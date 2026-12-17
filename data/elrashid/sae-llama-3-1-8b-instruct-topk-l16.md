# elrashid/sae-llama-3.1-8b-instruct-topk-l16

## Resumen

`elrashid/sae-llama-3.1-8b-instruct-topk-l16` es un autoencoder disperso (sparse autoencoder, SAE) de tipo TopK entrenado sobre las activaciones internas del modelo `meta-llama/Llama-3.1-8B-Instruct`. No es un modelo generativo de lenguaje: es una herramienta de interpretabilidad mecanística que descompone las representaciones del modelo base en características dispersas y monitorizables. Lo publica el usuario `elrashid` en Hugging Face bajo un acuerdo de acceso restringido para uso en investigación.

El artefacto se enmarca en la línea de trabajo de seguridad en IA y análisis de circuitos internos: permite extraer características interpretables de una capa concreta (capa 16, según el identificador `l16`) del Llama 3.1 8B Instruct, con el objetivo de auditar comportamientos, detectar sesgos o construir clasificadores basados en activaciones. Su relevancia actual radica en que los SAE TopK se han consolidado como una de las técnicas estándar para descomponer representaciones de modelos de lenguaje de forma escalable.

El repositorio ocupa 2,1 GB, lo que es coherente con un diccionario de características de gran tamaño (miles o decenas de miles de features) más los pesos del encoder/decoder del SAE. No se dispone de información detallada sobre el número exacto de características, la tasa de dispersión ni los hiperparámetros de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder TopK sobre activaciones de Llama 3.1 8B Instruct (capa 16) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: es un SAE, no un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | research-use-access-agreement (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (repositorio PyTorch, 2,1 GB) |

## Arquitectura y entrenamiento

El modelo es un sparse autoencoder de tipo TopK. Este tipo de arquitectura proyecta las activaciones de una capa del transformer (en este caso la capa 16 de Llama 3.1 8B Instruct) a un espacio de mayor dimensionalidad mediante un encoder lineal, aplica una activación TopK que retiene únicamente las k activaciones más grandes por token, y reconstruye la activación original mediante un decoder lineal. El objetivo de entrenamiento es minimizar el error de reconstrucción sujeto a la restricción de dispersión impuesta por TopK, lo que produce un diccionario de características interpretables y aproximadamente monosemánticas.

Los tags indican que el entrenamiento se realizó sobre el dataset `monology/pile-uncopyrighted`, un subconjunto del Pile sin material con derechos de autor, lo que sugiere un esfuerzo por evitar contaminación y facilitar la reproducibilidad. No se dispone de información sobre el número de tokens de entrenamiento, el tamaño del diccionario (número de características), el valor de k, la tasa de dispersión objetivo ni si se aplicaron técnicas adicionales como normalización o regularización L1 auxiliar. Tampoco se especifica si el SAE se entrenó sobre activaciones residuales, de MLP o de atención.

## Capacidades

- Extracción de características interpretables a partir de las activaciones de la capa 16 de Llama 3.1 8B Instruct.
- Reconstrucción de activaciones del modelo base con dispersión controlada mediante TopK.
- Análisis de mecanismos internos: identificación de features asociadas a conceptos, tokens o comportamientos concretos.
- Soporte para experimentos de interpretabilidad mecanística y auditoría de seguridad.
- No es un modelo generativo: no produce texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües propias (hereda indirectamente la distribución de activaciones del modelo base, pero no genera idioma).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Auditoría de seguridad de Llama 3.1 8B Instruct: usar las características extraídas para detectar activaciones asociadas a contenido dañino, sesgos o comportamientos no deseados en la capa 16, permitiendo construir clasificadores ligeros sobre las features del SAE.
- Análisis de circuitos y mecanismos: identificar qué características se activan ante prompts concretos para estudiar cómo el modelo representa conceptos como entidades, idiomas o relaciones.
- Investigación en interpretabilidad comparada: comparar las features de la capa 16 con SAE entrenados en otras capas o modelos para estudiar la evolución de representaciones a lo largo de la red.
- Detección de alucinaciones mediante monitorización de activaciones: usar las features del SAE como señal para clasificar respuestas del modelo base como factuales o inventadas en un pipeline de evaluación.
- Steering y edición de activaciones: manipular features concretas en la capa 16 para inducir o suprimir comportamientos en Llama 3.1 8B Instruct, como parte de experimentos de control de modelos.
- Docencia e investigación académica: material reproducible para cursos o proyectos de interpretabilidad mecanística, dado que el SAE se entrenó sobre un dataset público sin derechos de autor.
- Análisis de sesgos: estudiar qué características se activan de forma diferencial ante prompts con distintos grupos demográficos y medir sesgos representacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al tratarse de un SAE y no de un modelo de lenguaje, las métricas habituales (MMLU, HumanEval, GSM8K) no aplican; las métricas relevantes serían la pérdida de reconstrucción, la fracción de varianza explicada, la tasa de dispersión efectiva y la interpretabilidad humana de las features, ninguna de las cuales está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,1 GB, por lo que el SAE cabe holgadamente en GPUs de consumo (8-16 GB) si se carga en precisión completa o fp16.
- Para usar el SAE es necesario cargar también el modelo base Llama 3.1 8B Instruct, que en fp16 requiere aproximadamente 16 GB de VRAM; en cuantización 4 bits, alrededor de 5-6 GB.
- GPU recomendadas: cualquier GPU con al menos 24 GB (RTX 3090, RTX 4090, A10, L4) para ejecutar el modelo base en fp16 junto con el SAE; para cuantización 4 bits basta una RTX 4070 o superior.
- Cabe en GPU de consumo si se cuantiza el modelo base (por ejemplo, con llama.cpp o bitsandbytes).
- Opciones de despliegue: al ser un artefacto PyTorch, se carga con la librería `transformers` y hooks sobre la capa 16 del modelo base; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre SAE comparables en la información proporcionada. Como referencia cualitativa, la familia de SAE TopK de Anthropic y los SAE publicados por OpenAI (GPT-4) y por el proyecto Gemma Scope (Google DeepMind) son trabajos de la misma categoría, pero no se dispone de sus métricas para comparar con este artefacto.

| Modelo | Base | Capa | Licencia | Disponibilidad |
|---|---|---|---|---|
| elrashid/sae-llama-3.1-8b-instruct-topk-l16 | Llama 3.1 8B Instruct | 16 | research-use-access-agreement | Gated |
| SAE TopK de Anthropic | Modelos Claude | no disponible | no disponible | Parcialmente público |
| Gemma Scope | Gemma 2 | Múltiples | Gemma Terms | Público |
| SAE de OpenAI sobre GPT-4 | GPT-4 | no disponible | no disponible | No público |

## Limitaciones y advertencias

- Licencia `research-use-access-agreement` con acceso restringido: requiere aceptar condiciones en Hugging Face y no está pensada para uso comercial.
- Al ser un SAE, no puede usarse como modelo generativo; requiere siempre el modelo base Llama 3.1 8B Instruct, que tiene su propia licencia (Llama 3.1 Community License) con restricciones adicionales.
- No se han publicado métricas de reconstrucción, dispersión ni interpretabilidad, por lo que no es posible evaluar la calidad del SAE a partir de la información disponible.
- El número de características y el valor de k no están documentados, lo que dificulta reproducir o comparar resultados.
- Riesgo de features "muertas" o poco interpretables, común en SAE TopK entrenados con hiperparámetros no óptimos.
- No se especifica la composición exacta del dataset de entrenamiento más allá de `monology/pile-uncopyrighted`, por lo que puede haber sesgos heredados del Pile.
- El SAE solo cubre la capa 16; conclusiones sobre el comportamiento global del modelo base requieren SAE adicionales en otras capas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/sae-llama-3.1-8b-instruct-topk-l16
- DOI: 10.57967/hf/9447
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/monology/pile-uncopyrighted
