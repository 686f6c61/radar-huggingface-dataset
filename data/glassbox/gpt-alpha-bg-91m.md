# glassbox/gpt-alpha-bg-91m

## Resumen

`gpt-alpha-bg-91m` es un modelo de lenguaje decoder-only de 91,26 millones de parámetros entrenado desde cero (sin inicialización a partir de pesos preentrenados) sobre texto en búlgaro, desarrollado por el usuario `glassbox` en un codebase estilo nanoGPT. Su propósito no es generar texto conversacional, sino actuar como juez de fluidez en búlgaro: puntúa candidatos mediante perplejidad para clasificar y reordenar salidas producidas por otros sistemas.

El modelo resuelve un problema concreto y medido: discriminar entre una frase búlgara correcta y su versión errónea (errores de artículo, pronombre, concordancia, cambio vocálico, consonante doble, etc.). Según los datos declarados por el autor, alcanza un 92,3 % de precisión en preferencia emparejada sobre 26 pares curados, un resultado estadísticamente comparable al de Gemini (`gemini-3.5-flash`) en esa misma tarea, pero ejecutándose offline en CPU.

Es relevante porque demuestra que un modelo pequeño (91 M) entrenado específicamente para una lengua de recursos medios puede sustituir a una llamada a API de frontera en una función acotada de evaluación de calidad, con coste cero por inferencia y sin dependencia de red. No es un modelo de instrucciones ni un corrector: es un reranker de fluidez.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT decoder-only (estilo nanoGPT), transformer causal |
| Parámetros totales | 91.263.768 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors y checkpoint PyTorch en precisión completa) |
| Idiomas soportados | búlgaro (bg) |
| Licencia | MIT |
| Formato de pesos | safetensors y checkpoint PyTorch (`ckpt_gpt2bg.pt`); `config.json` con la arquitectura resuelta |
| Vocabulario | 8192 tokens (dimensión de embedding 768 × 8192) |
| Cabeza LM | atada (tied) al embedding de tokens, almacenada una sola vez |
| Compatibilidad con `transformers` | no |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal de 91,26 M de parámetros, con embedding de tokens de dimensión 768 y vocabulario de 8192 entradas, y cabeza de lenguaje atada al embedding. Se entrenó desde cero en PyTorch con un codebase tipo nanoGPT, sin inicialización desde ningún modelo preentrenado, sobre el corpus `hasankursun/bulgarian-corpus-33b`. El checkpoint se distribuye como state dict de PyTorch que lleva su propia configuración, además de una versión en safetensors que no requiere loader ni pickle.

El autor subraya dos propiedades medidas del entrenamiento: al ser un modelo base sin ajuste por instrucciones, no corrige texto ni responde preguntas; y al haberse entrenado sobre datos web, no funciona como detector de alfabeto o de gibberish, ya que el búlgaro romanizado puede obtener puntuaciones más altas que el cirílico natural. No se dispone de información sobre número exacto de tokens de entrenamiento, composición del dataset, ni si hubo fases de RLHF o DPO. El repositorio de evaluación `bg-eval` incluye un loader solo con torch verificado como bit-idéntico a la implementación de entrenamiento (máxima diferencia absoluta de logit de `0.000e+00` en los siete checkpoints publicados).

## Capacidades

- Puntuación de fluidez en búlgaro mediante perplejidad: compara y ordena candidatos de texto, eligiendo cuál es más natural.
- Clasificación de pares error/corrección: distingue la frase correcta de la errónea en 11 tipos de error gramatical y ortográfico.
- Reranking de salidas de sistemas externos: OCR, ASR y traducción automática.
- Detección de texto corrupto o generado por bots en búlgaro (como ranking, no como clasificador binario de alfabeto).
- Generación de texto autoregresiva básica, al ser un LM causal (no orientada a instrucciones).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de pensamiento, visión ni audio.
- Capacidad multilingüe limitada al búlgaro.

## Casos de uso

- Filtrado de salida OCR: el modelo puntúa por perplejidad cada línea candidata generada por un motor de reconocimiento de texto escaneado y descarta o reordena las que presentan mayor perplejidad, señal de caracteres mal reconocidos. Funciona en CPU y sin red, lo que permite ejecutarlo dentro del propio pipeline de digitalización.
- Reranking de transcripciones ASR: dado que la perplejidad discrimina frases naturales de frases corruptas, se puede usar como segunda etapa tras el reconocimiento de voz para elegir entre hipótesis alternativas del decodificador o marcar segmentos dudosos para revisión humana.
- Control de calidad en traducción automática: al comparar varias traducciones candidatas al búlgaro de una misma frase fuente, el modelo ordena las que suenan más naturales, actuando como gate de fluidez antes de publicar o entregar el resultado.
- Detección de texto generado por bots en foros y comentarios: el autor lo propone explícitamente para marcar búlgaro corrupto o escrito por bots, usando la puntuación de perplejidad como señal de ranking frente a textos humanos de referencia.
- Evaluación offline de sistemas de generación en búlgaro: integrado en un banco de pruebas, permite medir la calidad lingüística de las salidas de otro modelo sin depender de una API externa ni de coste por token, sustituyendo a un juez LLM de frontera en esa función acotada.
- Gate de fluidez en pipelines de datos: antes de incorporar texto búlgaro a un corpus de entrenamiento o a una base de conocimiento, el modelo puntúa y filtra los documentos con perplejidad anómala, reduciendo la contaminación por texto garbled.
- Verificación de correcciones gramaticales: en una herramienta de corrección, el modelo puede comparar la frase original con la propuesta corregida y confirmar que la segunda es más fluida, aunque no genera la corrección por sí mismo.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Tarea / dataset | Métrica | Valor |
|---|---|---|
| `thebogko/bulgarian-grammar-mistakes`, 26 pares curados | Precisión de preferencia emparejada | 92,3 % (IC 95 %: 81–100) |
| `thebogko/bulgarian-grammar-mistakes`, 26 pares curados | AUC | 0,77 |
| `thebogko/bulgarian-grammar-mistakes`, 200 pares aleatorios | Precisión de preferencia emparejada | 100,0 % (cota Clopper-Pearson 98,2–100) |
| `thebogko/bulgarian-grammar-mistakes`, 200 pares aleatorios | AUC | 0,85 |
| EXAMS (bg, zero-shot) | Accuracy | 27,85 % |

Comparación con jueces independientes en la misma tarea de fluidez (datos del autor):

| Juez | 26 pares curados | 200 pares aleatorios |
|---|---|---|
| Este modelo (91,26 M), perplejidad | 92,3 % (IC 81–100), AUC 0,77 | 100,0 % (IC 98,2–100), AUC 0,85 |
| Gemini (`gemini-3.5-flash`) | 88,5 % (IC 77–100), AUC 0,85 | 98,0 % (IC 96,3–99,5), AUC 0,94 |
| qwen2.5:3b | 65,4 % (IC 56–75), AUC 0,63 | 69,2 % (IC 65,5–73,0), AUC 0,65 |

Comparación cara a cara con BgGPT de INSAIT (mismo código, mismo texto reservado, ventanas de 256 tokens, mismo dispositivo):

| | Este modelo (91,26 M) | BgGPT-Gemma-2-2.6B-IT | BgGPT-Gemma-3-4B-IT |
|---|---|---|---|
| Parámetros | 91,26 M | 2,61 B | 4,30 B |
| Bits por carácter (~49,5 k caracteres) | 1,3041 | 1,1600 | 1,1683 |
| Preferencia de fluidez, 2000 pares | 0,9305 | 0,9175 | 0,846 |

El autor recomienda citar la columna de 26 pares curados, por ser el corte más difícil e informativo; en ella el modelo prefiere la frase correcta en 24 de 26 casos (p < 0,0001). En bits por carácter, BgGPT obtiene mejor perplejidad absoluta (1,1600 frente a 1,3041), pero este modelo gana en preferencia de fluidez emparejada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 91,26 M de parámetros en precisión completa (fp32) el peso ronda los 365 MB, y en fp16/bf16 unos 180 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- El autor indica explícitamente que el modelo se ejecuta en CPU, que es su entorno de uso previsto para evaluación offline.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 1 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100, etc. sin restricción práctica).
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: el checkpoint se carga con el loader de `bg-eval` (solo torch) o directamente con `safetensors.torch.load_file`. No es compatible con `transformers`, por lo que no se puede usar directamente con vLLM, TGI ni Ollama sin adaptación.
- Latencia y throughput estimados: no disponibles. El autor solo afirma que funciona offline en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en fluidez (26 pares curados) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gpt-alpha-bg-91m` | 91,26 M | no disponible | 92,3 % preferencia, AUC 0,77 | MIT | Hugging Face, offline |
| BgGPT-Gemma-2-2.6B-IT (INSAIT) | 2,61 B | no disponible | 0,9175 en 2000 pares (frente a 0,9305 de este modelo) | no disponible en la información | Hugging Face |
| BgGPT-Gemma-3-4B-IT (INSAIT) | 4,30 B | no disponible | 0,846 en 2000 pares | no disponible en la información | Hugging Face |
| Gemini (`gemini-3.5-flash`) | no disponible | no disponible | 88,5 % preferencia, AUC 0,85 | propietaria | API en la nube |
| qwen2.5:3b | 3 B | no disponible | 65,4 % preferencia, AUC 0,63 | no disponible en la información | local |

La comparación más directa es con los dos BgGPT de INSAIT, que son entre 28 y 47 veces más grandes y obtienen mejor perplejidad absoluta (bits por carácter) pero peor preferencia emparejada de fluidez en la prueba del autor. Frente a Gemini, el modelo empata en precisión emparejada en el corte curado y va por detrás en AUC agregado.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no corrige texto ni responde preguntas; solo puntúa y ordena candidatos.
- No es un detector de alfabeto ni de gibberish: al entrenarse con datos web, el búlgaro romanizado puede puntuar mejor que el cirílico natural.
- Solo compara candidatos búlgaros entre sí; no evalúa otros idiomas ni hace clasificación binaria de calidad absoluta.
- Riesgo de alucinación en generación libre: al ser un LM causal pequeño de 91 M entrenado desde cero, su generación de texto es limitada y no debe usarse para producir contenido.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre un corpus web, hereda los sesgos de ese corpus.
- Limitación de contexto: la longitud de contexto no está documentada; las evaluaciones usan ventanas de 256 tokens.
- Licencia MIT: permite uso comercial sin restricciones, siempre que se conserve el aviso de copyright.
- Caveats para producción: no es compatible con `transformers`, por lo que requiere el loader `bg-eval` o cargar safetensors directamente; los benchmarks son declarados por el autor y no están verificados de forma independiente; el rendimiento en EXAMS zero-shot es bajo (27,85 %), lo que confirma que no es un modelo de razonamiento ni de conocimiento general.
- El modelo tiene pocas descargas (83) y ningún "like", lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glassbox/gpt-alpha-bg-91m
- Repositorio de evaluación y loader `bg-eval`: https://github.com/iksnerd/bg-eval
- Dataset de entrenamiento: https://huggingface.co/datasets/hasankursun/bulgarian-corpus-33b
- Dataset de errores gramaticales: https://huggingface.co/datasets/thebogko/bulgarian-grammar-mistakes
- Dataset de errores ortográficos: https://huggingface.co/datasets/thebogko/bulgarian-spelling-mistakes
- Dataset EXAMS: https://huggingface.co/datasets/mhardalov/exams
- BgGPT de INSAIT: https://huggingface.co/INSAIT-Institute
