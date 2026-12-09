# mlx-community/Nanbeige4.3-3B-oQ8e

## Resumen

Nanbeige4.3-3B-oQ8e es un checkpoint cuantizado en formato MLX del modelo Nanbeige4.3-3B, desarrollado por el colectivo mlx-community a partir del modelo base original de Nanbeige. Se trata de una conversión de precisión reducida pensada para ejecución eficiente en hardware Apple Silicon mediante el framework MLX, no de un modelo nuevo entrenado desde cero. El checkpoint parte del peso en BF16 del modelo original y aplica la técnica de cuantización oQe del proyecto oMLX, que combina calibración con una matriz de importancia y refinamiento del redondeo.

El modelo base es un transformer de tipo decoder-only orientado a generación de texto y conversación, con soporte declarado para inglés y chino. El checkpoint cuantizado conserva 4.170 millones de parámetros lógicos en 8 bits efectivos, lo que da un peso total de aproximadamente 4,43 GB, un tamaño que lo sitúa en el rango de ejecución en equipos de sobremesa y portátiles con memoria unificada.

Su relevancia radica en el ecosistema MLX: permite desplegar un modelo conversacional de tamaño medio en Macs con chip de la serie M sin necesidad de GPUs dedicadas, manteniendo una fidelidad alta respecto al original gracias a una cuantización de 8 bits con grupo de 64. La licencia Apache 2.0 facilita su uso comercial, aunque la información publicada por el autor es escasa en cuanto a detalles de entrenamiento y benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles no disponibles) |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín con grupo de 64 (oQ8e); 8,500 bits efectivos por peso; escalas y sesgos en BF16 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4,43 GB / 4,13 GiB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Nanbeige4.3-3B más allá de su naturaleza de transformer decoder-only para generación de texto y conversación. No se publican datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se especifican innovaciones técnicas particulares del modelo original.

Lo que sí está documentado es el proceso de cuantización del checkpoint. Se realizó directamente desde el peso BF16 del modelo fuente mediante oMLX oQe, con dos pasadas por los bloques transformer compartidos incluidas en la calibración. La matriz de importancia se construyó con 1.024 secuencias y el refinamiento del redondeo empleó 240 secuencias, todas de 512 tokens. El resultado son 4.170 millones de parámetros lógicos almacenados en 8 bits afín con grupo de 64, más 138.240 parámetros en BF16 (escalas, sesgos y pesos no cuantizados), alcanzando 8,500 bits efectivos por peso.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Formato de prompt conversacional, según la etiqueta `conversational` del repositorio.
- Ejecución nativa en MLX sobre Apple Silicon, con pesos ya cuantizados listos para cargar.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- No se documenta soporte de function calling ni de agentes multi-paso.

## Casos de uso

- Asistente conversacional local en Mac: el checkpoint MLX permite cargar el modelo en memoria unificada de un equipo Apple Silicon y mantener conversaciones multi-turno sin conexión a servicios externos, aprovechando la cuantización de 8 bits para reducir el consumo de memoria.
- Prototipado rápido en investigación: al estar en formato MLX y con licencia Apache 2.0, sirve para experimentar con pipelines de generación de texto en entornos de desarrollo sobre macOS sin necesidad de GPUs dedicadas.
- Traducción y generación bilingüe inglés-chino: el modelo declara soporte para ambos idiomas, lo que permite tareas de redacción y adaptación entre estas lenguas en aplicaciones de escritorio.
- Generación de texto en herramientas de productividad para macOS: integrable en apps nativas que usen MLX como backend para resúmenes, borradores y respuestas asistidas.
- Evaluación comparativa de cuantizaciones: al ser un checkpoint oQ8e, resulta útil para medir la degradación de calidad frente al BF16 original en tareas de generación y conversación.
- Despliegue de bajo consumo en portátiles: con 4,43 GB de pesos, encaja en equipos con 16 GB de memoria unificada, permitiendo inferencia local en movilidad.
- Base para ajuste fino ligero o experimentación con adaptadores sobre el modelo cuantizado, dentro de los límites que impone la cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 4,43 GB solo para los pesos; con overhead de ejecución MLX, se recomienda al menos 8 GB de memoria unificada, y 16 GB para contexto amplio y conversaciones largas.
- Hardware recomendado: equipos Apple Silicon (series M1, M2, M3, M4) con memoria unificada; el framework MLX no está pensado para GPUs NVIDIA.
- GPU consumer: no aplica en el sentido habitual; el equivalente es la memoria unificada del chip Apple. No es ejecutable de forma nativa en RTX 4090 ni A100 sin reconvertir el formato.
- Opciones de despliegue: MLX (librería `mlx`), con utilidades del ecosistema mlx-community; para otros backends sería necesario reconvertir desde el modelo base BF16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-oQ8e (este) | 4,17B | no disponible | Apache 2.0 | MLX safetensors 8-bit | Hugging Face (mlx-community) |
| Nanbeige4.3-3B (base) | 4,17B | no disponible | Apache 2.0 | safetensors BF16 | Hugging Face (Nanbeige) |
| Alternativas de ~3-4B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otros modelos en la información proporcionada; la comparación se limita al modelo base del que deriva.

## Limitaciones y advertencias

- La información publicada sobre el modelo base es mínima: no hay datos de contexto, dataset de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Solo se declaran inglés y chino; el rendimiento en castellano no está verificado y probablemente sea limitado.
- Riesgo de alucinación inherente a los modelos generativos de este tamaño; no se documentan mitigaciones específicas.
- La cuantización a 8 bits puede introducir una degradación leve respecto al BF16 original, especialmente en tareas sensibles a la precisión numérica.
- El checkpoint está atado al ecosistema MLX; no es directamente utilizable en vLLM, llama.cpp, Ollama o TGI sin reconversión.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales antes de un uso comercial.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; se recomienda auditoría propia antes de producción.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/mlx-community/Nanbeige4.3-3B-oQ8e
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Documentación de oQ/oQe (oMLX): https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
