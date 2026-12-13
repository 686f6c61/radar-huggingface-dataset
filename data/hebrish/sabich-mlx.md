# Hebrish/Sabich-MLX

## Resumen

Sabich-MLX es la conversión al framework MLX de Apple del modelo Sabich, un sistema de reconocimiento automático del habla (ASR) especializado en code-switching hebreo-inglés. Lo desarrolla el usuario Hebrish y se distribuye con licencia CC BY-NC 4.0, lo que restringe su uso a fines no comerciales. El modelo resuelve un problema concreto y poco cubierto: la transcripción de audio donde los hablantes alternan entre hebreo e inglés dentro de la misma conversación, un fenómeno muy habitual en entornos tecnológicos y académicos israelíes.

La arquitectura se basa en Parakeet, la familia de modelos ASR de NVIDIA, y cuenta con aproximadamente 618 millones de parámetros en formato safetensors. Al estar empaquetado para MLX, está pensado para ejecutarse de forma nativa en hardware Apple Silicon (chips M1, M2, M3, M4 y posteriores), aprovechando la memoria unificada y los aceleradores neuronales de estos equipos.

Su relevancia actual es doble: por un lado, cubre un nicho lingüístico escasamente atendido por los modelos ASR multilingües generalistas; por otro, demuestra el ecosistema creciente de conversiones MLX que permiten desplegar modelos de audio en portátiles y equipos de sobremesa de Apple sin depender de GPUs dedicadas. El acceso está restringido y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet (ASR, familia NVIDIA) |
| Parametros totales | 617.869.958 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; el repo base figura como quantized) |
| Idiomas soportados | ingles (en), hebreo (he) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo deriva de Hebrish/Sabich, que a su vez se apoya en la arquitectura Parakeet de NVIDIA para reconocimiento automático del habla. Parakeet es una familia de modelos ASR de tipo encoder-decoder basados en transformer, diseñados para transcripción de audio con buen rendimiento en tiempo real. La conversión a MLX adapta los pesos al formato y las operaciones del framework de Apple, de modo que la inferencia se ejecuta de forma optimizada en chips de la serie M.

No se dispone de información pública en la documentación proporcionada sobre el número de horas de audio empleadas en el entrenamiento, la composición exacta del dataset, el uso de técnicas de aumento de datos o la aplicación de ajuste fino supervisado adicional. Tampoco se detalla si hubo entrenamiento específico para code-switching o si esta capacidad emerge del modelo base. El dato disponible indica que el modelo original Sabich fue cuantizado antes de la conversión a MLX, pero no se especifica el esquema de cuantización aplicado.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en hebreo, inglés y combinaciones de ambos.
- Manejo de code-switching intra-frase e inter-frase, es decir, cambios de idioma dentro de una misma intervención o entre turnos.
- Transcripción de audio en formato estándar para pipelines de ASR (pipeline `automatic-speech-recognition`).
- Ejecución nativa en Apple Silicon mediante MLX, con acceso a memoria unificada.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido; se trata de un modelo puramente ASR.
- Cobertura multilingüe limitada a los dos idiomas indicados (en, he).

## Casos de uso

- Transcripción de reuniones técnicas en empresas israelíes: el modelo puede procesar audio donde los participantes alternan hebreo e inglés, algo frecuente en equipos de ingeniería, y generar una transcripción unificada sin necesidad de segmentar por idioma.
- Subtitulado de contenido audiovisual bilingüe: útil para podcasts, webinars y vídeos formativos donde el ponente mezcla terminología inglesa con hebreo, con despliegue local en un Mac.
- Investigación lingüística sobre code-switching: permite generar corpus transcritos de conversaciones hebreo-inglés para estudios sociolingüísticos, con la ventaja de que el procesamiento ocurre en local y preserva la privacidad de los informantes.
- Atención al cliente en mercados bilingües: transcripción de llamadas de soporte donde el cliente alterna idiomas, para su posterior análisis de calidad o generación de resúmenes.
- Herramientas de accesibilidad: subtitulado en tiempo real de conversaciones presenciales o videollamadas en entornos Apple, aprovechando la ejecución nativa en MLX.
- Documentación clínica o legal en contextos bilingües: transcripción de entrevistas donde el profesional y el paciente o cliente cambian de idioma, siempre que el uso sea no comercial por la licencia.
- Prototipado rápido en macOS: desarrolladores que quieran integrar ASR hebreo-inglés en una app de escritorio Apple sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo tiene 617,9 millones de parámetros; en precisión de 16 bits los pesos ocupan aproximadamente 1,2 GB, y el repositorio completo pesa 4,9 GB (incluye posiblemente pesos en varias precisiones y metadatos).
- Diseñado para MLX, por lo que el hardware objetivo son chips Apple Silicon: M1, M2, M3, M4 y sus variantes Pro, Max y Ultra.
- Cabe holgadamente en cualquier Mac con 8 GB de memoria unificada o más; no requiere GPU dedicada.
- Despliegue mediante la librería `mlx` de Apple y el pipeline de Hugging Face con backend MLX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo ASR.
- No se dispone de datos publicados de latencia ni throughput (RTF, tokens por segundo) en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sabich-MLX (este modelo) | 617,9 M | en, he | no disponible | CC BY-NC 4.0 | Gated en Hugging Face |
| Whisper large-v3 (OpenAI) | ~1.550 M | multilingüe (incluye he, en) | 30 s de audio por ventana | MIT | Abierto |
| Parakeet TDT 0.6B (NVIDIA) | ~600 M | en (principalmente) | no disponible | CC BY 4.0 en variantes publicadas | Abierto |
| SeamlessM4T v2 (Meta) | ~2.300 M | multilingüe | no disponible | CC BY-NC 4.0 | Abierto |

La comparación con Whisper large-v3 es la más directa en cuanto a cobertura de hebreo e inglés, aunque Whisper no está específicamente optimizado para code-switching y requiere más memoria. Parakeet comparte arquitectura y tamaño, pero su cobertura lingüística se centra en inglés. SeamlessM4T ofrece cobertura multilingüe amplia con la misma restricción no comercial. Los datos de rendimiento comparativo no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial; cualquier producto o servicio de pago que lo integre infringe los términos.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Solo cubre hebreo e inglés; no es un modelo multilingüe generalista.
- Al ser un modelo ASR, puede cometer errores en audio con ruido, acentos marcados, solapamiento de hablantes o vocabulario técnico poco frecuente.
- No se documentan evaluaciones de sesgo; cabe esperar sesgos derivados de los datos de entrenamiento del modelo base, cuyo origen no se detalla.
- La conversión a MLX limita el despliegue efectivo a hardware Apple; no se garantiza compatibilidad con CUDA u otras plataformas.
- No hay información pública sobre la calidad de la cuantización aplicada ni sobre posibles degradaciones respecto al modelo original Sabich.
- El modelo es reciente y con cero descargas registradas, por lo que carece de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hebrish/Sabich-MLX
- Modelo base: https://huggingface.co/Hebrish/Sabich
- Framework MLX: https://github.com/ml-explore/mlx
- Documentación de MLX: https://ml-explore.github.io/mlx/
