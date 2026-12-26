# dschauhan08/Nanbeige4.3-3B-ACOER

## Resumen

Nanbeige4.3-3B-ACOER es un ajuste fino (post-entrenamiento) del modelo base Nanbeige4.3-3B, desarrollado por el usuario dschauhan08. Se trata de un modelo de generación de texto de tipo transformer con arquitectura "looped-transformer": 22 capas físicas que se aplican dos veces, lo que da 44 capas efectivas, y un total de aproximadamente 4,17 mil millones de parámetros en los pesos completos. El modelo está orientado a razonamiento y matemáticas.

El ajuste se realizó en dos fases sobre el modelo base: primero un SFT (fine-tuning supervisado) de compresión de trayectorias durante una epoch completa (257 pasos), y después un entrenamiento de refuerzo con verificación de recompensas (RLVR) mediante DAPO-ACOER con política on-policy, regularización de longitud adaptativa a la dificultad y una protección de ventaja "0/4". Todo el entrenamiento se llevó a cabo en 2 GPUs Tesla T4.

Es relevante ahora porque demuestra un pipeline de RLVR completo y reproducible sobre un modelo de 3-4B en hardware de consumo, con mejoras reportadas tanto en precisión en matemáticas (20,0 % frente a 16,7 % del base en un conjunto de 60 prompts) como en eficiencia de razonamiento (un 26,1 % menos de tokens en las etiquetas think). El modelo se publica con licencia Apache 2.0 y pesos BF16 fusionados en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (22 capas fisicas x 2 loops = 44 capas efectivas) |
| Parametros totales | 4.169.800.704 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos BF16 fusionados, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Nanbeige4.3-3B: un transformer con bucle interno de 22 capas físicas aplicadas dos veces (44 capas efectivas), lo que permite mayor profundidad efectiva sin aumentar el número de parámetros. Los pesos publicados son la fusión completa en BF16 del adaptador `dschauhan08/Nanbeige4.3-3B-Compressed-ACOER-LoRA` (rsLoRA de rango 16 aplicado sobre 154 capas lineales fusionadas).

El post-entrenamiento consta de dos etapas: Stage-1 SFT de compresión de trayectorias durante una epoch completa (257 pasos), y Stage-2 RLVR on-policy con DAPO-ACOER, regularización de longitud adaptativa a la dificultad y una protección de ventaja 0/4, detenido en el paso 70. El procedimiento se ejecutó sobre 2 GPUs Tesla T4. Se reporta una reducción del 23,9-26,1 % en la longitud de las etiquetas think (2.486 tokens frente a 3.363 del base) y una mejora de 1,62x en precisión por cada 1.000 tokens de razonamiento.

## Capacidades

- Generación de texto en inglés con soporte conversacional (pipeline `text-generation`).
- Razonamiento matemático con modo de razonamiento explícito mediante etiquetas think, con trayectorias más cortas que el modelo base.
- Resolución de problemas complejos de competición (se reportan resultados en AIME 2026).
- Entrenado con RLVR (recompensa verificable en matemáticas), lo que favorece respuestas verificables y autocontenidas.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está específicamente post-entrenado con RLVR en dominios de matemáticas y rinde en problemas tipo AIME; adecuado para pipelines de evaluación de razonamiento donde se necesita precisión verificable.
- Generación de soluciones paso a paso con presupuesto de tokens acotado: la compresión de trayectorias aprendida en Stage-1 reduce la longitud de las etiquetas think, útil en aplicaciones con límites estrictos de contexto o coste por token.
- Tutoría matemática automatizada: puede generar explicaciones paso a paso en inglés con razonamiento interno visible (etiquetas think), útil en entornos educativos de habla inglesa.
- Evaluación de técnicas de RLVR: sirve como referencia reproducible del pipeline DAPO-ACOER para investigadores que quieran estudiar regularización de longitud y protección de ventajas en modelos pequeños.
- Despliegue en hardware limitado: con ~4,17B parámetros en BF16 puede ejecutarse en GPUs de consumo con cuantización (no se publican versiones GGUF pero los pesos safetensors permiten conversión), útil para prototipado en single-GPU.
- Fine-tuning adicional sobre razonamiento: al ser un merged de un LoRA sobre un base pequeño y con licencia Apache 2.0, es una base práctica para continuar entrenando tareas matemáticas o de razonamiento específicas.
- Benchmark interno de eficiencia de razonamiento: su métrica acc/1k think sirve para medir coste-eficacia de modelos frente al baseline Nanbeige4.3-3B.

## Benchmarks y rendimiento

| Benchmark | Nanbeige4.3-3B-ACOER | Nanbeige4.3-3B (base) |
|---|---|---|
| Held-out 60-prompt math (cap=4096, greedy, exact match) | 20,0 % | 16,7 % |
| Longitud media de etiquetas think (held-out) | 2.486 tokens | 3.363 tokens (-26,1 %) |
| Precision por 1.000 tokens think | 1,62x respecto al base | 1,00x |
| AIME 2026 (FP16, T=0.6, top_p=0.95, cap=12K) | 71,7 % avg@2 (43/60); 72,9 % excl. 1 timeout | no disponible |
| AIME 2026 pass@2 | 83,3 % (25/30) | no disponible |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,4 GB en BF16 (tamaño del repo); con cuantización a 8 bits ~4,2 GB y a 4 bits ~2,1 GB (estimación segun 4,17B parámetros, no publicada por el autor).
- GPUs recomendadas: entrenado en 2x Tesla T4 (16 GB cada una); para inferencia BF16 se necesita al menos una GPU con 10-12 GB (RTX 3080/4070 o superior, A10, L4). A100/H100 no son necesarias pero aceleran la inferencia.
- Consumer GPU: sí cabe en placas de 16 GB o más en BF16; en 8 GB mediante cuantización (p. ej. RTX 3060 Ti/4060 Ti).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requisito del código personalizado). No se documentan soporte verificado para vLLM, llama.cpp, Ollama ni TGI; al no haber versiones GGUF publicadas, llama.cpp requeriría conversión propia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-ACOER | 4,17B | no disponible | 20,0 % held-out math; 71,7 % AIME 2026 avg@2 | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B (base) | no disponible (~3-4B) | no disponible | 16,7 % held-out math; 3.363 tokens think | no disponible | Hugging Face |
| Alternativas de ~3-4B con RLVR matematico | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos comparativos directos frente al modelo base del mismo autor; no hay en la información proporcionada datos de modelos externos equivalentes.

## Limitaciones y advertencias

- Solo soporta inglés (language: en); no se garantiza el rendimiento en castellano u otros idiomas.
- Mayor riesgo de alucinación en problemas fuera del dominio matemático del RLVR; el ajuste se centró en matemáticas.
- Precisión absoluta moderada en el conjunto held-out (20,0 %), incluso en dominio matemático; no es un modelo generalista fiable.
- Licencia Apache 2.0 permite uso comercial, pero se requiere `trust_remote_code=True` y revisar el código personalizado del repositorio antes de desplegarlo en producción.
- No se publica longitud de contexto, tipos de cuantización ni benchmarks generales (MMLU, HumanEval, GSM8K), lo que limita la evaluación completa.
- Modelo con 0 descargas y 0 likes en el momento de la publicación: sin validación de la comunidad.
- Prompt de evaluación AIME 2026 con un timeout (resultado 72,9 % excluyéndolo); los parciales de 43/60 y 25/30 son muestras pequeñas.
- Los resultados de AIME dependen de configuración de muestreo específica (T=0.6, top_p=0.95, cap=12K); fuera de esos ajustes pueden variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dschauhan08/Nanbeige4.3-3B-ACOER
- Adaptador LoRA fuente: dschauhan08/Nanbeige4.3-3B-Compressed-ACOER-LoRA
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la busqueda web.
