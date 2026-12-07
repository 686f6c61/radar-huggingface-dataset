# Nabidnur/RoboRACE-Net

## Resumen

RACE-Net es un modelo neuronal de fusión de información para enjambres de robots, desarrollado por el autor independiente Nabidnur en el marco del proyecto RoboRACE. Su función es combinar las puntuaciones que un robot receptor recibe de varios agentes (por ejemplo, parejas de cámara y VLM que estiman la probabilidad de éxito de una tarea) cuando algunos de esos agentes pueden estar mintiendo, invertidos, atascados, coludidos o replicados. A diferencia de los métodos clásicos de inferencia de verdad como Dawid-Skene, RACE-Net no requiere etiquetas: solo asume que la columna del propio receptor es honesta y actúa como ancla.

Se trata de un set transformer axial de tan solo 214.145 parámetros, con atención alterna entre agentes dentro de un episodio y entre episodios dentro de un agente, sin codificaciones posicionales y por tanto equivariante a permutaciones tanto de episodios como de pares. El modelo devuelve un logit por episodio que se umbraliza en cero para decidir el éxito. Es relevante ahora porque aborda un problema práctico de los sistemas multiagente reales (robótica con múltiples sensores y modelos de visión-lenguaje) con un coste computacional mínimo: se ejecuta en CPU en milisegundos por ventana.

El modelo se publicó junto al benchmark RoboRACE-Bench y una demo interactiva, y se distribuye con licencia mixta propia (`roborace-mixed`). Su entrenamiento es exclusivamente sintético, sin usar datos, etiquetas ni salidas de agentes del benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Set transformer axial (atención entre agentes y entre episodios, 4 bloques, d=64, 4 cabezas) |
| Parametros totales | 214.145 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (admite cualquier T y J; sin codificaciones posicionales) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión estándar) |
| Idiomas soportados | no disponible (el modelo no procesa texto; opera sobre matrices de puntuaciones) |
| Licencia | roborace-mixed (licencia propia, enlace a LICENSES.md del dataset) |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

RACE-Net procesa una matriz `P` de forma `[T, J]`, donde T es el número de episodios recientes y J el número de agentes, con puntuaciones en [0, 1]. Antes de entrar en la red, cada columna de agente se transforma mediante un ranking por agente seguido de una transformación probit dentro de la ventana, un preprocesamiento libre de etiquetas e invariante a cualquier descalibración monótona. El cuerpo son cuatro bloques idénticos que alternan atención entre agentes dentro de un episodio, atención entre episodios dentro de un agente y una MLP, con dimensión 64 y 4 cabezas de atención. La salida es un logit por episodio. Al carecer de codificaciones posicionales, el modelo es equivariante a permutaciones sobre episodios y sobre pares, lo que le permite generalizar a cualquier número de agentes y episodios sin reentrenar.

El entrenamiento se realizó únicamente con enjambres sintéticos generados por `racenet.sample_batch`, con habilidad heterogénea entre agentes, errores honestos correlacionados, sesgo afirmativo y un zoo de ataques con hasta J−1 mentirosos. No se usaron datos, etiquetas ni salidas de agentes del benchmark. Se entrenó durante 6.000 pasos de AdamW con batch 24, one-cycle con LR 0.002 y solo CPU. La precisión sintética en held-out al final fue del 98,1 %. El checkpoint publicado es la variante v3 refine con refinamiento EM.

## Capacidades

- Fusión de informes de múltiples agentes bajo ataque bizantino, con hasta J−1 agentes deshonestos.
- Inferencia de verdad sin etiquetas, anclada en la columna honesta del receptor.
- Aprovechamiento de mentirosos consistentes: sus informes se invierten de forma efectiva en lugar de descartarse.
- Generalización a cualquier número de episodios (T) y agentes (J) gracias a la ausencia de codificaciones posicionales.
- Robustez a descalibración monótona por agente mediante el preprocesamiento rank-probit.
- Salida de log-odds continuas por episodio, aptas para umbralizar o combinar con otras señales.
- Ejecución en CPU en milisegundos por ventana, con dependencias mínimas (torch, numpy, safetensors).
- No soporta tool calling, agentes multi-paso, visión, audio ni generación de texto: es un módulo numérico especializado.

## Casos de uso

- Robótica con múltiples cámaras y VLM: fusionar las probabilidades de éxito que varios pares cámara-VLM emiten por episodio y decidir si una tarea del brazo robótico se ha completado, aun cuando algunas cámaras o modelos estén descalibrados o manipulado.
- Monitorización de flotas de robots: agregar informes de estado de varios robots o sensores para estimar la probabilidad de éxito de cada episodio reciente, con tolerancia a unidades defectuosas o comprometidas.
- Detección de sensores bizantinos en producción: al comparar la fiabilidad efectiva de cada columna con el ancla del receptor, el sistema puede señalar agentes cuyo comportamiento se invierte o se vuelve aleatorio.
- Votación ponderada en pipelines de anotación automática: sustituir el voto mayoritario o Dawid-Skene por RACE-Net cuando no hay etiquetas y algunos anotadores pueden estar sesgados o coludidos.
- Validación de modelos de visión en robótica: usar el modelo como evaluador de la consistencia entre varias fuentes de puntuación antes de disparar una acción física.
- Sistemas de decisión de bajo coste en el borde: al ocupar 214.145 parámetros y ejecutarse en CPU, puede integrarse en controladores con recursos limitados donde no cabe un modelo grande.
- Investigación en tolerancia a fallos bizantinos: servir de referencia reproducible para comparar métodos de inferencia de verdad en enjambres sintéticos y reales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados de forma independiente). Precisión media en % sobre todas las celdas de ataque; la verdad de referencia es el estado físico final de un brazo robótico simulado.

| Método (libre de etiquetas salvo indicación) | A0 procedural (desarrollo) | SO-101 (test) | Franka Panda (test nuevo) | SO-101, mentirosos ≥ 50% | Panda, mentirosos ≥ 50% |
|---|---:|---:|---:|---:|---:|
| Voto mayoritario | 68,5 | 59,8 | 62,2 | 46,7 | 48,8 |
| Dawid-Skene (crowd-kit) | 69,4 | 60,1 | 65,0 | 43,5 | 45,1 |
| Solo el receptor | 81,4 | 71,3 | 74,5 | 71,3 | 74,5 |
| RACE online (EM) | 90,3 | 77,7 | 83,2 | 73,9 | 78,0 |
| RACE-S online (EM) | 91,2 | 82,7 | 87,0 | 79,8 | 83,6 |
| RACE-Net (este modelo) | 91,5 | 83,4 | 84,2 | 80,0 | 81,5 |
| Stacker con etiquetas (referencia) | 84,8 | 82,6 | 84,9 | 78,1 | 80,7 |

Precisión sintética en held-out del checkpoint publicado: 97,8 % (v3). El autor reporta 98,1 % al final del entrenamiento en la model card y 97,8 % en la tabla de checkpoints para la variante refine.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable; el modelo tiene 214.145 parámetros (menos de 1 MB en precisión estándar) y cabe en memoria de sistema.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU (A100, H100, RTX 4090, RTX 3060) es sobredimensionada para este modelo.
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos con CPU.
- Opciones de despliegue: inferencia directa con PyTorch y safetensors; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de texto.
- Latencia y throughput: milisegundos por ventana en CPU según la model card; no se publican cifras exactas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RACE-Net | 214.145 | cualquier T y J | Set transformer amortizado, libre de etiquetas | roborace-mixed | Hugging Face |
| RACE online (EM) | no disponible (método iterativo) | ventana completa | EM iterativo con ancla de receptor | no disponible | Demo en Space |
| RACE-S online (EM) | no disponible (método iterativo) | ventana completa | Variante EM con ancla | no disponible | Demo en Space |
| Dawid-Skene (crowd-kit) | no aplica (método clásico) | ventana completa | EM de fiabilidad por anotador | open source (crowd-kit) | Librería Python |

RACE-Net iguala o supera a RACE-S online en SO-101 (83,4 frente a 82,7) y queda ligeramente por debajo en Panda (84,2 frente a 87,0), con la ventaja de ser una pasada amortizada en lugar de una optimización iterativa.

## Limitaciones y advertencias

- Asume que la columna del receptor es honesta; si el receptor miente o está descalibrado de forma no monótona, el ancla falla y los resultados no son fiables.
- Entrenado solo con datos sintéticos; la generalización a distribuciones reales de ataque no está garantizada más allá de los conjuntos evaluados.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- No procesa texto, imágenes ni audio: es un módulo numérico que consume matrices de puntuaciones; no sirve como modelo de lenguaje ni de visión.
- Sin codificaciones posicionales, no modela dependencias temporales explícitas entre episodios; la ventana se trata como conjunto.
- Licencia `roborace-mixed` propia: es necesario revisar LICENSES.md antes de cualquier uso comercial.
- No hay información sobre sesgos, idiomas ni cuantizaciones disponibles.
- El tamaño del repo es de 0,0 GB y las descargas son 61, lo que sugiere un ecosistema aún muy incipiente y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nabidnur/RoboRACE-Net
- Dataset RoboRACE-Bench: https://huggingface.co/datasets/Nabidnur/RoboRACE-Bench
- Showcase Space: https://huggingface.co/spaces/Nabidnur/RoboRACE
- Demo de inferencia de verdad: https://huggingface.co/spaces/Nabidnur/liars-are-information-demo
- Código: https://github.com/Hisernberg/robotics
- Licencias: https://huggingface.co/datasets/Nabidnur/RoboRACE-Bench/blob/main/LICENSES.md
