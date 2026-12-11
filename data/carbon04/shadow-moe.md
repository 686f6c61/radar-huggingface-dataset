# Carbon04/Shadow-MoE

## Resumen

Shadow-MoE es un conjunto de modelos "sombra" (shadow models) de pequeno tamano disenados para acelerar la inferencia de `openai/gpt-oss-120b`, un modelo Mixture-of-Experts de 120 mil millones de parametros. Desarrollado por el autor independiente Carbon04 (JackCarbon2004 en GitHub), el proyecto no es un modelo generativo en si, sino un predictor de enrutamiento de expertos: pequenas redes que replican la estructura del modelo objetivo (las mismas 36 capas, 128 de ancho) y que predicen con antelacion que expertos va a seleccionar gpt-oss-120b en cada token. Un fork parcheado de llama.cpp usa esas predicciones para precargar los expertos por PCIe antes de que se necesiten, reduciendo el coste de la carga bajo demanda.

La propuesta es relevante porque ataca un cuello de botella concreto del despliegue de MoE grandes en hardware de consumo: la transferencia de expertos desde RAM del host a VRAM. Con un RTX 4090 y una cache de expertos del 20 %, el autor reporta entre un 5 y un 6 % de mejora end-to-end y entre un 8 y un 9 % mas de tokens por segundo en decodificacion a igual VRAM, con logits identicos a la carga bajo demanda. El modelo sombra por defecto (T-128) tiene 185,8 millones de parametros, ocupa unos 326 MiB de memoria del host y corre en CPU con 2-4 hilos.

El proyecto esta en fase preliminar (drop 2, publicado en diciembre de 2026), con licencia Apache 2.0 y pesos en formato GGUF. No es un modelo para generar texto, sino una infraestructura de aceleracion que requiere compilar el fork de llama.cpp del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sombra que replica la estructura de gpt-oss-120b (36 capas, dimension 128); predictor de enrutamiento de expertos |
| Parametros totales | 185.763.616 (T-128 por defecto); variantes experimentales de 181,0 M, 1,29 B, 1,30 B y 2,58 B |
| Parametros activos | No aplica (no es un MoE generativo; predice el enrutamiento del MoE objetivo) |
| Longitud de contexto | Hasta 1.024 posiciones |
| Tipos de cuantizacion | F16 y Q4_0 (archivos GGUF); el modelo objetivo usa los pesos MXFP4 oficiales de gpt-oss-120b |
| Idiomas soportados | No disponible (no genera texto; procesa ventanas de tokens del modelo objetivo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`kv-borrow-128.f16.gguf`, `kv-borrow-128.q4_0.gguf`, `token-only-128.f16.gguf`, etc.) |

## Arquitectura y entrenamiento

Cada modelo sombra es un transformer de 36 capas y anchura 128 que espeja la topologia de gpt-oss-120b y que se entrena para predecir, dado un contexto de tokens, que expertos seleccionara el modelo grande en la siguiente posicion. La variante por defecto, T-128, usa una estrategia de "KV-borrow" (reutiliza informacion de atencion del modelo objetivo) y tiene 185,8 M de parametros, aproximadamente el 0,16 % del tamano del modelo que acelera. Existe tambien una variante "token-only" de 181,0 M que sirve de control experimental.

El entrenamiento se evalua con dos conjuntos de ventanas de tokens: `hs20` (ventanas reservadas de FineWeb-Edu) y `book` (el conjunto por defecto del kit de GitHub). La metrica clave es Recall@4 con compuerta HS20: 67,36 para el T-128 por defecto, 66,54 para la version Q4_0 en GPU y 59,09 para el control token-only. El parche 0039 del fork de llama.cpp introduce lectura asincrona del prompt en segundo plano, de modo que el primer token no se retrasa (2-3 ms); los primeros 9-18 tokens de la respuesta no reciben pistas. No hay decodificacion especulativa ni cuantizacion adicional del modelo objetivo mas alla de sus pesos MXFP4 oficiales.

## Capacidades

- Prediccion de enrutamiento de expertos de gpt-oss-120b por token, con hasta 1.024 posiciones de contexto.
- Precarga de expertos por PCIe antes de que se necesiten, integrada en un fork parcheado de llama.cpp.
- Ejecucion en CPU (variante T-128, 2-4 hilos, x86-64 con AVX2, FMA y F16C) o en GPU (variante Q4_0, 206 MiB, con `SHADOW=128gpu`).
- Salida identica a la carga bajo demanda: logits iguales en todas las ejecuciones cronometradas.
- Modo asincrono de lectura del prompt (`LLAMA_SHADOW_PREFILL_ASYNC=0` recupera el comportamiento de espera anterior).
- No genera texto, no soporta tool calling ni agentes: es una capa de aceleracion, no un modelo de proposito general.
- Capacidades multilingues: no aplica (no procesa lenguaje de forma generativa).

## Casos de uso

- Aceleracion de inferencia de gpt-oss-120b en un unico RTX 4090: con una cache de expertos del 20 %, el modelo sombra precarga expertos por PCIe y reduce el tiempo end-to-end entre un 4,8 y un 5,9 % segun el conjunto de evaluacion.
- Servidores de inferencia con VRAM limitada: al mantener el mismo consumo de VRAM que la carga bajo demanda, permite servir el mismo modelo con mas tokens por segundo sin ampliar hardware.
- Despliegue de gpt-oss-120b con llama.cpp en entornos Linux con CUDA: el kit `bench.sh` permite medir la ganancia en cada host antes de adoptarlo en produccion.
- Investigacion sobre enrutamiento de MoE: los conjuntos `hs20-pairs-windows.i32` y `hs20-gate-windows.i32` permiten reproducir la evaluacion de Recall@4 y experimentar con predictores alternativos.
- Comparacion de estrategias de cache de expertos: el proyecto incluye variantes token-only y KV-borrow de distintos tamanos para estudiar el compromiso entre precision de prediccion y coste de memoria.
- Benchmarking de hardware: el script `bench.sh` genera una linea de resultado comparable entre hosts (tarjeta, generacion de PCIe, RAM, CPU) que se puede enviar al repositorio para ampliar la base de datos de ganancias por configuracion.

## Benchmarks y rendimiento

Resultados del build publicado (parche 0039, T-128 en CPU, host 4, RTX 4090 con caches dimensionadas para 24 GB), frente a carga bajo demanda a igual VRAM:

| Configuracion | Decodificacion | End-to-end |
|---|---:|---:|
| hs20, 20 % de expertos en cache | +9,27 % | +5,92 % |
| book, 20 % | +7,64 % | +4,76 % |
| hs20, tarjeta completa (35,9 %) | +5,67 % | +3,16 % |

Recall@4 (compuerta HS20) y ganancias de decodificacion por archivo, medidas antes del parche 0039:

| Archivo | Modelo | Recall@4 | Decodificacion vs demanda |
|---|---|---:|---|
| kv-borrow-128.f16.gguf (por defecto) | T-128, 185,8 M, CPU | 67,36 | +9,84 % (host 1), +10,38 % (host 2); book +8,66 %; tarjeta completa +6,76 % |
| kv-borrow-128.q4_0.gguf | T-128, Q4_0, GPU (206 MiB) | 66,54 | +7,58 % (hs20, 20 %); +3,79 % (tarjeta completa) |
| token-only-128.f16.gguf | token-only, 181,0 M, CPU | 59,09 | +8,25 % (host 1), +8,19 % (host 2); book +6,40 % |
| kv-borrow-360.f16.gguf | drop 1, 1,30 B (experimental) | 68,78 | +5,76 % en CPU; -9,11 % en GPU F16 (hs20) |
| kv-borrow-512.f16.gguf | drop 1, 2,58 B (experimental) | 70,99 | no medido a igual VRAM |

El autor indica que en otros dos hosts la misma build midio entre +0,6 % y +15 % end-to-end y entre +3,5 % y +23 % en decodificacion, y advierte que no deben compararse hosts entre si.

## Requisitos de hardware

- Modelo sombra T-128 en CPU: 326 MiB de memoria del host, 2-4 hilos (x86-64 con AVX2, FMA y F16C) y 2 MiB en GPU.
- Modelo sombra Q4_0 en GPU: 206 MiB de VRAM con `SHADOW=128gpu`.
- Modelo objetivo: gpt-oss-120b con pesos MXFP4; el autor probo con un RTX 4090 y caches dimensionadas para 24 GB.
- Entorno: Linux, driver NVIDIA y CUDA toolkit (`nvidia-smi` y `nvcc --version` operativos); en Ubuntu o Debian, `build-essential`, `git`, `cmake`, `python3-venv` y `python3-pip`.
- Despliegue: exclusivamente a traves del fork de llama.cpp del autor (github.com/JackCarbon2004/Shadow-MoE); no se menciona soporte para vLLM, TGI u Ollama.
- Latencia: lectura de un prompt de 512 tokens en 250-290 ms con 4 hilos; el primer token no se retrasa (2-3 ms); la respuesta va como maximo ~4 ms por detras de la carga bajo demanda y la supera de forma definitiva tras 2 tokens (hs20), 13 (book) o 19 (tarjeta completa).
- Los equipos de escritorio no han sido probados; todos los hosts del autor son servidores EPYC con muchos canales de memoria y nucleos libres.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otros predictores de enrutamiento de expertos comparables. La alternativa funcional directa es la carga bajo demanda de expertos de llama.cpp (linea base del proyecto) y el offload estandar con `-ot` / `--n-cpu-moe` (expertos calculados en CPU), que el autor declara no haber medido.

## Limitaciones y advertencias

- Proyecto preliminar: el autor califica los resultados como preliminares y la ganancia depende fuertemente del host (+0,6 % a +15 % end-to-end en tres servidores distintos).
- Solo soporta contexto de hasta 1.024 posiciones; no esta pensado para ventanas largas.
- Los primeros 9-18 tokens de cada respuesta no reciben pistas de precarga.
- Solo funciona con el fork parcheado de llama.cpp del autor; no es compatible con el llama.cpp estandar ni con otros motores de inferencia.
- Las variantes experimentales del drop 1 (1,30 B y 2,58 B) pierden rendimiento a igual VRAM en GPU (-9,11 % y -9,93 %); solo se conservan para experimentacion.
- No se han probado equipos de escritorio; el comportamiento en maquinas con menos canales de memoria y nucleos libres es desconocido.
- El modelo no genera texto ni ofrece garantias de calidad linguistica: es una capa de aceleracion y su fallo solo afecta al rendimiento, no a la salida, que permanece identica a la carga bajo demanda.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del fork de llama.cpp y la ausencia de pruebas en produccion desaconsejan adoptarlo sin validacion propia.
- No se dispone de informacion sobre sesgos, alucinacion o cobertura idiomatica porque el modelo no produce lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Carbon04/Shadow-MoE
- Repositorio GitHub: https://github.com/JackCarbon2004/Shadow-MoE
- Plantilla para enviar resultados de benchmark: https://github.com/JackCarbon2004/Shadow-MoE/issues/new?template=benchmark-result.yml
- Modelo objetivo: https://huggingface.co/openai/gpt-oss-120b
