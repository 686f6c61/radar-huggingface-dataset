# muhammedalierkul/ErkulAI

## Resumen

ErkulAI es un ajuste fino por LoRA y fusión de pesos del modelo Qwen2.5-3B, publicado por el usuario muhammedalierkul en Hugging Face. Su propósito es muy específico: forzar al modelo a responder directamente en el idioma de la petición, eliminar saludos, confirmaciones, tratamientos y frases de cierre, y respetar de forma estricta las restricciones de longitud y formato indicadas en el prompt.

El modelo se distribuye con licencia Apache 2.0, admite generación de texto en turco, inglés y otros idiomas, y se empaqueta junto a los archivos de entrenamiento (`erkul_veri.jsonl` y `egit.py`), lo que facilita auditar el proceso de ajuste. Es relevante porque representa un caso típico de personalización conductual de un modelo pequeño (3B) mediante SFT sobre LoRA, orientado a pipelines que necesitan salidas concisas y deterministas sin texto conversacional superfluo.

La información disponible no incluye detalles sobre la arquitectura más allá del modelo base, ni datos de entrenamiento cuantitativos, ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5-3B, decoder-only) con ajuste LoRA fusionado |
| Parametros totales | 3B (según modelo base Qwen2.5-3B; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del base Qwen2.5-3B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr), inglés (en), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo con script de carga vía `transformers`; safetensors presumible pero no confirmado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B, un transformer causal decoder-only de 3.000 millones de parámetros. Sobre este base se aplica un ajuste fino supervisado (SFT) con LoRA y posterior fusión de pesos en el modelo final, según indica la model card. No se detalla el rango de LoRA, la tasa de aprendizaje, el número de pasos ni la composición exacta del dataset.

El conjunto de entrenamiento se documenta como `erkul_veri.jsonl`, formado por una regla de sistema y diálogos de ejemplo, y el script `egit.py` describe el proceso completo de entrenamiento y subida. Las reglas de comportamiento aparentemente inducidas son: coincidencia de idioma con la petición, respuesta directa sin saludos ni cierres, ejecución sin advertencias ni correcciones de premisas, y cumplimiento literal de longitudes o formatos cuando se especifican. No se reporta información sobre RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto en el idioma de la petición, con cambio a un idioma objetivo si se especifica.
- Salidas directas sin saludos, confirmaciones, tratamientos ni frases de cierre.
- Cumplimiento de restricciones explícitas de formato y longitud.
- Ejecución sin advertencias ni notas de corrección sobre premisas del prompt.
- Capacidad multilingüe heredada del modelo base (turco, inglés y otros).
- Generación causal estándar; no se documentan tool calling, razonamiento multi-paso, agentes ni capacidades de visión o audio.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Generación de respuestas concisas para APIs: el modelo evita preámbulos y cierres, lo que reduce tokens de salida y simplifica el parseo en servicios de texto.
- Listas y extracciones estructuradas: útil cuando se pide "tres nombres" o "lista en JSON", ya que la conducta de obediencia a longitud y formato está ajustada explícitamente.
- Resúmenes en idioma fijo: si se pide el resumen en inglés o turco, la regla de cambio de idioma permite fijar el idioma de salida sin prompt engineering adicional.
- Pipelines de generación de documentación técnica: respuestas sin saludos ni cortesías encajan mejor en plantillas y ficheros generados automáticamente.
- Evaluación de instrucciones cuantitativas: el respeto estricto de longitudes lo hace apto para tareas donde se comprueba el número de elementos o caracteres.
- Sistemas multilingües con salida directa: para chatbots internos o asistentes de consola donde el texto conversacional es ruido.
- Base para experimentos de SFT: al incluir datos y script, sirve como plantilla reproducible para ajustar Qwen2.5-3B con LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 6-8 GB en fp16 para 3B de parámetros (estimación estándar para el base Qwen2.5-3B; no confirmada en la model card).
- GPU recomendadas: RTX 3090/4090, A10, L4, A100/H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más en fp16, y en 4-6 GB con cuantización de 4 bits (cuantizaciones no documentadas por el autor).
- Opciones de despliegue: `transformers` (código de ejemplo incluido); vLLM, llama.cpp, Ollama o TGI serían compatibles con el base, pero no se documentan en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ErkulAI | 3B (base Qwen2.5-3B) | No disponible | SFT + LoRA para respuesta directa | Apache 2.0 | Hugging Face |
| Qwen2.5-3B | 3B | No disponible en esta ficha | Base generalista | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | No disponible en esta ficha | Instrucciones generales | Apache 2.0 | Hugging Face |
| Otros LoRA de Qwen2.5-3B | 3B | Variable | Ajustes conductuales | Variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No hay benchmarks ni evaluación cuantitativa publicada; el rendimiento real es desconocido.
- El ajuste conductual (sin saludos, sin advertencias) puede producir respuestas demasiado secas o poco adecuadas en contextos conversacionales.
- Riesgo de alucinación heredado del base Qwen2.5-3B, agravado por la ausencia de datos de evaluación.
- La supresión de advertencias y correcciones de premisas puede ser problemática en dominios sensibles (seguridad, salud, legal).
- Contexto máximo y cuantizaciones no documentados; hay que verificar en el base Qwen2.5-3B antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- La model card menciona un identificador `muhammedalierkul/erkul-ai` distinto del ID del repositorio (`muhammedalierkul/ErkulAI`); conviene verificar cuál es el correcto al cargar el modelo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-3B también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/muhammedalierkul/ErkulAI
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Repositorio alternativo citado en la model card: https://huggingface.co/muhammedalierkul/erkul-ai
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
