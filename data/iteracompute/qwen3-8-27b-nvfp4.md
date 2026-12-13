# IteraCompute/Qwen3.8-27B-NVFP4

## Resumen

Qwen3.8-27B-NVFP4 es una edición de despliegue del modelo multimodal Qwen3.8-27B, publicada por IteraCompute sobre los pesos originales de Qwen. No se trata de un reentrenamiento ni de una nueva cuantización propietaria: el checkpoint mantiene los tensores y la configuración del modelo base, cuantizados en formato NVFP4 mediante NVIDIA Model Optimizer, y se distribuye empaquetado junto con una guía de servicio optimizada para GPUs Blackwell.

El modelo resuelve el problema de desplegar un modelo multimodal de gran tamaño en una única GPU de consumo de gama alta. Con 15.193.246.960 parámetros reales según los safetensors y un repositorio de 17,9 GB, cabe completo en una RTX 5090 de 32 GB, algo impensable en precisión BF16. La arquitectura declarada es Qwen3_5ForConditionalGeneration (qwen3_5), con pipeline image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto.

Su relevancia actual radica en la combinación de contexto configurado de 262.144 tokens, caché KV en FP8, prefill troceado, prefix caching y parsers de razonamiento y tool calling integrados en la configuración de vLLM 0.31.0. La licencia Apache 2.0 facilita su adopción comercial, aunque la ejecución NVFP4 exige hardware Blackwell y soporte de motor específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5), transformer multimodal image-text-to-text |
| Parametros totales | 15.193.246.960 (según safetensors; el nombre comercial indica 27B) |
| Parametros activos | no disponible (no se declara configuración MoE) |
| Longitud de contexto | 262.144 tokens configurados (entrada y salida combinadas) |
| Tipos de cuantizacion | NVFP4 (NVIDIA Model Optimizer); caché KV en FP8 en el despliegue de referencia |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos shards, 17.916.112.584 bytes); configuración en config.json y hf_quant_config.json |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen/Qwen3.8-27B: un transformer multimodal de tipo Qwen3_5ForConditionalGeneration con pipeline image-text-to-text, capaz de procesar imágenes y texto. IteraCompute no aporta entrenamiento nuevo; su edición documenta el trabajo de despliegue y conserva los tensores y la configuración originales. La cuantización NVFP4 se aplica con NVIDIA Model Optimizer y la cobertura por capas queda registrada en hf_quant_config.json.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO, ya que la model card de esta edición remite a la documentación upstream (SOURCE_MODEL_CARD.md) y no reproduce esos datos. La innovación técnica destacable de esta release es de despliegue: caché KV en FP8, prefill troceado, prefix caching, planificación de peticiones y parsers de razonamiento (qwen3) y tool calling (qwen3_xml) para vLLM, todo orientado a una única RTX 5090 de 32 GB.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia.
- Procesamiento de imagen y texto (image-text-to-text): descripción, extracción de información y respuesta sobre imágenes.
- Modo de razonamiento configurable mediante etiquetas think y el parámetro enable_thinking de la plantilla de chat.
- Tool calling y function calling con parser qwen3_xml y auto tool choice en vLLM.
- Razonamiento multi-paso y flujos de agente gracias al parser de razonamiento y al contexto de 262.144 tokens.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Servicio compatible con la API OpenAI de chat completions a través de vLLM.

## Casos de uso

- Asistente conversacional autoalojado: el modelo puede gestionar diálogos multi-turno con contexto largo gracias a sus 262.144 tokens configurados, manteniendo el historial completo de la conversación en una sola GPU RTX 5090.
- Análisis de documentos e imágenes en local: al ser image-text-to-text, permite extraer información de capturas, formularios o diagramas y responder preguntas sobre ellos sin enviar datos a un servicio externo.
- Agente con herramientas en producción: la configuración de vLLM con enable-auto-tool-choice y tool-call-parser qwen3_xml permite conectarlo a APIs internas, bases de datos o sistemas de ticketing dentro de un bucle de agente.
- Razonamiento asistido con modo thinking: activando enable_thinking se obtienen cadenas de razonamiento para tareas de análisis, planificación o resolución de problemas que requieren pasos intermedios verificables.
- Despliegue en estaciones de trabajo con Blackwell: equipos con RTX 5090 pueden servir el modelo con vLLM 0.31.0, caché KV FP8 y prefix caching, útil para prototipos y entornos de desarrollo con requisitos de privacidad.
- Backend compatible con OpenAI para aplicaciones existentes: al exponer /v1/chat/completions, se integra sin cambios en clientes y frameworks que ya hablan el protocolo OpenAI, reduciendo el coste de migración.
- Procesamiento por lotes de textos largos en inglés o chino: el contexto de 262.144 tokens y el prefill troceado permiten resumir o clasificar documentos extensos en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que esta release no añade una nueva evaluación de calidad ni benchmarks, y que las cifras de la tarjeta de origen pertenecen a sus autores y a sus condiciones de prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 17,92 GB; con caché KV FP8, overhead de motor y contexto configurado, el despliegue de referencia reserva hasta el 97 % de una GPU de 32 GB.
- GPU recomendadas: NVIDIA Blackwell, en particular RTX 5090 de 32 GB por instancia según la configuración de IteraCompute; la ejecución NVFP4 requiere hardware Blackwell compatible.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB con la configuración documentada (tensor-parallel-size 1, max-model-len 262144, gpu-memory-utilization 0.97, max-num-seqs 16, max-num-batched-tokens 2048).
- Opciones de despliegue: vLLM 0.31.0 con compilación CUDA/Blackwell, backend de atención FLASHINFER, cuantización modelopt, chunked prefill y prefix caching. No se documentan opciones para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles; dependen de la longitud de contexto, el número de secuencias y la versión de motor y driver.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Qwen3.8-27B-NVFP4 | 15.193.246.960 | 262.144 tokens | NVFP4, safetensors | Apache 2.0 | Hugging Face, 223 descargas |
| Qwen/Qwen3.8-27B (base) | no disponible en la informacion | no disponible en la informacion | pesos originales del autor | Apache 2.0 (según esta release) | Hugging Face |
| IteraCompute Qwen4-35B-A3B NVFP4/MXFP4 | no disponible en la informacion | no disponible en la informacion | NVFP4/MXFP4 mixto, FP8 PLE, atención BF16 | no disponible en la informacion | Hugging Face, citado en la model card |

La comparación con alternativas de otros autores no está disponible en la información proporcionada. Los datos de rendimiento del modelo base y de la variante Qwen4-35B-A3B no se detallan en esta ficha.

## Limitaciones y advertencias

- Idiomas: la model card solo declara inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad en esta release; como todo modelo generativo, puede producir contenido incorrecto, especialmente en modo de razonamiento largo.
- Sesgos: no se documentan análisis de sesgo ni mitigaciones en la información disponible.
- Hardware restringido: NVFP4 exige GPUs Blackwell y una compilación de vLLM compatible; no funcionará en arquitecturas anteriores ni en motores sin soporte modelopt.
- Contexto efectivo: los 262.144 tokens son configuración del checkpoint; la ventana real y la concurrencia dependen de los ajustes del motor y de la memoria disponible, y no equivalen a los límites de ningún plan de API alojada.
- Licencia: Apache 2.0 permite uso comercial, pero obliga a conservar el archivo LICENSE y los avisos upstream del modelo base.
- Reproducibilidad: se recomienda fijar una revisión concreta (--revision) y verificar SHA256SUMS antes de desplegar.
- Sin benchmarks propios: no hay datos de calidad, latencia ni throughput publicados para esta edición, por lo que cualquier decisión de producción debe basarse en pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3.8-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/
- Modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Documentación upstream preservada: SOURCE_MODEL_CARD.md (incluido en el repositorio)
- Licencia: LICENSE (incluido en el repositorio)
