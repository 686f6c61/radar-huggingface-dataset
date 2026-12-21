# mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp

## Resumen
NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp es una cuantizacion mixta en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), un modelo MoE multimodal de Mistral AI con 95,2B parametros totales y 6,7B activos. Lo publica mlx-community, comunidad que adapta pesos a Apple Silicon (framework MLX), y esta orientado a inferencia local en Mac. La cuantizacion oQ4e mantiene los expertos enrutados en el formato nativo MXFP4 del checkpoint original y cuantiza el resto de proyecciones segun su sensibilidad, con una media efectiva de 4,667 bits por peso. El checkpoint incluye el modelo de lenguaje, el codificador de vision y la cabeza de prediccion multi-token (MTP), y procesa texto e imagenes. Es relevante ahora porque permite ejecutar un modelo multimodal MoE de casi 100B parametros en equipos Apple con menos de 60 GB de almacenamiento, algo inviable en BF16.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion lineal con compuerta y atencion multi-query dispersa; 512 expertos por capa MoE |
| Parametros totales | 95,2B (checkpoint cuantizado: 100,162B logicos, incluidos vision y MTP) |
| Parametros activos | 6,7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e mixta: MXFP4 (grupo 32), affine 8-bit (grupo 64) y BF16; media de 4,667 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (MLX), 58,5 GB en repo |

## Arquitectura y entrenamiento
El modelo base es un MoE de Mistral 5 que combina capas de atencion lineal con compuerta y capas de atencion multi-query dispersa, enruta 512 expertos por capa MoE y acepta texto e imagenes. El checkpoint cuantizado conserva tres componentes: modelo de lenguaje (95,192B logicos, 49,623 GiB), codificador de vision (1,670B, 3,110 GiB) y cabeza MTP (3,300B, 1,690 GiB). La cuantizacion oQ4e de oMLX mantiene los expertos enrutados (93,416B, 93,264 % de los pesos) en MXFP4 nativo, cuantiza el resto de proyecciones a 8 bits segun sensibilidad medida por capa y redondea cada grupo con una matriz de importancia calculada sobre 128 muestras. No se dispone de datos sobre volumen de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento conversacional (pipeline image-text-to-text).
- Procesamiento de imagenes y texto: incluye codificador de vision de 1,670B parametros.
- Prediccion multi-token (MTP): cabeza de 3,300B que permite decodificacion especulativa y mayor throughput.
- Enrutamiento MoE de 512 expertos con 6,7B parametros activos, orientado a inferencia eficiente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes o modo de razonamiento explicito: no disponible en la informacion proporcionada.
- Requiere oMLX v0.8.6 o superior (soporte de Mistral 5); versiones anteriores no pueden cargarlo.

## Casos de uso
- Asistente multimodal local en Mac: con 54,4 GiB de checkpoint, se puede ejecutar en Apple Silicon con memoria unificada alta para conversaciones que combinan imagenes y texto sin enviar datos a la nube.
- Analisis de documentos con imagenes: el codificador de vision permite extraer informacion de capturas, graficos o formularios en flujos de trabajo locales.
- Generacion asistida con decodificacion especulativa: la cabeza MTP acelera la generacion en aplicaciones interactivas donde la latencia importa.
- Prototipado de agentes de investigacion: la ventana de contexto no esta publicada, pero la arquitectura con atencion lineal con compuerta sugiere escalabilidad a contextos largos; conviene validarlo antes de produccion.
- Evaluacion de modelos MoE en entornos de desarrollo: util para investigadores que comparan cuantizaciones oQ frente a BF16 en tareas de vision-lenguaje.
- Despliegue en estaciones de trabajo con MLX: integrable en apps nativas macOS mediante la libreria mlx y oMLX, sin dependencias de CUDA.
- Filtrado y clasificacion de contenido visual-textual en pipelines locales con requisitos de privacidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: el checkpoint ocupa 54,423 GiB (58,436 GB); con overhead de inferencia se recomienda al menos 64 GB de memoria unificada.
- GPU compatibles: Apple Silicon (M-series) con memoria unificada alta; no esta pensado para CUDA (A100, H100, RTX 4090) porque el formato es MLX.
- En consumer GPU: no aplica directamente; en Mac, equipos con 64 GB o mas (por ejemplo, Mac Studio o MacBook Pro M-series de gama alta).
- Opciones de despliegue: MLX y oMLX v0.8.6 o superior; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 95,2B totales / 6,7B activos | no disponible | mistral-5-ecosystem-open-weight-license | MLX safetensors (4,667 bits/peso) | Hugging Face, 9.004 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | no disponible | mistral-5-ecosystem-open-weight-license | safetensors original | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Solo funciona con oMLX v0.8.6 o superior; versiones anteriores fallan al cargar.
- Formato MLX exclusivo para Apple Silicon; no es portable a CUDA sin reconversion.
- Licencia "other" (mistral-5-ecosystem-open-weight-license): revisar LICENSE.md antes de uso comercial; no es una licencia permisiva estandar.
- La cuantizacion mixta a 4,667 bits/peso puede degradar calidad frente al BF16 original, especialmente en tareas sensibles.
- No hay datos publicados de benchmarks, contexto ni idiomas; no se puede garantizar rendimiento en produccion sin evaluacion propia.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El checkpoint incluye la cabeza MTP; su uso requiere soporte especifico del runtime.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- oMLX (repositorio): https://github.com/jundot/omlx
- oMLX releases: https://github.com/jundot/omlx/releases/latest
- Pull request de soporte Mistral 5: https://github.com/jundot/omlx/pull/6567
- Commit de cuantizacion: https://github.com/jundot/omlx/commit/89611ae6
