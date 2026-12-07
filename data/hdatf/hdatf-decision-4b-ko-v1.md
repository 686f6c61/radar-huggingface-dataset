# Hdatf/hdatf-Decision-4B-ko-v1

## Resumen

hdatf-Decision-4B-ko-v1 es un modelo de decisión de 4B parámetros desarrollado por Hdatf (HDATF LabChin) y especializado en tareas de juicio y clasificación en coreano. A diferencia de un modelo generativo convencional, no produce texto libre: recibe una situación descrita en texto y hasta cuatro imágenes junto con un conjunto de opciones, y devuelve una distribución de probabilidad sobre esas opciones. Admite tres formatos de pregunta: elección múltiple (hasta 255 opciones), sí/no y puntuación en escala de 2 a 10 niveles.

El modelo parte de Adjudex-4B v7 (a su vez basado en Qwen3.5-4B) y se afina mediante tres ejecuciones LoRA de rango 16 con semillas distintas, cuyos pesos se promedian y fusionan, aplicando después una temperatura de probabilidad de 2.5324. Está pensado para integrarse en pipelines de enrutamiento, triaje, moderación, evaluación automática (LLM-as-a-judge) y verificación de respuestas en RAG, donde se necesita una señal de decisión calibrada y no una respuesta en lenguaje natural.

Su relevancia actual radica en que cubre un nicho poco atendido: modelos de decisión específicos para coreano con salida probabilística estructurada y soporte multimodal ligero. El autor declara una puntuación de 72,02 en el Korean Jev Decision Index v0.2, por encima de los modelos de decisión coreanos públicos comparados en su evaluación interna, aunque se trata de una medición propia no verificada por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), ajuste LoRA fusionado; no disponible el detalle exacto de capas |
| Parametros totales | 4.539.265.536 (aproximadamente 4,54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0, con NOTICE del modelo base |
| Formato de pesos | safetensors |
| Pipeline | zero-shot-classification |
| Entrada multimodal | Texto mas hasta 4 imagenes (PNG, JPEG, WEBP) |
| Salida | Distribucion de probabilidad sobre opciones (sin generacion de texto) |
| Tipos de pregunta | choice (hasta 255 opciones), noul (si/no), score (2 a 10 niveles) |
| Modelo base | newsbang/adjudex-4b-v7 |
| Tamano del repositorio | 9,1 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre Adjudex-4B v7, que a su vez descansa en la arquitectura Qwen3.5-4B, un transformer denso de 4,54B parámetros. El ajuste se realizó con tres ejecuciones independientes de LoRA de rango 16 (semillas 21, 22 y 23) sobre datos de decisión en coreano; los adaptadores resultantes se promediaron y fusionaron en los pesos base. Posteriormente se aplicó una temperatura de probabilidad de 2.5324 para calibrar la distribución de salida. El modelo no genera texto: su cabeza de salida se interpreta como una probabilidad por opción, lo que lo convierte en un clasificador generativo reutilizado como evaluador.

Los datos de entrenamiento provienen de conjuntos coreanos públicos citados en la model card: skt/kobest_v1, KorQuAD/squad_kor_v1, klue/klue, miracl/miracl y e9t/nsmc. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset, y el repositorio no incluye texto de entrenamiento. No se documenta el uso de RLHF o DPO; el procedimiento descrito es exclusivamente supervisado con LoRA y promediado de semillas. La innovación técnica principal es el formato de salida probabilístico sobre opciones predefinidas, junto con la capacidad de incorporar hasta cuatro imágenes como contexto de la situación a evaluar.

## Capacidades

- Decisión por elección múltiple: devuelve una probabilidad por cada opción, con soporte de hasta 255 opciones en una sola consulta.
- Decisión binaria sí/no (tipo noul).
- Puntuación en escala ordinal de 2 a 10 niveles (tipo score), útil para grading y rating.
- Entrada multimodal: acepta hasta cuatro imágenes junto al texto de la situación.
- Juicio automático tipo LLM-as-a-judge: evalúa respuestas, relaciones ontológicas o candidatos de búsqueda.
- Clasificación zero-shot sobre etiquetas arbitrarias definidas en la consulta.
- Soporte bilingüe coreano-inglés; el autor declara que el rendimiento en inglés se mantiene respecto al modelo base (192 frente a 192 en los 231 ítems públicos de JevBench, y -0,76 puntos en un conjunto de desarrollo de políticas en inglés de 656 ítems).
- No soporta generación de texto libre, tool calling ni razonamiento multi-paso en el sentido habitual; su función es emitir una decisión, no una cadena de razonamiento.
- No se documenta soporte de audio ni de vídeo.

## Casos de uso

- Reranking de candidatos en búsqueda por embeddings: el modelo recibe la consulta y cada documento candidato como opciones y devuelve la probabilidad de relevancia; el área de recuperación (MIRACL coreano) del benchmark sube de 56,74 en el modelo base a 67,92. El autor incluye un ejemplo en `examples/rerank.py`.
- Verificación de respuesta en RAG: dada una pregunta, un contexto recuperado y las opciones "respondible" / "no respondible", el modelo actúa como filtro de alucinación antes de generar la respuesta final con otro modelo.
- Triaje y enrutamiento de tickets: clasificar una consulta de soporte entre un conjunto cerrado de colas o departamentos, aprovechando la salida probabilística para aplicar umbrales de confianza y derivar a revisión humana los casos ambiguos.
- Moderación y evaluación de toxicidad: puntuación ordinal de 2 a 10 niveles sobre mensajes, con la advertencia de que la precisión en toxicidad (RTP-LX) cae respecto al modelo base (de 44,4 a 39,0), por lo que conviene calibrar el umbral en datos propios.
- Elección de relaciones en ontologías y grafos de conocimiento: seleccionar entre un conjunto cerrado de relaciones la que conecta dos entidades, tarea para la que el formato de opciones múltiples encaja directamente.
- Detección de duplicados en wikis y bases documentales: comparar pares de artículos y decidir si son duplicados, con la probabilidad como medida de similitud semántica.
- Evaluación automática de exámenes o encuestas: usar el modo score para asignar una calificación ordinal a respuestas abiertas con una rúbrica codificada en las opciones.
- Clasificación de imágenes con etiquetas cerradas: hasta cuatro imágenes por consulta para tareas de verificación visual, aunque el autor advierte que el juicio sobre imágenes aún no se ha puntuado en un benchmark coreano.

## Benchmarks y rendimiento

Resultados declarados por el autor en Korean Jev Decision Index v0.2 (82.452 ítems, script oficial `score.py`, autoevaluados y no verificados por terceros):

| Modelo | Puntuacion |
|---|---:|
| hdatf-Decision-4B-ko-v1 (este modelo) | 72,02 |
| Jev 1.14 (TypeSafe, via OpenRouter) | 67,75 |
| Adjudex-4B v7 (modelo de partida) | 66,21 |
| nari-decision-9b | 63,89 |
| nari-decision-4b | 62,68 |
| Torchcast Decision 4B | 61,67 |
| Xevn-4B | 61,50 |
| kd-4b-ko-v0 | 58,65 |
| Kev-9B | 57,95 |
| K-Decision-9B-v2 | 57,70 |
| Kanana decide 3B | 57,64 |
| CoCo-Decision-4B-Ko | 57,23 |
| CoCo-Decision-2.4-4B | 57,17 |
| Qwen3.5-4B (base, evaluacion textual) | 51,92 |
| kojev-4b | 50,16 |
| Kev-4B | 49,53 |
| KoJev-v0 | 1,35 |

Significancia estadística declarada (bootstrap de conglomerados pareado, 1.000 remuestreos, sobre la versión previa a la corrección de temperatura, 70,60 puntos):

| Comparacion | Diferencia | Intervalo de confianza al 95% |
|---|---:|---:|
| Adjudex-4B v7 | +4,39 | [+3,40, +5,44] |
| nari-decision-9b | +6,71 | [+5,51, +7,83] |
| nari-decision-4b | +7,92 | [+6,68, +9,13] |
| Xevn-4B | +9,10 | [+7,97, +10,25] |

Otras métricas declaradas: 192 frente a 192 en los 231 ítems públicos de JevBench (inglés) y -0,76 puntos en un conjunto de desarrollo de políticas en inglés de 656 ítems, ambos frente al modelo base. No se publican resultados de MMLU, HumanEval ni GSM8K. El benchmark no cuenta con leaderboard oficial y el propio script indica `official_jev_index=False`, por lo que estas cifras no deben presentarse como un ranking oficial.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 9 a 10 GB solo para pesos, más overhead de activaciones y del codificador visual; en la práctica, 12 a 16 GB como mínimo.
- Cuantización a 8 bits: alrededor de 5 GB de pesos; a 4 bits, alrededor de 2,5 a 3 GB, aunque el autor no publica variantes GGUF ni cuantizadas, por lo que habría que generarlas.
- GPU profesionales recomendadas: A100, H100 o L40S para despliegue concurrente con vLLM o TGI.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, en cuantización de 4 bits, potencialmente en tarjetas de 8 a 12 GB; el repositorio de 9,1 GB en safetensors requiere al menos ese espacio en disco.
- Opciones de despliegue: el autor indica servir el modelo con el código original en `source/src/autojev`; no se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI, y al no ser un modelo generativo estándar es probable que requiera un wrapper personalizado para interpretar la salida como distribución de probabilidad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion Jev v0.2 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| hdatf-Decision-4B-ko-v1 | 4,54B | no disponible | 72,02 (autoevaluado) | Apache 2.0 | Hugging Face |
| Adjudex-4B v7 (base) | aproximadamente 4B | no disponible | 66,21 | no disponible en la informacion | Hugging Face |
| nari-decision-9b | 9B (aproximado) | no disponible | 63,89 | no disponible en la informacion | Hugging Face |
| Jev 1.14 (TypeSafe) | no disponible | no disponible | 67,75 | propietario, via API OpenRouter | API |
| Kanana decide 3B (Kakao) | 3B (aproximado) | no disponible | 57,64 | no disponible en la informacion | Hugging Face |

La comparación se limita al benchmark declarado por el autor; no hay datos independientes que permitan contrastar el rendimiento relativo en otras tareas.

## Limitaciones y advertencias

- Todos los resultados son autoevaluados por el autor, sin verificación independiente ni leaderboard oficial; el propio script de evaluación marca `official_jev_index=False`.
- El modelo no genera texto: cualquier uso que requiera explicaciones o cadenas de razonamiento necesita un modelo generativo adicional.
- Degradación en toxicidad: la precisión en RTP-LX cae de 44,4 a 39,0 respecto al modelo base, por lo que no es fiable como moderador de toxicidad sin recalibración.
- Descenso leve en conocimiento general: KMMLU baja de 59,7 a 59,2.
- El juicio sobre imágenes no se ha puntuado en ningún benchmark coreano; el rendimiento multimodal es una incógnita.
- Sesgos conocidos: no documentados explícitamente en la información disponible; al entrenarse sobre datasets coreanos públicos (KLUE, KorQuAD, MIRACL, NSMC) hereda los sesgos de esas fuentes.
- Riesgo de alucinación: bajo en el sentido generativo, ya que no produce texto libre, pero la distribución de probabilidad puede estar mal calibrada en dominios alejados de los datos de entrenamiento.
- Cobertura lingüística limitada a coreano e inglés; el rendimiento en otros idiomas no está evaluado.
- Longitud de contexto no documentada, lo que dificulta planificar su uso en documentos largos.
- Licencia Apache 2.0 con NOTICE del modelo base: es necesario conservar y reproducir el aviso de Adjudex-4B v7 y verificar las licencias de los datasets de entrenamiento citados antes de un uso comercial.
- El repositorio no incluye texto de entrenamiento, lo que limita la auditoría de datos.
- El despliegue requiere código propio (`autojev`); no hay integración estándar con servidores de inferencia habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hdatf/hdatf-Decision-4B-ko-v1
- Repositorio de evaluación y reproducción: https://github.com/hdatf-admin/hdatf-Decision-4B-ko-v1
- Modelo base Adjudex-4B v7: https://huggingface.co/newsbang/adjudex-4b-v7
- Benchmark Korean Jev Decision Index v0.2: https://huggingface.co/datasets/bzantium/korean-jev-decision-index
- Modelo comparado nari-decision-9b: https://huggingface.co/blackmallangcow/nari-decision-9b
- Modelo comparado Kanana decide 3B: https://huggingface.co/kakaocorp/kanana-2-v-decide-3b-2611
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset KLUE: https://huggingface.co/datasets/klue/klue
- Dataset KorQuAD: https://huggingface.co/datasets/KorQuAD/squad_kor_v1
- Dataset MIRACL: https://huggingface.co/datasets/miracl/miracl
- Dataset NSMC: https://huggingface.co/datasets/e9t/nsmc
- Dataset Kobest: https://huggingface.co/datasets/skt/kobest_v1
