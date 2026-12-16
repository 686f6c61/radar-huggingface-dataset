# meyralabs/meyra-models

## Resumen

Meyra models es un repositorio de pesos cuantizados en formato GGUF distribuido por Meyra AI para su aplicación de escritorio Meyra Desktop (v0.1). No se trata de un modelo entrenado por Meyra, sino de dos conversiones a 4 bits de pesos oficiales de Qwen: Qwen/Qwen3.5-2B y Qwen/Qwen3.5-4B. Segun la model card, los archivos son pesos sin modificar, sin fine-tuning ni fusiones, únicamente convertidos y cuantizados con una versión fijada de llama.cpp.

La relevancia del repositorio es operativa: Qwen no publica GGUF oficiales para estos modelos, por lo que Meyra AI genera sus propias conversiones con una receta reproducible (conversión a BF16 y cuantización Q4_K_M) y verifica la integridad mediante SHA-256 antes de que el instalador de la aplicación descargue el archivo adecuado según la memoria y la GPU del equipo del usuario. El repositorio incluye dos variantes: `model-small-q4.bin` (aproximadamente 1,32 GB) y `model-medium-q4.bin` (aproximadamente 2,82 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.5-2B y Qwen/Qwen3.5-4B; no se detalla en la model card) |
| Parametros totales | no disponible de forma explicita; los nombres de los modelos base indican 2B y 4B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (nombrados `.bin` por Meyra) |

Detalle de los archivos:

| Archivo | Modelo base | Revision original | Formato | Tamano (bytes) | SHA-256 |
|---|---|---|---|---|---|
| `model-small-q4.bin` | Qwen/Qwen3.5-2B | `15852e8c16360a2fea060d615a32b45270f8a8fc` | GGUF Q4_K_M | 1.322.975.808 | `051520c2c51af6309aebb3b0f3882825dd7c3603ecf6687eda6407feeb4812f7` |
| `model-medium-q4.bin` | Qwen/Qwen3.5-4B | `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` | GGUF Q4_K_M | 2.815.884.064 | `3dda8379bdc5638749962640d653b046e0ed8e0be1494834613c8075838f39a1` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de los modelos base; se limita a indicar que los archivos derivan de Qwen/Qwen3.5-2B y Qwen/Qwen3.5-4B. No hay información sobre número de tokens de entrenamiento, composición del dataset ni procesos de alineación (RLHF, DPO) en la documentación proporcionada.

El proceso de generación de estos archivos sí está documentado con precisión: descarga de los safetensors oficiales en la revisión fijada (verificando el SHA-256 de cada archivo), conversión con `convert_hf_to_gguf.py --outtype bf16` (solo el modelo de texto), cuantización con `llama-quantize Q4_K_M` y borrado de los pesos originales y del archivo BF16 intermedio. La herramienta utilizada es llama.cpp en el tag `b12909` (commit `04586184cedb8802623b81e025355f4fa1b0050f`). No hay fine-tuning, no hay fusión de pesos ni cambios más allá del formato y la cuantización.

## Capacidades

- Las capacidades concretas dependen íntegramente de los modelos base Qwen3.5-2B y Qwen3.5-4B; la model card de este repositorio no las enumera.
- Generación de texto en local mediante llama.cpp, en formato GGUF Q4_K_M.
- Verificación de integridad por SHA-256 antes de la carga, pensada para el instalador de Meyra Desktop.
- Selección automática de variante según la memoria y la GPU del equipo del usuario (small para equipos con menos recursos, medium para equipos con más margen).
- Soporte de tool calling, agentes, razonamiento multi-paso, multilingüismo o modalidades adicionales: no disponible en la información proporcionada (debe consultarse la documentación de los modelos base).

## Casos de uso

- Aplicación de escritorio con inferencia local: Meyra Desktop descarga `model-small-q4.bin` o `model-medium-q4.bin` según el hardware del usuario y ejecuta el modelo en local sin depender de una API externa, lo que encaja con el objetivo del repositorio.
- Equipos con recursos limitados: la variante de 2B en Q4_K_M (~1,32 GB) permite ejecutar el modelo en portátiles con poca VRAM o incluso en CPU, cubriendo tareas de generación de texto y asistentes básicos.
- Equipos con más margen de memoria: la variante de 4B en Q4_K_M (~2,82 GB) ofrece mayor calidad a cambio de más memoria, adecuada para estaciones de trabajo con GPU de gama media.
- Distribución reproducible en pipelines internos: el repositorio fija la revisión exacta de los pesos originales y publica los SHA-256, lo que permite integrar la descarga y verificación en scripts de despliegue o en un instalador.
- Evaluación comparativa con llama.cpp: al usar una receta fijada (tag `b12909`), estos GGUF sirven como referencia reproducible en benchmarks internos frente a otras cuantizaciones (Q5, Q6, Q8) o frente a los safetensors originales.
- Prototipado sin conexión: útil en entornos aislados o con requisitos de privacidad donde no se puede llamar a un servicio en la nube y se necesita un modelo pequeño en formato GGUF listo para cargar.
- Integración en aplicaciones de terceros basadas en llama.cpp: cualquier cliente que acepte GGUF puede cargar estos archivos directamente, siempre que se respete la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para `model-small-q4.bin` (1,32 GB de pesos) y aproximadamente 3-3,5 GB para `model-medium-q4.bin` (2,82 GB de pesos), incluyendo overhead de contexto y buffers de llama.cpp (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, ambas variantes caben en GPUs de consumo con 4 GB o más de VRAM.
- Cabe en GPU de consumo: sí, ambas variantes; la de 2B es apta para GPUs con 2-4 GB y la de 4B para GPUs con 4-6 GB o más.
- Opciones de despliegue: llama.cpp (herramienta usada para la conversión y cuantización, tag `b12909`), y cualquier runtime compatible con GGUF (Ollama, LM Studio, llama-cpp-python). vLLM y TGI no están confirmados para estos archivos en la documentación proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de Meyra models ni de los modelos base en la información proporcionada, por lo que la comparativa se limita a aspectos de formato y licencia.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meyra `model-small-q4.bin` | ~2B (base Qwen3.5-2B) | no disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face (meyralabs/meyra-models) |
| Meyra `model-medium-q4.bin` | ~4B (base Qwen3.5-4B) | no disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face (meyralabs/meyra-models) |
| Qwen/Qwen3.5-2B (original) | 2B | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (original) | 4B | no disponible | safetensors | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo propio de Meyra: cualquier limitación, sesgo o comportamiento del modelo base Qwen3.5-2B/4B se traslada sin cambios a estos archivos.
- La model card no documenta sesgos conocidos, tasas de alucinación, idiomas soportados ni longitud de contexto; deben consultarse las fichas de los modelos base.
- La cuantización Q4_K_M introduce una pérdida de precisión respecto a los pesos originales en BF16/FP16; para tareas sensibles a la precisión conviene evaluar cuantizaciones superiores.
- Los archivos se nombran `.bin` en lugar de `.gguf`, lo que puede requerir renombrarlos o indicar el formato explícitamente en algunos runtimes.
- El repositorio no incluye un pipeline declarado en Hugging Face ni idiomas declarados; la integración debe hacerse a través de llama.cpp o runtimes compatibles con GGUF.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; el crédito de los modelos corresponde al equipo de Qwen (Alibaba Cloud).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso ni de validación por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/meyralabs/meyra-models
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp (tag b12909, commit 04586184cedb8802623b81e025355f4fa1b0050f): https://github.com/ggml-org/llama.cpp
