# loom-draft/XHToken-Spark-X2.5-1.7B-loom

## Resumen

XHToken-Spark-X2.5-1.7B-loom es un paquete de ejecucion en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `XHToken/Spark-X2.5-1.7B-GGUF`, en su variante cuantizada `Q4_K_M`. Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero: se trata de un artefacto de portabilidad que traduce el grafo de computo del modelo original a programas Loom, pensados para ejecutarse sobre GPUs AMD mediante el runtime `hrx-system` y la pila `hrx-loom`.

El modelo subyacente tiene 1.700 millones de parametros y una ventana de contexto de 40.960 tokens por peticion, segun la propia tarjeta. Su interes practico no reside en la calidad del modelo base, sino en el objetivo del proyecto Loom: ofrecer una via de inferencia alternativa a llama.cpp sobre hardware AMD, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151). La generacion se hizo con `loom-port` sin intervencion de un LLM en el bucle, a partir de un commit concreto del runtime.

La relevancia actual es limitada y experimental: el propio autor lo etiqueta como "draft runtime", advierte que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavia no pueden servir estos programas, y todas las puertas de correccion y las mediciones de rendimiento aparecen como "not yet re-measured". Es, por tanto, un artefacto de evaluacion temprana para desarrolladores que sigan el ecosistema Loom sobre ROCm, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; no se detalla en la informacion proporcionada) |
| Parametros totales | 1.700 millones (segun el nombre del checkpoint, 1.7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |

Otros datos operativos declarados en la tarjeta: maximo de tokens de salida 4.096 (preset `max_tokens`), concurrencia de 1 peticion simultanea, API compatible con OpenAI en `/v1/chat/completions`, y esquema de tarjeta `loom-card/3`.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base `XHToken/Spark-X2.5-1.7B-GGUF` ni sobre su proceso de entrenamiento: la tarjeta de este repositorio solo describe el empaquetado, no el modelo. Lo unico deducible es que se trata de un transformer de 1.7B parametros con ventana de 40.960 tokens, cuantizado en Q4_K_M, y que el paquete Loom conserva el checkpoint sin modificar (no hay fine-tuning ni destilacion en este paso).

La innovacion tecnica relevante esta en la capa de ejecucion, no en los pesos. `loom-port` genera programas `.loom` que implementan las operaciones del grafo (kernels) para el backend ROCm/hrx-system, y el paquete se sirve con `loom-serve` exponiendo una API estilo OpenAI. La tarjeta documenta un conjunto de puertas de verificacion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) cuyo proposito es demostrar equivalencia numerica frente a llama.cpp sobre el mismo GGUF; sin embargo, ninguna de ellas tiene medicion registrada en esta publicacion. Tampoco se declara uso de decodificacion especulativa ni de atencion lineal: la fila de decodificacion especulativa figura como "not applicable".

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Concurrencia de una sola peticion simultanea.
- Tool calling: estado "no determinado" en la tarjeta; no hay evidencia registrada.
- Razonamiento o modo thinking: estado "no determinado"; el campo de esfuerzo de razonamiento figura como no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Multilingue: no disponible; la tarjeta no declara idiomas.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado"; la puerta `sampling` no tiene medicion registrada.

## Casos de uso

- Evaluacion de la pila Loom sobre AMD: el caso de uso principal es medir si los programas generados por `loom-port` reproducen la salida de llama.cpp sobre el mismo GGUF. Sirve para desarrolladores que contribuyan al runtime o quieran validar kernels ROCm antes de que exista una release estable.
- Pruebas de integracion con `loom-serve`: permite levantar un endpoint compatible con OpenAI en local y comprobar el flujo completo (`loom-fetch`, `loom-serve`, peticion `curl`) en un entorno controlado con GPU AMD.
- Comparativas de rendimiento en Strix Halo: el paquete esta orientado explicitamente a gfx1151 (Ryzen AI Max+ 395), de modo que puede usarse como banco de pruebas para comparar throughput y latencia frente a llama.cpp en ese SoC, aunque las cifras aun no estan medidas.
- Prototipado de asistentes de chat de contexto largo: con 40.960 tokens de ventana y un modelo de 1.7B en Q4_K_M, es viable experimentar con resumenes de documentos extensos o analisis de ficheros de hasta decenas de miles de tokens en equipos con memoria unificada.
- Integracion en Lemonade: la tarjeta documenta `lemonade pull loom-draft/XHToken-Spark-X2.5-1.7B-loom` como via de despliegue, por lo que el paquete sirve para probar el soporte de paquetes Loom dentro de ese servidor local, con la salvedad de que la version publicada todavia no puede servirlos.
- Referencia para autores de paquetes Loom: el repositorio incluye `model.json`, `model.json.lock`, `llm_config.json`, `info.json` y `REPORT.md`, lo que lo convierte en una plantilla util para entender el esquema `loom-card/3` y el formato de evidencias de las puertas de correccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin medicion registrada. Tampoco hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia orientativa, un modelo de 1.7B en Q4_K_M ocupa del orden de 1 a 1,2 GB de pesos, a lo que hay que sumar la cache KV para 40.960 tokens de contexto, cuyo tamano exacto no se publica.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Backend: ROCm a traves de `hrx-system` y `hrx-loom`; no se menciona soporte CUDA ni Metal.
- Compatibilidad con GPU de consumo: no confirmada. El paquete esta construido contra ROCm/hrx-system y no se declara funcionamiento en RTX 4090 ni en GPUs NVIDIA.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/XHToken-Spark-X2.5-1.7B-loom`) y descarga con `loom-fetch`. Para el commit concreto del runtime es necesario compilar `loom-serve` desde `loom-port` con Bazel: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Parametros de ejecucion recomendados por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no se han medido en esta publicacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| XHToken-Spark-X2.5-1.7B-loom | 1,7B | 40.960 tokens | Paquete Loom (`.loom`) sobre GGUF Q4_K_M | MIT | Borrador, sin mediciones |
| XHToken/Spark-X2.5-1.7B-GGUF | 1,7B | no disponible en esta ficha | GGUF | MIT (heredada) | Checkpoint base del que deriva este paquete |
| llama.cpp sobre el mismo GGUF | 1,7B | 40.960 tokens (referencia usada por las puertas) | GGUF | MIT | Runtime de referencia frente al que se valida Loom |

La comparativa con modelos de la misma categoria (por ejemplo, otras familias de 1,5B a 2B como Qwen2.5-1.5B o Llama-3.2-1B) no se puede establecer con rigor porque no hay datos de benchmarks ni de arquitectura del modelo base en la informacion disponible. La comparacion relevante aqui es de runtime, no de modelo: este paquete se posiciona como alternativa a llama.cpp sobre AMD ROCm, sin evidencia numerica todavia.

## Limitaciones y advertencias

- Estado de borrador: el autor lo etiqueta como "draft runtime" y advierte que `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Ausencia total de evidencias: ninguna puerta de correccion tiene medicion registrada, por lo que no hay prueba de equivalencia numerica con llama.cpp en esta publicacion.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo figuran como "not determined"; no deben asumirse en produccion.
- Sin datos de arquitectura, entrenamiento ni idiomas del modelo base: no se puede evaluar su calidad, sesgos ni cobertura linguistica desde esta ficha.
- Riesgo de alucinacion: desconocido, al no haber benchmarks ni evaluaciones publicadas.
- Concurrencia limitada a una peticion simultanea, lo que descarta escenarios de servido con carga real.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero la licencia del modelo base debe verificarse en `XHToken/Spark-X2.5-1.7B-GGUF` antes de redistribuir.
- Dependencia de hardware AMD: no se declara soporte para NVIDIA ni Apple Silicon, lo que restringe su portabilidad.
- La informacion de busqueda web disponible no contiene resultados relevantes sobre este modelo (los resultados recuperados corresponden a productos y servicios ajenos llamados "Loom"), por lo que no hay fuentes externas que corroboren las afirmaciones de la tarjeta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/XHToken-Spark-X2.5-1.7B-loom
- Checkpoint base GGUF: https://huggingface.co/XHToken/Spark-X2.5-1.7B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado para la generacion: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
