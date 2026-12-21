# Hooshaai/qwen-2.5-0.5b-zeros-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-zeros-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Hoosha AI, publicado por Mohammad Taha Majlesi) ha sustituido quirurgicamente los bloques de atencion del decodificador por el operador `zeros_attention` (ZeroSAttention, una atencion lineal de media cero) perteneciente al registro `ATTENTION_REGISTRY` de la libreria NeuralOps. El resultado es un modelo de 0,5 mil millones de parametros con atencion subcuadratica en 18 de sus 24 capas y atencion cuadratica completa preservada en 6 capas ancla, siguiendo un patron hibrido 3:1 intercalado (`hybrid_3_1`).

El objetivo del experimento es validar que una cirugia de atencion subcuadratica sobre un transformer preentrenado puede recuperarse mediante destilacion de conocimiento en dos etapas sobre WikiText-2, reduciendo la perplejidad de validacion de 406.888,29 (linea base cero-shot tras la cirugia) a 656,20 tras 221 pasos de optimizacion. Es relevante ahora porque documenta de forma reproducible el coste de recuperacion y la telemetria de un reemplazo de atencion en un modelo pequeno, un paso habitual en la investigacion de atencion eficiente y operadores lineales.

El repositorio contiene unicamente los pesos de atencion (`attention_weights.safetensors`, 114,86 MB), no un checkpoint completo: para usarlo hay que cargar el modelo base Qwen2.5-0.5B, aplicar la cirugia con `apply_qwen_attention_surgery` y cargar despues los pesos con `strict=False`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion hibrida 3:1: 18/24 capas con `zeros_attention` (atencion lineal de media cero) y 6/24 capas con atencion cuadratica completa en indices [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0,5 mil millones (heredados de Qwen2.5-0.5B; no se especifica el recuento exacto tras la cirugia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso `seq_len=512`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente FP16/BF16; no se documentan cuantizaciones GGUF o AWQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 114,86 MB) mas `config.json` (2,2 KB) y `tokenizer.json` (10,89 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer decoder-only con 24 capas, `hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV (GQA 14:2) y `head_dim=64`. La cirugia sustituye la atencion en 18 de las 24 capas mediante `QwenAttentionAdapter`, que mapea las proyecciones de `Qwen2Attention` con expansion automatica de cabezas KV (7x donde es necesario) y aplica el contrato de bypass de una sola `o_proj`. El operador `ZeroSAttention` soporta causalidad, bidireccionalidad, atencion cruzada, GQA nativo y RoPE, y se implementa como operador de atencion personalizado.

El entrenamiento consiste en una destilacion de conocimiento en dos etapas sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`). La etapa 0 (cero-shot tras la cirugia) arroja una perplejidad causal de 406.888,29. La etapa 1 (alineamiento con backbone congelado) ejecuta 67 pasos en 54,3 s con `lm_head` puenteado y perdida MSE + coseno por capa con peso 0,25. La etapa 2 (destilacion de representaciones multicapa) ejecuta 154 pasos en 125,6 s con MSE + coseno por capa con peso 0,50. En total, 221 pasos en 180,2 s con `seq_len=512`, `grad_accum=4` y `topk=64`, alcanzando 17.333 MB de VRAM pico en FP16 con parametros maestros del estudiante en FP32. La perplejidad final de validacion es 656,20 (delta de -406.232,09).

## Capacidades

- Generacion de texto autoregresiva causal en ingles, heredada de Qwen2.5-0.5B.
- Atencion hibrida con soporte de causalidad, bidireccionalidad y atencion cruzada a nivel de operador.
- Soporte nativo de GQA (14 cabezas de consulta, 2 KV) y RoPE.
- Conversacion y generacion de texto (pipeline `text-generation`, tags `conversational`).
- No se documentan capacidades de tool calling, agentes, vision, audio, modo de razonamiento ni matematicas avanzadas; el checkpoint es un experimento de atencion sobre WikiText-2 y no se ha evaluado en esas tareas.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint sirve como referencia reproducible para medir la degradacion y recuperacion de perplejidad al sustituir atencion cuadratica por un operador lineal de media cero en un transformer preentrenado.
- Experimentos de cirugia de atencion con NeuralOps: permite validar el flujo `apply_qwen_attention_surgery` + carga de pesos con `strict=False` y comparar patrones hibridos (aqui 3:1) frente a otros del `ATTENTION_REGISTRY`.
- Destilacion de conocimiento como linea base: la telemetria de dos etapas (67 + 154 pasos, 180,2 s, 17.333 MB de VRAM pico) sirve para calibrar presupuestos de recuperacion en modelos de 0,5B.
- Evaluacion de perplejidad en WikiText-2: util como punto de comparacion para operadores de atencion alternativos medidos sobre `wikitext-2-raw-v1` en split de validacion.
- Prototipado educativo de atencion lineal: al ser un modelo de 0,5B con pesos de atencion de 114,86 MB, permite inspeccionar y modificar capas concretas en entornos de laboratorio.
- Pruebas de integracion de la libreria `neuralops`: el `load_surgeried_model` del Hub API permite cargar el checkpoint en una linea y verificar compatibilidad de la libreria en pipelines de investigacion.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Perplejidad (causal LM) | Salesforce/wikitext, `wikitext-2-raw-v1`, validation | 656,20 |
| Perplejidad pre-KD (etapa 0) | `wikitext-2-raw-v1` | 406.888,29 |
| Delta de perplejidad | `wikitext-2-raw-v1` | -406.232,09 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento con destilacion en dos etapas alcanzo 17.333 MB pico en FP16 con parametros maestros en FP32 y `seq_len=512`. Para inferencia en FP16 de un modelo de 0,5B se espera un consumo muy inferior, pero no hay cifra publicada.
- GPU recomendadas: no disponible; el autor no especifica el modelo de GPU usado en el entrenamiento.
- Cabe en GPU de consumo: si, por el tamano de 0,5B y los 114,86 MB de pesos de atencion, aunque no se documenta una configuracion concreta.
- Opciones de despliegue: carga mediante `transformers` (`AutoModelForCausalLM` + `AutoTokenizer`) aplicando la cirugia con `apply_qwen_attention_surgery`, o mediante `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; solo se reporta el tiempo de entrenamiento (180,2 s para 221 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-zeros-attention-wikitext2` | 0,5B | no disponible | 656,20 (validation) | MIT | Hugging Face, pesos de atencion unicamente |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 0,5B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face |
| Otros operadores del `ATTENTION_REGISTRY` de NeuralOps | 0,5B | no disponible | no disponible | MIT (libreria) | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Perplejidad de validacion de 656,20, muy superior a la de un modelo de 0,5B bien entrenado en ingles; el checkpoint no es apto para produccion.
- El repositorio contiene solo `attention_weights.safetensors` (114,86 MB), no un modelo completo: requiere cargar `Qwen/Qwen2.5-0.5B`, aplicar la cirugia y cargar los pesos con `strict=False`.
- El resultado del benchmark esta marcado como `verified: false` por el propio autor.
- Entrenado exclusivamente sobre WikiText-2 en ingles; no hay evaluacion multilingue ni de dominios generales.
- Riesgo alto de alucinacion y de generacion incoherente dado el nivel de perplejidad y el alcance limitado del ajuste.
- No se documentan sesgos, evaluaciones de seguridad ni comportamientos en tool calling o agentes.
- Licencia MIT en el repositorio, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse antes de uso comercial.
- El codigo de ejemplo de la model card referencia el repositorio `tahamajs/qwen-2.5-0.5b-zeros-attention-wikitext2`, distinto del ID `Hooshaai/qwen-2.5-0.5b-zeros-attention-wikitext2`; conviene comprobar cual es el ID operativo.
- La longitud de contexto no se documenta; el entrenamiento uso `seq_len=512`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-zeros-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext
