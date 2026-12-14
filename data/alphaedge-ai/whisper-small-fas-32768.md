# alphaedge-ai/whisper-small-fas-32768

## Resumen

`alphaedge-ai/whisper-small-fas-32768` es una variante podada (trimmed) de `openai/whisper-small`, el modelo de reconocimiento automático del habla (ASR) de OpenAI publicado en 2022. El autor, alphaedge-ai, ha aplicado la técnica de trimming descrita por Hugging Face para reducir el vocabulario del tokenizador de 51.865 a 32.768 tokens, eliminando los tokens poco relevantes para el persa (fa). El resultado es un modelo un 36,82 % más pequeño en vocabulario y un 6,07 % más pequeño en número de parámetros (227.068.416 frente a 241.734.912), con una huella de memoria menor y un rendimiento esperado similar al original en persa.

La relevancia de esta variante radica en su eficiencia: mantiene la arquitectura y los pesos de Whisper small (un transformer encoder-decoder de unos 244 M de parámetros en su versión original) pero reduce el coste de memoria y de almacenamiento del vocabulario, algo útil en despliegues con recursos limitados o en entornos de inferencia en el borde. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y está pensado exclusivamente para transcripción en persa; el propio autor advierte de que el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens de su vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion estándar de transformers) |
| Idiomas soportados | Persa (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un transformer encoder-decoder entrenado con supervisión débil a gran escala sobre 680.000 horas de audio etiquetado de forma débil (paper arXiv:2212.04356). Whisper procesa audio muestreado a 16 kHz en ventanas de 30 segundos y genera texto mediante decodificación autorregresiva. No se ha realizado un reentrenamiento completo: la modificación consiste en el trimming del vocabulario, que reduce el tamaño de la matriz de embeddings y de la capa de salida del decodificador.

El proceso de trimming se llevó a cabo con 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, seleccionando los tokens más frecuentes en persa hasta alcanzar los 32.768 tokens. El modelo resultante conserva los pesos del original para los tokens que permanecen y elimina las filas y columnas correspondientes a los tokens descartados, lo que explica la reducción del 6,07 % en parámetros. No se dispone de información sobre fases adicionales de ajuste fino, RLHF o DPO en la documentación proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en persa: transcripción de audio a texto.
- Traducción de audio a texto (task `translate` de Whisper) si se invoca explícitamente, aunque el modelo está optimizado para transcripción en persa.
- Detección de idioma integrada en la arquitectura Whisper (aunque el vocabulario reducido puede afectar a la fiabilidad en idiomas distintos del persa).
- Procesamiento de audio de hasta 30 segundos por ventana, con posibilidad de segmentación para audios más largos mediante la pipeline de transformers.
- Integración con la pipeline `automatic-speech-recognition` de Hugging Face transformers.
- No dispone de soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y entrevistas en persa: el modelo puede procesar audio de hasta 30 segundos por segmento y concatenar resultados para grabaciones largas, con una huella de memoria reducida que facilita el despliegue en servidores modestos.
- Subtitulado automático de vídeo en persa: integrado en un pipeline de ASR con segmentación temporal, permite generar subtítulos para contenido audiovisual en persa con un coste de almacenamiento menor que el modelo original.
- Atención al cliente en persa: transcripción de llamadas o mensajes de voz para su posterior análisis o enrutamiento, aprovechando la reducción de memoria para ejecutar múltiples instancias en paralelo.
- Archivado y búsqueda de audio histórico: conversión de grabaciones en persa a texto indexable, con un modelo de 0,5 GB de repositorio que cabe en entornos con almacenamiento limitado.
- Investigación lingüística en persa: análisis de corpus orales, estudios de fonética o sociolingüística que requieren transcripción masiva con un modelo ligero y de licencia permisiva.
- Despliegue en el borde (edge): al ser un 6,07 % más pequeño que whisper-small, es adecuado para dispositivos con memoria restringida donde se necesite transcripción en persa sin conexión a la nube.
- Evaluación comparativa de técnicas de trimming: sirve como caso de estudio reproducible para medir el impacto de la reducción de vocabulario en el rendimiento ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en precisión fp32 para los 227 M de parámetros, más memoria para activaciones y el procesador de audio; en fp16 o int8 se reduce a unos 250-500 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funcionan A100, H100, RTX 4090, RTX 3090, RTX 3060 y GPUs integradas modernas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más de VRAM; también puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: pipeline de transformers, vLLM (con soporte ASR), TGI, llama.cpp (si se convierte a GGUF, aunque no está documentado), Ollama (no documentado), ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-fas-32768 | 227.068.416 | Ventana de audio de 30 s | Persa (fa) | Apache 2.0 | Hugging Face |
| openai/whisper-small | 241.734.912 | Ventana de audio de 30 s | Multilingüe (99 idiomas) | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74 M | Ventana de audio de 30 s | Multilingüe | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 769 M | Ventana de audio de 30 s | Multilingüe | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Whisper, ya que no se dispone de información sobre otras variantes trimmed para persa. Frente a `whisper-small`, esta versión reduce parámetros y vocabulario a cambio de perder cobertura multilingüe. Frente a `whisper-base` es más precisa pero también más grande; frente a `whisper-medium` es mucho más ligera pero con menor capacidad.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del persa: el autor advierte explícitamente de que los tokens eliminados del vocabulario pueden afectar a la transcripción en otras lenguas.
- Riesgo de alucinación: como todos los modelos Whisper, puede generar texto inventado en segmentos de silencio o audio ruidoso.
- Sesgos: hereda los sesgos del corpus de entrenamiento de Whisper (mayoritariamente inglés y con desequilibrios por idioma y acento).
- Limitación de contexto: ventana de audio de 30 segundos por segmento; audios más largos requieren segmentación externa.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Whisper también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El modelo tiene 42 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada; no se han publicado evaluaciones independientes de su calidad en persa.
- No se dispone de información sobre cuantizaciones probadas ni sobre latencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-fas-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introducción al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
