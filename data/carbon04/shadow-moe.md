# Carbon04/Shadow-MoE

## Resumen

Shadow-MoE es un conjunto de modelos "sombra" (shadow models) de pequeno tamano disenados por Carbon04 para predecir las selecciones de expertos del modelo openai/gpt-oss-120b antes de que se necesiten. No es un modelo de lenguaje autonomo: es un componente auxiliar que replica la estructura del MoE objetivo (36 capas, entre el 1 % y el 2 % de sus parametros) y que, integrado en un fork parcheado de llama.cpp, permite precargar expertos por PCIe antes de que el decodificador los solicite. El objetivo es acelerar la inferencia cuando solo una parte de los pesos de los expertos cabe en VRAM.

La relevancia es practica: en escenarios de offloading de expertos (20 % de los pesos de expertos residentes en una RTX 4090 de 24 GB), el autor reporta entre un 7 % y un 9,5 % mas de tokens por segundo en decodificacion, con logits identicos a la carga bajo demanda. Las ganancias son modestas y preliminares, medidas con batch 1 y contextos de hasta 1024 tokens, pero el planteamiento (prediccion de routing para prefetch) es poco habitual y tecnicamente interesante.

Los pesos publicados son tres sombras en formato GGUF F16 (1,29B y 1,30B para las variantes token-only y KV-borrow de 360, y 2,58B para la KV-borrow de 512), junto con ficheros de calibracion y ventanas de benchmark. El repositorio ocupa 10,4 GB e incluye 1.304.173.440 parametros reales en safetensors segun los metadatos de Hugging Face. La licencia de los ficheros es Apache 2.0 y el codigo del repositorio es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos sombra que replican la estructura del MoE gpt-oss-120b (36 capas); predicen selecciones de expertos; variantes token-only y KV-borrow |
| Parametros totales | 1.304.173.440 (variante por defecto, kv-borrow-360); 2,58B en kv-borrow-512; 1,29B en token-only-360 |
| Parametros activos | No aplica (son modelos sombra, no MoE desplegables de forma autonoma) |
| Longitud de contexto | Hasta 1024 posiciones (una sola secuencia) |
| Tipos de cuantizacion | F16 en las sombras; el modelo objetivo usa los pesos MXFP4 originales de gpt-oss-120b |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (ficheros); MIT (codigo del repositorio) |
| Formato de pesos | GGUF (F16); ficheros de calibracion y ventanas en formato i32 |

## Arquitectura y entrenamiento

Las sombras son redes pequenas entrenadas desde inicializacion aleatoria sobre las decisiones de routing de gpt-oss-120b; no contienen pesos del modelo base. La variante KV-borrow lee en tiempo de ejecucion la cache KV del modelo objetivo (sin almacenarla) para mejorar la prediccion, mientras que la token-only se basa unicamente en los tokens. Cada sombra predice, capa a capa, que expertos seleccionara el MoE, y un llama.cpp parcheado (upstream 2392423 mas 16 parches) usa esas predicciones para copiar expertos por PCIe antes de que se necesiten. No hay decodificacion especulativa ni cuantizacion adicional.

El entrenamiento se realizo en PyTorch (los checkpoints no se publican). La metrica de calidad reportada es Recall@4 con la puerta HS20: 68,78 para kv-borrow-360, 70,99 para kv-borrow-512 y 61,68 para token-only-360. Como referencia, un predictor perfecto daria entre un 21,9 % y un 25,2 % de mejora, frente al 7-9,5 % obtenido, lo que situa el margen de mejora del enfoque.

## Capacidades

- Prediccion de selecciones de expertos del MoE gpt-oss-120b para prefetch por PCIe.
- Precarga de expertos antes de la decodificacion, reduciendo esperas de transferencia.
- Dos modos de prediccion: token-only (solo tokens) y KV-borrow (usa la cache KV del objetivo).
- Integracion con un fork especifico de llama.cpp (no funciona con llama.cpp upstream).
- Ejecucion en el programa de benchmark del fork y en `./run.sh` (llama-completion, un unico prompt).
- Salidas identicas a la carga bajo demanda: los logits coinciden en todas las ejecuciones cronometradas.
- No soporta tool calling, agentes, vision ni audio: no es un modelo generativo de proposito general.

## Casos de uso

- Aceleracion de inferencia de gpt-oss-120b con offloading de expertos: cuando solo el 20 % de los pesos de expertos cabe en una RTX 4090, la sombra precarga los expertos previstos y reduce las pausas por PCIe, con ganancias del 7-9,5 % en tokens/s.
- Investigacion sobre routing en MoE: las sombras permiten estudiar la predictibilidad de las selecciones de expertos y comparar estrategias (token-only frente a KV-borrow) con metricas de Recall@4.
- Laboratorio de tecnicas de prefetch: sirve como banco de pruebas para medir el impacto de la prediccion de routing en latencia y throughput antes de invertir en hardware con mas VRAM.
- Despliegue en estaciones de trabajo con una GPU de 24 GB y 80 GB de RAM: el escenario minimo documentado (Linux, CUDA, RTX 4090, 80 GB de RAM, 80 GB de disco) encaja en equipos de desarrollo de un solo usuario.
- Validacion de reproducibilidad: el script `./bench.sh` permite ejecutar comparaciones pareadas demanda frente a sombra en el propio equipo y compartir resultados con el autor.
- Base para extension a otros MoE abiertos: el autor anuncia resultados proximos sobre Inkling 2 Mini, lo que sugiere reutilizacion del metodo en otros modelos con routing similar.

## Benchmarks y rendimiento

| Metrica | kv-borrow-360 | kv-borrow-512 | token-only-360 | Predictor perfecto |
|---|---:|---:|---:|---:|
| Recall@4 (HS20-gate) | 68,78 | 70,99 | 61,68 | no disponible |
| Decode tokens/s vs demanda (host A) | +9,53 % | no comparable | +8,08 % | +25,2 % |
| Decode tokens/s vs demanda (host B) | no disponible | +9,12 % | no disponible | +21,9 % |
| Fresh-clone (host C, FineWeb-Edu) | +7,00 % | no disponible | no disponible | no disponible |
| Fresh-clone (host C, ventanas de libro) | +8,30 % | no disponible | no disponible | no disponible |

Condiciones: una RTX 4090, batch 1, contextos de hasta 1024 tokens, 20 % de pesos de expertos residentes en VRAM, tres pares por modelo, una semilla por modelo. La comparacion KV-borrow frente a token-only se declara ambigua (1,3 % de diferencia, umbral del 2 %). La linea base es carga bajo demanda, no el offload estandar de llama.cpp con `-ot`/`--n-cpu-moe`, que el autor no ha medido.

## Requisitos de hardware

- VRAM: 24 GB de GPU NVIDIA; el escenario medido mantiene el 20 % de los pesos de expertos en VRAM y el resto se transfiere por PCIe.
- RAM: al menos 80 GB.
- Disco: unos 80 GB (repositorio de 10,4 GB mas pesos del modelo objetivo).
- GPU recomendadas: RTX 4090 (unica verificada); no se documentan resultados en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB, con las limitaciones descritas.
- Despliegue: exclusivamente en el fork de llama.cpp del autor (upstream 2392423 + 16 parches); llama.cpp estandar no carga estos ficheros. `llama-server` y `llama-cli` aun no arrancan la sombra; solo el programa de benchmark y `./run.sh`.
- Latencia y throughput: incrementos de 7-9,5 % en tokens/s de decodificacion respecto a la carga bajo demanda; no se publican valores absolutos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shadow-MoE (kv-borrow-360) | 1,30B | 1024 | Predictor de routing para gpt-oss-120b | Apache 2.0 (ficheros), MIT (codigo) | GGUF en HF; requiere fork de llama.cpp |
| Shadow-MoE (token-only-360) | 1,29B | 1024 | Predictor de routing (solo tokens) | Apache 2.0 (ficheros), MIT (codigo) | GGUF en HF; requiere fork de llama.cpp |
| Shadow-MoE (kv-borrow-512) | 2,58B | 1024 | Predictor de routing con ventana mayor | Apache 2.0 (ficheros), MIT (codigo) | GGUF en HF; requiere fork de llama.cpp |

No se conocen modelos publicos comparables de prediccion de routing para MoE con resultados medidos; el autor no cita alternativas directas. La comparacion natural seria con el propio gpt-oss-120b sin sombra (linea base de carga bajo demanda), frente al cual la mejora es del 7-9,5 %.

## Limitaciones y advertencias

- Ganancias modestas y preliminares: 7-9,5 % en decodificacion, con una sola semilla por modelo y batch 1.
- Solo funciona con el fork de llama.cpp del autor; llama.cpp upstream no carga los ficheros.
- `llama-server` y `llama-cli` no arrancan la sombra todavia; el soporte de servidor esta anunciado como siguiente paso.
- Una sola secuencia y solo las primeras 1024 posiciones.
- La linea base es carga bajo demanda; no se ha comparado con el offload estandar de llama.cpp (`-ot`/`--n-cpu-moe`), por lo que la ventaja frente a configuraciones habituales es desconocida.
- Los resultados varian entre hosts (7-9,5 % en tres maquinas) y dependen de la generacion de PCIe y de la RAM.
- La comparacion KV-borrow frente a token-only es ambigua segun el propio autor.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; su unico proposito es el prefetch de expertos.
- No se publican los checkpoints de entrenamiento en PyTorch, lo que limita la reproducibilidad del entrenamiento.
- Las ventanas de benchmark incluyen tokens de FineWeb-Edu (ODC-By 1.0) sujetos tambien a los terminos de Common Crawl.
- El uso de gpt-oss-120b queda sujeto a su licencia Apache 2.0 y a la politica de uso de OpenAI; esta herramienta no altera esos terminos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Carbon04/Shadow-MoE
- Repositorio de codigo: https://github.com/JackCarbon2004/Shadow-MoE
- Plantilla para enviar resultados de benchmark: https://github.com/JackCarbon2004/Shadow-MoE/issues/new?template=benchmark-result.yml
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Dataset de benchmark: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
