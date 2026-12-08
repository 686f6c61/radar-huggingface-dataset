# DranxX/FED-1-Mini-Preview

## Resumen

FED-1-Mini-Preview es un modelo de extraccion de caracteristicas (feature extraction) y clasificacion zero-shot desarrollado por el usuario DranxX bajo el paraguas conceptual de "FED" (feature extraction decisions). Se presenta como un modelo no autorregresivo, de "system-one", orientado a la toma de decisiones calibradas y tipadas en lugar de a la generacion libre de texto. Con aproximadamente 321 millones de parametros, esta construido sobre el modelo base vllm-sr/mmbert-32k-yarn, una variante de ModernBERT con ventana de contexto extendida a 32k tokens mediante YaRN.

El modelo esta disenado para tareas de enrutamiento (routing), guardrails, moderacion y clasificacion zero-shot, con especial enfasis en el multilingue y en el indonesio. Su naturaleza no autorregresiva implica que no genera texto token a token, sino que produce decisiones o etiquetas de forma directa, lo que lo hace adecuado para pipelines de baja latencia donde se necesita una clasificacion rapida y calibrada.

Es relevante ahora porque propone un enfoque alternativo a los LLM generativos para tareas de decision: en lugar de pedir a un modelo grande que "razone" una etiqueta, FED-1-Mini-Preview emite decisiones tipadas y calibradas con un modelo pequeno (321M) que cabe en hardware modesto. El repositorio tiene un tamano de 0.7 GB y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base mmbert-32k-yarn) |
| Parametros totales | 321.710.593 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32k tokens (heredada del modelo base mmbert-32k-yarn) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Multilingue extenso (cientos de codigos ISO 639-3, incluye indonesio y espanol) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | zero-shot-classification |
| Tipo de modelo | no autoregresivo, system-one, feature-extraction |
| Tamano del repo | 0.7 GB |
| Modelo base | vllm-sr/mmbert-32k-yarn |
| Requiere codigo custom | si (custom_code) |

## Arquitectura y entrenamiento

FED-1-Mini-Preview se construye sobre un encoder transformer de tipo ModernBERT (mmbert-32k-yarn), con 321 millones de parametros. La eleccion de un encoder bidireccional en lugar de un decoder autorregresivo es coherente con su proposito: extraer representaciones y emitir decisiones de clasificacion, no generar texto secuencial. El modelo se etiqueta como "non-autoregressive" y "system-one", lo que sugiere una inferencia de un solo paso, sin cadena de razonamiento explicita.

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones tecnicas mas alla de la herencia del contexto extendido a 32k tokens via YaRN del modelo base. El modelo incluye codigo personalizado (custom_code), lo que implica que su carga requiere confiar en la implementacion del autor. No se dispone de informacion sobre la estrategia de calibracion ni sobre como se generan las "decisiones tipadas" mencionadas en las etiquetas.

## Capacidades

- Extraccion de caracteristicas (feature extraction) para representaciones vectoriales de texto.
- Clasificacion zero-shot sobre categorias definidas en tiempo de inferencia.
- Toma de decisiones calibradas (calibrated decisions) y tipadas (typed decisions).
- Enrutamiento (routing) entre opciones o modelos en pipelines.
- Guardrails y moderacion de contenido.
- Soporte multilingue amplio (cientos de idiomas segun los codigos ISO 639-3 declarados).
- Naturaleza no autorregresiva: no genera texto libre, emite decisiones o etiquetas.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Moderacion de contenido en plataformas multilingues: el modelo clasifica textos en cientos de idiomas sin necesidad de un LLM generativo, reduciendo coste y latencia en la ruta critica de moderacion.
- Enrutamiento de consultas en sistemas RAG: dado un mensaje de usuario, FED-1-Mini-Preview puede decidir a que submodelo, indice o herramienta derivarlo, aprovechando su naturaleza de decision no autorregresiva.
- Guardrails en produccion: clasificacion zero-shot para detectar intenciones maliciosas o fuera de politica antes de invocar un LLM mayor, con contexto de hasta 32k tokens para conversaciones largas.
- Clasificacion de tickets de soporte: asignacion automatica de categoria y prioridad en funcion de descripciones multi-turno, gracias a la ventana de contexto extendida.
- Filtrado de datasets y curacion de datos: extraccion de embeddings para deduplicacion, clustering tematico o etiquetado semiautomatico de corpus multilingues.
- Deteccion de idioma y clasificacion cross-lingual: aprovechando la cobertura de cientos de codigos de idioma para tareas de enrutamiento linguistico.
- Decisiones calibradas en entornos de riesgo: cuando se necesita una probabilidad calibrada (no solo una etiqueta) para umbrales de actuacion automatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB (321M parametros x 4 bytes).
- VRAM estimada en fp16/bf16: aproximadamente 0,65 GB.
- VRAM estimada en int8: aproximadamente 0,35 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequenos.
- GPU recomendadas para alto throughput: A100, H100 o L40S para procesamiento por lotes a gran escala.
- Opciones de despliegue: transformers (libreria declarada), con posible exportacion a ONNX o uso en vLLM/TGI si el codigo custom lo permite; llama.cpp y Ollama no estan confirmados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FED-1-Mini-Preview | 321M | 32k | Clasificacion zero-shot / feature extraction | Apache 2.0 | Hugging Face |
| ModernBERT-base | ~149M | 8k | Encoder generalista | Apache 2.0 | Hugging Face |
| BGE-M3 | ~568M | 8k | Embeddings multilingues | MIT | Hugging Face |

La comparativa se limita a modelos de la misma familia (encoders para clasificacion y embeddings). No se dispone de datos de rendimiento de FED-1-Mini-Preview que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, por lo que no sirve para tareas de generacion, resumen o dialogo directo.
- Requiere codigo personalizado (custom_code) para su carga, lo que introduce un riesgo de seguridad y de mantenimiento en produccion.
- No se documentan sesgos conocidos, pero al ser multilingue y entrenado sobre datos no especificados, puede heredar sesgos de su corpus.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir decisiones erroneas o mal calibradas fuera de su distribucion de entrenamiento.
- La cobertura de idiomas declarada es muy amplia, pero no se garantiza calidad uniforme en todos ellos; el indonesio parece ser un idioma prioritario.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base mmbert-32k-yarn.
- El modelo esta en fase "Preview", con solo 1 descarga y 1 like, lo que sugiere poca validacion externa.
- No hay informacion sobre calibracion real, tasas de error ni evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/DranxX/FED-1-Mini-Preview
- Modelo base: https://huggingface.co/vllm-sr/mmbert-32k-yarn
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
