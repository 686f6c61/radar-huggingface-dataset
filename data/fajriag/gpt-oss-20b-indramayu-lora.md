# fajriag/gpt-oss-20b-indramayu-lora

## Resumen

`fajriag/gpt-oss-20b-indramayu-lora` es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base `unsloth/gpt-oss-20b-unsloth-bnb-4bit`, que a su vez es una versión cuantizada del modelo abierto gpt-oss-20b de OpenAI. Lo desarrolla el usuario fajriag y su objetivo es especializar el modelo en la lengua y la cultura de la región de Indramayu (Java Occidental, Indonesia), incluyendo el idioma local dermayon (variante del javanés) y conocimientos sobre historia, cultura, turismo y geografía de la regencia.

El adaptador se ha entrenado con un conjunto de datos pequeño (976 muestras) que combina un corpus de traducción indramayu-indonesio y 14 artículos de la Wikipedia en indonesio sobre la regencia. El resultado es un ajuste fino ligero que modifica el comportamiento conversacional del modelo base hacia el dominio local, manteniendo la arquitectura MoE de 20B parámetros del original.

Es relevante como ejemplo de adaptación de un modelo de gran tamaño a una lengua minoritaria y a un dominio geográfico concreto mediante técnicas de bajo coste (QLoRA en una única GPU T4 de 15 GB), un patrón cada vez más habitual para preservar y digitalizar lenguas regionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (gpt-oss-20b) |
| Parametros totales | 20B (modelo base); adaptador LoRA con r=8 |
| Parametros activos | no disponible (el modelo base gpt-oss-20b es MoE, pero la model card no detalla el reparto de expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base en 4-bit (bnb-4bit); adaptador en safetensors |
| Idiomas soportados | indonesio (id), javanés (jv) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); modelo base en bnb-4bit |

## Arquitectura y entrenamiento

El adaptador se aplica sobre gpt-oss-20b, un modelo de mezcla de expertos (MoE) de 20B parámetros. El entrenamiento se realizó con QLoRA de 4 bits usando Unsloth, con rango `r=8`, `lora_alpha=16`, tasa de aprendizaje `2e-4` y el optimizador `adamw_8bit`, durante 40 pasos en una GPU Tesla T4 de 15 GB, con un pico de VRAM de 12,79 GB. La pérdida de entrenamiento descendió de 5,95 a 4,69.

Los datos de entrenamiento constan de 976 muestras: el corpus `indramayu_text_translation.parquet` del dataset `indramayu-ai-volunteer/datasete-reang`, orientado a la traducción entre dermayon (ngoko y bebasan/krama) e indonesio, y 14 artículos factuales de la Wikipedia en indonesio sobre la regencia de Indramayu. No se documenta el uso de RLHF ni DPO, ni el número de tokens de entrenamiento más allá de los 40 pasos indicados.

## Capacidades

- Generación de texto conversacional en indonesio y en dermayon (javanés de Indramayu), incluyendo registro ngoko y bebasan/krama.
- Traducción bidireccional entre dermayon e indonesio, según el corpus de entrenamiento.
- Conocimiento factual sobre la regencia de Indramayu: cultura, historia, turismo y geografía, derivado de los artículos de Wikipedia.
- Herencia de las capacidades del modelo base gpt-oss-20b (razonamiento, código, matemáticas, tool calling), aunque no se documenta su preservación tras el ajuste.
- Capacidades multilingües limitadas a los idiomas declarados (id, jv); no se garantiza el rendimiento en otros idiomas.
- No se documentan modos especiales (thinking, visión, audio) específicos de este adaptador.

## Casos de uso

- Traducción y preservación del dermayon: el adaptador puede traducir textos entre dermayon e indonesio, útil para digitalizar documentos y materiales educativos en la lengua local.
- Asistente cultural local: responder preguntas sobre historia, tradiciones y geografía de Indramayu apoyándose en los artículos de Wikipedia incluidos en el entrenamiento.
- Atención al cliente en lengua regional: un chatbot para administraciones o comercios de Indramayu que atienda en dermayon y en indonesio.
- Turismo: generar guías y descripciones de destinos de la regencia en la lengua local para visitantes y residentes.
- Educación: crear materiales didácticos bilingües (dermayon-indonesio) para escuelas de la región.
- Investigación lingüística: estudiar el comportamiento de un modelo MoE de 20B ajustado con QLoRA sobre una lengua minoritaria con pocos datos (976 muestras), como caso de referencia para adaptaciones de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la pérdida de entrenamiento (5,95 a 4,69) y el pico de VRAM (12,79 GB), sin métricas de evaluación como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,4 GB, pero requiere cargar el modelo base gpt-oss-20b para inferencia.
- Entrenamiento realizado en una Tesla T4 de 15 GB con QLoRA 4-bit (pico de 12,79 GB), por lo que el ajuste cabe en GPU de consumo con al menos 16 GB.
- Para inferencia en 4-bit se estima un requisito de VRAM en el rango de 12-16 GB, aunque no se documenta una cifra oficial; conviene verificar con el modelo base.
- GPU recomendadas: T4 (validada para entrenamiento), A100, H100 para despliegue en producción; RTX 4090 o GPUs con 16 GB o más para uso local en cuantización 4-bit.
- Opciones de despliegue: PEFT con Transformers, llama.cpp u Ollama si se convierte el modelo base a GGUF, vLLM o TGI para servir el modelo completo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt-oss-20b-indramayu-lora | 20B (MoE) + LoRA r=8 | no disponible | no disponible | Hugging Face (adaptador) |
| gpt-oss-20b (base) | 20B (MoE) | no disponible | no disponible | Hugging Face |
| Adaptadores LoRA para lenguas regionales de Indonesia | variable | variable | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy pequeño (976 muestras, 40 pasos): riesgo alto de sobreajuste y de degradación de las capacidades generales del modelo base.
- Pérdida de entrenamiento final de 4,69, relativamente alta, lo que sugiere un ajuste limitado.
- Licencia no disponible: no se puede confirmar el uso comercial; además, la licencia del modelo base gpt-oss-20b debe verificarse por separado.
- Riesgo de alucinación en contenidos culturales e históricos, especialmente fuera de los 14 artículos de Wikipedia usados.
- Cobertura lingüística restringida a indonesio y javanés (dermayon); no se garantiza un comportamiento correcto en otros idiomas.
- Longitud de contexto no documentada para el adaptador.
- Sin métricas de evaluación publicadas: no hay evidencia cuantitativa de la calidad del ajuste.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/fajriag/gpt-oss-20b-indramayu-lora
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-unsloth-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/indramayu-ai-volunteer/datasete-reang
