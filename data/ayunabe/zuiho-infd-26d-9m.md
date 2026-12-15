# ayunabe/ZUIHO-InfD-26D-9M

## Resumen

ZUIHO-InfD-26D-9M es un modelo de lenguaje en japones de 9.035.674 parametros efectivos desarrollado por Airu Takeshima (proyecto ZUIHO Research) y publicado bajo el identificador `ayunabe/ZUIHO-InfD-26D-9M`. Se presenta como un modelo entrenado desde cero, sin destilacion de profesores externos y sin contaminacion de benchmarks, sobre un total declarado de 157,77 millones de tokens.

La propuesta tecnica es inusual: combina bloques de espacio de Hilbert de dimension infinita (H∞ = L²([0,1])) con bloques de hoja de mundo de cuerda bosonica critica en 26 dimensiones (D = 2 + 24), un operador Active Tucker de orden 5 y un mezclador temporal causal con estado recurrente O(1) sin cache KV. El modelo esta orientado exclusivamente al idioma japones y se distribuye en formato `safetensors` con codigo personalizado (`custom_code`), con licencia Apache-2.0.

Su relevancia actual es mas experimental que practica: explora alternativas a la arquitectura transformer estandar (atencion cuadratica, cache KV lineal en longitud) en un regimen de parametros muy reducido, y publica resultados en tareas de comprension del japones (JCommonsenseQA y XWinograd-JA) tanto en modo puramente neuronal como con recuperacion aumentada (RAG).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 3 capas `InfD_Hilbert` (espacio de Hilbert de dimension infinita) + 3 capas `26D_Bosonic` (cuerda bosonica critica en 26 dimensiones), con operador Active Tucker de orden 5 y mezclador temporal causal de estado O(1) |
| Parametros totales | 9.035.674 (nucleo de 6 capas: 4.316.058; embedding y LM head con cuello de botella Mercer de rango 256: 4.718.592; RMSNorm final: 1.024) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en FP32, 36,16 MB) |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (FP32), con codigo de modelo personalizado (`modeling_zuiho_infd_26d.py`) |

## Arquitectura y entrenamiento

El modelo se construye con un nucleo de 6 capas de dimension `d = 1.024` que alterna tres bloques `InfD_Hilbert` y tres bloques `26D_Bosonic`. El operador Active Tucker de orden 5 es una fusion de Kronecker exacta de 4⁵ = 1.024 entradas, que mapea 80 coordenadas dinamicas a 1.048.576 entradas. El mezclador temporal es un mixer asociativo causal de 16 cabezas con estado O(1) (`dk = 16`, `dv = 64`) que elimina la cache KV de crecimiento lineal en la longitud de secuencia. El embedding y la cabeza de lenguaje comparten un cuello de botella Mercer de rango 256 sobre un vocabulario de 16.384 tokens.

El entrenamiento se realizo desde inicializacion aleatoria sobre 157,77 millones de tokens, con un esquema de programacion WSD y EMA en linea, y un `decay_floor` de 0,05 en el checkpoint base (0,002 en la variante de chat/RAG). Los conjuntos de datos declarados son `wikimedia/wikipedia` y `kunishou/databricks-dolly-15k-ja`. El autor declara una garantia "tachyon-free" en los 12 modos transversales complejos de la cuerda, con `max |λm| = 0,77740 < 1,0`. Como innovacion adicional, el modelo soporta truncamiento espectral Mercer en tiempo de inferencia: se pueden descartar modos de Fourier (`K = 128 → 64 → 32 → 16`) sin reentrenar, con un impacto medido en perplejidad de 34,34 → 35,30 → 38,37 → 53,24 sobre un barrido de 16 lotes no vistos.

## Capacidades

- Generacion de texto en japones a partir de prompts en lenguaje natural.
- Razonamiento de sentido comun y resolucion de correferencias en japones, evaluado en JCommonsenseQA y XWinograd-JA.
- Modo de chat calibrado con plantilla de turnos (`<|im_start|>`, `<|system|>`, `<|user|>`, `<|assistant|>`) en la variante `chat_o1`.
- Recuperacion aumentada (RAG) en modo "Triple-RAG", con mejoras notables en JCommonsenseQA (31,28% en modo puramente neuronal frente a 57,37% con Triple-RAG).
- Truncamiento espectral Mercer en tiempo de inferencia para reducir coste computacional sin reentrenamiento.
- Estado recurrente O(1) sin cache KV, lo que en teoria permite secuencias largas con memoria constante.
- No se declaran capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre arquitecturas alternativas al transformer: el modelo sirve como banco de pruebas reproducible para estudiar bloques de dimension infinita y mezcladores de estado O(1) frente a atencion estandar, gracias a su tamano reducido (36,16 MB en FP32) y a su codigo de modelo abierto.
- Experimentos de truncamiento espectral en produccion: la capacidad de reducir modos de Fourier en inferencia (`set_mercer_truncation`) permite medir el compromiso entre perplejidad y coste computacional en un modelo ya entrenado, util para estudiar compresion dinamica.
- Generacion de texto japones de bajo coste en entornos con recursos muy limitados: con 9 millones de parametros y pesos FP32 de 36 MB, el modelo cabe en CPU y en GPUs de gama baja, adecuado para prototipos y demostraciones.
- Evaluacion de sistemas RAG en japones: la comparativa publicada entre modo puramente neuronal y Triple-RAG (31,28% frente a 57,37% en JCommonsenseQA) lo convierte en un caso de estudio para medir cuanto aporta la recuperacion externa en modelos pequenos.
- Base para ajuste fino (fine-tuning) en tareas japonesas especificas: al ser un modelo pequeno con licencia Apache-2.0 y entrenado desde cero, es viable reentrenarlo o adaptarlo en una sola GPU para tareas acotadas de clasificacion o generacion.
- Docencia y formacion en arquitecturas de lenguaje: la implementacion de capas `InfD_Hilbert`, `26D_Bosonic` y Active Tucker, junto con la garantia tachyon-free, ofrece material didactico concreto para explicar conceptos avanzados de algebra lineal y fisica teorica aplicados a modelos de lenguaje.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Checkpoint | Tamano | Entrenamiento / variante | PPL en validacion no vista | JCommonsenseQA (Pure / Triple-RAG) | XWinograd-JA (Pure / Triple-RAG) |
|---|---|---|---|---|---|
| `model.safetensors` | 36,16 MB | Base (157,77M tokens desde cero, WSD + Online EMA, `decay_floor = 0,05`) | 37,47 | 31,28% / 57,37% | 51,51% / 52,45% |
| `model_chat_rag_o1.safetensors` | 36,16 MB | Chat/RAG O(1) calibrado (Soup α = 0,25 + SFT balanceado, `decay_floor = 0,002`) | Chat 28,88 / RAG 1,71 | 28,42% / 57,02% | 51,09% / 52,55% |

Detalle de los conjuntos de evaluacion declarados:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Japanese Commonsense QA (Zero-RAG Pure Neural) | JCommonsenseQA (JGLUE validation, 1.119 preguntas) | Accuracy | 31,28% |
| Japanese Commonsense QA (Triple-RAG) | JCommonsenseQA (JGLUE validation, 1.119 preguntas) | Accuracy | 57,37% |
| Japanese Coreference Resolution (Zero-RAG Pure Neural) | XWinograd-JA (test, 959 preguntas) | Accuracy | 51,51% |
| Japanese Coreference Resolution (Triple-RAG) | XWinograd-JA (test, 959 preguntas) | Accuracy | 52,45% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (36,16 MB de pesos mas estados intermedios y vocabulario de 16.384 tokens), dado el tamano de 9,036 millones de parametros.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien es viable en CPU para generacion de baja latencia en lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, y en CPU.
- Opciones de despliegue: el modelo requiere codigo personalizado (`modeling_zuiho_infd_26d.py`) cargado via `importlib` desde el repositorio de Hugging Face; no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI. La carga se realiza con `torch`, `safetensors`, `tokenizers` y `huggingface_hub`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoria en la informacion proporcionada. El modelo es una propuesta experimental sin equivalentes directos publicados en el material disponible; los unicos puntos de referencia son los propios checkpoints base y chat/RAG del mismo autor.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZUIHO-InfD-26D-9M (base) | 9.035.674 | No disponible | Apache-2.0 | Hugging Face |
| ZUIHO-InfD-26D-9M (chat_o1) | 9.035.674 | No disponible | Apache-2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Con 9,036 millones de parametros efectivos y 157,77 millones de tokens de entrenamiento, la recuperacion factual puramente neuronal esta acotada; el propio autor indica que el rendimiento en QA factual depende de combinar el backbone con recuperacion externa (por ejemplo, `wikimedia/wikipedia` `20231101.ja`) y memoria de n-gramas sin retropropagacion.
- La copia literal de definiciones largas en modo O(1) estricto esta limitada por la discretizacion finita del semigrupo en GPU (`K_sg = 32` modos por capa `InfD`).
- El modelo solo soporta japones; no se declara cobertura multilingue.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion; dado el tamano y el regimen de entrenamiento, es esperable una tasa alta en preguntas factuales sin RAG.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); deben tratarse con cautela.
- La licencia Apache-2.0 permite uso comercial, pero el modelo depende de codigo personalizado (`custom_code`) cuya calidad y mantenimiento no estan garantizados.
- No se declara longitud de contexto soportada, por lo que no es posible planificar despliegues con secuencias largas sin validacion empirica.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ayunabe/ZUIHO-InfD-26D-9M
- Dataset `wikimedia/wikipedia`: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset `kunishou/databricks-dolly-15k-ja`: https://huggingface.co/datasets/kunishou/databricks-dolly-15k-ja
- Dataset JGLUE (JCommonsenseQA): https://huggingface.co/datasets/llm-book/JGLUE
- Dataset XWinograd: https://huggingface.co/datasets/Muennighoff/xwinograd
