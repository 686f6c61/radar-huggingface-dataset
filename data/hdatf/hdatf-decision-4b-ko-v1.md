# Hdatf/hdatf-Decision-4B-ko-v1

## Resumen

hdatf-Decision-4B-ko-v1 es un modelo de decisión de 4B parámetros desarrollado por Hdatf, especializado en tareas de juicio y clasificación en coreano. A diferencia de un modelo generativo convencional, no produce texto libre: recibe una situación descrita en texto (y hasta cuatro imágenes) junto con un conjunto de opciones, y devuelve una distribución de probabilidad sobre esas opciones. Está afinado a partir de Adjudex-4B v7 (que a su vez se construye sobre Qwen3.5-4B) mediante tres ejecuciones LoRA de rango 16 que se promedian y fusionan.

El modelo cubre tres modalidades de decisión: elección múltiple (hasta 255 opciones), sí/no y puntuación en escalas de 2 a 10 niveles. Su relevancia práctica está en tareas de enrutamiento, triaje, moderación, evaluación automática (LLM-as-a-judge) y verificación de respuesta en RAG, donde se necesita una probabilidad calibrada en lugar de una generación abierta.

Declara una puntuación de 72,02 sobre las 82.452 preguntas del Korean Jev Decision Index v0.2 con el `score.py` oficial, superando según el autor a diez modelos de decisión coreanos públicos comparados en las mismas condiciones. El modelo tiene 4.539.265.536 parámetros y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B, vía Adjudex-4B v7), con adaptadores LoRA fusionados |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 (con NOTICE del modelo base) |
| Formato de pesos | safetensors |
| Pipeline | zero-shot-classification |
| Modalidad de entrada | texto + hasta 4 imágenes (PNG, JPEG, WEBP) |
| Salida | distribución de probabilidad sobre opciones (no genera texto) |
| Tamaño del repositorio | 9,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Adjudex-4B v7, un ajuste de Qwen3.5-4B, y se entrena con tres ejecuciones independientes de LoRA de rango 16 (semillas 21, 22 y 23) sobre datos de decisión en coreano; los adaptadores resultantes se promedian y se fusionan en los pesos base. La temperatura de probabilidad aplicada a la salida es de 2,5324. El modelo no genera texto: la cabeza de decisión produce una probabilidad por cada opción presentada.

Los datos de entrenamiento provienen de conjuntos coreanos como skt/kobest_v1, KorQuAD/squad_kor_v1, klue/klue, miracl/miracl y e9t/nsmc, según los metadatos de la model card. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset. El repositorio no incluye texto de entrenamiento, solo pesos y resultados de evaluación. La inferencia debe realizarse con el código original incluido en `source/src/autojev`.

## Capacidades

- Decisión de elección múltiple con hasta 255 opciones, devolviendo una probabilidad por opción.
- Decisión binaria sí/no (`noul`).
- Puntuación en escalas de 2 a 10 niveles (`score`).
- Entrada multimodal: acepta hasta cuatro imágenes junto con el texto de la situación.
- Juicio automático estilo LLM-as-a-judge sobre respuestas candidatas.
- Clasificación zero-shot y reranking de candidatos.
- Comprensión de coreano e inglés (el inglés se mantiene respecto al modelo base).
- No soporta generación de texto libre, tool calling ni razonamiento multi-paso en el sentido de un modelo generativo; su función es exclusivamente emitir probabilidades sobre opciones dadas.

## Casos de uso

- Reranking de candidatos de búsqueda por embeddings: dado un conjunto de documentos recuperados y una consulta, el modelo asigna probabilidad a cada candidato y permite reordenarlos; el área de recuperación (MIRACL coreano) subió de 56,74 en el modelo base a 67,92. El repositorio incluye `examples/rerank.py`.
- Verificación de respuesta en RAG: se presenta la pregunta y la respuesta generada como opciones sí/no para decidir si la respuesta es contestable con el contexto recuperado.
- Triaje y enrutamiento de consultas: clasificar una consulta entrante entre un conjunto acotado de departamentos o intenciones devolviendo la opción más probable.
- Moderación de contenido: evaluar textos o imágenes contra categorías predefinidas mediante decisión de elección múltiple o puntuación.
- Evaluación automática de respuestas (LLM-as-a-judge): comparar varias respuestas candidatas y seleccionar la preferida mediante probabilidad sobre opciones.
- Detección de duplicados en wikis o bases documentales: decidir si dos entradas son equivalentes mediante una pregunta sí/no.
- Selección de relaciones en ontologías: elegir la relación correcta entre entidades a partir de un conjunto cerrado de opciones.
- Clasificación de sentimiento y temas sobre reseñas coreanas (NSMC), con decisión de elección múltiple.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Métrica | Resultado |
|---|---|---|
| Korean Jev Decision Index v0.2 (82.452 ítems) | score oficial `score.py` | 72,02 |
| Korean Jev Decision Index v0.2 (muestra 2.102 ítems) | score | 72,53 |
| Área conocimiento y razonamiento (muestra) | score | 57,81 |
| Área comprensión del lenguaje (muestra) | score | 71,27 |
| Área recuperación y clasificación (muestra) | score | 71,03 |
| Área uso de herramientas (muestra) | score | 99,28 |
| Área preferencia de respuesta (muestra) | score | 68,00 |
| RTP-LX (toxicidad) | accuracy | 39,0 (base: 44,4) |
| KMMLU | accuracy | 59,2 (base: 59,7) |
| JevBench inglés (231 ítems) | aciertos | 192 vs 192 (igual que base) |

Comparativa declarada en la model card (muestra de 2.102 ítems):

| Modelo | Índice muestra | Índice completo | Conocimiento | Lenguaje | Recuperación | Herramientas | Preferencia |
|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 (thinking: high) | 82,68 | no medido | 97,59 | 78,04 | 55,63 | 100,00 | 78,67 |
| Claude Opus 5.5 (thinking: high) | 82,38 | no medido | 97,05 | 75,75 | 53,34 | 99,74 | 88,00 |
| GPT-6 Astra (reasoning: high) | 80,71 | no medido | 97,29 | 71,62 | 51,14 | 100,00 | 85,33 |
| hdatf-Decision-4B-ko-v1 | 72,53 | 72,02 | 57,81 | 71,27 | 71,03 | 99,28 | 68,00 |
| Jev 1.14 (API TypeSafe) | 68,02 | 67,75 | 60,28 | 66,29 | 45,06 | 100,00 | 80,00 |

El autor indica que la comparación con modelos de propósito general no permite ordenarlos entre sí por el tamaño de la muestra (diferencias de 0,30 a 1,97 puntos, dentro del margen de la muestra). Los archivos de predicciones y los resultados del `score.py` oficial están en el directorio `eval/` del repositorio de GitHub para permitir la reproducción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,54B parámetros en safetensors, en FP16 requiere aproximadamente 9 GB de pesos, y en cuantización de 8 bits o 4 bits bajaría de forma proporcional (estimación orientativa, no declarada por el autor).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: probablemente en modelos con 12 GB o más en FP16 y en 8 GB con cuantización, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: el autor indica servir el modelo con el código original de `source/src/autojev`. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, dado que la salida no es texto generativo sino probabilidades.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Índice Jev (completo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hdatf-Decision-4B-ko-v1 | 4,54B | no disponible | 72,02 | Apache 2.0 | Hugging Face |
| Adjudex-4B v7 (modelo base) | ~4B | no disponible | +4,39 puntos por debajo según bootstrap | no disponible | Hugging Face |
| nari-decision-9b | 9B | no disponible | +6,71 puntos por debajo según bootstrap | no disponible | no disponible |
| Jev 1.14 (TypeSafe) | no disponible | no disponible | 67,75 | propietaria (API) | API OpenRouter |

El autor declara superar a diez modelos de decisión coreanos públicos comparados con el mismo conjunto de ítems, el mismo `score.py` y la misma GPU. Los intervalos de confianza del bootstrap por conglomerados pareado indican +4,39 puntos sobre Adjudex-4B v7 (IC 95%: +3,40 a +5,44) y +6,71 sobre nari-decision-9b (IC 95%: +5,51 a +7,83) en la versión previa a la temperatura.

## Limitaciones y advertencias

- No genera texto libre: solo emite probabilidades sobre opciones proporcionadas, lo que limita su uso a tareas de clasificación y decisión.
- El rendimiento en juicio de toxicidad (RTP-LX) cae de 44,4 a 39,0 respecto al modelo base.
- KMMLU baja ligeramente, de 59,7 a 59,2, respecto al modelo base.
- El juicio sobre imágenes no se ha evaluado en ningún benchmark coreano, por lo que su calidad multimodal es incierta.
- El benchmark no tiene leaderboard oficial y no hay resultados de rescoring por terceros; la puntuación de 72,02 está declarada por el autor y no verificada de forma independiente.
- Los resultados en modelos de propósito general (Claude, GPT) proceden de una muestra de 2.102 ítems y no permiten establecer un ranking fiable frente a ellos.
- El modelo está optimizado para coreano; el inglés se mantiene pero no se mejora, y otros idiomas no están soportados de forma declarada.
- La licencia Apache 2.0 exige conservar el NOTICE del modelo base; deben revisarse las licencias de los datasets de entrenamiento para uso comercial.
- La longitud de contexto no está documentada, lo que dificulta planificar entradas largas en producción.
- El despliegue requiere el código propietario `autojev`; no se garantiza compatibilidad con los runners estándar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Hdatf/hdatf-Decision-4B-ko-v1
- Repositorio GitHub con predicciones y evaluación: https://github.com/hdatf-admin/hdatf-Decision-4B-ko-v1
- Modelo base Adjudex-4B v7: https://huggingface.co/newsbang/adjudex-4b-v7
- Benchmark Korean Jev Decision Index v0.2: https://huggingface.co/datasets/bzantium/korean-jev-decision-index
- Dataset skt/kobest_v1: https://huggingface.co/datasets/skt/kobest_v1
- Dataset KorQuAD/squad_kor_v1: https://huggingface.co/datasets/KorQuAD/squad_kor_v1
- Dataset klue/klue: https://huggingface.co/datasets/klue/klue
- Dataset miracl/miracl: https://huggingface.co/datasets/miracl/miracl
- Dataset e9t/nsmc: https://huggingface.co/datasets/e9t/nsmc
