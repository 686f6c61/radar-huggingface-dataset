# kingjones777/Muse-Glimmer-1.5-30B-ROCmFP4-GGUF

## Resumen

Muse-Glimmer-1.5-30B-ROCmFP4-GGUF es una cuantizacion en 4 bits (formato ROCmFP4) del modelo denso meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario kingjones777 para GPUs AMD "Strix Halo", concretamente el Ryzen AI Max+ 395 con arquitectura gfx1151 y ROCm. El modelo original tiene 27.854.794.240 parametros, 52 capas y una ventana de entrenamiento de 1M tokens, con capacidades de razonamiento, tool calling y entrada de imagen.

La ficha es relevante porque documenta una cuantizacion especifica con tipos de tensor GGUF tipo 101 (ROCmFP4) que el llama.cpp estandar no reconoce, y requiere el motor propietario Super Roc (0.26.5 o superior). El autor publica mediciones reales sobre un Ryzen AI Max+ 395 con 128 GiB de memoria unificada, incluyendo un decodificador especulativo DFlash2 de Meta.

La actualizacion del 25 de diciembre de 2026 reduce la perdida frente al modelo en precision completa de 0.0576 a 0.0289 y eleva la coincidencia del siguiente token mas probable del 91.0 % al 93.8 %, manteniendo el mismo tamano de 14.82 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas (39 de ventana deslizante, 13 de atencion completa); arquitectura GGUF `muse-glimmer` |
| Parametros totales | 27.854.794.240 (~27.85B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens con Super Roc 0.26.9 (ventana de 2.048 tokens en las 39 capas deslizantes); 1M en entrenamiento |
| Tipos de cuantizacion | ROCmFP4 (GGUF type 101) en todas las matrices de pesos; normales en F32; drafter DFlash2 en INT4/Q4_K |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con una combinacion de atencion: 39 capas usan ventana deslizante de 2.048 tokens y 13 capas mantienen atencion completa sobre todos los tokens. Este diseno reduce el consumo de memoria KV a 39.936 bytes por token (frente a 159.744 con los 39 capas en atencion completa), lo que permite que el contexto completo de 1.048.576 tokens quepa en el Ryzen AI Max+ 395 con 128 GiB de memoria unificada. El modelo base fue entrenado con contexto de 1M tokens y soporta razonamiento y tool calling.

La cuantizacion ROCmFP4 convierte todas las matrices de pesos a 4 bits con un esquema de redondeo especifico para ROCm. No se dispone de detalles sobre el dataset de entrenamiento, el numero de tokens vistos, ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion principal de esta ficha es el decodificador especulativo DFlash2 de Meta, que se incluye como archivo separado (1.88 GB, INT4/Q4_K) y que Super Roc usa con 4 tokens de borrador y verificacion exacta: cada token propuesto se comprueba contra la prediccion del propio modelo antes de aceptarse.

## Capacidades

- Generacion de texto en conversaciones multi-turno con plantilla de chat especifica de Muse Glimmer 1.5.
- Modo de razonamiento con etiquetas think, activable o desactivable ("thinking off").
- Tool calling y function calling nativo, servido a traves de API HTTP compatible con OpenAI.
- Entrada de imagen mediante el proyector de vision de Meta (latencia de 2.9-4.3 s por imagen, incluyendo la respuesta).
- Decodificacion especulativa con DFlash2 para incrementar el rendimiento de generacion.
- Contexto largo de hasta 1M tokens con busqueda de hechos plantados verificada en 131K, 524K y 1M tokens.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historial completo de interacciones y documentos de referencia sin truncar, con tool calling para consultar bases de datos o sistemas internos.
- Asistentes de codigo en produccion: la generacion de codigo alcanza 42.9 tok/s con prompt de 1K y 22.7 tok/s con 32K en un Ryzen AI Max+ 395, suficiente para integrarse en pipelines de CI/CD o editores locales que necesiten tool calling y razonamiento.
- Analisis de documentos extensos: con ventana de 1M tokens y verificacion de hechos plantados a 131K, 524K y 1M, es adecuado para resumir contratos, libros tecnicos o expedientes completos sin chunking.
- Despliegue en equipos AMD Strix Halo: el archivo de 14.82 GB cabe en la memoria unificada de 128 GiB del Ryzen AI Max+ 395, permitiendo inferencia local con Super Roc sin depender de GPUs NVIDIA.
- Procesamiento multimodal de imagenes: con el proyector de vision de Meta, puede describir o responder preguntas sobre imagenes en 2.9-4.3 s, util para inspeccion de capturas, lecturas de documentos escaneados o atencion visual.
- Asistentes de razonamiento con modo think activado/desactivado: el modelo permite alternar entre respuestas directas y cadenas de razonamiento, util en tareas de matematicas o planificacion donde se quiere controlar el coste de generacion.
- Evaluacion de decodificacion especulativa: el repositorio incluye el drafter DFlash2 para experimentar con tecnicas de aceleracion en hardware AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de velocidad sobre un Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4, 128 GiB):

| Metrica | Valor |
|---|---|
| Prompt processing (2.786 tokens) | 719.4 tok/s |
| Prompt processing (10.312 tokens) | 672.2 tok/s |
| Prompt processing (30.612 tokens) | 631.4 tok/s |
| Generacion, codigo, 1K | 42.9 tok/s |
| Generacion, codigo, 8K | 24.6 tok/s |
| Generacion, codigo, 16K | 25.9 tok/s |
| Generacion, codigo, 32K | 22.7 tok/s |
| Generacion, prosa, 1K | 38.1 tok/s |
| Generacion, prosa, 8K | 29.6 tok/s |
| Generacion, prosa, 16K | 26.8 tok/s |
| Generacion, prosa, 32K | 22.3 tok/s |
| Entrada de imagen | 2.9-4.3 s por imagen |
| Perdida frente a precision completa | 0.0289 |
| Coincidencia del siguiente token | 93.8 % |

Comparacion con motores alternativos en el mismo chip (modelo Muse Glimmer 1.0, version anterior):

| Motor, archivo, fecha | Prompt 2K | Prompt 8K | Generacion corta | Generacion 32K |
|---|---:|---:|---:|---:|
| Otro motor, Q4_K_M + DFlash2 (depth 3), 2026-12-01 | 526.6 | 524.2 | 28.2 | 23.3 |
| llama.cpp ROCm, Q4_K_M + DFlash2, 2026-11-13 | 369.7 | 379.2 | 21.0 | 21.0 |
| llama.cpp ROCm b10362, quant 17 GB, 2026-08-11 | 427.9 | no disponible | 12.4 (sin drafter) | no disponible |

Estos datos son de una version distinta del modelo, por lo que son referencia, no comparacion directa.

## Requisitos de hardware

- VRAM/memoria: el archivo principal ocupa 14.82 GB; el drafter DFlash2 ocupa 1.88 GB; total ~16.7 GB en disco. Con KV cache de 39.936 bytes por token, el contexto completo de 1M tokens requiere ~40 GB adicionales de memoria para la cache KV, lo que cabe en los 128 GiB unificados del Ryzen AI Max+ 395.
- GPU recomendadas: Ryzen AI Max+ 395 (gfx1151, Strix Halo) es el objetivo principal y el unico con velocidades medidas. Preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el build AMD Preview 1 de Super Roc, sin velocidades publicadas.
- Consumer GPU: cabe en GPUs con al menos 16 GB de VRAM para el modelo y el drafter, pero solo hay mediciones en Strix Halo; en GPUs con menos memoria que el modelo, algunas capas se quedan en memoria del sistema a menor velocidad.
- Opciones de despliegue: Super Roc 0.26.5 o superior (unico motor que reconoce los tipos GGUF 101 ROCmFP4 y la arquitectura `muse-glimmer`). llama.cpp estandar no es compatible con estos tipos de tensor.
- Latencia y throughput: 719.4 tok/s de prompt processing a 2.786 tokens; 38-43 tok/s de generacion tras prompt de 1K; 22-23 tok/s a 32K; 91.9-97.9 ms por pase de 160 tokens generados a temperatura 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Strix Halo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-ROCmFP4-GGUF (esta ficha) | 27.85B | 1M | 719.4 tok/s prompt 2.8K; 42.9 tok/s gen 1K; 22.7 tok/s gen 32K | Apache-2.0 | Hugging Face, requiere Super Roc 0.26.5+ |
| Muse-Glimmer-1.0-30B Q4_K_M + DFlash2 (otro motor, 2026-12-01) | ~30B | no disponible | 526.6 tok/s prompt 2K; 28.2 tok/s gen corta; 23.3 tok/s gen 32K | no disponible | medicion publicada |
| Muse-Glimmer-1.0-30B Q4_K_M + DFlash2 (llama.cpp ROCm, 2026-11-13) | ~30B | no disponible | 369.7 tok/s prompt 2K; 21.0 tok/s gen corta y 32K | no disponible | llama.cpp ROCm |
| Muse-Glimmer-1.0-30B quant 17 GB (llama.cpp ROCm b10362, 2026-08-11) | ~30B | no disponible | 427.9 tok/s prompt 2K; 12.4 tok/s gen sin drafter | no disponible | llama.cpp ROCm |

Las comparaciones son con versiones anteriores del mismo modelo y archivos distintos, por lo que no son comparaciones equivalentes.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp estandar: los tipos de tensor ROCmFP4 (GGUF type 101) y el campo `general.architecture: muse-glimmer` solo los reconoce Super Roc 0.26.5 o superior; no funciona en Ollama, vLLM ni llama.cpp sin modificaciones.
- Rendimiento no medido fuera de Strix Halo: los builds preview para RDNA 3, RDNA 3.5 y RDNA 4 no tienen velocidades publicadas; el autor solicita reportes en la issue #4.
- Riesgo de alulcinacion: no se han publicado evaluaciones de tasas de alucinacion en la informacion disponible, aunque el modelo base tiene perdida de 0.0289 frente a precision completa, lo que implica degradacion residual respecto al original.
- Sesgos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: no se especifican idiomas soportados; la plantilla de chat es especifica de Muse Glimmer 1.5.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el despliegue depende del motor Super Roc, cuyo terminos de licencia no se detallan en esta ficha.
- Caveat de produccion: el autor publica el archivo como cuantizacion personal; no hay garantia de que el drafter DFlash2 sea compatible con otros motores distintos de Super Roc, aunque el archivo del drafter proviene de meta-models/Muse-Glimmer-1.5-30B-GGUF (revision `916bf4e673`).
- Sustitucion de pesos: el 25 de diciembre de 2026 se reemplazaron los pesos con el mismo nombre de archivo y mismo tamano (14.82 GB); quien haya descargado antes de esa fecha debe volver a descargar para obtener la mejora de calidad.

## Enlaces

- [Hugging Face: kingjones777/Muse-Glimmer-1.5-30B-ROCmFP4-GGUF](https://huggingface.co/kingjones777/Muse-Glimmer-1.5-30B-ROCmFP4-GGUF)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Modelo base GGUF: meta-models/Muse-Glimmer-1.5-30B-GGUF](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF)
- [Motor Super Roc](https://github.com/kingjones30/superroc)
- [Release AMD Preview 1](https://github.com/kingjones30/superroc/releases/tag/amd-preview-1)
- [Issue #4 de Super Roc (reportes de chips)](https://github.com/kingjones30/superroc/issues/4)
- [Medicion de llama.cpp en Strix Halo (soothill.io)](https://www.soothill.io/blog/2026/08/11/muse-glimmer-30b-strix-halo-rocm-vulkan/)
- [Video de velocidad en el repositorio](https://huggingface.co/kingjones777/Muse-Glimmer-1.5-30B-ROCmFP4-GGUF/resolve/main/media/muse-glimmer-1.5-30b.mp4)
