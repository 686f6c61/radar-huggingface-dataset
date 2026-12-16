# elrashid/sae-phi-4-mini-instruct-topk-l16

## Resumen

`elrashid/sae-phi-4-mini-instruct-topk-l16` es un autoencoder disperso (SAE, *sparse autoencoder*) de tipo TopK entrenado sobre las activaciones de la capa 16 del modelo `microsoft/Phi-4-mini-instruct`. Lo publica el usuario `elrashid` en Hugging Face y su propósito no es generar texto, sino servir como herramienta de interpretabilidad mecanística: descompone las activaciones internas del transformer en características dispersas y potencialmente interpretables, útiles para auditar comportamiento, detectar rasgos y estudiar seguridad de IA.

El artefacto se distribuye en formato PyTorch con un tamaño de repositorio de 1,2 GB, lo que es coherente con un SAE de diccionario amplio entrenado sobre un modelo de aproximadamente 3.800 millones de parámetros. El entrenamiento se asocia al dataset `monology/pile-uncopyrighted`. La licencia es un acuerdo de acceso para uso en investigación (*research-use-access-agreement*) y el repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia actual radica en que Phi-4-mini es un modelo pequeño y ampliamente desplegable, y disponer de un SAE sobre una capa intermedia concreta permite analizar representaciones sin necesidad de infraestructura de gran escala. No obstante, la ficha se basa únicamente en los metadatos públicos disponibles; la model card no aporta detalles de arquitectura del SAE, hiperparámetros ni métricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder (SAE) de tipo TopK, entrenado sobre activaciones de la capa 16 de `microsoft/Phi-4-mini-instruct` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (el SAE opera sobre activaciones por token del modelo base) |
| Tipos de cuantizacion | no disponible (el repositorio se publica en PyTorch; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | research-use-access-agreement (acceso restringido, gated) |
| Formato de pesos | PyTorch (librería `pytorch`; no se especifica si safetensors o pickle) |

## Arquitectura y entrenamiento

Se trata de un autoencoder disperso con activación TopK, una variante en la que se fuerza la dispersión seleccionando únicamente las k activaciones mayores por token en lugar de aplicar una penalización L1. El SAE se entrena sobre las activaciones de la capa 16 del modelo base `microsoft/Phi-4-mini-instruct`, un transformer decoder-only de la familia Phi-4-mini. El nombre del repositorio indica la capa objetivo (`l16`) y el tipo (`topk`), pero no se publican el número de características del diccionario, el valor de k, la tasa de expansión ni la función de pérdida exacta.

El dataset citado en las etiquetas es `monology/pile-uncopyrighted`, un corpus de texto en inglés sin material con derechos de autor, lo que sugiere que las activaciones se recolectaron sobre ese corpus. No se documenta el número de tokens de entrenamiento, el régimen de optimización, ni si hubo fases de ajuste adicionales. Tampoco se describe ninguna innovación técnica más allá del uso de TopK como mecanismo de dispersión.

## Capacidades

- Extracción de características dispersas a partir de las activaciones de la capa 16 de Phi-4-mini-instruct.
- Análisis de interpretabilidad: identificación de rasgos activados por tokens o conceptos concretos.
- Soporte para estudios de seguridad de IA y auditoría de representaciones internas.
- No es un modelo generativo: no produce texto, código ni respuestas.
- No dispone de tool calling, function calling ni capacidades de agente.
- No se documentan capacidades multilingües propias; dependen del modelo base y del corpus de entrenamiento.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Auditoría de representaciones internas: cargar el SAE junto con Phi-4-mini-instruct y proyectar las activaciones de la capa 16 sobre el diccionario para inspeccionar qué características se activan ante entradas concretas.
- Investigación en interpretabilidad mecanística: estudiar la estructura de características del modelo base para publicar análisis reproducibles sobre un modelo pequeño y abierto.
- Detección de rasgos asociados a contenido sensible: monitorizar características activadas por prompts concretos como señal auxiliar en pipelines de seguridad.
- Análisis de sesgos: correlacionar la activación de características con atributos demográficos o temáticos en el corpus de evaluación.
- Estudio de circuitos y atribución: usar las características del SAE como base para experimentos de atribución y análisis de circuitos en la capa 16.
- Educación y formación: material práctico para cursos de interpretabilidad que necesitan un SAE ya entrenado sobre un modelo accesible.
- Comparación entre capas o modelos: servir como referencia para comparar SAEs entrenados en otras capas o sobre otros modelos de tamaño similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de reconstrucción, dispersión, interpretabilidad automática ni comparaciones con otros SAE.

## Requisitos de hardware

- VRAM estimada para inferencia del SAE: no disponible con precisión; el repositorio ocupa 1,2 GB, por lo que el SAE cabe holgadamente en GPUs de consumo una vez cargado.
- Para ejecutar el SAE sobre activaciones reales es necesario cargar también `microsoft/Phi-4-mini-instruct`, lo que incrementa los requisitos de memoria según la precisión (aprox. 8 GB en fp16 y menos en cuantización de 4 bits).
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM para el flujo completo; para el SAE aislado basta una GPU de gama media o incluso CPU.
- Cabe en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) siempre que se ajuste la precisión del modelo base.
- Opciones de despliegue: carga directa con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Capa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/sae-phi-4-mini-instruct-topk-l16 | SAE TopK | microsoft/Phi-4-mini-instruct | 16 | research-use-access-agreement | Gated en Hugging Face |
| SAEs públicos de Gemma Scope | SAE (JumpReLU/TopK) | Gemma 2 | Múltiples capas | Términos de Gemma | Público en Hugging Face |
| SAEs de Llama Scope | SAE | Llama 3.1 8B | Múltiples capas | Licencia Llama | Público en Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos SAE en la información proporcionada. La comparativa se limita a tipo, modelo base, capa y licencia.

## Limitaciones y advertencias

- El repositorio está restringido (gated): es obligatorio aceptar el acuerdo de uso en investigación antes de la descarga.
- La licencia `research-use-access-agreement` limita el uso comercial; debe revisarse el texto completo antes de cualquier despliegue productivo.
- No se documentan hiperparámetros del SAE (tamaño del diccionario, k, tasa de expansión), lo que dificulta reproducir el entrenamiento o interpretar los resultados.
- No se publican métricas de calidad del SAE (reconstrucción, dispersión, interpretabilidad), por lo que no es posible evaluar su fidelidad.
- Las características extraídas pueden contener sesgos heredados del modelo base y del corpus `pile-uncopyrighted`.
- El SAE no genera texto; cualquier uso que requiera respuestas debe combinarse con el modelo base.
- No se especifica el formato exacto de los pesos (safetensors frente a pickle), lo que introduce un riesgo de seguridad al cargar ficheros de origen no verificado.
- No hay información sobre idiomas soportados ni sobre el comportamiento del SAE fuera del dominio de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/elrashid/sae-phi-4-mini-instruct-topk-l16
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Dataset citado: https://huggingface.co/datasets/monology/pile-uncopyrighted
- DOI asociado: https://doi.org/10.57967/hf/9448
