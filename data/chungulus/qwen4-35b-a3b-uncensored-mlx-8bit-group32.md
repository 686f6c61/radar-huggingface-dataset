# Chungulus/Qwen4-35B-A3B-Uncensored-MLX-8bit-Group32

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit-Group32 es una cuantización en 8 bits con agrupación de 32 (Group32) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario Chungulus. Se distribuye en formato MLX, el framework de Apple para ejecución de modelos en silicio de la compañía (chips M-series), y conserva tanto el codificador visual como el drafter MTP nativo del checkpoint original. El modelo base pertenece a la familia Qwen4 con arquitectura MoE (mixture of experts), con 35B de parámetros nominales en la denominación y aproximadamente 56 mil millones de parámetros totales según el inventario de safetensors.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamaño en hardware Apple con cuantización de 8 bits, manteniendo el pipeline image-text-to-text. El repo ocupa 65,1 GB y se publicó el 4 de diciembre de 2026. No obstante, la información disponible es muy limitada: no hay datos de benchmarks, idiomas soportados, composición del dataset de entrenamiento ni detalles sobre el proceso de descensura. Cualquier evaluación de rendimiento o calidad debe hacerse empíricamente.

La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque la naturaleza "uncensored" del modelo base implica que se ha eliminado o reducido el alineamiento de seguridad, con las implicaciones éticas y legales que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con codificador visual y drafter MTP |
| Parametros totales | 55.964.637.075 (~56B) |
| Parametros activos | no disponible (denominacion A3B sugiere ~3B activos, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit Group32 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), incluye subdirectorio mtp-drafter/ |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, identificado en los tags como `qwen4_moe`. La nomenclatura "35B-A3B" sugiere 35B de parámetros totales con aproximadamente 3B activos por token, aunque el inventario real de safetensors asciende a ~56B, lo que puede deberse a la inclusión del codificador visual y del drafter MTP en el recuento. El paquete conserva el codificador de visión, por lo que mantiene capacidad multimodal image-text-to-text.

La versión aquí descrita es una cuantización MLX de 8 bits con tamaño de grupo 32, realizada por Chungulus sobre el checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base aplicó RLHF o DPO. El modelo base incorpora la etiqueta "Uncensored", lo que indica que se ha reducido o eliminado el alineamiento de seguridad respecto al modelo original de Qwen. El drafter MTP (multi-token prediction) nativo se incluye en el subdirectorio `mtp-drafter/`, lo que permite decodificación especulativa para acelerar la generación.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), gracias al codificador visual conservado.
- Razonamiento y generación de código (capacidades heredadas del modelo base Qwen4, no verificadas en esta cuantización).
- Decodificación especulativa mediante el drafter MTP incluido, que puede acelerar la inferencia.
- Modo "uncensored": menor rechazo a peticiones que los modelos alineados convencionalmente rechazarían.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con chip Apple Silicon: el formato MLX y la cuantización de 8 bits permiten ejecutar un modelo de ~56B en equipos con memoria unificada suficiente (64 GB o más), sin necesidad de GPU dedicada.
- Análisis de imágenes en flujos de trabajo locales: al conservar el codificador visual, se puede usar para describir imágenes, extraer texto de capturas o responder preguntas sobre figuras en un entorno de escritorio.
- Experimentación con decodificación especulativa: el drafter MTP incluido permite medir la aceleración de la generación frente a la decodificación estándar en MLX.
- Investigación sobre alineamiento y seguridad: al ser una variante "uncensored", sirve para estudiar el comportamiento de modelos sin salvaguardas y comparar respuestas frente a versiones alineadas.
- Prototipado de asistentes conversacionales sin restricciones de contenido: útil en entornos controlados de investigación donde se necesita analizar temáticas que los modelos alineados rechazan.
- Generación de código en local para desarrolladores con hardware Apple: integrable en editores o scripts mediante la CLI de mlx-vlm, sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 65,1 GB en disco; en memoria se requiere un margen adicional para el estado de activaciones y caché KV, por lo que se recomienda un mínimo de 80 GB de memoria unificada para una ejecución cómoda, y 96 GB o más para contextos largos.
- GPU recomendadas: exclusivamente Apple Silicon (M1/M2/M3/M4 en variantes Pro, Max o Ultra) con memoria unificada suficiente. No es compatible con CUDA.
- ¿Cabe en consumer GPU? No en GPUs NVIDIA de consumo (la cuantización es MLX, no GGUF ni safetensors estándar para CUDA). En Apple Silicon, sí en configuraciones de gama alta.
- Opciones de despliegue: MLX-VLM (rama con soporte Qwen4), `mlx_vlm.generate` como CLI. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin reconversión de formato.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chungulus/Qwen4-35B-A3B-Uncensored-MLX-8bit-Group32 | ~56B totales | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~56B totales | no disponible | safetensors (original) | no disponible | Hugging Face |
| Versión alineada de Qwen4-35B-A3B (oficial) | ~35B nominales | no disponible | safetensors, GGUF | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- Modelo "uncensored": se ha reducido o eliminado el alineamiento de seguridad, por lo que puede generar contenido dañino, ilegal o éticamente problemático. No apto para producción orientada al público sin filtros adicionales.
- Riesgo elevado de alucinación: no se han publicado evaluaciones de fidelidad factual para esta cuantización.
- La cuantización de 8 bits puede degradar ligeramente la calidad respecto al checkpoint original en fp16/bf16; no hay datos que cuantifiquen esta pérdida.
- Compatibilidad restringida: solo funciona con MLX y hardware Apple Silicon; requiere la rama específica de MLX-VLM con soporte Qwen4.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del inglés o chino sin pruebas empíricas.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificación previa.
- El autor del repo (Chungulus) no es el desarrollador original del modelo; la licencia Apache 2.0 se hereda del modelo base, pero conviene verificar los términos completos en el archivo LICENSE.
- Fecha de creación futura (diciembre de 2026) y cero descargas/likes: modelo sin validación comunitaria; usar con cautela en entornos críticos.

## Enlaces

- Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-MLX-8bit-Group32
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio MLX-VLM con soporte Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Framework MLX: https://github.com/ml-explore/mlx
