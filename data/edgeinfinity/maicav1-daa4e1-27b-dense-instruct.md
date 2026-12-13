# edgeinfinity/MAICAv1-DAA4E1-27B-Dense-Instruct

## Resumen

MAICAv1-DAA4E1-27B-Dense-Instruct es un modelo de lenguaje multimodal de 27.781 millones de parámetros, resultado de un fine-tuning del modelo base Qwen/Qwen3.8-27B. Lo desarrolla el usuario edgeinfinity dentro del proyecto MAICA, una iniciativa centrada en la creación de modelos de personaje conversacional. El modelo hereda la arquitectura Qwen3.5 (tipo `qwen3_5` en la configuración) y se distribuye como una release completa en BF16 que fusiona el modelo base denso con los adaptadores obtenidos tras un proceso de SFT (paso 2900) y DPO (paso 40).

El modelo está orientado a tareas de conversación con imagen y texto (`image-text-to-text`), lo que lo sitúa en la categoría de modelos multimodales capaces de procesar entradas visuales junto con instrucciones en lenguaje natural. Su relevancia radica en que combina un backbone denso de gran tamaño con un ajuste fino específico para personaje conversacional, incluyendo pesos de visión, una capa MTP (multi-token prediction), procesador, tokenizador y plantilla de chat.

La licencia es propia (`maica-tos`), sujeta a los términos de servicio del proyecto MAICA y a la licencia original de Qwen, lo que condiciona su uso comercial. El repositorio ocupa 55,6 GB y no registra descargas ni likes en el momento de la consulta, lo que indica una publicación muy reciente (13 de diciembre de 2026).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (tipo `qwen3_5`, arquitectura Qwen3.5) con pesos de visión y una capa MTP |
| Parámetros totales | 27.781.427.952 (27,78 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (release oficial en BF16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | `maica-tos` (términos de servicio de MAICA) más licencia original de Qwen |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso con arquitectura Qwen3.5, y se ha ajustado mediante un pipeline en dos fases: un SFT que alcanzó el paso 2900 y un DPO posterior en el paso 40. La release fusiona los adaptadores resultantes con el modelo base en precisión BF16, e incluye además los pesos de visión, una capa MTP (multi-token prediction, técnica de decodificación especulativa que predice varios tokens por paso), el procesador multimodal, el tokenizador y la plantilla de chat.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de alineación más allá de la existencia de las fases SFT y DPO. La model card indica que, para la configuración de chat de texto empleada en su evaluación, debe pasarse `enable_thinking=False` a `apply_chat_template`, lo que sugiere que el modelo base incorpora un modo de razonamiento (etiquetas think) que el ajuste de personaje desactiva por defecto.

## Capacidades

- Generación de texto conversacional multi-turno orientada a personaje.
- Procesamiento de imagen y texto (`image-text-to-text`): acepta entradas visuales junto con instrucciones.
- Razonamiento y matemáticas heredados del modelo base Qwen3.8-27B (no verificados en esta release).
- Generación de código como capacidad del backbone (no documentada específicamente para este fine-tuning).
- Modo de razonamiento (etiquetas think) disponible en el modelo base, desactivable mediante `enable_thinking=False`.
- Decodificación especulativa mediante la capa MTP incluida en la release.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas (idiomas no disponibles).

## Casos de uso

- Personajes conversacionales interactivos: el ajuste SFT+DPO sobre un backbone de 27B permite mantener diálogos coherentes y consistentes en personalidad a lo largo de múltiples turnos, aprovechando la plantilla de chat incluida.
- Asistentes con entrada visual: al incluir pesos de visión, puede describir imágenes, responder preguntas sobre capturas o material gráfico en flujos de atención al usuario.
- Moderación y generación de contenido narrativo: el ajuste orientado a personaje lo hace adecuado para generar diálogos y guiones con voz consistente en videojuegos o ficción interactiva.
- Prototipado de agentes conversacionales con imagen: la release completa (procesador, tokenizador, plantilla) permite desplegar un endpoint multimodal sin necesidad de fusionar adaptadores manualmente.
- Investigación en alineación de personajes: la combinación de SFT y DPO en un backbone denso de 27B sirve como caso de estudio para evaluar cómo el ajuste fino altera el comportamiento del modelo base en tareas de razonamiento.
- Evaluación comparativa de fine-tunes: al ser una release BF16 completa, permite medir la degradación o preservación de capacidades del modelo base (razonamiento, código) tras el ajuste de personaje.
- Despliegue de decodificación especulativa: la capa MTP incluida permite experimentar con aceleración de inferencia en entornos que soporten esta técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se requieren GPUs de 80 GB (A100, H100) para una sola instancia sin cuantizar.
- Cuantización a 8 bits: alrededor de 28 GB de pesos, viable en una RTX 4090 (24 GB) solo con cuantizaciones más agresivas o partición de capas.
- Cuantización a 4 bits: aproximadamente 14-16 GB de pesos, lo que permitiría su ejecución en GPUs consumer de 24 GB (RTX 3090/4090) con margen para contexto.
- No se documentan versiones GGUF oficiales; para llama.cpp u Ollama sería necesario convertir los pesos safetensors.
- Opciones de despliegue: `transformers` (librería declarada), con compatibilidad de endpoints según los tags; vLLM y TGI no están confirmados para esta arquitectura concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAICAv1-DAA4E1-27B-Dense-Instruct | 27,78B (denso) | No disponible | Imagen + texto | `maica-tos` + Qwen | Hugging Face (0 descargas) |
| Qwen/Qwen3.8-27B (base) | 27B (denso) | No disponible | Texto (base del fine-tuning) | Licencia Qwen | Hugging Face |
| Alternativas de 27B denso multimodal | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente sobre modelos comparables de la misma categoría (27B denso multimodal con ajuste de personaje) para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia restrictiva: `maica-tos` remite a los términos de servicio de MAICA, que pueden limitar el uso comercial; además se aplica la licencia original de Qwen. Es imprescindible revisar ambos documentos antes de un despliegue en producción.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del idioma o idiomas empleados en el ajuste.
- Longitud de contexto no especificada: no hay datos sobre la ventana efectiva tras el fine-tuning, lo que impide planificar cargas con contexto largo.
- Riesgo de alucinación inherente a los modelos de 27B, potencialmente acentuado por el ajuste de personaje, que puede priorizar la coherencia narrativa sobre la veracidad factual.
- Sesgos no evaluados: no se han publicado análisis de sesgo ni evaluaciones de seguridad para esta release.
- Sin benchmarks publicados: no hay evidencia cuantitativa de que el fine-tuning preserve las capacidades de razonamiento, código o matemáticas del modelo base.
- Modo de razonamiento desactivado por defecto en la configuración de chat recomendada (`enable_thinking=False`), lo que puede reducir el rendimiento en tareas que requieran cadena de pensamiento.
- Modelo con 0 descargas y 0 likes: sin validación comunitaria ni informes de uso en producción.
- El tamaño en BF16 (55,6 GB) exige hardware de gama alta o cuantización, y no se ofrecen versiones cuantizadas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edgeinfinity/MAICAv1-DAA4E1-27B-Dense-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Proyecto MAICA: https://maica.monika.love
- Términos de servicio MAICA: https://maica.monika.love/tos
