# companyjupiter/Gemma4-E4B-3bit-Android-CPU

## Resumen

Gemma4-E4B-3bit-Android-CPU es un empaquetado no oficial de Gemma 4 E4B, reconstruido por el usuario companyjupiter (Team Jupiter) a partir del checkpoint original `google/gemma-4-E4B-it` en BF16 (15,99 GB). El objetivo es la inferencia completamente local en CPU ARM64 sobre Android 8.0+, sin GPU, NPU ni frameworks externos: el paquete incluye una aplicación APK de 369 KB con tres binarios PIE propios (225 KB) que seleccionan automaticamente el juego de instrucciones ARM64 disponible (i8mm, dotprod o NEON base).

El modelo conserva la estructura de ~8.000 millones de parametros totales del original (nucleo computacional activo de ~4,5B y ~3,5B de embeddings y Per-Layer Embeddings) pero aplica una cuantizacion mixta agresiva: 3 bits para las capas MLP y 4 bits para la atencion del nucleo activo (1,68 GB), mientras que los embeddings y PLE se mantienen en INT8 (3,56 GB, mapeados con mmap desde disco). El resultado ocupa 5,44 GB en almacenamiento pero solo 1,80–1,86 GB de RAM residente.

Su relevancia practica reside en el rendimiento medido sobre hardware de consumo: 47,48–50,43 tok/s en un Galaxy S26 con decodificacion especulativa activada (MTP, drafter de 28 MB) y 22,73 tok/s sin ella, con una carga en caliente de 0,13 s. En un Galaxy S21 de 2021 alcanza 13,05–13,54 tok/s con 1,80 GB de RAM en modo avion, lo que lo hace util como respaldo de IA totalmente offline en escenarios de perdida de conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Per-Layer Embeddings (PLE); nucleo de 42 capas, empaquetado para CPU ARM64 |
| Parametros totales | ~8.0B (~4.5B nucleo activo + ~3.5B embeddings/PLE) |
| Parametros activos | ~4.5B (nucleo computacional activo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 3 bits MLP / 4 bits atencion en el nucleo (~5.4 bpw global); INT8 en embeddings/PLE; cabezal de 64K tokens en 172 MB |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete propietario dividido en 8 archivos (5,44 GB total) para la app TJ_E4B_Public; también APK distribuible (369 KB) |

## Arquitectura y entrenamiento

El checkpoint base es `google/gemma-4-E4B-it`, un transformer de ~8.000 millones de parametros totales que combina un nucleo activo de ~4,5B con ~3,5B parametros en embeddings de vocabulario y Per-Layer Embeddings (PLE). No se dispone en la informacion proporcionada de detalles sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de este empaquetado no esta en el modelo base sino en la reconstruccion para CPU: las capas MLP se cuantizan a 3 bits y la atencion a 4 bits (1,68 GB, residente en RAM), mientras que los embeddings y PLE se preservan en INT8 (3,56 GB) y se acceden mediante mmap desde disco, de modo que no consumen RAM residente de forma permanente. El paquete incorpora ademas un cabezal de vocabulario de 64K entradas (172 MB), un vocabulario de 9 MB y un drafter MTP de 28 MB para decodificacion especulativa con K=3 y una aceptacion media de 2,17 tokens. El motor de ejecucion es un binario PIE personalizado de 225 KB que solo enlaza `libc.so` y `libdl.so`, sin simbolos `socket`, `connect` ni `execve`.

## Capacidades

- Generacion de texto conversacional en local sobre Android, con ejecucion completamente offline (funciona en modo avion).
- Inferencia en CPU ARM64 pura, sin dependencia de GPU, NPU ni de frameworks como LiteRT-LM o llama.cpp.
- Decodificacion especulativa mediante drafter MTP integrado (K=3), que eleva el rendimiento hasta 50,43 tok/s en Galaxy S26.
- Seleccion automatica de ISA ARM64 en tres niveles (i8mm, dotprod, NEON base) para evitar fallos `SIGILL` en dispositivos de 2016 en adelante.
- Carga rapida en caliente: 0,09–0,13 s segun dispositivo.
- Capacidades de vision, audio, tool calling, agentes o modo de razonamiento: no disponibles en este empaquetado, que es explicitamente text-only.
- Multilingue: no disponible; la model card no documenta los idiomas soportados. El texto de la propia ficha aparece en ingles, coreano y espanol, pero no se especifica la cobertura linguistica del modelo.

## Casos de uso

- Asistente offline de emergencia: en un Galaxy S21 de 2021, con modo avion y sin red electrica ni cobertura, el modelo genera texto a 13,05–13,54 tok/s usando 1,80 GB de RAM, lo que permite consultas y guiones de respuesta cuando no hay acceso a servicios en la nube.
- Privacidad en el dispositivo: los binarios nativos no enlazan simbolos de red (`socket`, `connect`, `execve`) y el permiso `INTERNET` solo se usa para la descarga inicial del modelo; es adecuado para entornos donde los datos no pueden salir del telefono.
- Descarga y uso en campo sin conectividad fija: la app gestiona la descarga de los 5,44 GB con reanudacion por HTTP Range, de modo que un tecnico puede preparar el dispositivo antes de desplazarse a zonas sin cobertura.
- Automatizacion de respuestas cortas en dispositivos de bajo coste: con 1,86 GB de RAM residente y decodificacion a 22,73 tok/s sin drafter, cabe en telefonos de gama media con 4 GB de RAM.
- Prototipado de inferencia LLM en Android sin dependencias de framework: el APK de 369 KB sirve como base para integrar generacion de texto en aplicaciones nativas que no quieren anadir LiteRT-LM o llama.cpp.
- Evaluacion comparativa de cuantizacion en CPU movil: el empaquetado documenta cifras separadas por nivel de ISA y por dispositivo, lo que permite medir el impacto de 3 y 4 bits sobre hardware real.

## Benchmarks y rendimiento

| Dispositivo | ISA | Drafter | Decodificacion | Carga en caliente |
|---|---|---|---|---|
| Galaxy S26 | i8mm | ON (K=3) | 50,43 tok/s (32 tokens) / 47,48 tok/s (80 tokens) | 0,13 s |
| Galaxy S26 | i8mm | OFF | 22,73 tok/s | no disponible |
| Galaxy S26 | dotprod | no disponible | 39,43 tok/s | no disponible |
| Galaxy S21 (2021, Exynos 2100) | dotprod | no disponible | 13,05–13,54 tok/s | 0,09 s / 87,7 ms |
| Dispositivo con NEON base | base | no disponible | 13,58 tok/s | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores son mediciones de velocidad de decodificacion, no de precision.

## Requisitos de hardware

- RAM residente: 1,80–1,86 GB (solo el nucleo activo queda residente; embeddings y PLE se mapean desde disco).
- Almacenamiento libre: ~6 GB recomendados (5,44 GB de modelo + APK de 369 KB).
- Sistema: Android 8.0 o superior (API 26+), arquitectura arm64-v8a.
- CPU: ARMv8.6+ con i8mm (2019 en adelante: Snapdragon 8 Gen 1+, Exynos 2200+, Dimensity 9000+, Tensor G2+) es el nivel mas rapido; ARMv8.2+ con dotprod (2019-2021: SD 855/865/888, Exynos 990/2100) es el nivel intermedio; ARMv8.0+ con NEON base (2016-2018) es el modo de compatibilidad.
- GPU: no se utiliza; la ejecucion es solo CPU. El calor y el rendimiento dependen del SoC y del numero de hilos (32 o 80 hilos en las pruebas del S26).
- Despliegue: solo mediante la APK TJ_E4B_Public; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, y los pesos no estan en formato GGUF ni safetensors.
- Latencia: la carga del modelo es de 0,09–0,13 s; no hay datos de tiempo hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Formato y tamano | Ejecucion | Velocidad documentada | Licencia |
|---|---|---|---|---|---|
| Gemma4-E4B-3bit-Android-CPU (esta release) | ~8.0B totales (~4.5B activos) | Paquete custom, 5,44 GB (~5.4 bpw) | CPU ARM64 pura, binario propio de 225 KB | 47,48–50,43 tok/s en S26 con MTP; 13,05–13,54 tok/s en S21 | Apache 2.0 |
| google/gemma-4-E4B-it (original BF16) | ~8.0B totales (~4.5B activos) | safetensors, 15,99 GB | GPU de escritorio / PyTorch-Transformers | no disponible | no disponible en la informacion proporcionada |
| Google AI Edge Gallery (LiteRT-LM, variante E4B) | ~8.0B totales (~4.5B activos) | `.litertlm`, 3,49 GB (GPU 3,36 GB) | LiteRT-LM, foco en backend GPU, multimodal | no disponible | no disponible en la informacion proporcionada |

La diferencia clave frente a las otras dos opciones es el enfoque: LiteRT-LM prioriza el tamano total del paquete y el soporte multimodal, mientras que esta release prioriza la RAM residente y la velocidad en CPU pura a costa de un paquete mayor (5,44 GB) y de renunciar a las capacidades multimodales.

## Limitaciones y advertencias

- Es una compilacion comunitaria no oficial: no esta afiliada ni respaldada por Google LLC ni por Samsung Electronics.
- Solo texto: se ha eliminado el soporte multimodal presente en el checkpoint original.
- No se documentan la longitud de contexto, los idiomas soportados ni la calidad del modelo tras la cuantizacion mixta de 3 y 4 bits; el autor afirma que los embeddings se conservan "sin perdida de calidad", pero no aporta mediciones de perplejidad ni de benchmarks.
- La licencia declarada es Apache 2.0, pero al derivar de `google/gemma-4-E4B-it` conviene verificar las condiciones de la licencia original de Gemma antes de un uso comercial en produccion.
- El empaquetado no es portable a otros runtimes: los archivos en 8 fragmentos solo funcionan con el motor incluido en la APK, lo que dificulta la integracion en pipelines existentes.
- El requisito de espacio (descarga de 5,44 GB) y el uso de reanudacion HTTP implican que la experiencia inicial depende de la calidad de la conexion; en navegadores integrados de Threads/Instagram la descarga del APK queda bloqueada.
- Se recomienda un minimo de 4 GB de RAM y ~6 GB libres de almacenamiento; no hay datos sobre comportamiento con memoria mas limitada.
- Riesgo de alucinacion: inherente a cualquier LLM; no se han publicado evaluaciones de fiabilidad para esta cuantizacion.
- No hay datos publicados sobre sesgos, ni informacion sobre el tratamiento de datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/companyjupiter/Gemma4-E4B-3bit-Android-CPU
- APK de la aplicacion: https://huggingface.co/companyjupiter/Gemma4-E4B-3bit-Android-CPU/resolve/main/release_bin/TJ_E4B_Public.apk?download=true
- Pagina de descargas y benchmarks del autor: https://jupiter-offline.vercel.app
- Checkpoint original de referencia: google/gemma-4-E4B-it (no se proporciona URL directa en la informacion disponible)
