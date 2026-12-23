# glassbox/gpt-alpha-bg-91m

## Resumen

`gpt-alpha-bg-91m` es un modelo de lenguaje decoder-only de 91,26 millones de parámetros entrenado desde cero (sin inicialización preentrenada) sobre texto en búlgaro por el autor `glassbox`, con una base de código al estilo nanoGPT. Su propósito declarado no es generar texto de calidad, sino actuar como juez de fluidez en búlgaro mediante perplejidad: puntúa y ordena candidatos producidos por otros sistemas (OCR, ASR, traducción automática) en lugar de escribirlos.

La relevancia del modelo radica en su relación coste/rendimiento para una tarea muy concreta: en pares de error/corrección del corpus `thebogko/bulgarian-grammar-mistakes`, alcanza un 92,3 % de precisión de preferencia emparejada en 26 pares curados, un resultado estadísticamente comparable al de Gemini (`gemini-3.5-flash`, 88,5 %) ejecutándose de forma offline en CPU. Es, por tanto, una alternativa gratuita y local a una llamada a API para filtrar texto búlgaro corrupto o generado por bots.

Es un modelo base sin ajuste de instrucciones, con vocabulario de 8192 tokens y embeddings de dimensión 768, distribuido en safetensors y en un checkpoint PyTorch con su propia configuración. No es compatible con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo nanoGPT), head LM atada a los embeddings |
| Parametros totales | 91.263.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las evaluaciones usan ventanas de 256 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | búlgaro (bg) |
| Licencia | MIT |
| Formato de pesos | safetensors y checkpoint PyTorch (state dict con config embebida) |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only entrenado desde cero en un código base de tipo nanoGPT, sin inicialización a partir de ningún modelo preentrenado. La configuración resuelta se distribuye en `config.json`, con todos los interruptores explícitos en lugar de depender de una tabla de valores por defecto. El vocabulario tiene 8192 tokens y la dimensión de embedding es 768 (`token_embedding_table.weight` con forma `[8192, 768]`). La cabeza del modelo de lenguaje está atada a la matriz de embeddings, por lo que se almacena una sola vez bajo el nombre del embedding.

El entrenamiento se realizó sobre el corpus `hasankursun/bulgarian-corpus-33b`. No se dispone de información sobre el número exacto de tokens procesados, la composición detallada del dataset ni sobre si se aplicaron fases de RLHF o DPO; la model card no menciona ajuste por preferencias ni instrucciones, y describe explícitamente el modelo como base LM sin instruction tuning. El autor publica siete checkpoints y una implementación de carga (`bg-eval`) verificada como bit-idéntica a la del entrenamiento (diferencia máxima de logit `0.000e+00`).

## Capacidades

- Generación de texto en búlgaro como modelo base (sin ajuste de instrucciones).
- Puntuación de fluidez mediante perplejidad sobre texto búlgaro.
- Ordenación (reranking) de pares de candidatos: dada una oración errónea y su corrección, asigna mayor probabilidad a la correcta.
- Evaluación de salidas de OCR, ASR y traducción automática para detectar texto corrupto.
- Detección de texto generado por bots o malformado en búlgaro.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; solo búlgaro.
- Capacidades especiales: no dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Control de calidad de OCR en búlgaro: el modelo puntúa líneas de texto extraídas de documentos escaneados y ordena las hipótesis rivales de un motor de OCR, permitiendo descartar las transcripciones con perplejidad anómala antes de indexarlas.
- Validación de transcripciones ASR: tras el reconocimiento de voz en búlgaro, se comparan n-best listas y se elige la hipótesis con menor perplejidad, lo que reduce errores gramaticales y de concordancia sin necesidad de GPU.
- Reranking en traducción automática: entre varias traducciones candidatas al búlgaro, el modelo selecciona la más fluida puntuando cada hipótesis, útil como etapa final de un pipeline de MT.
- Filtrado de contenido generado por bots: en foros o comentarios, el modelo puede marcar texto búlgaro sospechosamente malformado o incoherente comparándolo con texto humano de referencia.
- Puerta de fluidez en pipelines de datos: durante la curación de corpus en búlgaro, se usa para descartar documentos con perplejidad elevada antes de incluirlos en un conjunto de entrenamiento.
- Evaluación offline en CPU: al ejecutarse en CPU sin dependencias de API, sirve como juez de referencia reproducible en pruebas de regresión de sistemas de texto en búlgaro.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por un tercero):

| Tarea / dataset | Métrica | Valor |
|---|---|---|
| `thebogko/bulgarian-grammar-mistakes` | Precisión de preferencia emparejada | 92,3 |
| `thebogko/bulgarian-grammar-mistakes` | AUC | 0,77 |
| EXAMS (bg, zero-shot) | Accuracy | 27,85 |

Comparativa de juicio de fluidez publicada en la model card:

| Juez | 26 pares curados | 200 pares aleatorios |
|---|---|---|
| Este modelo (91,26M), perplejidad | 92,3 % (81–100), AUC 0,77 | 100,0 % (98,2–100), AUC 0,85 |
| Gemini (`gemini-3.5-flash`) | 88,5 % (77–100), AUC 0,85 | 98,0 % (96,3–99,5), AUC 0,94 |
| qwen2.5:3b | 65,4 % (56–75), AUC 0,63 | 69,2 % (65,5–73,0), AUC 0,65 |

Comparativa frente a BgGPT (mismo texto reservado, ventanas de 256 tokens, misma función de puntuación):

| | Este modelo (91,26M) | BgGPT-Gemma-2-2.6B-IT | BgGPT-Gemma-3-4B-IT |
|---|---|---|---|
| Parámetros | 91,26M | 2,61B | 4,30B |
| Bits por carácter (~49,5k caracteres) | 1,3041 | 1,1600 | 1,1683 |
| Preferencia de fluidez, 2000 pares | 0,9305 | 0,9175 | 0,846 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 91,26M de parámetros en fp32 el peso ocupa aproximadamente 365 MB, y en fp16 unos 183 MB.
- GPU recomendadas: no disponibles; el modelo está diseñado para ejecutarse en CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: carga mediante el repositorio `bg-eval` (solo PyTorch) o directamente con `safetensors.torch.load_file`. No es compatible con `transformers`, por lo que no se integra directamente en vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en fluidez búlgara | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gpt-alpha-bg-91m` | 91,26M | no disponible | 92,3 % en 26 pares curados; 0,9305 en 2000 pares | MIT | Hugging Face y GitHub (`bg-eval`) |
| BgGPT-Gemma-2-2.6B-IT | 2,61B | no disponible | 0,9175 en 2000 pares | no disponible | Hugging Face (INSAIT-Institute) |
| BgGPT-Gemma-3-4B-IT | 4,30B | no disponible | 0,846 en 2000 pares | no disponible | Hugging Face (INSAIT-Institute) |
| qwen2.5:3b | 3B | no disponible | 65,4 % en 26 pares curados | no disponible | Ollama |

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no corrige texto ni responde preguntas; solo puntúa y ordena candidatos.
- No es un detector de escritura ni de texto sin sentido: al entrenarse con datos web, el búlgaro romanizado puede obtener mejor puntuación que el cirílico natural.
- Solo compara candidatos búlgaros entre sí; no funciona como evaluador multilingüe.
- Riesgo de alucinación relevante si se usa para generación libre, ya que no ha recibido ajuste por instrucciones ni preferencias.
- El resultado de 100,0 % en los 200 pares aleatorios corresponde a una porción más fácil y con saturación de ambos jueces; el autor recomienda citar la columna de 26 pares curados.
- El modelo no es compatible con `transformers`, lo que limita su integración en herramientas estándar.
- Licencia MIT: permite uso comercial, pero no se han publicado análisis de sesgos ni evaluaciones de seguridad.
- El accuracy de 27,85 en EXAMS zero-shot indica un conocimiento factual limitado, coherente con su tamaño y su orientación a fluidez.

## Enlaces

- Hugging Face: https://huggingface.co/glassbox/gpt-alpha-bg-91m
- Repositorio de carga y evaluación: https://github.com/iksnerd/bg-eval
- Dataset de entrenamiento: https://huggingface.co/datasets/hasankursun/bulgarian-corpus-33b
- Dataset de errores gramaticales: https://huggingface.co/datasets/thebogko/bulgarian-grammar-mistakes
- Dataset de errores ortográficos: https://huggingface.co/datasets/thebogko/bulgarian-spelling-mistakes
- Dataset EXAMS: https://huggingface.co/datasets/mhardalov/exams
- BgGPT (INSAIT): https://huggingface.co/INSAIT-Institute
