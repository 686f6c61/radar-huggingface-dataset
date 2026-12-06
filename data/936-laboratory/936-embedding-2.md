# 936-laboratory/936-embedding-2

## Resumen

936-embedding-2 es un codificador de recuperación de información en chino desarrollado por 936-laboratory, publicado como vista previa de investigación (research preview) con licencia MIT. Se trata de un transformer denso de 6 capas y 13.222.400 parámetros que genera vectores de 384 dimensiones, diseñado específicamente para tareas de similitud semántica y recuperación (retrieval) sobre texto en chino. El modelo se distribuye junto con su tokenizador, código de inferencia y pesos en formato safetensors.

El modelo parte de un checkpoint de aprendizaje contrastivo con pares humanos (`arm5-human-20261128`) y se somete a un proceso de destilación desde `BAAI/bge-base-zh-v1.5` sobre un conjunto de 200.000 pares. El punto de publicación corresponde al step 1000 del proceso de destilación, que fue seleccionado como el mejor checkpoint sobre el conjunto de desarrollo congelado, aunque el entrenamiento se detuvo en el step 1870.

La relevancia de esta ficha es principalmente metodológica y de transparencia: el propio autor declara que el modelo no supera el umbral de publicación pre-registrado (`quality_accepted=false`), rinde por debajo de BM25 y del modelo de la generación anterior, y desaconseja explícitamente su uso en producción. Es, por tanto, un artefacto de investigación útil para estudiar dinámicas de destilación y protocolos de evaluación, no un modelo listo para despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder denso (6 capas, hidden 256, FFN 1024, 4 cabezas de atención) |
| Parámetros totales | 13.222.400 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de entrada (máximo de posición 384) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; sin variantes GGUF/AWQ/GPTQ documentadas) |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (más `config.json`, `tokenizer.json`, `release.json`, código Python) |

Detalles adicionales de configuración: vocabulario BPE de 32.000 tokens, embeddings de entrada y salida atados (tied embeddings), codificación posicional absoluta aprendida, Pre-LN con RMSNorm, activación GELU, pooling por media excluyendo PAD/CLS/SEP, proyección lineal 256→384 y normalización L2. Dimensión de salida: 384.

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder compacto de 6 capas con dimensión oculta 256, FFN de 1024 y 4 cabezas de atención, muy alejado de los tamaños habituales en modelos de embeddings de recuperación (que suelen situarse entre 100M y 500M de parámetros). El modelo produce embeddings de 384 dimensiones mediante pooling por media (excluyendo tokens especiales), una proyección lineal de 256 a 384 y normalización L2, de modo que la similitud coseno equivale al producto escalar.

El entrenamiento combina varias señales: inicialización desde el checkpoint `arm5-human-20261128` (resultado de aprendizaje contrastivo con pares humanos), destilación desde `BAAI/bge-base-zh-v1.5` (768 dimensiones, sin instrucciones, pooling CLS, con vectores del profesor precalculados offline) y una función objetivo compuesta por InfoNCE (escala 20, cola de 4.096), regresión coseno hacia el profesor, KL intra-lote (T=2, escala del profesor 20) y un 10% de MLM replay. El conjunto de destilación contiene 200.000 pares: 111.127 pares reales pregunta-web (MIRACL zh train, DuRetrieval, T2Retrieval, con negativos difíciles), 2.045 pares de preguntas humanas y 86.828 pares débiles de Wikipedia depurados.

La configuración de entrenamiento incluye lote efectivo de 64 (micro-lote 32 × acumulación 2), learning rate máximo de 2e-5 (2e-4 en la capa de proyección), warmup del 3%, weight decay 0.01, gradient clipping 1.0 y semilla 1314. El plan era de 3.125 pasos, pero el entrenamiento se detuvo en el paso 1870 tras un retroceso en el paso 1500. Todo el proceso se ejecutó en una única GPU de portátil con 4 GB de VRAM (NVIDIA MX130), tardando aproximadamente 64 minutos hasta el paso 1000. No se documenta el número total de tokens procesados.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación (feature-extraction), con salida de 384 dimensiones normalizada en L2.
- Recuperación monolingüe en chino: emparejamiento pregunta-documento y documento-documento.
- Soporte de negativos difíciles en entrenamiento, lo que en principio mejora la discriminación en recuperación densa.
- Manejo de texto en chino simplificado; el tokenizador es BPE con vocabulario de 32.000 entradas.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso: es un encoder puro, no un modelo generativo.
- No soporta visión, audio ni modo de razonamiento (thinking).
- Capacidad multilingüe: no disponible; solo chino.
- Integración con `text-embeddings-inference` como pipeline declarado, aunque no se documentan configuraciones oficiales.

## Casos de uso

- Estudio de dinámicas de destilación: el modelo permite reproducir el protocolo de destilación desde un profesor de 768 dimensiones a un estudiante de 256, comparando checkpoints intermedios (steps 500, 1000, 1500) sobre un dev congelado, útil para investigación sobre cuándo y por qué la destilación degrada el rendimiento.
- Baseline de recuperación densa en chino para experimentos académicos: sirve como referencia de "modelo pequeño denso" frente a BM25 y a modelos de mayor tamaño (bge-small-zh, gte-base-zh) en conjuntos como DuRetrieval o MIRACL zh.
- Análisis de sesgo de idioma y variante: el modelo documenta una caída de nDCG@10 de 0.5200 a 0.2766 al convertir las consultas a chino tradicional, lo que lo convierte en un caso de estudio para evaluar robustez ante variantes ortográficas.
- Evaluación de anisótropía en espacios de embeddings: el autor señala una anisótropía marcada y cosenos elevados entre documentos, lo que permite investigar técnicas de calibración o whitening sobre un modelo pequeño y rápido de entrenar.
- Prototipado educativo en hardware modesto: al entrenarse en una GPU de 4 GB, el modelo es adecuado para docencia y experimentación en entornos con recursos limitados, incluyendo la reproducción completa del pipeline de destilación.
- Pruebas de integración de pipelines de embeddings: sirve para validar infraestructura de extracción de características (formato safetensors, tokenizador, código de inferencia) antes de sustituir por un modelo listo para producción.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de desarrollo congelado (125 consultas únicas × 1.000 candidatos), con normalización a chino simplificado mediante `zhconv`, relevancia binaria y nDCG@10:

| Dataset | nDCG@10 | Recall@1 | Recall@10 | MRR@10 |
|---|---:|---:|---:|---:|
| Dev congelado (125 × 1.000) | 0.5200 | 0.2172 | 0.6516 | 0.5468 |
| Consultas en chino tradicional (mismos candidatos) | 0.2766 | 0.0805 | 0.3922 | 0.2836 |
| DuRetrieval dev (2.000 × 100.001) | 0.1140 | 0.0335 | 0.1145 | 0.2038 |

Comparación por etapas sobre el mismo dev congelado (misma arquitectura de 13.222.400 parámetros):

| Checkpoint | Etapa | nDCG@10 |
|---|---|---:|
| 936-embedding-2-base | Preentrenamiento MLM | 0.1893 |
| arm5-human-20261128 | Contrastivo con pares humanos | 0.5381 |
| distill step 500 | Destilación intermedia | 0.5097 |
| distill step 1000 | Punto de publicación | 0.5200 |
| distill step 1500 | Punto de retroceso | 0.4901 |

Referencias de tamaño (no comparables en parámetros, mismo dev y protocolo):

| Modelo | Parámetros | Dimensión | nDCG@10 |
|---|---:|---:|---:|
| bge-small-zh-v1.5 | 23,95M | 512 | 0.9202 |
| gte-base-zh | aprox. 102M | 768 | 0.9311 |
| bge-base-zh-v1.5 | 102,27M | 768 | 0.9548 |
| 936-1-embed (vista previa) | 8.448 (híbrido léxico) | 8.448 | 0.8355 |

Diferencias por consulta: frente a BM25, −0.2406 (IC 95%: −0.3160 a −0.1636); frente al modelo de la generación anterior, −0.2556 (IC 95%: −0.3283 a −0.1800). Desglose por grupo en el dev congelado: baja superposición léxica ≤0.3, n=38, nDCG@10 0.5406; alta superposición >0.3, n=87, nDCG@10 0.5111; muy baja ≤0.2, n=22, nDCG@10 0.4833; subconjunto de 31 consultas donde BM25 es más débil, nDCG@10 0.4165.

## Requisitos de hardware

- VRAM para inferencia: el modelo tiene 13,2M de parámetros; en fp32 ocupa aproximadamente 53 MB de pesos, en fp16 unos 26 MB y en int8 unos 13 MB. Con activaciones y overhead de runtime, cabe holgadamente en cualquier GPU con 1 GB o más.
- GPU recomendadas: cualquier GPU moderna, incluidas GTX 1650, RTX 3060, RTX 4090, A100 o H100. El entrenamiento se realizó en una NVIDIA MX130 de 4 GB, lo que da una idea del perfil de recursos.
- GPU de consumo: sí, cabe en todas las GPU de consumo actuales e incluso en CPU. El ejemplo de la model card se ejecuta en `device="cpu"`.
- Opciones de despliegue: el paquete incluye `inference.py` con funciones `load` y `embed` para PyTorch. El pipeline declarado es `text-embeddings-inference`, aunque no se documenta una configuración oficial. No se publican variantes GGUF, por lo que llama.cpp u Ollama no están soportados de forma nativa sin conversión.
- Latencia y throughput: no disponibles. Dado el tamaño (6 capas, 256 de dimensión oculta) y la longitud máxima de 256 tokens, se espera una latencia muy baja en GPU y aceptable en CPU, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Dimensión | Contexto | nDCG@10 (dev congelado) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| 936-embedding-2 | 13,22M | 384 | 256 | 0.5200 | MIT | Hugging Face (vista previa) |
| bge-small-zh-v1.5 | 23,95M | 512 | 512 | 0.9202 | MIT | Hugging Face |
| bge-base-zh-v1.5 | 102,27M | 768 | 512 | 0.9548 | MIT | Hugging Face |
| gte-base-zh | aprox. 102M | 768 | 512 | 0.9311 | MIT | Hugging Face |

La comparación debe interpretarse con cautela: los tres modelos de referencia tienen entre 2 y 8 veces más parámetros y fueron evaluados con el mismo protocolo sobre el dev congelado, pero no son equivalentes en tamaño. Aun así, la diferencia de rendimiento es sustancial (0.52 frente a 0.92-0.95), y el propio autor reconoce que el modelo no alcanza el umbral de 0.60 fijado antes del entrenamiento.

## Limitaciones y advertencias

- Vista previa de investigación con `quality_accepted=false`: no debe usarse en producción para recuperación, según indicación explícita del autor.
- El nDCG@10 en el dev congelado (0.5200) queda por debajo del umbral pre-registrado de 0.60 en el agregado y en los grupos de baja (0.5406) y alta (0.5111) superposición léxica.
- La destilación no supera al checkpoint de inicialización `arm5-human-20261128` (0.5381), lo que indica que el proceso de destilación degradó el rendimiento en este caso.
- El dev congelado comparte origen con el corpus de entrenamiento y no constituye un test independiente; el test sellado no ha sido evaluado.
- Solo admite chino; no hay soporte multilingüe documentado.
- Degradación severa con chino tradicional: el nDCG@10 cae de 0.5200 a 0.2766 al convertir las consultas.
- Límite de entrada de 256 tokens; textos más largos se truncan, lo que puede perder información relevante en documentos extensos.
- Anisótropía marcada en el espacio de representaciones, con cosenos elevados entre documentos, lo que puede inflar similitudes espurias.
- Diferencias negativas frente a BM25 (−0.2406) y frente a la generación anterior (−0.2556), con intervalos de confianza que no cruzan cero.
- Riesgo de alucinación no aplicable en sentido generativo (es un encoder), pero sí riesgo de recuperaciones irrelevantes por la baja calidad medida.
- La licencia MIT permite uso comercial, pero el estado de vista previa y los resultados negativos hacen desaconsejable cualquier despliegue productivo.
- No se publican variantes cuantizadas ni formatos alternativos de pesos, lo que limita opciones de despliegue fuera de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/936-laboratory/936-embedding-2
- Profesor de destilación: https://huggingface.co/BAAI/bge-base-zh-v1.5
- Modelo de referencia bge-small-zh-v1.5: https://huggingface.co/BAAI/bge-small-zh-v1.5
- Modelo de referencia gte-base-zh: https://huggingface.co/thenlper/gte-base-zh
- Conjunto MIRACL (zh): https://huggingface.co/datasets/miracl/miracl
- Documentación de text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference
