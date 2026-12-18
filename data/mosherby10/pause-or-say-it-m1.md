# mosherby10/pause-or-say-it-m1

## Resumen

`mosherby10/pause-or-say-it-m1` es un conjunto de cinco adaptadores LoRA (PEFT) sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct` que convierten transcripciones de expresiones matematicas habladas en ingles a LaTeX valido. Forma parte del proyecto *Pause or Say It* y su objetivo es evaluar si las etiquetas de prosodia (pausas y tono fundamental F0) extraidas del audio mejoran la desambiguacion de notacion matematica hablada, un problema donde la puntuacion implicita del habla (por ejemplo, una pausa antes de "over") determina la estructura de fracciones, potencias y raices.

Los cinco adaptadores corresponden a condiciones experimentales: `none` (solo palabras, control textual), `pauses` (etiquetas de pausa), `f0` (etiquetas de tono fundamental), `full` (ambas) y `shuffled` (control con etiquetas permutadas aleatoriamente, no destinado a uso real). El modelo base tiene 1.5B parametros, contexto de 32K tokens segun la ficha de Qwen2.5, y los adaptadores se entrenaron con LoRA r=16 sobre `q_proj` y `v_proj` durante 2 epocas con 15.530 clips del split `equations_train` del dataset Speech2Latex.

Es relevante como caso de estudio metodologico: los resultados publicados muestran que las etiquetas de prosodia reales reducen el character error rate del LaTeX (de 0.503 a 0.369 en `s2l_eval`), pero no mejoran la exactitud simbolica respecto al control textual, y las diferencias no son estadisticamente significativas con las muestras disponibles. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptadores LoRA (PEFT) |
| Parametros totales | 1.5B en el modelo base; adaptadores LoRA r=16, alpha=32 sobre `q_proj` y `v_proj` (parametros del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5-1.5B-Instruct; entrenamiento con max_length 256 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (compatible con las cuantizaciones del modelo base: fp16, int8, int4 via herramientas estandar) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros. Sobre el se aplican cinco adaptadores LoRA independientes con rango 16, alpha 32 y dropout 0.05 en las proyecciones `q_proj` y `v_proj`. Cada adaptador se entrena con 2 epocas, batch size 8, learning rate 2e-4, precision fp16, semilla 42 y longitud maxima de 256 tokens, en una unica Tesla T4 (29 a 42 minutos por adaptador).

Los datos de entrenamiento son 15.530 clips de grabaciones humanas en ingles del split `equations_train` del dataset Speech2Latex (CC BY 4.0), tras eliminar toda formula, pronunciacion, frase y hablante presentes en los conjuntos de evaluacion del proyecto. La entrada es la pronunciacion de referencia y el objetivo es el LaTeX de referencia. Las etiquetas de prosodia se generan alineando palabras con el audio mediante CTC forced alignment (`facebook/wav2vec2-base-960h`), con audio remuestreado a 16 kHz; la pausa se mide como silencio tras la palabra (umbral fijo de 80 ms) y el F0 como la media de la palabra con Praat, z-scored por hablante (umbral de 1 desviacion estandar). El formato de etiqueta es del tipo `over <f0 high> <pause 320ms> two`, con la etiqueta F0 primero y sin etiqueta de pausa tras la ultima palabra. Cada carpeta incluye `run_metadata.json`, `training_history.json` y `training_overlap_check.json` con 0 filas solapadas.

## Capacidades

- Conversion de transcripciones de matematicas habladas en ingles a expresiones LaTeX.
- Interpretacion de etiquetas de prosodia textualizadas: pausas (`<pause Xms>`) y tono fundamental (`<f0 high>` / `<f0 low>`).
- Desambiguacion de ambito en fracciones, potencias, raices y funciones a partir de pausas y agrupaciones explicitas.
- Generacion de texto condicionada a un prompt fijo con instruccion de sistema, transcripcion y prefijo `LaTeX:`.
- Decodificacion greedy determinista (el autor recomienda `do_sample=False`).
- No dispone de tool calling, capacidades de agente, vision ni audio directo: el audio debe preprocesarse externamente para generar las etiquetas.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Prototipado de asistentes de dictado matematico: el adaptador `full` o `pauses` puede recibir transcripciones de un ASR (por ejemplo Whisper-large-v3) con etiquetas de pausa insertadas para producir LaTeX en un editor de formulas, aprovechando que las pausas reales reducen el character error rate del LaTeX.
- Investigacion sobre prosodia y desambiguacion: los cinco adaptadores permiten reproducir el experimento de ablacion (control textual, pausas, F0, ambas y etiquetas permutadas) con el mismo prompt y el mismo dataset.
- Generacion de datasets sinteticos de LaTeX a partir de corpus hablados: el adaptador `none` sirve como linea base textual para etiquetar clips de Speech2Latex u otros corpus similares.
- Evaluacion de pipelines ASR + post-corrector: el modelo se integra como etapa final de un pipeline donde el ASR produce texto y un alineador CTC anade etiquetas de pausa antes de la conversion a LaTeX.
- Docencia e investigacion en procesamiento de habla: el repositorio incluye metadatos de entrenamiento y comprobaciones de solapamiento que facilitan la replicacion en una sola GPU T4.
- Analisis de robustez de adaptadores LoRA: la condicion `shuffled` permite estudiar si el modelo aprende a ignorar etiquetas sin informacion, comparando CER frente a `none` y `full`.

## Benchmarks y rendimiento

Los resultados publicados por el autor miden exactitud simbolica (igualdad matematica del LaTeX con la referencia) y character error rate (CER) del LaTeX, usando transcripciones de Whisper-large-v3 sobre los splits congelados de notacion ambigua del proyecto:

| Condicion | dev (15 clips) | s2l_eval (18 clips) | s2l_eval CER |
|---|---:|---:|---:|
| `none` | 0.867 | 0.444 | 0.503 |
| `pauses` | 0.733 | 0.389 | 0.394 |
| `f0` | 0.800 | 0.389 | 0.379 |
| `full` | 0.867 | 0.389 | 0.369 |
| `shuffled` | 0.867 | 0.389 | 0.484 |

El autor indica que ningun adaptador con etiquetas supera al control textual en exactitud simbolica; las diferencias equivalen a uno o dos clips y no son significativas (McNemar, p de Holm = 1.0). En CER, las etiquetas reales si reducen el error (`full` menos `none`: -0.134, IC 95% [-0.231, -0.032]) mientras que las permutadas no (-0.018, IC 95% [-0.091, +0.051]). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en fp16 para el modelo base de 1.5B mas el adaptador LoRA; alrededor de 1-2 GB con cuantizacion de 4 bits (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: el autor entreno en una Tesla T4; para inferencia son suficientes GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o cualquier GPU con 6 GB o mas de VRAM en fp16.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas en fp16 y con 4 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: carga mediante `peft` y `transformers` (procedimiento documentado por el autor); el modelo base puede servirse con vLLM, TGI o llama.cpp, aunque los adaptadores LoRA requieren soporte especifico de PEFT en el servidor elegido.
- Latencia y throughput: no disponibles en la informacion proporcionada; el prompt fijo y la decodificacion greedy con `max_new_tokens=96` limitan la generacion a respuestas cortas.

## Comparativa con modelos similares

No hay modelos directamente comparables publicados en la informacion disponible (adaptadores LoRA especificos para post-correccion de transcripciones matematicas habladas a LaTeX). Como referencia del modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pause-or-say-it-m1 (adaptadores sobre Qwen2.5-1.5B-Instruct) | 1.5B + LoRA | 32K (base) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32K | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3B | 32K | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1.2B | 128K | Llama 3.2 Community License | Hugging Face |

La comparativa de rendimiento frente a alternativas no esta disponible porque el autor solo reporta resultados internos del proyecto sobre sus propios splits.

## Limitaciones y advertencias

- Los conjuntos de evaluacion son muy pequenos (15 y 18 clips), por lo que los resultados son evidencia debil en cualquier direccion.
- Solo ingles y entrenado con expresiones matematicas leidas de un unico corpus (Speech2Latex); la generalizacion a otros dominios o acentos no esta validada.
- Los adaptadores esperan exactamente el prompt documentado (`<instruction>\nSpoken: <transcript>\nLaTeX:`), decodificacion greedy y el formato de etiquetas descrito; cualquier variacion degrada la salida.
- Las etiquetas deben generarse con el mismo alineador (`facebook/wav2vec2-base-960h`), audio a 16 kHz y los mismos umbrales (80 ms y 1 desviacion estandar); etiquetas de otro alineador o umbral no coinciden con lo visto en entrenamiento.
- La condicion `shuffled` es un control experimental y no debe usarse en produccion.
- Riesgo de alucinacion en LaTeX: el modelo puede generar expresiones sintacticamente validas pero matematicamente distintas de la referencia, como refleja el CER de 0.369 en la mejor condicion.
- Licencia Apache 2.0 permisiva para uso comercial, pero los datos de entrenamiento (Speech2Latex, CC BY 4.0) requieren citar a sus autores.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de mantenimiento ni de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mosherby10/pause-or-say-it-m1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset Speech2Latex: https://huggingface.co/datasets/marsianin500/Speech2Latex
- Alineador CTC: https://huggingface.co/facebook/wav2vec2-base-960h
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
