# Nanthasit/sakthai-vision-7b

## Resumen

SakThai Vision 7B es un modelo multimodal imagen-texto-a-texto publicado por Nanthasit (House of Sak) como parte de la familia SakThai. A pesar del nombre comercial "7B", el modelo está construido sobre Qwen2-VL-2B-Instruct, con aproximadamente 6.739 millones de parámetros en los pesos completos según los metadatos del Hub, y su enfoque principal es el análisis de capturas de pantalla, documentos y diagramas, así como el grounding de herramientas (tool grounding) a partir de contenido visual.

El modelo está ajustado para devolver descripciones estructuradas y accionables que puedan alimentar directamente un pipeline agéntico, en lugar de generar simples leyendas de imágenes. Soporta inglés, tailandés y chino, y está pensado tanto para inferencia en GPU como en CPU, lo que lo hace atractivo para despliegues ligeros y fuera de línea.

La relevancia actual radica en su orientación a la automatización de agentes que necesitan interpretar interfaces de usuario y documentos para ejecutar acciones, un caso de uso cada vez más demandado en flujos de trabajo de automatización y RPA asistida por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen2-VL-2B-Instruct (vision-language) |
| Parametros totales | 6.738.939.904 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (llava-1.5-7b-hf-q4_k_m.gguf + mmproj-model-f16.gguf según nota de la model card) |
| Idiomas soportados | Inglés (en), tailandés (th), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers), GGUF |
| Tamaño del repositorio | 4,7 GB |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen2-VL-2B-Instruct |

## Arquitectura y entrenamiento

El modelo se presenta como un fine-tune de Qwen2-VL-2B-Instruct, una arquitectura transformer multimodal de tipo vision-language que procesa texto e imágenes conjuntamente. La model card menciona que fue entrenado con el formato de estilo de herramientas de SakThai, con el objetivo de que el modelo aprenda a describir imágenes como entradas para acciones y no solo como leyendas descriptivas.

Existe una discrepancia importante en la documentación: la nota de la model card indica que los pesos del repositorio corresponden a `llava-1.5-7b-hf-q4_k_m.gguf` más `mmproj-model-f16.gguf` (LLaVA-1.5-7B), mientras que los metadatos `base_model` apuntan a Qwen/Qwen2-VL-2B-Instruct. Además, el nombre "Vision 7B" se describe como una marca de familia y no como el recuento exacto de parámetros. Los datos de entrenamiento provienen de los datasets `Nanthasit/sakthai-combined-v7` y `Nanthasit/sakthai-bench-v2`. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto multimodal con contexto de imagen (image-text-to-text).
- Análisis de capturas de pantalla y extracción estructurada de información de interfaces de usuario.
- Razonamiento OCR en documentos densos cuando las instrucciones son explícitas.
- Grounding de herramientas (tool grounding) a partir de contenido visual, orientado a agentes.
- Respuesta visual a preguntas (VQA) con contexto de imagen.
- Razonamiento asistente multimodal de estilo conversacional.
- Soporte multilingüe en inglés, tailandés y chino.
- Compatibilidad con el formato de marcadores `<img>` en los prompts de texto.
- Capacidad de ejecución en CPU y GPU, con soporte para inferencia fuera de línea.

## Casos de uso

- Automatización de agentes sobre interfaces de usuario: el modelo puede parsear capturas de pantalla de aplicaciones y devolver descripciones estructuradas que un agente utiliza para decidir la siguiente acción (clics, introducción de texto, navegación).
- Extracción estructurada de documentos: a partir de imágenes de documentos con texto denso, el modelo puede generar salidas estructuradas aprovechando su capacidad OCR, útil en flujos de digitalización y procesamiento de facturas o formularios.
- Grounding de herramientas en pipelines agénticos: el modelo traduce contenido visual en llamadas a herramientas o funciones, integrándose en arquitecturas de function calling donde la entrada incluye imágenes.
- Asistencia multimodal en atención al cliente: responde preguntas sobre imágenes enviadas por usuarios (capturas de error, productos, documentos) en inglés, tailandés o chino.
- Análisis de diagramas técnicos: interpreta diagramas y esquemas para generar descripciones accionables que alimentan documentación o sistemas de soporte.
- Despliegue en entornos con recursos limitados: gracias a su tamaño reducido y soporte GGUF, puede ejecutarse en CPU o en GPU de consumo para tareas de inspección visual en entornos offline.
- Automatización de pruebas de interfaz: analiza capturas de pantalla de aplicaciones para verificar estados visuales y generar informes estructurados en pipelines de CI/CD.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (dataset SakThai Bench v2):

| Metrica | Valor | Verificado |
|---|---|---|
| Screenshot Parsing Accuracy | 0,92 | No |
| Tool Grounding F1 | 0,88 | No |
| OCR-heavy Accuracy | 0,78 | No |
| Visual Q&A Accuracy | 0,84 | No |

Nota: los resultados del model-index figuran como no verificados (`verified: false`), aunque la model card los marca como verificados (`verified: true`) en su cabecera YAML. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos de aproximadamente 6,7 mil millones de parámetros, la inferencia en precisión completa requeriría del orden de 14-16 GB de VRAM, mientras que las versiones cuantizadas GGUF (q4_k_m) reducen sustancialmente el requisito.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en GPU de consumo como RTX 4090 (24 GB) en precisión completa y en GPUs de menor VRAM con cuantización.
- Cabe en GPU de consumo: sí, especialmente con cuantización GGUF; el autor indica soporte de ejecución en CPU.
- Opciones de despliegue: transformers (librería declarada), GGUF (llama.cpp y compatibles), endpoints compatibles según los tags del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SakThai Vision 7B | ~6,7B (metadatos Hub) | No disponible | Apache 2.0 | Hugging Face (Nanthasit) |
| Qwen2-VL-2B-Instruct | ~2B | No disponible en esta ficha | Apache 2.0 | Hugging Face (Qwen) |
| LLaVA-1.5-7B | ~7B | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos referenciados en la documentación del propio repositorio (modelo base Qwen2-VL-2B-Instruct y los pesos GGUF de LLaVA-1.5-7B mencionados en la nota). No se dispone de datos de rendimiento comparativos verificados.

## Limitaciones y advertencias

- Inconsistencia documental grave: la model card indica que los pesos GGUF son de LLaVA-1.5-7B, mientras que los metadatos `base_model` apuntan a Qwen2-VL-2B-Instruct; el nombre "7B" no refleja el recuento real de parámetros. Es necesario verificar qué pesos se están descargando antes de usarlos en producción.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el model-index; no hay validación independiente.
- Riesgo de alucinación inherente a los modelos de visión-lenguaje, especialmente en OCR de documentos densos (precisión declarada del 78 %).
- Cobertura lingüística limitada a inglés, tailandés y chino; no se garantiza rendimiento en castellano.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con entradas extensas.
- Aunque la licencia es Apache 2.0, la procedencia real de los pesos debe confirmarse por la discrepancia entre metadatos y nota de la model card.
- No se documentan sesgos conocidos ni detalles del proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-vision-7b
- Perfil del autor: https://huggingface.co/Nanthasit
- Colección SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Demo en Spaces: https://huggingface.co/spaces/Nanthasit/sakthai-vision-demo
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
