# Luigi/Prime6-mfa-engine

## Resumen

Prime6 mfa engine es un motor de inferencia C++ que ejecuta los grafos de la familia de modelos Prime6 con un esquema de cache dividido (split-cache), pensado para ejecucion en CPU de dispositivos Android mediante LiteRT y XNNPACK. Lo publica el usuario Luigi en Hugging Face bajo el identificador `Luigi/Prime6-mfa-engine` y esta derivado del `mfa::Engine` de la aplicacion Prime Minutes.

El repositorio no contiene pesos de un modelo, sino codigo fuente, binarios compilados para Android arm64-v8a (`libmfa.so`, `mfa_host`, `libLiteRt.so`, `libomp.so`) y sumas de verificacion SHA-256. El motor da servicio a modelos externos de la misma familia: Prime6 v2 (actual), Prime6-3.5GB (retirado) y Prime6-2GB v1, todos ellos etiquetados como resumidores de reuniones en chino (`meeting-summarizer-zh`).

Su relevancia radica en que documenta cifras de rendimiento medidas en hardware movil real, con caches KV int8 por token y por cabeza, atencion fusionada en int8, un anillo SWA de 512 ranuras y vocabulario disperso reducido (`.ids`). El autor indica expresamente que la rama de iOS no se ha compilado ni probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia C++ sobre grafos LiteRT (ejecucion CPU con XNNPACK); no es un modelo, no aplica arquitectura de red |
| Parametros totales | No disponible (el repositorio aloja codigo y binarios; los pesos residen en los repos de modelos) |
| Parametros activos | No disponible |
| Longitud de contexto | 32 768 tokens (mediciones realizadas a 4k y 32k); anillo SWA de 512 ranuras |
| Tipos de cuantizacion | Cache KV int8 por token y por cabeza; atencion fusionada en int8; cuantizacion de pesos no disponible |
| Idiomas soportados | No disponibles (los modelos servidos se etiquetan como `meeting-summarizer-zh`) |
| Licencia | GPL-3.0; `libLiteRt.so` y `third_party/litert` en Apache-2.0; `libomp.so` en LLVM (Apache-2.0 con excepcion LLVM) |
| Formato de pesos | Grafos `.tflite` con fichero de vocabulario reducido `.ids`; embedders y `auxiliary.tflite` en el directorio del modelo |

Datos adicionales del repositorio:

| Dato | Valor |
|---|---|
| Tamano del repositorio | 0.0 GB |
| Libreria declarada | litert |
| Etiquetas | litert, on-device, android, inference-engine |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-04 |
| Ultima actualizacion | 2026-12-28 |
| Toolchain Android | NDK r27c, `-march=armv8.2-a+dotprod+fp16`, `ANDROID_PLATFORM=android-28` |

## Arquitectura y entrenamiento

El proyecto implementa `mfa::Engine` extendido con un diseno de cache dividido: la cache KV se escribe por token y por cabeza en int8, la atencion se ejecuta de forma fusionada en int8, se mantiene un anillo de ventana deslizante (SWA) de 512 ranuras y se aplica dispersion sobre un vocabulario reducido mediante el fichero `.ids` situado junto al grafo `main.tflite`. El runtime es LiteRT con XNNPACK sobre CPU, sin dependencia de GPU. Los ficheros fuente son `mfa_engine.{cc,h}`, `split_attn.*`, `i8_attn.*` y `mfa_host.cc`, con cabeceras de LiteRT incluidas en `third_party/`.

No hay informacion sobre entrenamiento de los modelos servidos en la model card: no se indican tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. El motor controla la generacion de forma parcial: `mfa_host` decodifica de forma voraz e imprime ids y tiempos, mientras que el muestreo de la aplicacion (`sampler_profile.json` en el repositorio del modelo) se ejecuta fuera del motor llamando a `prefill_prefix(ids)` y luego a `step(tok, pos)`. El contrato de integracion es relevante porque el motor no aplica el `logit softcap`: el llamador debe aplicar `30·tanh(x/30)` antes del muestreador para las logicas de DRY, gramatica y longitud minima. No se mencionan decodificacion especulativa ni otras tecnicas fuera del cache dividido y el SWA.

## Capacidades

- Inferencia en CPU de dispositivos Android arm64-v8a mediante LiteRT y XNNPACK, sin aceleracion GPU ni NPU indicada.
- Ejecucion de grafos con cache dividido: cache KV int8 por token y por cabeza y atencion fusionada en int8.
- Ventana deslizante con anillo SWA de 512 ranuras, compatible con prompts largos de hasta 32k tokens.
- Decodificacion voraz en la CLI `mfa_host` con salida de ids y tiempos de prefill y decode.
- Interfaz `prefill_prefix(ids)` y `step(tok, pos)` que devuelve logicas en crudo dispersas al vocabulario completo, apta para muestreadores externos con DRY, restricciones gramaticales y longitud minima.
- Soporte de vocabulario reducido mediante fichero `.ids` junto al grafo principal.
- Compatibilidad declarada con tres modelos de la familia Prime6: v2, 3.5GB y 2GB v1.
- No se documenta tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Resumen de reuniones en local en Android: el motor ejecuta los modelos `meeting-summarizer-zh` con ventanas de hasta 32k tokens, lo que permite procesar transcripciones largas sin salir del dispositivo y sin coste de API.
- Integracion en aplicaciones Android existentes: `libmfa.so` se enlaza mediante CMake con NDK r27c y sustituye al motor original `mfa::Engine` manteniendo el contrato de `prefill_prefix`/`step`.
- Experimentacion con cuantizacion int8 de cache KV: al exponer el layout por token y por cabeza, el motor sirve de banco de pruebas para medir impacto de precision en perplejidad y velocidad.
- Despliegue en dispositivos de gama media y alta con poca memoria: con peak VmHWM de 2,11 GiB a 32k en Prime6 v2, es adecuado para telefonos con 8-12 GB de RAM.
- Prototipado de muestreadores personalizados: la devolucion de logicas sin softcap permite acoplar DRY, gramaticas y control de longitud minima sin recompilar el motor.
- Evaluacion comparativa de variantes de modelo: el mismo binario ejecuta Prime6 v2, Prime6-3.5GB y Prime6-2GB v1, lo que facilita comparar latencia y consumo de memoria en un mismo dispositivo.
- Compilacion reproducible y auditoria de binarios: el repositorio incluye comandos de build y `SHA256SUMS` para verificar los binarios probados en Galaxy A53.

## Benchmarks y rendimiento

Mediciones del autor en Samsung Galaxy Note 10+ (SM-N9750, Snapdragon 855, 12 GB, 4 hilos, `MFA_PREFILL=128`):

| Modelo | Prefill 4k (tok/s) | Prefill 32k (tok/s) | Decode 4k (tok/s) | Decode 32k (tok/s) | Peak VmHWM |
|---|---|---|---|---|---|
| Prime6 v2 | 56.6 | 26.9 | 7.35 | 3.13 | 2.11 GiB (32k) |
| Prime6-3.5GB | 39.1 | 19.3 | 4.67 | 1.83 | 3.32-3.33 GB |
| Prime6-2GB v1 | 36.4-36.6 | 21.4 | 5.3-5.4 | 2.07 | 1.98 GB (32k); minimo `MemAvailable` del dispositivo 7.4 GB |

Mediciones historicas en Samsung Galaxy A53 (5 hilos, chunk de prefill 512; el dispositivo ya no es referencia). Prime6-3.5GB, prompt de 3600 tokens: prefill 22.7 tok/s, decode 3.27 tok/s, VmHWM 3.12 GB. A 32k: prefill 14.8 tok/s, decode 1.69 tok/s, VmHWM 3.33 GB. El autor advierte de que las cifras de Note 10+ y A53 no son comparables entre si.

No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Ejecucion en CPU: el motor no usa GPU ni NPU; requiere LiteRT y XNNPACK.
- Memoria: peak VmHWM de 2,11 GiB a 32k con Prime6 v2, 3,32-3,33 GB con Prime6-3.5GB y 1,98 GB con Prime6-2GB v1. Con 2GB v1 se documento un minimo de `MemAvailable` de 7,4 GB en el dispositivo de prueba.
- Dispositivos de referencia: Samsung Galaxy Note 10+ (Snapdragon 855, 12 GB, 4 hilos) y, historicamente, Samsung Galaxy A53 (5 hilos).
- No cabe en GPUs de consumo porque no hay backend GPU; el requisito es un SoC Android arm64-v8a compatible con `armv8.2-a+dotprod+fp16` (ajustable con `-DMFA_MARCH`). `ANDROID_PLATFORM=android-28`.
- Compilacion: NDK r27c, CMake, con `src/android/CMakeLists.txt` para Android y `src/CMakeLists.txt` para host.
- Latencia y throughput: prefill de 26,9 a 56,6 tok/s y decode de 3,13 a 7,35 tok/s segun modelo y longitud de contexto en Note 10+; en A53, decode de 1,69 a 3,27 tok/s.
- iOS: no compilado ni probado; el autor indica que requiere macOS con Xcode 15+ y CMake 3.24+, y que los parametros `.so` y `-march` de `src/CMakeLists.txt` podrian necesitar cambios para un objetivo framework o estatico.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros motores de inferencia comparables con datos publicados en el mismo formato ni modelos de referencia de la misma categoria con especificaciones verificables.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft sobre obras derivadas, lo que puede ser incompatible con aplicaciones propietarias. `libLiteRt.so` y `third_party/litert` quedan bajo Apache-2.0 y `libomp.so` bajo LLVM (Apache-2.0 con excepcion LLVM), según el propio README.
- No es un modelo: no contiene pesos ni se pueden evaluar capacidades linguisticas directamente sobre este repositorio.
- Los binarios publicados no son byte-identicos a una recompilacion; el autor advierte de que `SHA256SUMS` fija los ficheros probados en Galaxy A53 y de que no se mezclen con un rebuild.
- La ruta de iOS esta sin implementar ni verificar; solo se documentan pasos teoricos.
- El motor no aplica el logit softcap: omitir `30·tanh(x/30)` en el llamador produce logicas incorrectas para el muestreador.
- El repositorio tiene 0 descargas y 0 likes y un tamano declarado de 0.0 GB, lo que indica escasa validacion externa.
- No se documentan sesgos, riesgo de alucinacion ni cobertura de idiomas en la informacion disponible.
- Las mediciones provienen de un solo dispositivo de referencia; el propio autor advierte de que no son comparables entre modelos de telefono.
- Las cifras de rendimiento dependen de `MFA_PREFILL=128` y de 4 hilos; cambiar estos parametros invalida la comparacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Luigi/Prime6-mfa-engine
- Prime6 v2 (modelo actual): https://huggingface.co/Luigi/Prime6-v2-meeting-summarizer-zh-LiteRT
- Prime6-3.5GB (retirado): https://huggingface.co/Luigi/Prime6-3.5GB-meeting-summarizer-zh-LiteRT
- Prime6-2GB v1: https://huggingface.co/Luigi/Prime6-2GB-meeting-summarizer-zh-LiteRT
- Contrato de integracion, secciones 11 a 13: https://github.com/vieenrose/meeting-summarizer/blob/main/docs/voxsumdroid-integration.md
