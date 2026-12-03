# chrisvee/reax-r2-soup3

## Resumen

REAX-G2-soup1 (publicado en Hugging Face como `chrisvee/reax-r2-soup3`) es un modelo multimodal de tipo image-text-to-text desarrollado por el usuario chrisvee. Se trata de un "weight-space soup", es decir, una combinación de pesos en el espacio de parámetros de dos fine-tunes propios (karpo 0.85 / Jeffan 0.15) partiendo del modelo base MachinePulseAI/karpo-decision-31B. La técnica de model souping promedia los pesos de varios fine-tunes para obtener un modelo con capacidades combinadas sin necesidad de reentrenar.

El modelo cuenta con 31.273.088.876 parámetros totales (aproximadamente 31,3 mil millones) y se distribuye en formato safetensors con un tamaño de repositorio de 62,6 GB, lo que sugiere pesos en precisión bf16/fp16. La arquitectura declarada en los tags es "gemma4", lo que indica que hereda la familia arquitectónica Gemma de Google, aunque el modelo base es un fine-tune de terceros.

Es relevante ahora por su carácter experimental: demuestra el flujo de trabajo de model merging aplicado a modelos multimodales de gran tamaño y con licencia Apache 2.0, lo que permite uso comercial. No obstante, la información publicada es muy escasa y el modelo no cuenta con benchmarks ni documentación técnica detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, segun tags) |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer multimodal de la familia Gemma 4, orientado a tareas image-text-to-text, segun los tags del repositorio. El modelo no se ha entrenado desde cero: es un "weight-space soup" construido promediando los pesos de dos fine-tunes propios sobre el modelo base MachinePulseAI/karpo-decision-31B, con una ponderación de 0,85 para "karpo" y 0,15 para "Jeffan". El autor remite a un archivo `reax-lineage.json` para detalles del linaje, pero no se proporciona información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF, DPO u otras fases de alineamiento.

La innovación técnica destacable es precisamente el model souping: promediar pesos de fine-tunes independientes para combinar habilidades sin reentrenar. No se documentan técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento explícitos. Tampoco se especifican los detalles del entrenamiento de los fine-tunes originales (karpo y Jeffan).

## Capacidades

- Generación de texto conversacional: el pipeline declarado es image-text-to-text con tag "conversational", por lo que está orientado a diálogo multi-turno.
- Procesamiento de imágenes y texto: capacidad multimodal de entrada (imagen + texto) heredada de la arquitectura Gemma 4.
- Razonamiento y respuesta a instrucciones: presumible de un modelo de 31B afinado, aunque no documentado explícitamente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (thinking mode, visión, audio): visión sí por el pipeline image-text-to-text; thinking mode y audio no disponibles.

## Casos de uso

- Asistencia conversacional multimodal: el modelo puede gestionar diálogos en los que el usuario adjunta imágenes (capturas, diagramas, fotos) y pide explicaciones o descripciones, gracias a su pipeline image-text-to-text.
- Descripción y análisis de imágenes en flujos de accesibilidad: generación de texto alternativo o descripciones detalladas de contenido visual en aplicaciones de lectura asistida.
- Extracción de información de documentos escaneados: combinación de OCR implícito y razonamiento sobre el texto para resumir facturas, formularios o informes.
- Prototipado de asistentes de atención al cliente con soporte visual: el modelo puede responder consultas donde el cliente envía una imagen del producto o del error, aprovechando la entrada multimodal.
- Experimentación en investigación sobre model merging: sirve como caso de estudio para evaluar cómo el souping de pesos afecta a las capacidades multimodales en modelos de 31B.
- Generación de contenido asistida por imagen en entornos de creación: redacción de pies de foto, posts o descripciones de producto a partir de imágenes, con licencia Apache 2.0 que permite uso comercial.
- Base para fine-tuning posterior: al ser un modelo de 31B con licencia permisiva, puede servir como punto de partida para ajustes específicos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, los 31,3 B de parámetros requieren aproximadamente 62-63 GB de VRAM solo para los pesos, más overhead de activaciones y caché KV.
- Cuantización: en 8 bits (int8) se estiman ~31-32 GB; en 4 bits (GGUF/AWQ/GPTQ) ~16-18 GB, aunque no se confirma la disponibilidad de estos formatos en el repositorio.
- GPU recomendadas: para precisión completa, A100 80 GB, H100 80 GB o configuraciones multi-GPU (2x A100 40 GB). Para cuantización 4 bits, una RTX 4090 (24 GB) podría ser suficiente, aunque no está verificado.
- ¿Cabe en GPU consumer? Solo en cuantización agresiva (4 bits) y con margen ajustado en GPUs de 24 GB como la RTX 4090 o 3090.
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI, llama.cpp u Ollama no están confirmados para este modelo concreto, especialmente por la componente multimodal.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| chrisvee/reax-r2-soup3 | ~31,3 B | no disponible | Apache 2.0 | Si (image-text-to-text) | Hugging Face |
| MachinePulseAI/karpo-decision-31B (base) | ~31 B (presumible) | no disponible | no disponible | no disponible | Hugging Face |
| Gemma 3 27B (referencia de familia) | 27 B | 128 K (segun version) | Gemma license | Si | Hugging Face / Google |
| Qwen2.5-VL 32B (referencia multimodal similar tamano) | ~32 B | 128 K | Apache 2.0 | Si | Hugging Face |

Nota: los datos de las filas de comparación corresponden a modelos de referencia de la misma categoría; los valores del modelo base karpo-decision-31B no están confirmados en la información disponible.

## Limitaciones y advertencias

- Documentación mínima: la model card es de una sola línea y remite a un archivo de linaje no incluido en la información; no hay detalles de entrenamiento, datos ni evaluación.
- Sin benchmarks: no existen métricas publicadas que permitan estimar su calidad real frente a alternativas.
- Riesgo de alucinación: al ser un modelo de lenguaje generativo sin evaluación documentada, el riesgo de respuestas incorrectas o inventadas es alto, especialmente en dominios especializados.
- Sesgos desconocidos: no se documenta la composición del dataset ni procesos de mitigación de sesgos.
- Idiomas no declarados: se desconoce el soporte multilingüe real; probablemente herede el del modelo base, pero no está confirmado.
- Model souping experimental: la combinación de pesos puede degradar capacidades si los fine-tunes divergen; no hay validación publicada de que el promedio preserve el rendimiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que el modelo base MachinePulseAI/karpo-decision-31B y los fine-tunes originales tengan licencias compatibles, ya que el autor no lo detalla.
- Bajo uso comunitario: 41 descargas y 0 likes en el momento de la consulta, lo que implica poca validación por parte de terceros.
- Fecha de creación futura (2026-11-30): dato anómalo en los metadatos que conviene tener en cuenta al evaluar la trazabilidad del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chrisvee/reax-r2-soup3
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Archivo de linaje referenciado (no verificado): reax-lineage.json en el repositorio del modelo
- Paper de referencia sobre model souping: https://arxiv.org/abs/2203.05482 (Model Soups, Wortsman et al.)
- Documentación de Gemma (familia arquitectónica): https://ai.google.dev/gemma/docs
