# JackHsieh/TRIP.round-1.thinker.Qwen3-4B.160M.statML-arxiv

## Resumen

TRIP.round-1.thinker.Qwen3-4B.160M.statML-arxiv es un ajuste fino por refuerzo (RL) del modelo base Qwen3-4B, publicado por el usuario JackHsieh. No es un modelo conversacional de uso general: ha sido entrenado específicamente como generador de "notas de pensamiento" (thought generator) en el marco de un proyecto denominado TRIP/prestar. El modelo recibe un prefijo de documento y produce un párrafo general que anticipa el contenido que viene a continuación, con el modo de razonamiento desactivado.

El entrenamiento se realizó con 2.176 pasos de RL usando RLOO con 8 muestras por prompt, pérdida CISPO y un rewarder congelado de 160M de parámetros que puntúa la verosimilitud del sufijo real del documento condicionada a la nota generada. El checkpoint publicado corresponde al mejor paso de validación (paso 2176). La mejora sobre el modelo de partida es modesta pero medible en la métrica interna de log-probabilidad media por token.

Con 4.022 millones de parámetros y pesos en fp32, el repositorio ocupa 16,1 GB y puede servirse en bf16 con vLLM. Su relevancia es acotada: es una pieza de un pipeline de investigación sobre generación de notas y preentrenamiento condicionado, no un modelo listo para producto. La licencia no está declarada en la información disponible, lo que supone un riesgo para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basada en Qwen3-4B) |
| Parámetros totales | 4.022.468.096 (4,02B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B, no confirmada) |
| Tipos de cuantización | no disponible (pesos publicados en fp32; servible en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (fp32 en la raíz del repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only denso de 4,02B de parámetros. Sobre él se aplicó un ajuste por RL cuyo objetivo no es seguir instrucciones ni conversar, sino generar una nota de párrafo general que maximice la probabilidad del sufijo real de un documento. El rewarder es un modelo congelado de 160M de parámetros (derivado de Qwen3-4B-Base con CPT sobre statML-arxiv) que recibe la nota envuelta en etiquetas de nota y el prefijo del documento, y devuelve la log-probabilidad por token del sufijo verdadero.

El algoritmo de entrenamiento usa RLOO con 8 muestras por prompt, 64 prompts por paso, temperatura 1 y top_p 1, con parada en EOS y un límite de 2.560 tokens. La recompensa es la recompensa por token menos una penalización lineal por longitud (de 0 a 2.048 tokens a 0,1 a 2.560 tokens). La pérdida es CISPO, con learning rate 3e-7 y sin término KL. Los datos de RL son los 256 documentos que el rewarder nunca vio (`train[38656:38912]`), usando todos los fragmentos con stride 1. El entrenamiento se ejecutó en 8 × H100 80 GB en Nebius. La generación debe hacerse con la plantilla `prestar/general-paragraph-nothink-prefill.jinja`, que desactiva el razonamiento y prefija la respuesta con "The text"; la plantilla de chat estándar de Qwen3 no es la adecuada.

## Capacidades

- Generación de notas de pensamiento: produce un párrafo general que anticipa el contenido de un documento a partir de su prefijo.
- Generación de texto condicionada a prefijo, con modo de razonamiento desactivado por plantilla.
- Continuación de documentos con estilo y estructura de artículos de estadística y machine learning (dominio statML-arxiv).
- Salida controlada por plantilla: la respuesta se prefija con "The text" y se detiene en EOS o en el límite de tokens.
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso de forma documentada.
- Capacidades multilingües: no documentadas.
- Capacidades especiales: ninguna adicional (sin visión, sin audio).

## Casos de uso

- Investigación sobre generación de notas: usar el modelo para producir notas de párrafo general sobre prefijos de documentos y evaluar su utilidad como representación intermedia en pipelines de preentrenamiento condicionado.
- Preentrenamiento condicionado por notas: generar notas con este modelo e insertarlas como contexto en el entrenamiento de modelos predictores, replicando el esquema del rewarder del proyecto.
- Evaluación de rewarders: emplear las notas generadas como entradas para probar y comparar modelos rewarders de sufijo condicional en tareas de modelado de lenguaje.
- Análisis de dominio statML-arxiv: generar resúmenes anticipatorios de fragmentos de artículos de estadística y machine learning para estudiar la coherencia de las notas frente al texto real.
- Reproducción de experimentos de RL: servir el checkpoint con vLLM en bf16 y reproducir las métricas de validación publicadas (log-probabilidad media por token de −1,206679) sobre la cuadrícula de test indicada.
- Estudio de dinámica de RL: comparar este checkpoint (paso 2176) con el modelo base (paso 0) para medir el efecto del ajuste por refuerzo sobre la generación de notas, usando la diferencia de métrica reportada.
- Generación de datos sintéticos de notas: producir pares prefijo-nota para aumentar datasets de entrenamiento en tareas de anticipación de contenido.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas internas de validación del proyecto, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Métrica | Modelo base (paso 0) | Este checkpoint (paso 2176) |
|---|---|---|
| Log-probabilidad media por token del sufijo (sin penalización de longitud) | −1,20972 | −1,206679 |
| Métrica con penalización de longitud (W&B `val-core/.../reward/mean@1`) | no disponible | −1,206716 |
| Longitud media de completado (validación, T=1, top_p=1) | no disponible | 702 tokens (std 132, mín. 349) |
| Completados que alcanzan el límite de 2.560 tokens | no disponible | 0,037 % |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 16 GB solo para pesos, más memoria para activaciones y caché KV.
- VRAM estimada en bf16: en torno a 8 GB para pesos, más overhead; viable en GPUs consumer de 16 GB o superiores.
- GPU recomendadas: H100 80 GB o A100 40/80 GB para servir en producción o procesar lotes grandes; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bf16 con lotes pequeños.
- Cabe en GPU consumer: sí, en bf16 en tarjetas de 16-24 GB; en cuantizaciones de 8 o 4 bits no documentadas, previsiblemente en 8-12 GB.
- Opciones de despliegue: vLLM (soporta servir los pesos en bf16), transformers; llama.cpp, Ollama y TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles. El entrenamiento usó 8 × H100 80 GB, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRIP.round-1.thinker.Qwen3-4B.160M.statML-arxiv | 4,02B | no disponible | RL para generación de notas (dominio statML-arxiv) | no disponible | Hugging Face |
| Qwen/Qwen3-4B | 4,02B | no disponible en esta ficha | Modelo base conversacional y de razonamiento | no disponible | Hugging Face |
| JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.160M.statML-arxiv | 160M (rewarder) | no disponible | Rewarder de sufijo condicional | no disponible | Hugging Face |

La comparación con modelos de propósito general no es directa: este checkpoint está especializado en una tarea estrecha y no compite en benchmarks estándar con Qwen3-4B ni con otros modelos de 4B.

## Limitaciones y advertencias

- Especialización extrema: solo genera notas de párrafo general sobre prefijos de documentos del dominio statML-arxiv; no es un modelo conversacional ni de instrucciones.
- Requiere una plantilla específica (`prestar/general-paragraph-nothink-prefill.jinja`); usar la plantilla estándar de Qwen3 produce resultados fuera de distribución.
- Licencia no declarada: no hay autorización explícita para uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no documentados: el entrenamiento se realizó sobre un corpus de arXiv en inglés, por lo que el rendimiento en castellano es incierto.
- Riesgo de alucinación: el modelo genera texto anticipatorio que puede no corresponder con el sufijo real; su utilidad se mide estadísticamente, no por corrección factual.
- Mejora modesta sobre el modelo base: la diferencia en la métrica interna es de aproximadamente 0,003 puntos, por lo que el beneficio práctico es limitado.
- No incluye el checkpoint reanudable de verl (estado del optimizador, posición del dataloader): no sirve para continuar el RL.
- Sesgos: no documentados; al derivar de Qwen3-4B y de un corpus de arXiv, puede heredar sesgos del modelo base y del dominio científico.
- Longitud de contexto no confirmada: aunque Qwen3-4B soporta ventanas amplias, no se especifica en esta ficha qué contexto admite este ajuste.
- Uso en producción no recomendado sin validación adicional: es una pieza de investigación, no un modelo de producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/TRIP.round-1.thinker.Qwen3-4B.160M.statML-arxiv
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Rewarder del proyecto: https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.160M.statML-arxiv
- Proyecto W&B: `prestar-RL` (run `.../train=iid160M-heldout256.38656-38912/lr=3e-07-kl=0.0-lenpen2048-2560-0.1`), sin URL directa en la información disponible
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada
