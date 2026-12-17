# Luigi/Prime6-mfa-engine

## Resumen

Prime6-mfa-engine es un motor de inferencia en C++ publicado por el usuario Luigi en Hugging Face, no un modelo de lenguaje en si mismo. Su funcion es ejecutar los grafos "split-cache" de la familia de modelos Prime6 (Prime6-3.5GB y Prime6-2GB, orientados a resumen de reuniones en chino) sobre CPU mediante LiteRT y XNNPACK, con soporte principal para Android arm64-v8a. El repositorio contiene el codigo fuente (`mfa_engine.{cc,h}`, `split_attn.*`, `i8_attn.*`, `mfa_host.cc`), binarios precompilados para Android arm64-v8a (`libmfa.so`, `mfa_host`, `libLiteRt.so`, `libomp.so`) y sumas SHA256.

Tecnicamente, el motor implementa una cache KV int8 por token y por cabeza escrita por el propio engine, atencion int8 fusionada, una ventana deslizante (SWA) en anillo de 512 slots y un mecanismo de "reduced-vocabulary scatter" mediante ficheros `.ids`. El repositorio tiene un tamano de 0.0 GB y no incluye pesos del modelo: solo el runtime. La relevancia actual reside en que permite ejecutar modelos de varios gigabytes en moviles de gama media-alta sin GPU dedicada, con cifras medidas en un Snapdragon 855.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia C++ sobre LiteRT + XNNPACK (no es un modelo; ejecuta grafos `.tflite` con cache KV split) |
| Parametros totales | no disponible (depende del modelo Prime6 cargado: 2 GB o 3.5 GB de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 32 000 tokens medidos en los modelos Prime6 (SWA de 512 slots) |
| Tipos de cuantizacion | Cache KV int8 por token y por cabeza; atencion int8 fusionada; cuantizacion de pesos no especificada |
| Idiomas soportados | no disponible (los modelos Prime6 asociados estan orientados a chino) |
| Licencia | GPL-3.0 (LiteRT y `third_party/litert`: Apache-2.0; `libomp.so`: LLVM Apache-2.0 con excepcion LLVM) |
| Formato de pesos | Grafos LiteRT `.tflite` + fichero `.ids` de vocabulario reducido + `auxiliary.tflite` y embedders en el directorio del modelo |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: es un runtime. La arquitectura del motor se organiza en torno a un `mfa::Engine` derivado del proyecto Prime Minutes, extendido para el layout "split-cache" de los grafos Prime6. Las piezas clave son: cache KV int8 escrita por el motor con granularidad por token y por cabeza, atencion int8 fusionada (`i8_attn.*`), ventana deslizante en anillo de 512 slots (`SWA ring`) y scatter de vocabulario reducido a traves de ficheros `.ids` colocados junto al grafo principal. El motor no aplica el logit softcap: el llamador debe aplicar `30·tanh(x/30)` antes del sampler, que corre fuera del engine (DRY, gramatica, longitud minima).

En cuanto al entrenamiento, no hay datos: el motor no se entrena y la model card no describe el entrenamiento de los modelos Prime6 subyacentes. La innovacion tecnica destacable es la combinacion de cache KV int8, atencion int8 fusionada y ventana deslizante de 512 slots para mantener el consumo de memoria acotado en dispositivos moviles, con un contrato de integracion documentado (`prefill_prefix(ids)` y `step(tok, pos)` que devuelve logits crudos dispersados al vocabulario completo).

## Capacidades

- Ejecucion de inferencia en CPU sobre LiteRT y XNNPACK, sin GPU dedicada.
- Soporte de cache KV int8 por token y por cabeza con atencion int8 fusionada.
- Ventana deslizante (SWA) en anillo de 512 slots para contextos largos con memoria acotada.
- Scatter de vocabulario reducido mediante ficheros `.ids`.
- Prefill por chunks configurable (`MFA_PREFILL=128` en la referencia; 512 en la medicion historica de la A53).
- Decodificacion greedy en el CLI `mfa_host`, con timings impresos; el sampler (DRY, gramatica, longitud minima) se ejecuta fuera del motor.
- Compilacion para Android arm64-v8a con NDK r27c; instrucciones para iOS (sin probar) con Xcode 15+ y CMake 3.24+.
- No es un modelo generativo: no tiene capacidades de razonamiento, codigo, vision ni tool calling propias; dependen del modelo Prime6 que cargue.

## Casos de uso

- Resumen de reuniones en movil: el motor ejecuta los grafos Prime6-3.5GB o Prime6-2GB orientados a resumen de reuniones en chino, con contextos de hasta 32 000 tokens y un pico de memoria de 3.32-3.33 GB (3.5GB) o 1.98 GB (2GB a 32k), adecuado para dispositivos con 12 GB de RAM como el Galaxy Note 10+.
- Integracion en aplicaciones Android nativas: el binario `libmfa.so` (arm64-v8a, NDK r27c) se enlaza en la app y se invoca mediante el contrato `prefill_prefix(ids)` / `step(tok, pos)`, con el sampler de la app ejecutandose fuera del motor.
- Procesamiento offline en dispositivos sin conectividad: al ejecutarse integramente en CPU con LiteRT y XNNPACK, no requiere red ni GPU, lo que permite transcripcion-resumen local en entornos aislados.
- Prototipado en host Linux: el build de host (`cmake -S src -B build`) permite validar prompts y tiempos con `mfa_host` antes de desplegar en Android.
- Evaluacion de latencia en dispositivos de gama media: las cifras publicadas (39.1 tok/s de prefill a 4k y 4.67 tok/s de decode en Snapdragon 855) sirven como referencia para dimensionar experiencias de usuario en moviles.
- Despliegue en iOS (experimental): la model card proporciona pasos con CMake y Xcode 15+ para compilar `libmfa` para iOS arm64, aunque el autor indica que no esta probado y que pueden requerirse ajustes en `src/CMakeLists.txt`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican mediciones de rendimiento del motor:

| Modelo | Dispositivo | Prefill 4k / 32k (tok/s) | Decode 4k / 32k (tok/s) | Peak VmHWM |
|---|---|---|---|---|
| Prime6-3.5GB | Galaxy Note 10+ (Snapdragon 855, 12 GB, 4 hilos, `MFA_PREFILL=128`) | 39.1 / 19.3 | 4.67 / 1.83 | 3.32-3.33 GB |
| Prime6-2GB | Galaxy Note 10+ (mismas condiciones) | 36.4-36.6 / 21.4 | 5.3-5.4 / 2.07 | 1.98 GB (32k); `MemAvailable` minimo 7.4 GB |
| Prime6-3.5GB (historico) | Galaxy A53 (5 hilos, chunk 512) | 22.7 (3.6k) / 14.8 (32k) | 3.27 (3.6k) / 1.69 (32k) | 3.12 GB (3.6k) / 3.33 GB (32k) |

Nota del autor: las cifras de Note 10+ y A53 no son comparables entre si.

## Requisitos de hardware

- VRAM/RAM estimada: pico de 3.32-3.33 GB para Prime6-3.5GB y 1.98 GB para Prime6-2GB a 32k; el autor indica `MemAvailable` minimo de 7.4 GB en el dispositivo de referencia para el modelo de 2 GB.
- GPU recomendadas: no aplica; el motor esta disenado para CPU con LiteRT + XNNPACK.
- Dispositivos probados: Samsung Galaxy Note 10+ (SM-N9750, Snapdragon 855, 12 GB, 4 hilos) como referencia desde 2026-12-05; Samsung Galaxy A53 (5 hilos) como referencia historica.
- Cabe en moviles de gama media-alta con 8-12 GB de RAM; no hay datos de ejecucion en GPUs de escritorio ni consumer.
- Opciones de despliegue: binario `libmfa.so` + `mfa_host` en Android arm64-v8a (NDK r27c); build de host con CMake; instrucciones para iOS arm64 con Xcode 15+ (no probadas). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (decode entre 1.69 y 5.4 tok/s segun modelo, contexto y dispositivo; prefill entre 14.8 y 39.1 tok/s).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (motores de inferencia on-device para LiteRT en Android). El propio autor menciona como modelos asociados Prime6-3.5GB y Prime6-2GB, pero no se aportan datos de alternativas como MLC LLM, llama.cpp Android o MediaPipe LLM Inference.

## Limitaciones y advertencias

- El repositorio contiene solo el runtime, no los pesos: sin los modelos Prime6 (2 GB o 3.5 GB) el motor no puede ejecutar inferencia.
- Licencia GPL-3.0: impone obligaciones de copyleft en obras derivadas; puede ser incompatible con aplicaciones propietarias que enlacen `libmfa.so`. LiteRT y `libomp.so` tienen licencias Apache-2.0 / LLVM aparte.
- El motor no aplica el logit softcap: el llamador debe aplicar `30·tanh(x/30)` antes del sampler o los resultados seran incorrectos.
- El sampler (DRY, gramatica, longitud minima) no esta incluido en el motor; debe implementarse fuera.
- La build de iOS no esta probada y puede requerir editar `src/CMakeLists.txt` (sufijo `.so`, flag `-march`).
- Los binarios precompilados en `dist/` no son reproducibles byte a byte: una recompilacion no coincidira con `SHA256SUMS`, que fija los ficheros probados en la Galaxy A53.
- Las cifras de rendimiento son especificas de dos dispositivos Android y no deben extrapolarse; el autor advierte que Note 10+ y A53 no son comparables.
- No hay informacion sobre sesgos, alucinacion ni idiomas del motor; esas propiedades dependen de los modelos Prime6, orientados a chino.
- Contexto maximo medido: 32 000 tokens; no hay datos de comportamiento por encima.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Luigi/Prime6-mfa-engine
- Modelo asociado Prime6-3.5GB: https://huggingface.co/Luigi/Prime6-3.5GB-meeting-summarizer-zh-LiteRT
- Modelo asociado Prime6-2GB: https://huggingface.co/Luigi/Prime6-2GB-meeting-summarizer-zh-LiteRT
- Documento de integracion (secciones 11-13): https://github.com/vieenrose/meeting-summarizer/blob/main/docs/voxsumdroid-integration.md
