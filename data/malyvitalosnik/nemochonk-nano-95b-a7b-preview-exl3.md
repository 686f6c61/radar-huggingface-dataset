# MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-exl3

## Resumen

NemoChonk-Nano-95B-A7B-Preview-EXL3 es una cuantizacion comunitaria en formato EXL3 del modelo multimodal NemoChonk-Nano-95B-A7B-Preview de Mistral, publicada por el usuario MalyVitalosnik. El modelo original es un transformer MoE de tipo Mixtral 5 con vision, orientado a tareas image-text-to-text, que combina un encoder visual Pixtral en BF16 con un modelo de lenguaje de aproximadamente 6,7B de parametros activos por token.

La cuantizacion en EXL3 (formato de Shelf) reduce el peso del modelo para que pueda ejecutarse en GPU Radeon AI PRO R9700 (arquitectura gfx1201, ROCm). Se ofrecen dos variantes: 2.1bpw (30,05 GB, una tarjeta de 32 GB) y 3.94bpw (51,96 GB, dos tarjetas de 32 GB), ambas con el mismo encoder visual de 3,34 GB. La ficha es relevante para desarrolladores que quieran desplegar inferencia multimodal de Mistral en hardware AMD con soporte ROCm y memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixtral 5) con encoder visual Pixtral BF16, patch merger y adapter de lenguaje |
| Parametros totales | 95B (segun el nombre del modelo base; no disponible en detalle) |
| Parametros activos | ~6,7B por token (segun model card) |
| Longitud de contexto | Hasta 411.648 tokens verificados en configuracion warm con MTP y KV cache FP8; 8.192 tokens en configuracion estandar verificada |
| Tipos de cuantizacion | EXL3: 2.1 bits por peso (2.1bpw) y 3.94 bits por peso (3.94bpw); KV cache FP8 opcional con MTP |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (exl3, shelf); vision.safetensors en BF16 |

## Arquitectura y entrenamiento

El modelo base NemoChonk-Nano-95B-A7B-Preview es un Mixtral 5 multimodal con arquitectura MoE (Mixture of Experts) de 95B de parametros totales y aproximadamente 6,7B activos por token. Integra un encoder visual Pixtral en BF16 junto con un patch merger y un adapter de lenguaje que trasladan las representaciones visuales al espacio del modelo de lenguaje. Soporta prediccion multi-token (MTP), funcionalidad que la cuantizacion 3.94bpw conserva y que la 2.1bpw no incluye.

La cuantizacion ha sido realizada por la comunidad para el runtime Shelf (kusuriya-labs/shelf), no por Mistral. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, si hubo RLHF o DPO, ni innovaciones de entrenamiento del modelo base. La model card indica que las pruebas realizadas por el cuantizador se limitaron a imagenes PNG sinteticas y a comprobaciones aritmeticas simples; no se han realizado benchmarks formales de precision ni evaluaciones con fotografias reales u OCR.

## Capacidades

- Generacion de texto y razonamiento en modo multimodal image-text-to-text.
- Entrada de imagenes y texto con salida de texto, incluyendo multiples imagenes por peticion.
- Comprension visual basica verificada: identificacion de colores, patrones (rayas horizontales blanco y negro) y disposicion espacial.
- Razonamiento aritmetico simple (verificado: `17 * 23 = 391`, `23 * 29 = 667`).
- Tool calling / function calling: la model card confirma que el modelo devolvio correctamente una llamada a herramienta.
- Streaming de respuestas.
- Prediccion multi-token (MTP) en la variante 3.94bpw, con borrador de 3 tokens y KV cache FP8.
- Contexto largo: hasta 411.648 tokens en configuracion verificada con dos tarjetas R9700.
- Rechazo de datos de imagen malformados con HTTP 400 (comportamiento del servidor Shelf).
- Idiomas: no disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo gestiona conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) y contexto largo de hasta 411.648 tokens, lo que permite mantener historial extenso sin truncar.
- Procesamiento de documentos con imagenes en pipelines de vision: extraccion de informacion de capturas o imagenes sinteticas y respuesta textual, desplegable en una o dos Radeon R9700.
- Razonamiento aritmetico asistido en entornos con restricciones de memoria: el modelo resuelve operaciones basicas verificadas y puede integrarse en asistentes de calculo sobre GPU AMD.
- Agentes con tool calling: el soporte de function calling verificado permite construir agentes que invocan APIs externas y encadenan varios pasos de razonamiento.
- Despliegue en infraestructura AMD con ROCm: alternativa para organizaciones con GPUs Radeon AI PRO R9700 que no quieren depender de CUDA, usando Shelf como servidor.
- Prototipado de aplicaciones multimodal con contexto muy largo: la ventana de 411.648 tokens verificada con MTP y KV cache FP8 permite experimentar con tareas de recuperacion sobre corpus extensos.
- Evaluacion comparativa de cuantizaciones EXL3: util para estudiar el compromiso entre bits por peso (2.1 vs 3.94) y calidad de inferencia en hardware de 32 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta verificaciones funcionales: identificacion de colores y patrones en imagenes sinteticas, dos multiplicaciones (`17 * 23 = 391`, `23 * 29 = 667`), devolucion de tool call, rechazo HTTP 400 ante imagen malformada y comprobacion de checksums. Tiempos de carga verificados:

| Variante | Hardware | Tiempo de carga | Contexto | Notas |
|---|---|---|---|---|
| 3.94bpw | 2 x Radeon AI PRO R9700 | 6 min 23 s (cold start) | 8.192 | --no-mtp, 1 peticion concurrente |
| 3.94bpw | 2 x Radeon AI PRO R9700 | 2 min 22 s (warm start) | 411.648 | --mtp --mtp-drafts 3, KV FP8, 30,5 GiB arena por tarjeta |
| 2.1bpw | 1 x Radeon AI PRO R9700 | 1 min 11 s | 8.192 | --no-mtp, 30,5 GiB arena |

## Requisitos de hardware

- VRAM: 2.1bpw ocupa 30,05 GB en disco y cabe en una Radeon AI PRO R9700 de 32 GB con arena de 30,5 GiB; 3.94bpw ocupa 51,96 GB y requiere dos tarjetas de 32 GB (arena de 30,5 GiB por tarjeta).
- GPU recomendada: Radeon AI PRO R9700 (gfx1201, ROCm 7.2.4) es el hardware validado. No hay datos para A100, H100 ni RTX 4090.
- GPU consumer: no se dispone de verificacion en GPU consumer; el modelo completo no cabe en una consumer GPU de 24 GB en ninguna de las configuraciones publicadas.
- Despliegue: Shelf (servidor `shelf-server`), revision concreta c1703f3fac, con dependencias Python (PyTorch, Pillow, NumPy, opencv-python-headless, safetensors, regex) para el encoder visual en CPU FP32 (tambien valido). Requiere aplicar el patch `shelf-mistral5-timeout.patch` y, con ROCm 7.2.4, el patch `shelf-rocm-7.2.4.patch`.
- Latencia y throughput: no se han publicado mediciones; solo tiempos de carga como se indica en la seccion de benchmarks.
- El modelo no se distribuye en GGUF, vLLM, Ollama ni TGI segun la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-EXL3 (este) | 95B totales, ~6,7B activos | Hasta 411.648 verificados | EXL3 2.1bpw / 3.94bpw | mistral-5-ecosystem-open-weight-license | Disponible (21 descargas, 0 likes) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales, ~6,7B activos | No disponible | BF16 | mistral-5-ecosystem-open-weight-license | Disponible en Hugging Face |
| Revision 4.6bpw (version anterior) | 95B totales, ~6,7B activos | No disponible | EXL3 4.6bpw (~61,1 GB estimado) | mistral-5-ecosystem-open-weight-license | Disponible en commit e64b6d19 |
| Otros modelos MoE multimodales comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo cuantizado: la cuantizacion a 2.1 y 3.94 bits por peso introduce perdida de precision; el autor no ofrece evaluacion equiparable entre 3.94bpw y 4.6bpw, ni respecto al modelo BF16.
- Las pruebas del autor se han realizado exclusivamente con imagenes PNG sinteticas. No se han probado fotografias reales ni OCR, por lo que su rendimiento en vision del mundo real esta sin verificar.
- No hay resultados de benchmarks publicados (MMLU, HumanEval, GSM8K, etc.), lo que impide evaluar su calidad frente a alternativas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado; no hay datos experimentales.
- Soporte de idiomas: no disponible en la model card; no se puede asumir calidad en castellano.
- Requiere entorno especifico: Shelf con revision fijada, parches para ROCm 7.2.4 y para el timeout de carga; fuera de ese entorno el despliegue puede fallar o no ser reproducible.
- La licencia "mistral-5-ecosystem-open-weight-license" es de tipo "other"; es necesario revisar el archivo LICENSE.md del repo para conocer las restricciones de uso comercial antes de produccion.
- Tamano del repositorio (136,4 GB) incluye todas las variantes y versiones anteriores; descargar solo la carpeta de la variante deseada.
- La variante 2.1bpw no conserva MTP, por lo que no dispone de decodificacion especulativa ni del beneficio de la misma en contexto largo.
- El modelo se publica con 21 descargas y 0 likes: es una cuantizacion muy reciente (creada el 24 de diciembre de 2026), sin adopcion comunitaria contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-exl3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Shelf (runtime): https://github.com/kusuriya-labs/shelf
- Shelf, revision fijada: https://github.com/kusuriya-labs/shelf/tree/c1703f3faccdc88c3de31a3b357ada5a658805ae
- Instrucciones de compilacion de Shelf: https://github.com/kusuriya-labs/shelf/blob/c1703f3faccdc88c3de31a3b357ada5a658805ae/docs/user/build.md
- Dependencias del servidor Shelf: https://github.com/kusuriya-labs/shelf/blob/c1703f3faccdc88c3de31a3b357ada5a658805ae/docs/user/server.md
- Patch de timeout: https://huggingface.co/MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-exl3/blob/main/shelf-mistral5-timeout.patch
- Patch ROCm 7.2.4: https://huggingface.co/MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-exl3/blob/main/shelf-rocm-7.2.4.patch
- Variante 2.1bpw: https://huggingface.co/MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/main/2.1bpw
- Variante 3.94bpw: https://huggingface.co/MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/main/3.94bpw
- Revision 4.6bpw anterior: https://huggingface.co/MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/e64b6d192038156fe7247a5dd58b22ab6726a78d/4.6bpw
