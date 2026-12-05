# elrashid/Llama-3.1-8B-Instruct-GPTQ-4bit

## Resumen

`elrashid/Llama-3.1-8B-Instruct-GPTQ-4bit` es una cuantización de 4 bits del modelo `meta-llama/Llama-3.1-8B-Instruct` de Meta, publicada por el usuario elrashid en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales a precisión reducida mediante GPTQ con tamaño de grupo 128, lo que reduce el peso del repositorio a unos 5,8 GB frente a los aproximadamente 16 GB en BF16 del modelo base.

El modelo hereda todas las capacidades del Llama 3.1 8B Instruct original: generación de texto, razonamiento, código, matemáticas, soporte multilingüe y una ventana de contexto de 128.000 tokens. La cuantización GPTQ permite ejecutar el modelo en GPUs de consumo con menor VRAM, manteniendo una calidad cercana a la del modelo original en la mayoría de tareas.

La relevancia de esta ficha es doble: por un lado, documenta una receta de cuantización concreta (GPTQModel 7.12.2, calibración con C4, grupo 128) que puede reproducirse; por otro, advierte de que el repositorio no incluye evaluación de calidad, ni datos de benchmarks, ni una model card detallada más allá de los metadatos de conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredado del modelo base) |
| Tipos de cuantizacion | GPTQ 4 bits, group size 128 |
| Idiomas soportados | no disponible (heredado del modelo base: 8 idiomas oficiales) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con 8.030 millones de parámetros, atención con RoPE, GQA y normalización RMSNorm. El modelo base fue entrenado por Meta con aproximadamente 15 billones de tokens y posteriormente alineado mediante SFT y RLHF (DPO) para instrucciones y diálogo. No hay innovaciones arquitectónicas adicionales en esta versión cuantizada.

El proceso de cuantización se realizó con GPTQModel 7.12.2 sobre PyTorch 2.13.0 y Transformers 5.20.2, con tamaño de grupo 128 y calibración sobre `allenai/c4` en la revisión `1588ec454efa1a09f29cd18ddd04fe05fc8653a2`, semilla 0. El repositorio incluye un archivo `calibration_record.txt` con el número de fragmentos de calibración y el tiempo de cuantización. No se documenta ningún ajuste fino posterior ni evaluación de la degradación introducida por la cuantización.

## Capacidades

- Generación de texto y diálogo multi-turno en formato instruct.
- Razonamiento, matemáticas y código (capacidades heredadas del modelo base).
- Soporte de tool calling / function calling mediante el formato de plantilla de Llama 3.1.
- Capacidad de seguir instrucciones con system prompt y roles definidos.
- Multilingüismo según el modelo base (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).
- Ventana de contexto larga de hasta 128.000 tokens.
- No incluye visión, audio ni modo thinking explícito.

## Casos de uso

- Asistente conversacional autoalojado: el modelo puede gestionar diálogos multi-turno con contexto largo (hasta 128k tokens) en una GPU de consumo, útil para prototipos y entornos con requisitos de privacidad.
- Generación de código en pipelines locales: soporta el formato de tool calling de Llama 3.1, lo que permite integrarlo en asistentes de IDE o scripts de automatización sin depender de APIs externas.
- Resumen de documentos extensos: la ventana de 128k tokens permite procesar informes, contratos o artículos largos en una sola pasada, siempre que la VRAM disponible lo permita.
- Extracción de información estructurada: con instrucciones y few-shot prompting puede convertir texto libre en JSON o tablas, útil en procesos ETL.
- Atención al cliente automatizada en despliegues pequeños: al caber en GPUs de 12-16 GB con cuantización 4 bits, es viable para demos y entornos de bajo tráfico.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de GPTQ 4 bits frente al modelo BF16 en tareas concretas.
- Clasificación y etiquetado de textos: puede usarse para categorizar tickets, correos o reseñas con prompts controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni métricas de perplejidad tras la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB para los pesos en 4 bits, más overhead de KV cache; con contexto largo la VRAM crece de forma significativa.
- GPU recomendadas: RTX 3090, RTX 4090, A10, L4, A100 o H100.
- Cabe en GPUs de consumo con 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) para contextos moderados.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), GPTQModel, AutoGPTQ y Transformers con kernels GPTQ.
- Latencia y throughput: no disponibles; dependen del backend y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Llama-3.1-8B-Instruct-GPTQ-4bit | 8,03B | 128k | GPTQ 4-bit | llama3.1 | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128k | BF16 | llama3.1 | Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32k | BF16 / GPTQ | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7,6B | 128k | BF16 / GPTQ / AWQ | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No se han publicado evaluaciones de la degradación de calidad introducida por la cuantización GPTQ 4 bits; el rendimiento puede diferir del modelo BF16 en tareas sensibles.
- Riesgo de alucinación inherente al modelo base, especialmente en contextos largos y preguntas factuales.
- Sesgos heredados del corpus de entrenamiento de Llama 3.1; no se documenta ningún análisis adicional.
- La licencia llama3.1 impone restricciones de uso comercial y requiere aceptar los términos de Meta; no es una licencia de código abierto permisiva.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- No se documentan idiomas soportados en la model card de esta cuantización; deben asumirse los del modelo base.
- El contexto de 128k tokens puede agotar la VRAM en GPUs de consumo; conviene limitar la longitud efectiva en producción.
- No se garantiza compatibilidad con todos los backends GPTQ; verificar la versión de kernels y de Transformers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/Llama-3.1-8B-Instruct-GPTQ-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de calibración: https://huggingface.co/datasets/allenai/c4
- GPTQModel: https://github.com/ModelCloud/GPTQModel
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
