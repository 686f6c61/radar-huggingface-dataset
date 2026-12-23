# kkt94/Llama-V-JEPA-LM-Llama3.2-3B

## Resumen

Llama-V-JEPA-LM-Llama3.2-3B es un modelo multimodal de video y lenguaje desarrollado por el autor kkt94, que combina un codificador de video congelado basado en V-JEPA 2.1 (ViT-g), concebido como modelo del mundo, con el modelo de lenguaje Llama-3.2-3B-Instruct de Meta. La conexión entre ambos se realiza mediante un puente espectral que transforma cada clip de 32 fotogramas en 1.024 tokens visuales, lo que permite alimentar el modelo de lenguaje con representaciones dinámicas del video sin necesidad de entrenar el codificador visual.

El modelo se entrena con supervisión contrafactual: se generan variantes de videos públicos mediante transformaciones de píxeles con respuestas equilibradas y fijadas por construcción, de modo que el modelo de lenguaje aprende a interpretar la dinámica de la escena (dirección, velocidad, orden, estado) que el codificador del modelo del mundo captura. El entrenamiento emplea 4,53 millones de muestras públicas y el modelo alcanza una media de 68,97 en 12 puntuaciones sobre 11 benchmarks de video, superando a los modelos abiertos de su clase de tamaño (el mejor modelo abierto de la clase 4B, Molmo2-4B, obtiene 61,08).

Con 4.248.521.728 parámetros totales y un repositorio de 8,5 GB, el modelo está orientado a tareas de respuesta a preguntas sobre video (video-text-to-text) y se distribuye bajo la licencia Llama 3.2, con soporte únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje Llama-3.2-3B-Instruct combinado con codificador de video V-JEPA 2.1 (ViT-g) congelado mediante puente espectral |
| Parametros totales | 4.248.521.728 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | Safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida de video y lenguaje. Por un lado, un codificador de video V-JEPA 2.1 (ViT-g) congelado actúa como modelo del mundo y extrae representaciones de cada clip de 32 fotogramas. Por otro, el modelo de lenguaje Llama-3.2-3B-Instruct procesa el texto y las representaciones visuales. Un puente espectral proyecta la salida del codificador de video a 1.024 tokens visuales que se integran en la secuencia de entrada del modelo de lenguaje.

El entrenamiento se basa en supervisión contrafactual: a partir de videos públicos se aplican transformaciones de píxeles que generan variantes con respuestas equilibradas y fijadas por construcción, de forma que la única diferencia entre variantes es cómo cambia la escena. Así, el modelo de lenguaje aprende a leer la dinámica (dirección, velocidad, orden, estado) que el codificador del modelo del mundo ya codifica. El conjunto de entrenamiento consta de 4,53 millones de muestras públicas. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni sobre el uso de RLHF o DPO.

## Capacidades

- Respuesta a preguntas sobre video (video question answering) y generación de texto condicionada por video (video-text-to-text).
- Razonamiento sobre dinámica de escenas: dirección, velocidad, orden temporal y cambios de estado.
- Comprensión de relaciones temporales y de movimiento en clips de 32 fotogramas.
- Capacidades multilingües: solo inglés.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: representación visual mediante modelo del mundo V-JEPA 2.1; no se mencionan modos de pensamiento (etiquetas think), visión de imagen fija ni audio.

## Casos de uso

- Análisis de vigilancia y seguridad: el modelo puede responder preguntas sobre dirección, velocidad y orden de eventos en clips de 32 fotogramas, aprovechando su entrenamiento en dinámica de escenas para detectar cambios de estado relevantes.
- Indexación y búsqueda semántica de archivos de video: al convertir cada clip en 1.024 tokens visuales, permite generar descripciones y etiquetas temporales que alimentan un índice de búsqueda sobre grandes volúmenes de grabaciones.
- Control de calidad en líneas de producción: el modelo puede evaluar secuencias de video de procesos industriales y responder si una acción ocurrió en el orden o la dirección esperados, gracias a su sensibilidad al movimiento y al orden temporal.
- Asistencia en deportes y análisis de movimiento: responde preguntas sobre trayectorias, velocidad y secuencias de acciones en clips cortos, útil para revisión táctica o análisis de técnica.
- Evaluación de interfaces y pruebas de usuario: analiza grabaciones de sesiones para responder preguntas sobre interacciones, orden de clics y cambios de estado en la pantalla.
- Moderación de contenido en video: clasifica y responde preguntas sobre clips para detectar secuencias inapropiadas o eventos concretos, con la ventaja de un modelo de 4,25B parámetros desplegable en hardware moderado.
- Investigación en modelos del mundo: sirve como base para experimentos que estudian cómo un codificador de video congelado tipo V-JEPA transfiere conocimiento dinámico a un modelo de lenguaje mediante supervisión contrafactual.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| MVBench | accuracy | 70,7 |
| PerceptionTest | accuracy | 74,3 |
| TVBench | accuracy | 70,3 |
| TempCompass | accuracy | 76,5 |
| TOMATO | accuracy | 55,9 |
| MotionBench | accuracy | 54,2 |
| NExT-QA | accuracy | 77,0 |
| MVP | pair accuracy | 56,3 |
| TemporalBench (binary) | accuracy | 67,3 |
| SSv2 (multiple choice) | accuracy | 91,3 |
| Vinoground text | text pair accuracy | 71,0 |
| Vinoground video | video pair accuracy | 62,8 |

Media declarada por el autor: 68,97 en 12 puntuaciones sobre 11 benchmarks de video. El autor indica que supera a todos los modelos abiertos de su clase de tamaño, con Molmo2-4B como mejor modelo abierto de la clase 4B (61,08). No se han publicado en la información disponible resultados de benchmarks de texto como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,25B parámetros en precisión completa (fp16/bf16) se estima en torno a 8,5-9 GB solo para pesos, a lo que hay que sumar la memoria del codificador de video y de los 1.024 tokens visuales por clip.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría esperar viabilidad en GPU de gama alta de consumo con cuantización, aunque el autor no lo confirma.
- Cabe en GPU de consumo: no confirmado; el tamaño del repositorio (8,5 GB) sugiere que en fp16 podría requerir más de 8 GB de VRAM.
- Opciones de despliegue: transformers con FlashAttention 2 para inferencia por lotes; servicio con vLLM, SGLang y TokenSpeed según el repositorio del autor; demos en Hugging Face Spaces con ZeroGPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 12 puntuaciones) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-V-JEPA-LM-Llama3.2-3B | 4,25B | No disponible | 68,97 | Llama 3.2 Community License | Hugging Face |
| Molmo2-4B | No disponible | No disponible | 61,08 | No disponible | No disponible |
| Llama-V-JEPA-LM-Llama3.1-8B | No disponible | No disponible | No disponible | No disponible | Hugging Face Spaces (demo) |
| Llama-V-JEPA-LM-Qwen3-4B | No disponible | No disponible | No disponible | No disponible | Hugging Face Spaces (demo) |

El autor menciona que la familia Llama-V-JEPA-LM incluye siete modelos, entre ellos variantes sobre Llama-3.1-8B, Qwen3-4B y Qwen3-30B-A3B, pero no se proporcionan sus especificaciones ni resultados comparativos en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con videos públicos, es probable que herede sesgos de esos datos, pero el autor no lo documenta.
- Riesgo de alucinación: no evaluado en la información disponible; como modelo de lenguaje, puede generar respuestas plausibles pero incorrectas sobre el contenido del video.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada; cada clip se procesa en ventanas de 32 fotogramas, lo que limita el análisis de videos largos a clips discretos.
- Restricciones de licencia: sujeta a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy de Meta; el uso comercial debe cumplir ambas.
- Caveats para producción: requiere `custom_code` y `trust_remote_code` en transformers; los resultados de benchmarks son declarados por el autor y no están verificados; el modelo se basa en Llama-3.2-3B-Instruct y hereda sus limitaciones; la cuantización no está documentada, lo que complica el despliegue en hardware limitado.

## Enlaces

- Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.2-3B
- Paper: https://arxiv.org/abs/2611.17831
- Codigo y reporte tecnico: https://github.com/kkt94/Llama-V-JEPA-LM
- Demo Llama-V-JEPA-LM-Llama3.1-8B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Demo Llama-V-JEPA-LM-Qwen3-4B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-4b
- Demo Llama-V-JEPA-LM-Qwen3-30B-A3B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-30b-a3b
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Politica de uso aceptable Llama 3.2: https://www.llama.com/llama3_2/use-policy/
