# denizakkoc/ThinkMorph-Grounded-GRPO-10k-EVA64

## Resumen

ThinkMorph-Grounded-GRPO-10k-EVA64 es un conjunto de checkpoints intermedios de un ajuste fino mediante aprendizaje por refuerzo (GRPO) sobre el modelo multimodal ThinkMorph-7B. Lo publica el usuario denizakkoc y corresponde a una tanda de actualizaciones sobre un conjunto de entrenamiento de 10.000 preguntas centrado en tareas de grounding visual: reenfoque de graficos, ensamblaje de puzles (jigsaw), navegacion espacial y busqueda visual.

El entrenamiento utiliza adaptadores LoRA de rango 64 (alpha 128) inicializados con EVA (Explained Variance Adaptation) sobre los expertos de texto e imagen del modelo base, y emplea un juez externo (Gemini 3.8 Flash) para la puntuacion de recompensas. El repositorio incluye tanto las politicas (estado del trainer) como sus medias moviles exponenciales (EMA) en los pasos 100, 150, 200, 250, 300 y 350.

No se trata de un modelo final ni evaluado en benchmarks publicos: la propia model card advierte de que son checkpoints intermedios con regresiones de formato conocidas, especialmente en el paso 350. Su relevancia es metodologica: documenta de forma auditable un pipeline de RL multimodal con LoRA, EVA y trazas de entrenamiento reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base ThinkMorph-7B multimodal con expertos de texto e imagen) |
| Parametros totales | No disponible (base de 7B inferidos por nombre; 322.961.408 parametros entrenables LoRA FP32) |
| Parametros activos | No aplica (no indicado como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Adaptadores LoRA nativos en `adapters.pt` + `Export_Manifest.json`; repositorio de 39,0 GB; no se especifica cuantizacion GGUF |

## Arquitectura y entrenamiento

El modelo se construye como un adaptador LoRA sobre el checkpoint ThinkMorph-7B, con adaptadores text e image inicializados mediante EVA (Explained Variance Adaptation, arXiv:2410.07170), que usa PCA incremental sobre activaciones de los primeros 32 prefijos de entrenamiento para fijar las direcciones principales en los factores A, mientras B comienza en cero. El LoRA tiene rango 64, alpha 128 y 392 proyecciones repartidas entre los expertos de texto e imagen, con 322.961.408 parametros FP32 entrenables.

El RL se ejecuta con GRPO: batch de 16 preguntas x 8 rollouts, normalizacion de ventajas por grupo, descuento 0,7, clip de ventaja 5 y clip de ratio de politica 0,2. La recompensa combina imagen (1), texto (1), respuesta final (4) y penalizacion por respuestas sin terminar (0,5), con un juez Gemini 3.8 Flash para grounding directo. Hardware: 4 nodos x 4 NVIDIA H200 (16 workers). AdamW con LR de texto 3e-5, LR de imagen 5e-5, sin weight decay y clipping de norma 1,0. La EMA se calcula en CPU FP32 con decaimiento 0,99. El entrenamiento se reanudo desde el paso 216 verificado, con historial de 16 intentos interrumpidos.

## Capacidades

- Generacion de texto y razonamiento multimodal con el modelo base ThinkMorph-7B.
- Grounding visual: localizacion y referenciacion de regiones en imagenes.
- Reenfoque de graficos (chart refocusing) y analisis de visualizaciones.
- Ensamblaje de puzles (jigsaw assembly) y manipulacion de imagenes.
- Navegacion espacial sobre una cuadricula simulada.
- Busqueda visual en imagenes.
- Tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, segun el esquema de hasta 3 rondas de la configuracion de muestreo.
- Multilingue: no disponible.
- Capacidades especiales: etiquetas think en las respuestas del modelo base (no verificable en la model card proporcionada).

## Casos de uso

- Evaluacion de grounding visual: usar los checkpoints para medir la precision de localizacion de objetos en imagenes con el conjunto de 10k preguntas y el juez externo.
- Estudio de estabilidad de GRPO: comparar la politica y su EMA en pasos 100/150/200/250/300/350 para analizar el efecto del suavizado en el rendimiento.
- Investigacion en adaptacion de bajo rango multimodal: reproducir la inicializacion EVA con LoRA rango 64 sobre expertos de texto e imagen como punto de partida para nuevos experimentos.
- Extraccion de informacion de graficos: aplicar el checkpoint a tareas de reenfoque de graficos y verificar la calidad de las ediciones a nivel de pixel con la pantalla de comparacion descrita (160x160, error RGB medio < 5).
- Prototipos de agentes de manipulacion de imagenes: utilizar hasta 3 rondas de muestreo para tareas encadenadas de edicion y respuesta final.
- Auditoria de pipelines de RL: reutilizar el esquema de historial de muestras, grupos planos y grupos saltados como referencia para reproducir entrenamientos con trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma explicitamente que no se reclaman puntuaciones en conjuntos de evaluacion separados.

| Metrica | Valor |
|---|---|
| Evaluacion en conjuntos held-out | No disponible (no reclamada por el autor) |
| MMLU | No disponible |
| HumanEval | No disponible |
| GSM8K | No disponible |

## Requisitos de hardware

- Entrenamiento original: 4 nodos x 4 NVIDIA H200 (16 GPUs distribuidas), un grupo de preguntas por GPU y un paso de acumulacion.
- VRAM para inferencia: no disponible; depende del modelo base ThinkMorph-7B y de la carga del VAE, no cuantificado en la model card.
- GPU recomendadas: no disponible; el autor solo documenta el hardware de entrenamiento (H200).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles en la informacion proporcionada; los adaptadores se cargan con los pesos originales de ThinkMorph-7B, el tokenizador y el VAE.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkMorph-Grounded-GRPO-10k-EVA64 | LoRA sobre base de 7B (322,9M entrenables) | No disponible | No disponibles | No disponible | Hugging Face (0 descargas) |
| ThinkMorph-7B (modelo base) | 7B | No disponible | No disponibles | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado modelos comparables con datos suficientes en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoints intermedios: no son modelos finales; no hay evaluaciones separadas del policy ni de la EMA exportados.
- Regresion de formato en el paso 350: 287 de 640 rollouts de entrenamiento terminaron en una imagen en el limite de tres rondas, frente a 1 de 6.400 en los pasos 251-300.
- Concesion de credito por respuesta: de 584 rollouts puntuados en actualizaciones 346-350, 251 estaban sin terminar pero recibieron credito por respuesta correcta.
- Recompensa de imagen debil: durante los pasos 251-300, 175 de 1.592 rollouts de graficos recibieron recompensa completa por inspeccion casi identica a la entrada (pantalla de pixel: 160x160, error RGB medio < 5, < 0,5 % de pixeles cambiados > 45, maximo 5 pixeles rojos nuevos).
- Etiquetas de respuesta multiples: en actualizaciones 191-200, 102 de 1.248 respuestas puntuadas contenian varias etiquetas de respuesta completa, sobre todo en preguntas de graficos.
- Alucinacion de edicion: algunas respuestas de jigsaw mantuvieron la entrada barajada alegando reordenamiento exitoso.
- Grupos planos y saltados: hasta el paso 350 se registraron 206 grupos planos y 288 saltados, lo que indica senal de recompensa debil en parte de las muestras.
- Sesgos idiomaticos y de dominio: no disponibles; el entrenamiento se centra en cuatro tareas visuales concretas.
- Licencia: no disponible; no se puede confirmar el uso comercial.
- No hay ancho de contexto ni cuantizaciones documentadas, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/denizakkoc/ThinkMorph-Grounded-GRPO-10k-EVA64
- Modelo base: https://huggingface.co/ThinkMorph/ThinkMorph-7B
- Conjunto de datos: https://huggingface.co/datasets/denizakkoc/ThinkMorph-Grounding-GRPO-10k
- Paper EVA: https://arxiv.org/abs/2410.07170
