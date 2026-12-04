# llaa33219/CWEM-KAN-LM-10.8M-en-from-scratch-chat-training

## Resumen

CWEM-KAN-LM-10.8M-en-from-scratch-chat-training es un modelo de lenguaje a nivel de byte desarrollado por el autor independiente llaa33219 dentro de la serie CWEM-KAN-LM. Con 10.767.104 parametros, emplea una columna vertebral V7 basada en KAN (Kolmogorov-Arnold Networks) con funciones de onda wavelet de Chebyshev evaluadas como producto matricial, en lugar de las capas densas convencionales de un transformer estandar. No usa tokenizador: el vocabulario son los 256 valores de byte UTF-8 y el modelo predice el siguiente byte directamente.

La particularidad de esta variante concreta es que se entreno desde inicializacion aleatoria directamente sobre datos de chat de SmolTalk, sin preentrenamiento previo en texto web. El autor la describe explicitamente como el "modelo de advertencia" de la serie: la continuacion extendida del entrenamiento sobreajusto (perplejidad de validacion paso de 6,61 a 6,91), por lo que los pesos publicados corresponden a la parada temprana original.

Es relevante como pieza de investigacion sobre arquitecturas alternativas (KAN con base wavelet) en el regimen de modelos ultrapequenos y como banco de pruebas reproducible de entrenamiento desde cero en hardware de consumo (RTX 3070 y RTX 5060 Ti). No esta pensado para uso en produccion ni para tareas de generacion de texto de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7: byte-level, 2 mezcladores FIR causales depthwise, backbone feed-forward KAN con base wavelet de Chebyshev, cabeza de salida atada |
| Parametros totales | 10.767.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 bytes |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32; la model card no documenta cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Parametros de configuracion: `d_model = 512`, `hidden_dim = 1024`, `degree = 3` (ordenes locales T_0..T_3), `levels = 2` (N = 4 soportes), vocabulario de 256 bytes, cabeza atada.

## Arquitectura y entrenamiento

El modelo opera a nivel de byte puro: el texto se codifica en UTF-8, el vocabulario es de 256 valores y los limites de documento se marcan con EOS = byte 0 (NUL), un byte ordinario del vocabulario y no un token especial. La secuencia se procesa con embedding de token mas embedding posicional aprendido, dos mezcladores FIR causales depthwise (cada uno dentro de LayerNorm con conexion residual), una LayerNorm final y el backbone feed-forward V7 dentro de una conexion residual, con cabeza de salida atada al embedding.

El backbone V7 es un KAN de matriz de evaluacion con wavelet de Chebyshev: cada arista aprende una funcion univariante expandida en una base wavelet compacta y la capa se evalua como `Y = Psi @ W`. Los soportes compactos (`N = 2^levels`) particionan el dominio de entrada mapeado a `[-1, 1]` y la base es exactamente cero fuera de su soporte; en el soporte `n` con coordenada local `z`, `E_0 = sqrt(N/pi)` y `E_m = sqrt(2N/pi) * T_m(z)` para `m >= 1`, con `T_m` por la recurrencia estable de Chebyshev. Ademas, `N - 1` logits por caracteristica de entrada parametrizan un mapa monotono de nudos libres con ancho softmax que aprende donde mira la base (grid warp aprendido), con continuidad c0 exacta en los bordes de soporte. Todo el calculo es fp32 (TF32 desactivado), con grafos de entrenamiento CUDA estaticos multi-paso y AdamW fusionado capturable.

El entrenamiento de esta variante consistio en 48.828 pasos sobre datos de chat de SmolTalk partiendo de inicializacion aleatoria, sin preentrenamiento en texto web. Se ejecuto en una RTX 3070; la evaluacion final agoto memoria en esa GPU y se completo en una RTX 5060 Ti a partir de los pesos guardados. Una continuacion extendida con 4x de presupuesto sobreajusto (perplejidad de validacion de 6,61 a 6,91), por lo que se publicaron los pesos de la parada temprana original. La plantilla de chat usa etiquetas de rol planas (`User:`, `Assistant:`, `System:`), sin tokens especiales tipo ChatML.

## Capacidades

- Generacion de texto a nivel de byte en ingles, con prediccion del siguiente byte UTF-8.
- Conversacion de un solo turno o multi-turno muy corta mediante la plantilla de roles plana.
- Modelado de lenguaje de caracteres/bytes: util para estudiar tokenizacion alternativa y fronteras de documento via byte NUL.
- Razonamiento, matematicas y codigo: no documentados ni evaluados; el tamano y el contexto de 256 bytes lo hacen inviable para tareas reales.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: ninguna (sin modo thinking, sin vision, sin audio).

## Casos de uso

- Investigacion de arquitecturas KAN: el modelo sirve como referencia reproducible de un KAN con base wavelet de Chebyshev en regimen ultrapequeno, para comparar curvas de perplejidad frente a transformers de igual presupuesto.
- Estudio de modelos byte-level sin tokenizador: permite analizar como aprende un modelo a predecir bytes UTF-8 y a usar el byte NUL como delimitador de documento, sin artefactos de BPE.
- Reproduccion de experimentos en hardware de consumo: el entrenamiento completo cabe en una RTX 3070, lo que facilita replicar el pipeline y medir el efecto del sobreajuste con presupuestos extendidos.
- Docencia y divulgacion: ejemplo didactico de entrenamiento desde cero sobre datos de chat, con plantilla de roles simple y sin tokens especiales.
- Pruebas de infraestructura de inferencia: banco de pruebas ligero para validar cargas de safetensors y pipelines de generacion en entornos con recursos minimos.
- Analisis de sobreajuste en modelos pequenos: la variante publicada (parada temprana) y la continuacion sobreajustada permiten estudiar el punto de inflexion del sobreajuste en datos de chat.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | HuggingFaceTB/smoltalk | byte-level validation perplexity | 6,61 |

Contexto de la serie (mejor perplejidad de validacion a nivel de byte, segun el manifiesto del autor):

| Tamano | Parametros | en base | en scratch (este modelo) | en chat | ko base | ko scratch | ko chat |
|---|---|---|---|---|---|---|---|
| 1.00k | 1.000 | 21,26 | 17,53 | 19,78 | 22,35 | 16,86 | 18,13 |
| 9.98k | 9.984 | 8,74 | 7,49 | 7,70 | 7,76 | 5,49 | 5,51 |
| 100k | 100.048 | 5,64 | 4,47 | 4,52 | 5,47 | 3,56 | 3,59 |
| 1.11M | 1.112.096 | 4,95 | 3,79 | 3,46 | 4,78 | 2,98 | 2,95 |
| 10.8M | 10.767.104 | 8,19 | **6,61** | 3,40 | 6,03 | 4,01 | 2,69 |

Advertencias del autor: la perplejidad a nivel de byte no es comparable con la de nivel de token (un "token" aqui es un byte) y las tres recetas se validan sobre datos distintos, por lo que las columnas tampoco son comparables entre si.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (10,8M parametros, unos 43 MB de pesos mas activaciones para contexto de 256 bytes); en la practica cabe en cualquier GPU.
- GPU recomendadas: cualquier GPU consumer moderna; el autor entreno en RTX 3070 y finalizo la evaluacion en RTX 5060 Ti. Tambien viable en CPU.
- Cabe en GPU consumer: si, en todas las gamas actuales, incluidas integradas.
- Opciones de despliegue: carga directa de safetensors; el autor publica el codigo en GitHub. No hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI (arquitectura no estandar).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CWEM-KAN-LM-10.8M-en-from-scratch-chat-training | 10,8M | 256 bytes | KAN wavelet de Chebyshev, byte-level | apache-2.0 | Hugging Face |
| CWEM-KAN-LM-10.8M-en-chat (misma serie) | 10,8M | 256 bytes | KAN wavelet de Chebyshev, byte-level | apache-2.0 | Hugging Face |
| CWEM-KAN-LM-1.11M-en-chat (misma serie) | 1,11M | 256 bytes | KAN wavelet de Chebyshev, byte-level | apache-2.0 | Hugging Face |
| Modelos transformer ultrapequenos tipo TinyStories | no disponible | no disponible | Transformer | no disponible | no disponible |

Dentro de la propia serie, la variante `en chat` de 10,8M obtiene mejor perplejidad (3,40 frente a 6,61), aunque sobre un flujo de validacion distinto; la comparacion directa no es valida segun el autor. No se dispone de datos de benchmarks frente a transformers de tamano equivalente en la informacion proporcionada.

## Limitaciones y advertencias

- Sobreajuste documentado: la continuacion extendida del entrenamiento empeoro la perplejidad de validacion (6,61 a 6,91); los pesos publicados son los de la parada temprana.
- Contexto de solo 256 bytes: insuficiente para conversaciones o documentos reales.
- Solo ingles declarado; sin capacidades multilingues evaluadas.
- Perplejidad a nivel de byte no comparable con metricas de nivel de token de otros modelos; evita comparaciones directas con benchmarks estandar (MMLU, HumanEval, GSM8K), que no se han publicado.
- Arquitectura no estandar: no hay soporte conocido en frameworks de inferencia populares, lo que complica el despliegue en produccion.
- Riesgo alto de alucinacion y de texto incoherente por el tamano y el regimen de entrenamiento; no apto para uso comercial real pese a la licencia apache-2.0.
- Sesgos: no documentados; al entrenarse solo con SmolTalk en ingles, hereda los sesgos de ese corpus.
- Modelo de investigacion: el propio autor lo presenta como "modelo de advertencia" de la serie.

## Enlaces

- Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-10.8M-en-from-scratch-chat-training
- Repositorio de codigo: https://github.com/llaa33219/cwem-kan
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Logo de la serie: https://raw.githubusercontent.com/llaa33219/cwem-kan/main/logo.svg
- Otras variantes de la serie: https://huggingface.co/llaa33219 (30 modelos con el patron `CWEM-KAN-LM-<size>-<lang>-<recipe>`)
