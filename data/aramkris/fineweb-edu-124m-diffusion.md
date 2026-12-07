# aramkris/fineweb-edu-124m-diffusion

## Resumen

FineWeb-Edu 124M masked diffusion (F6) es un modelo de lenguaje de 124 millones de parámetros entrenado desde cero con un objetivo de difusión enmascarada (masked diffusion), desarrollado por el usuario aramkris y publicado en Hugging Face. A diferencia de los modelos autorregresivos convencionales, este modelo genera texto mediante un proceso de eliminación de ruido: el texto de continuación se inicializa completamente enmascarado y, en cada paso, un transformer bidireccional predice todas las posiciones enmascaradas, revelando primero aquellas en las que tiene mayor confianza.

El modelo comparte diseño, datos y tokenizador con su contrapartida autorregresiva FineWeb-Edu 124M base, de modo que la única diferencia entre ambos es la función objetivo de entrenamiento. La arquitectura consta de 12 capas de 768 dimensiones, con RoPE, SwiGLU, ausencia de sesgos, QK-norm, contexto de 512 tokens y 64 niveles de ruido, entrenado sobre Mini FineWeb-Edu completo y subconjuntos de Cosmopedia.

Se trata de un modelo de investigación, no de un modelo listo para producción: el propio autor lo describe como fluido pero con conexiones de texto laxas, pocos hechos y un coste de 64 pasadas para generar 64 tokens. Su interés radica en servir como banco de pruebas controlado para comparar objetivos de entrenamiento (autorregresivo frente a difusión) sobre datos y arquitectura idénticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional con difusión enmascarada (masked diffusion), 12 capas × 768, RoPE, SwiGLU, sin sesgos, QK-norm |
| Parámetros totales | 124M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`), más `config.json`, `metrics.json`, `loss.png` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo es un transformer de 12 capas y 768 dimensiones ocultas con atención bidireccional, RoPE, activación SwiGLU, sin términos de sesgo y con QK-norm. Emplea un objetivo de difusión enmascarada con 64 niveles de ruido: durante el entrenamiento se enmascaran posiciones según un nivel de ruido y el modelo aprende a predecir las posiciones enmascaradas leyendo el contexto en ambas direcciones. La generación consiste en un proceso iterativo de desenmascaramiento en el que se revelan primero las posiciones de mayor confianza.

El entrenamiento se realizó desde cero sobre Mini FineWeb-Edu (completo) más subconjuntos de Cosmopedia, hasta 2.5B tokens (152.600 actualizaciones, las mismas que el modelo autorregresivo base). Los pesos subidos corresponden al mejor checkpoint según la cota de verosimilitud, en la actualización 120.000; la cota empeoró hasta aproximadamente 3.9 en las últimas 30.000 actualizaciones. No se menciona en la información disponible el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto en inglés mediante desenmascaramiento iterativo (denoising), no mediante decodificación token a token.
- Razonamiento básico y respuesta a preguntas de sentido común, evaluado en HellaSwag, LAMBADA, ARC-Easy, PIQA y Winogrande.
- Puntuación de verosimilitud de secuencias mediante la cota de verosimilitud (likelihood bound), útil para evaluación y ranking.
- Modelado bidireccional del contexto, lo que permite condicionar cada token tanto por el prefijo como por el sufijo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües más allá del inglés.
- No se documentan modos especiales como thinking, visión o audio.

## Casos de uso

- Investigación comparativa de objetivos de entrenamiento: al compartir arquitectura, datos y tokenizador con el modelo autorregresivo base, permite aislar el efecto del objetivo (difusión frente a autorregresivo) en benchmarks y cotas de verosimilitud.
- Estudio de generación no autorregresiva: sirve para analizar el comportamiento de la decodificación por desenmascaramiento iterativo, incluida la evolución de la confianza por posición y el efecto del número de pasos.
- Evaluación de modelos pequeños en entornos con recursos limitados: con 124M parámetros y pesos en un único `model.pt` de aproximadamente 0.5 GB, se puede cargar en CPU para experimentos de laboratorio.
- Reproducción de resultados: el repositorio incluye `metrics.json` con historial de pérdida, velocidad y muestras, lo que facilita replicar curvas de entrenamiento y comparar checkpoints.
- Docencia y formación: ilustra de forma concreta la diferencia entre modelado autorregresivo y difusión enmascarada sobre un corpus educativo conocido (FineWeb-Edu, Cosmopedia).
- Puntuación de verosimilitud de textos: la cota de verosimilitud puede emplearse como señal de puntuación en tareas de filtrado o selección de datos, con las cautelas propias de un modelo de este tamaño.
- Base para experimentos de ajuste fino: al ser un modelo pequeño con licencia MIT, puede servir como punto de partida para probar variantes del objetivo de difusión o del esquema de ruido.

## Benchmarks y rendimiento

| Modelo | Cota de verosimilitud (nats/token) | HellaSwag | LAMBADA | ARC-Easy | PIQA | Winogrande | Media |
|---|---|---|---|---|---|---|---|
| Este modelo, 2.5B tokens (subido) | 3.830 | 28.0 | 14.4 | 30.1 | 55.4 | 49.1 | 35.4 |
| Este modelo tras 1B tokens | 3.923 | 27.6 | 11.8 | 30.7 | 54.2 | 49.6 | 34.8 |
| Base autorregresivo, 2.5B tokens (mismos datos) | 2.963 (pérdida) | 32.3 | 20.3 | 46.8 | 62.4 | 49.9 | 42.3 |

En ventanas retenidas de FineWeb-Edu, la cota de verosimilitud del modelo es 4.148 frente a una pérdida de 3.296 del base autorregresivo. La evaluación de benchmarks puntúa cada respuesta por su cota de verosimilitud con 8 enmascarados por respuesta. La cota de verosimilitud es una cota superior de la pérdida por token.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 124M parámetros, los pesos en fp32 ocupan aproximadamente 0.5 GB, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; el ejemplo de la model card ejecuta la carga en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de consumo (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: el repositorio oficial `tinystories-ARM-model` con sus módulos `diffusion_models.model.load` y `diffusion_models.sample.diffusion_generate`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; el autor señala que la generación requiere 64 pasadas para producir 64 tokens, lo que implica un coste computacional notablemente superior al de un modelo autorregresivo equivalente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Objetivo | Media benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FineWeb-Edu 124M masked diffusion (F6) | 124M | 512 | Difusión enmascarada | 35.4 | MIT | Hugging Face |
| FineWeb-Edu 124M base (autorregresivo) | 124M | 512 | Autorregresivo | 42.3 | no disponible en la información | Hugging Face |
| Otros modelos de difusión de lenguaje de tamaño similar | no disponible | no disponible | Difusión | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigación: el propio autor lo describe como fluido pero con conexiones de texto laxas y pocos hechos, no apto para producción.
- Riesgo elevado de alucinación y de afirmaciones factualmente incorrectas, coherente con su tamaño y con la baja puntuación en LAMBADA (14.4).
- Contexto limitado a 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta inglés; no se documentan otros idiomas.
- Coste de generación alto: 64 pasadas para 64 tokens, muy por encima de un modelo autorregresivo equivalente.
- El checkpoint subido es el mejor según la cota de verosimilitud (actualización 120.000), pero la cota empeoró hasta aproximadamente 3.9 en las últimas 30.000 actualizaciones, lo que sugiere inestabilidad en la fase final del entrenamiento.
- No se documentan sesgos específicos; al entrenarse sobre FineWeb-Edu y Cosmopedia, puede heredar sesgos presentes en esos corpus.
- Licencia MIT: permite uso comercial, pero la calidad del modelo desaconseja ese uso sin validación adicional.
- No se documentan cuantizaciones ni formatos GGUF, lo que limita las opciones de despliegue en herramientas estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aramkris/fineweb-edu-124m-diffusion
- Modelo autorregresivo base: https://huggingface.co/aramkris/fineweb-edu-124m-base
- Repositorio del proyecto: https://github.com/a-ramakrishnan/tinystories-ARM-model
- Documentación del proyecto (sección 38, comparación de objetivos): https://a-ramakrishnan.github.io/tinystories-ARM-model/story.html#38-two-ways-to-write-compared-f4
- Dataset Mini FineWeb-Edu: https://huggingface.co/datasets/BaoMinhTran/mini-fineweb-edu
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
