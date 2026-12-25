# l0c4lh0s7/Hindi-disfl-tagger

## Resumen

Hindi-disfl-tagger es un etiquetador de disfluencias a nivel de palabra para hindi, desarrollado por el usuario l0c4lh0s7 como componente del pipeline de datos de Syrinx-3B (Inter IIT Tech Meet 15.0, patrocinado por Sarvam). El modelo recibe una transcripción o texto en hindi y predice, para cada palabra, cinco etiquetas independientes en una sola pasada: `FILLER` (muletillas), `REP` (repeticiones), `COR` (correcciones), `FS` (falsos arranques) y `EDIT` (términos de edición). Resuelve un problema concreto de los pipelines de ASR: detectar y filtrar disfluencias del habla espontánea antes de construir corpus de entrenamiento o de generar texto limpio.

Se trata de un ajuste fino de `google/muril-base-cased` (un encoder BERT-base multilingüe para lenguas índicas), con 237,6 millones de parámetros y una única cabeza lineal multi-etiqueta con activación sigmoide. Su salida es a nivel de palabra y se lee de la primera subpalabra, sin necesidad de decodificación de spans. El modelo usa como máximo 160 subpalabras de entrada.

Es relevante ahora porque demuestra que un modelo pequeño y ajustado específicamente puede alcanzar un F1 de detección de disfluencia de 0,84 en un benchmark de hindi real, muy cerca del mejor resultado publicado (0,85), con un coste de inferencia muy bajo. No obstante, hay que advertir de un dato crítico: **los pesos no están publicados en el repositorio**; solo se distribuye código de entrenamiento y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder MuRIL (BERT-base) con una cabeza lineal multi-etiqueta |
| Parametros totales | 237.560.069 (encoder 237.556.224, cabeza 3.845) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 160 subpalabras |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; el autor no documenta otras precisiones) |
| Idiomas soportados | hindi (hi) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (950 MB en float32) y head.pt; no obstante, los pesos no están publicados |
| Tarea (pipeline) | token-classification |
| Cabeza de salida | 5 sigmoide scores por palabra (FILLER, REP, COR, FS, EDIT) |
| Modelo base | google/muril-base-cased |

## Arquitectura y entrenamiento

El modelo parte del encoder `google/muril-base-cased`, un BERT-base con 12 capas, tamaño oculto de 768, 12 cabezas de atención, capa feed-forward de 3.072 y vocabulario de 197.285 tokens. Sobre la representación del encoder se añade una cabeza lineal multi-etiqueta entrenada con sigmoide, de modo que cada palabra puede llevar más de una etiqueta simultáneamente. La etiqueta de cada palabra se toma de su primera subpalabra, lo que elimina la necesidad de un decodificador de spans posterior.

El entrenamiento combina tres fuentes: transcripciones de habla hindi con etiquetado plateado (silver), frases sintéticas con disfluencias completamente etiquetadas, y el corpus DISCO Hindi. Los autores documentan un esquema de validación cruzada agrupada por hablante: cinco modelos, cada uno entrenado sin una partición de hablantes (carpetas `0/` a `4/`), más un modelo `full/` entrenado con todas las particiones. No se especifican en la documentación disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO. Se menciona que la detección de `COR`, `FS` y `EDIT` se aprende principalmente de ejemplos sintéticos, mientras que el desempeño real se mide sobre `FILLER` y `REP`.

## Capacidades

- Etiquetado de disfluencias a nivel de palabra en hindi con cinco etiquetas: `FILLER`, `REP`, `COR`, `FS` y `EDIT`.
- Salida multi-etiqueta (varias etiquetas por palabra) mediante sigmoide, sin decodificación de spans.
- Inferencia sobre transcripciones de ASR y sobre texto sintético.
- Validación cruzada por hablante para generalización a hablantes nuevos, mediante el conjunto de cinco modelos `0/` a `4/`.
- Capacidad de analizar corpus de habla a gran escala: el autor lo aplicó sobre nueve fuentes de habla hindi (55.892 clips, 194,5 horas).
- No se documentan tool calling, capacidades de agente, visión, audio directo ni modo de razonamiento. Es un clasificador de tokens, no un modelo generativo.

## Casos de uso

- Limpieza de transcripciones de ASR: el tagger identifica muletillas y repeticiones (`FILLER`, `REP`) en transcripciones hindi para eliminarlas o marcarlas antes de entrenar modelos de lenguaje o construir corpus limpios. Su F1 de 0,84 en hindi real lo hace apto para esta tarea.
- Construcción de corpus de entrenamiento para modelos de habla: el propio autor lo usó en el pipeline de datos de Syrinx-3B para filtrar disfluencias en datos de habla, con una ventana de 160 subpalabras adecuada para fragmentos de transcripción.
- Investigación sobre frecuencia de disfluencias: permite cuantificar tasas de muletillas y repeticiones por 100 palabras en distintas fuentes; en el análisis del autor se observó que las fuentes conversacionales e de descripción de imagen multiplican por 11,1 y 5,5 la tasa de disfluencias frente a las demás.
- Post-procesado de sistemas de reconocimiento de voz en tiempo real: con 237,6 M de parámetros y entrada de 160 subpalabras, puede ejecutarse en CPU o GPU de consumo para marcar disfluencias en cada fragmento recibido.
- Selección de datos para entrenamiento de ASR: permite descartar clips con alta proporción de disfluencias o ponderar los datos según su calidad de espontaneidad.
- Análisis de calidad de diálogo en atención al cliente: en transcripciones de llamadas en hindi, el tagger puede marcar titubeos y correcciones para que los equipos de analítica midan la fluidez percibida.
- Etiquetado asistido de nuevos corpus: usar las etiquetas del modelo como pre-etiquetado (silver labels) para reducir el coste de anotación humana de disfluencias en hindi.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| Typed benchmark (hindi sintetico) | Any-disfluency F1 | 0,93 |
| Real Hindi benchmark | Any-disfluency F1 | 0,84 |
| DISCO Hindi (held out) | Any-disfluency F1 | 0,84 |
| Real speech, held-out speakers | Any-disfluency F1 | 0,57 |

Datos adicionales de la model card:

- En real speech de hablantes no vistos (400 frases), la precisión de `FILLER` es de 0,99 y el recall de `REP` de 0,79; estas frases se etiquetaron desde sus transcripciones con un LLM.
- En el Real Hindi benchmark, el F1 de 0,84 se compara con un mejor resultado publicado de 0,85.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan 950 MB, por lo que la inferencia con precisión completa requiere aproximadamente 2-3 GB de VRAM en función del tamaño de lote; en fp16/bf16 rondaría 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente (RTX 3050, RTX 3060, RTX 4090, T4, A100, H100); el modelo es pequeño y las GPUs de gama alta solo aportan velocidad.
- Cabe sin problemas en GPU de consumo: encaja holgadamente en RTX 3050/3060/4060/4090.
- Opciones de despliegue: transformers con PyTorch es la opción documentada; llama.cpp/Ollama no aplican directamente al formato de este modelo (encoder BERT con cabeza multi-etiqueta), y no se documentan opciones de vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Advertencia operativa: los pesos no están publicados, por lo que no es posible desplegar el modelo sin volver a entrenarlo con el código disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hindi-disfl-tagger (este) | 237,6 M | 160 subpalabras | Disfluencias en hindi | CC BY 4.0 | Codigo publico; pesos no publicados |
| google/muril-base-cased | ~237 M (BERT-base) | 512 tokens | Encoder multilingue indico | Apache 2.0 | Pesos publicados |
| Mejor resultado publicado en Real Hindi benchmark | no disponible | no disponible | Disfluencias en hindi | no disponible | no disponible (metrica citada de 0,85 F1) |

No se dispone de información proporcionada sobre otros modelos comparables de etiquetado de disfluencias en hindi. El único punto de comparación documentado es el mejor resultado publicado citado por el autor (F1 0,85 frente al 0,84 de este modelo).

## Limitaciones y advertencias

- **Los pesos no están publicados**: el repositorio contiene únicamente código de entrenamiento y la model card; los fragmentos que cargan pesos necesitan diccionarios no públicos.
- El rendimiento cae notablemente con hablantes no vistos: el F1 any-disfluency es de 0,57 en real speech de hablantes fuera del conjunto de entrenamiento, frente a 0,84 en el benchmark real.
- `COR`, `FS` y `EDIT` se aprenden principalmente de ejemplos sintéticos, por lo que su comportamiento en habla real no está validado de forma sólida.
- Las métricas del model-index están marcadas como no verificadas (`verified: false`).
- La entrada máxima de 160 subpalabras limita el análisis a fragmentos cortos; enunciados largos requieren segmentación previa.
- Modelo monolingüe (solo hindi); no se documenta soporte para otros idiomas.
- Posible dependencia del sesgo del hablante y del dominio: el análisis de las nueve fuentes muestra diferencias de frecuencias muy marcadas entre dominios, lo que sugiere sensibilidad a la procedencia de los datos.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero la ausencia de pesos impide su uso sin entrenamiento previo.
- Riesgo de alucinación en el sentido de falsos positivos o negativos de etiquetas no medido fuera de los conjuntos de evaluación descritos.

## Enlaces

- Hugging Face: https://huggingface.co/l0c4lh0s7/Hindi-disfl-tagger
- Modelo base: https://huggingface.co/google/muril-base-cased
- Proyecto relacionado Syrinx-3B: https://huggingface.co/cryptic-mortal/syrinx-3B
- Repositorio de código de entrenamiento: incluido en la carpeta `code/` del propio repositorio de Hugging Face
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
