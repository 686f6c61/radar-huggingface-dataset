# MoritzMo123/kfac-svd_uniform_mistral-7b_0.6

## Resumen
kfac-svd_uniform_mistral-7b_0.6 es un checkpoint de Mistral-7B comprimido mediante descomposicion en valores singulares con informacion de Fisher (KFAC-SVD), aplicando una busqueda de rangos de tipo uniforme con un ratio objetivo de 0,6 sobre el numero de parametros. Lo publica el autor MoritzMo123 dentro del proyecto LEMS, y parte del modelo base unsloth/mistral-7b. El resultado es un transformer denso de 4.448.587.776 parametros, aproximadamente el 60 % del original, con los pesos recomputados en octubre de 2026 tras corregir un error en la implementacion del blanqueado KFAC de la version inicial.

El modelo no introduce arquitectura nueva: mantiene la estructura de Mistral-7B (atencion con sliding window, RoPE, SwiGLU en el MLP) pero sustituye 224 capas lineales por factorizaciones de bajo rango con rangos fijados por capa (por ejemplo, 1911 para las proyecciones del MLP y 491 para k_proj y v_proj). Es relevante porque documenta de forma reproducible un pipeline de compresion post-entrenamiento con evaluacion de perplejidad y tareas zero-shot, y porque la revision v1-paper conserva los pesos originales del articulo para comparaciones.

La licencia no esta declarada en el repositorio, lo que condiciona cualquier uso comercial hasta que el autor la explicite. El checkpoint esta pensado para inferencia en float16 con codigo remoto (trust_remote_code) y su interes principal es la investigacion en compresion de modelos, no el despliegue en produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Mistral-7B) con capas lineales factorizadas de bajo rango (KFAC-SVD) |
| Parametros totales | 4.448.587.776 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Mistral-7B; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (la model card solo recomienda float16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors, con codigo remoto (custom_code) para transformers |

## Arquitectura y entrenamiento
El modelo es un Mistral-7B comprimido, no reentrenado. La compresion aplica KFAC-SVD: se estiman matrices de Fisher (aproximacion KFAC) para cada capa lineal, se blanquean las activaciones y se descompone el peso en factores de bajo rango, truncando segun un rango asignado por capa. La busqueda "uniform" fija un ratio global de 0,6 sobre el numero de parametros y reparte rangos de forma homogenea entre capas del mismo tipo: 1911 para gate_proj, up_proj y down_proj del MLP, 1228 para q_proj y o_proj, y 491 para k_proj y v_proj. En total se comprimen 224 capas.

No hay datos de preentrenamiento adicionales ni de ajuste fino posteriores a la compresion: el modelo base es unsloth/mistral-7b y los datasets citados (wikitext2, ptb, c4) se usan solo para evaluacion. La model card documenta una correccion importante: la version v1 del codigo usaba el factor de Cholesky L en lugar de L^T para blanquear la salida, lo que afectaba a los pesos publicados en el articulo; los pesos actuales se recomputaron con la implementacion corregida y los antiguos quedan accesibles como revision v1-paper.

## Capacidades
- Generacion de texto autoregresiva en ingles, heredada del modelo base Mistral-7B.
- Razonamiento basico y respuesta a preguntas de opcion multiple en formato zero-shot (evaluado con LM-Eval).
- Modelado de lenguaje y calculo de perplejidad sobre corpus como WikiText-2, PTB y C4.
- Conversacion multi-turno basica (pipeline text-generation, tag conversational), sujeta a la calidad degradada por la compresion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidades multilingues: no declaradas; la evaluacion es exclusivamente en ingles.
- No dispone de vision, audio ni modo thinking.

## Casos de uso
- Investigacion en compresion de modelos: sirve como punto de comparacion reproducible frente a otras tecnicas (cuantizacion, poda, otras factorizaciones) midiendo perplejidad en WikiText-2, PTB y C4 con el mismo protocolo.
- Experimentos academicos de bajo coste: con 4.448 millones de parametros en float16 ocupa unos 8,9 GB, lo que permite ejecutarlo en una unica GPU consumer para estudiar el efecto del rango en la calidad.
- Generacion de texto en ingles para prototipos: util para validar pipelines de transformers con codigo remoto antes de invertir en modelos mayores.
- Analisis de sesgo y robustez de modelos comprimidos: permite medir como afecta la factorizacion KFAC a tareas como HellaSwag, PIQA o WinoGrande frente al Mistral-7B original.
- Benchmarking de infraestructura: sirve para comparar latencia y throughput entre un checkpoint denso de 7B y su version comprimida a 4,4B en el mismo hardware.
- Docencia y divulgacion: ejemplo didactico de compresion post-entrenamiento con evaluacion estandarizada y trazabilidad de revisiones (v1-paper frente a la version corregida).

## Benchmarks y rendimiento

| Tarea | Metrica | Valor |
|---|---|---|
| WikiText-2 (test) | Perplejidad | 14,47 |
| PTB (test) | Perplejidad | 182,12 |
| C4 (validation) | Perplejidad | 67,11 |
| OpenBookQA (zero-shot) | Accuracy | 19,40 % |
| ARC-e (zero-shot) | Accuracy | 46,55 % |
| ARC-c (zero-shot) | Accuracy | 22,53 % |
| WinoGrande (zero-shot) | Accuracy | 56,91 % |
| HellaSwag (zero-shot) | Accuracy | 31,41 % |
| PIQA (zero-shot) | Accuracy | 58,54 % |
| Media de las seis tareas zero-shot | Accuracy | 39,22 % |

Todos los resultados proceden del model-index declarado por el autor y no estan verificados de forma independiente. La model card no incluye comparaciones directas con el Mistral-7B original ni con otros checkpoints comprimidos.

## Requisitos de hardware
- VRAM estimada en float16: unos 8,9 GB solo para pesos; con cache KV y overhead de activaciones, entre 10 y 12 GB para contextos moderados.
- GPU recomendadas: A100 40 GB o H100 para evaluacion por lotes; RTX 4090 (24 GB) para inferencia comoda; RTX 3090 o 4080 (16-24 GB) como minimo practico.
- Cabe en GPU consumer de 12 GB o mas en float16; por debajo seria necesario convertir a cuantizaciones de 8 o 4 bits, no documentadas por el autor.
- Opciones de despliegue: transformers con trust_remote_code y device_map="auto" es la via documentada; vLLM, llama.cpp, Ollama y TGI no estan verificados para este checkpoint con codigo remoto.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kfac-svd_uniform_mistral-7b_0.6 | 4.448 M | no disponible | no disponible | Hugging Face, codigo remoto |
| unsloth/mistral-7b (base) | 7.242 M (aprox.) | 32.768 tokens (Mistral-7B) | Apache 2.0 (Mistral-7B) | Hugging Face |
| Mistral-7B-v0.1 (original) | 7.242 M | 32.768 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y al original porque no se han identificado en la informacion disponible otros checkpoints comprimidos con KFAC-SVD comparables. El checkpoint comprimido reduce parametros en un 40 % aproximadamente, pero no se aportan datos de rendimiento frente al base que permitan cuantificar la perdida.

## Limitaciones y advertencias
- Licencia no declarada: no hay autorizacion explicita para uso comercial; conviene consultar al autor antes de cualquier despliegue productivo.
- La compresion degrada la calidad respecto a Mistral-7B; la media zero-shot de 39,22 % y la perplejidad en PTB de 182,12 indican una capacidad limitada en tareas de conocimiento y sentido comun.
- Riesgo de alucinacion y de generacion incoherente superior al del modelo base, especialmente en contextos largos o dominios especializados.
- Evaluacion exclusivamente en ingles; el comportamiento en castellano no esta documentado.
- Requiere trust_remote_code, lo que implica ejecutar codigo del autor; auditar el repositorio antes de usarlo en entornos sensibles.
- La revision por defecto corresponde a los pesos recomputados en octubre de 2026; los resultados del articulo se obtuvieron con la revision v1-paper, por lo que las cifras publicadas y el checkpoint actual pueden no coincidir exactamente.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia de alto rendimiento; el rendimiento en produccion no esta validado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MoritzMo123/kfac-svd_uniform_mistral-7b_0.6
- Modelo base: https://huggingface.co/unsloth/mistral-7b
- Articulo: https://huggingface.co/papers/2610.32878
- Codigo: https://github.com/lems-svd/lems
- Pagina del proyecto: https://lems-svd.github.io
