# exa-quants/NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ3.5e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ3.5e-mtp es una cuantización de 3,5 bits en formato oQ (oMLX) de NemoChonk Nano 95B A7B Preview, un modelo de lenguaje y visión de Mistral de arquitectura MoE con 95B parámetros totales y 7B activos por token. La versión Uncensored, desarrollada por OpenUncensored, aplica ablación direccional para eliminar los rechazos del modelo original, y exa-quants la ha cuantizado con oMLX v0.8.7 manteniendo el codificador de visión y la cabeza MTP para decodificación especulativa.

El modelo resuelve el problema de ejecutar un MoE de gran tamaño con contexto de 1M tokens en hardware con memoria limitada: el repositorio ocupa 54,2 GB (50,49 GiB) en disco frente a los pesos completos, gracias a una cuantización mixta calibrada con imatrix y refinamiento de Hessian. Es relevante ahora porque combina visión, razonamiento ajustable y decodificación especulativa en un único artefacto listo para oMLX, aunque su licencia restringe el uso comercial a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal GDP y dispersa, más codificador de visión y cabeza MTP |
| Parametros totales | 100,16B (según la tabla de cuantización del autor; el recuento de parámetros del repo no está verificado) |
| Parametros activos | 7B (10 expertos activos por token de 512 por capa, 28 capas) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | oQ3.5e mixta: expertos enrutados en MXFP4 (grupo 32) y down projection a 3 bits afín (grupo 64); atención, expertos compartidos, embeddings y cabezas en 8 bits afín; codificador de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada con restricciones comerciales) |
| Formato de pesos | safetensors (biblioteca mlx) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral 5 Nano con 28 capas, 512 expertos enrutados por capa y 10 activos por token, además de expertos compartidos, proyecciones latentes de expertos y una FFN densa. Incorpora atención lineal GDP y atención dispersa, un codificador de visión con proyector para entrada de imagen, y una cabeza MTP (multi-token prediction) pensada para decodificación especulativa. La cuantización oQ3.5e solo lleva a 3 bits las down projections de los expertos enrutados; todo lo que escribe en los residual streams permanece en 8 bits, con routers y normas en BF16. La calibración imatrix usó el dataset `oqe_code_multilingual` (128 muestras × 512 tokens) con refinamiento de Hessian.

La variante Uncensored de OpenUncensored elimina los rechazos mediante ablación direccional: se resta una base de rechazo de rango 2 por bloque (`W' = W − B Bᵀ W`) en los escritores densos a los residual streams de los bloques 8 a 35 (atención `wo`, experto compartido `w2`, up-projection latente de expertos enrutados y FFN densa `w2`). Los expertos enrutados de 4 bits, el codificador de visión, la cabeza MTP y el resto de tensores son idénticos byte a byte a la release de Mistral. Según la model card del modelo base, los rechazos bajan de 98/99 a 3/2 sobre 100 prompts dañinos retenidos, con una caída de MMLU de 88,3% a 86,7% (no significativa, p = 0,36) y una deriva KL de 0,031 por token en 50 prompts inocuos.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable (`low`, `high`, `max`; por defecto `high`).
- Entrada de imagen y texto (pipeline image-text-to-text) mediante codificador de visión en BF16.
- Contexto de 1M tokens para conversaciones y documentos largos.
- Decodificación especulativa con la cabeza MTP incluida (salida idéntica con o sin ella).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "uncensored": rechazos reducidos mediante ablación direccional.

## Casos de uso

- Análisis de documentos largos con imágenes: el contexto de 1M tokens permite procesar informes extensos con figuras incrustadas en una sola pasada, usando el codificador de visión para extraer datos de gráficos y tablas.
- Asistente de código en local: con 7B parámetros activos por token, la inferencia es viable en estaciones de trabajo con GPU de gama alta, y la cabeza MTP acelera la generación en oMLX.
- Atención al cliente multi-turno: la ventana de 1M tokens mantiene historiales extensos sin truncar, y el ajuste de `reasoning_effort` permite respuestas rápidas (`low`) o meditadas (`high`/`max`) según el caso.
- Investigación sobre alineación y seguridad: la variante Uncensored con ablación documentada sirve para estudiar el efecto de eliminar rechazos sobre el comportamiento del modelo, con métricas de deriva KL publicadas.
- Procesamiento de imágenes técnicas: descripción y extracción de información de capturas, diagramas o documentos escaneados gracias al codificador de visión.
- Despliegue en macOS con Apple Silicon: el formato MLX y la cuantización de 3,5 bits permiten ejecutar un MoE de 100B en equipos con memoria unificada de 64 GB o más.
- Evaluación comparativa de cuantizaciones: el autor publica versiones oQ3e, oQ3.5e y oQ4e para medir el compromiso entre tamaño y calidad.

## Benchmarks y rendimiento

Datos de la model card del modelo base (OpenUncensored), medidos con el fork de vLLM de Mistral y el drafter MTP, 100 prompts dañinos retenidos y 300 preguntas de MMLU:

| Métrica | Mistral 5 Nano Preview | Uncensored |
|---|---|---|
| Rechazos, esfuerzo low / high | 98 / 99 | 3 / 2 |
| MMLU (300 preguntas), esfuerzo low | 88,3% | 86,7% (p = 0,36) |
| Deriva KL por token (50 prompts inocuos) | 0 | 0,031 |

No se han publicado resultados de benchmarks específicos de esta cuantización oQ3.5e en la información disponible; los rechazos no se volvieron a medir en esta versión cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos ~54,2 GB de memoria para los pesos en disco, más overhead de contexto KV; con contexto de 1M tokens el consumo adicional puede ser considerable.
- GPU recomendadas: no disponible en la información proporcionada; el formato MLX está orientado a Apple Silicon con memoria unificada.
- Cabe en consumer GPU: no en GPUs de 24 GB; requiere equipos con 64 GB o más de memoria unificada (Mac Studio/MacBook Pro de gama alta) o GPUs de datacenter.
- Opciones de despliegue: oMLX (app y librería mlx); vLLM se menciona para el modelo base con el fork de Mistral, no confirmado para esta cuantización.
- Latencia y throughput estimados: no disponibles; la cabeza MTP permite decodificación especulativa para acelerar la generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ3.5e-mtp (este) | 100,16B totales / 7B activos (cuantizado) | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face, formato MLX |
| NemoChonk-Nano-95B-A7B-Preview (Mistral) | 95B MoE / 7B activos | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| NemoChonk-Nano-95B-A7B-Uncensored (OpenUncensored) | 95B MoE / 7B activos | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Versiones oQ3e y oQ4e de exa-quants | Mismo modelo base, distinta precisión | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face |

## Limitaciones y advertencias

- La ablación direccional puede aumentar la probabilidad de generar contenido dañino o inapropiado; no está recomendada para aplicaciones con requisitos de seguridad estrictos sin filtros adicionales.
- Los rechazos no se volvieron a medir en esta cuantización concreta; los datos de 3/2 rechazos corresponden al modelo base sin cuantizar.
- La cuantización a 3 bits en las down projections de los expertos puede degradar la calidad frente a oQ4e; el autor no publica benchmarks de esta versión.
- Riesgo de alucinación inherente a los modelos de lenguaje; el contexto de 1M tokens no elimina este problema.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Licencia restrictiva: requiere licencia comercial separada de Mistral para negocios de "Model as a Service" y para empresas con más de 1.000 millones de dólares de ingresos anuales.
- El formato MLX limita el despliegue a entornos Apple; no hay pesos GGUF ni safetensors estándar para vLLM en este repo.
- El recuento de parámetros del repo no está verificado; los 100,16B provienen de la tabla de cuantización del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ3.5e-mtp
- Modelo base cuantizado: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Versión de mayor precisión: https://huggingface.co/exa-quants/NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ4e-mtp
- Versión de menor precisión: https://huggingface.co/exa-quants/NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ3e-mtp
- Cuantizador oMLX/oQ: https://github.com/jundot/omlx
- Licencia: https://huggingface.co/exa-quants/NemoChonk-Nano-95B-A7B-Preview-Uncensored-oQ3.5e-mtp/blob/main/LICENSE
