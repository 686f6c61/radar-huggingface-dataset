# achu-mohith/sys-one-qwen35-4b-final-03

## Resumen

sys-one-qwen35-4b-final-03 es un ajuste fino (fine-tuning) del modelo Qwen3.5-4B de Alibaba, publicado por el usuario achu-mohith bajo licencia Apache-2.0. El modelo parte de la revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` del modelo base, elimina el codificador de visión y utiliza pesos fusionados en BF16. Su propósito declarado es la extracción estructurada de información, devolviendo JSON estructurado a través de las APIs de chat compatibles con vLLM.

El modelo tiene 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) y un tamaño de repositorio de 8,4 GB, lo que es coherente con pesos en BF16 sin el codificador de visión. La plantilla de chat incluida desactiva el modo de razonamiento (thinking) por defecto, lo que indica que está optimizado para respuestas directas y estructuradas en lugar de cadenas de razonamiento largas.

El entrenamiento se realizó con ejemplos del conjunto de práctica "System One Extraction Challenge" de Interfaze y con ejemplos sintéticos generados de forma independiente. El conjunto SOB se excluyó del entrenamiento, así como el holdout de práctica congelado. La relevancia de este modelo radica en su especialización en una tarea concreta (extracción estructurada) sobre una base moderna de Qwen3.5, aunque su adopción es aún nula (0 descargas, 0 likes) y la documentación disponible es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (qwen3_5_text), sin codificador de visión |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionado) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `qwen3_5_text` del modelo Qwen3.5-4B, un transformer denso de aproximadamente 4,2 mil millones de parámetros. El autor eliminó el codificador de visión del modelo base, por lo que se trata de un modelo exclusivamente de texto. Los pesos se publican fusionados en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

El entrenamiento utilizó ejemplos del conjunto de práctica "System One Extraction Challenge" de Interfaze y ejemplos sintéticos generados de forma independiente. Se excluyeron explícitamente el conjunto SOB y el holdout de práctica congelado. La plantilla de chat incluida desactiva el modo de razonamiento por defecto, lo que sugiere un ajuste orientado a respuestas directas y estructuradas. No se han documentado innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y respuestas conversacionales mediante plantilla de chat.
- Extracción estructurada de información: el modelo devuelve JSON estructurado a través de las APIs de chat de vLLM.
- Modo de razonamiento (thinking) desactivado por defecto en la plantilla de chat incluida.
- Compatibilidad con vLLM chat completions para integración en pipelines de inferencia.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión: no (el codificador de visión fue eliminado).

## Casos de uso

- Extracción de datos estructurados de documentos: el modelo puede recibir texto no estructurado (contratos, facturas, correos) y devolver JSON con campos definidos, gracias a su ajuste específico para extracción estructurada y su integración con vLLM chat completions.
- Enriquecimiento de pipelines de datos: integrado como paso de parseo en un ETL, el modelo convierte texto libre en registros JSON normalizados antes de insertarlos en una base de datos o un almacén analítico.
- Procesamiento de formularios y encuestas: a partir de respuestas en texto libre, el modelo extrae campos concretos (nombre, fecha, importe) en formato JSON, lo que facilita la validación automática posterior.
- Automatización de back-office: clasificación y extracción de campos en correos de clientes o tickets de soporte, devolviendo estructuras JSON que alimentan sistemas de gestión.
- Generación de datasets sintéticos etiquetados: dado que el autor usó ejemplos sintéticos en el entrenamiento, el modelo puede emplearse para generar pares texto-JSON en tareas de anotación semiautomática.
- Prototipado rápido de APIs de extracción: al ser compatible con vLLM chat completions, se puede desplegar como servicio HTTP que recibe texto y devuelve JSON, adecuado para pruebas de concepto en entornos de desarrollo.
- Investigación en ajuste fino especializado: sirve como referencia de cómo un fine-tuning sobre Qwen3.5-4B puede orientarse a una tarea concreta con licencia Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB solo para pesos, más overhead de activaciones y caché KV (estimación típica de 10-12 GB en total para contexto moderado).
- VRAM estimada en cuantización de 8 bits: aproximadamente 4,2-5 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2,1-3 GB para pesos.
- GPU recomendadas: A100, H100, L40S para producción; RTX 4090, RTX 3090, RTX A6000 para entornos de desarrollo.
- Cabe en GPU de consumo: sí, en BF16 cabe en GPUs con 12-16 GB de VRAM (RTX 4080, RTX 4070 Ti Super, RTX 3090); en cuantización de 4 bits cabe en GPUs de 8 GB (RTX 3070, RTX 4060 Ti).
- Opciones de despliegue: vLLM (soporte declarado en la model card para chat completions); llama.cpp, Ollama y TGI no están confirmados en la información disponible, aunque al ser safetensors estándar podrían requerir conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sys-one-qwen35-4b-final-03 | 4,2 B | no disponible | Apache-2.0 | Hugging Face (0 descargas) | Fine-tuning para extracción estructurada; sin benchmarks |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Apache-2.0 (según modelo base) | Hugging Face | Modelo base multimodal original; incluye visión |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Apache-2.0 | Hugging Face | Alternativa de tamaño similar con benchmarks públicos |
| Llama-3.2-3B-Instruct | 3,2 B | 131.072 tokens | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar con benchmarks públicos |

La comparación con Qwen2.5-3B-Instruct y Llama-3.2-3B-Instruct es aproximada, ya que no se dispone de benchmarks del modelo evaluado. No se dispone de datos de rendimiento para comparar directamente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-4B, puede heredar sesgos del modelo base, pero no se documentan.
- Riesgo de alucinación: presente como en cualquier modelo generativo; en tareas de extracción estructurada puede inventar campos o valores si el texto de entrada es ambiguo.
- Limitaciones de contexto o idioma: no se especifican ni la longitud de contexto ni los idiomas soportados; la plantilla de chat está en inglés y el ajuste se realizó con datos en inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución; el modelo base Qwen3.5-4B también es Apache-2.0 según la información disponible.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, sin benchmarks públicos ni validación independiente; la documentación es mínima y no se especifican los formatos JSON de salida esperados ni el esquema de extracción.
- El codificador de visión fue eliminado, por lo que no puede procesar imágenes a pesar de derivar de un modelo multimodal.
- El conjunto de evaluación (holdout de práctica) se excluyó del entrenamiento, pero no se publican métricas de rendimiento sobre él.

## Enlaces

- Hugging Face: https://huggingface.co/achu-mohith/sys-one-qwen35-4b-final-03
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de práctica: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
