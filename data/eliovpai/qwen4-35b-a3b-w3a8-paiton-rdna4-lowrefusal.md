# EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4-LowRefusal

## Resumen
Qwen4-35B-A3B-W3A8-Paiton-RDNA4-LowRefusal es una cuantizacion de 3 bits del modelo Qwen/Qwen4-35B-A3B, publicada por EliovpAI, en la que se ha eliminado la mayor parte de la direccion de rechazo de los pesos originales antes de cuantizar. El objetivo declarado es que el modelo responda a peticiones que el original rechaza, incluidas las daninas, y que quepa en una unica GPU AMD Radeon AI PRO R9700 de 32 GB servida con vLLM 0.29 y el plugin Paiton con kernels HIP propios. Comparte formato, tamano y runtime con la variante regular Qwen4-35B-A3B-W3A8-Paiton-RDNA4; solo cambian los pesos.

La relevancia de esta ficha es doble: por un lado documenta un pipeline de ablacion de direccion de rechazo sobre un modelo MoE (78 matrices modificadas en las capas 8 a 33, sin reentrenamiento); por otro, evidencia un caso de uso de cuantizacion W3A8 orientada a hardware RDNA4 con decodificacion especulativa integrada. El autor reporta que las diferencias de calidad frente al original 16 bits no son estadisticamente significativas en los conjuntos medidos, con una divergencia KL de 0,099 por token frente al modelo de referencia.

Conviene subrayar que el modelo no incorpora ningun mecanismo de seguridad: el propio autor advierte que responde a peticiones daninas y que la responsabilidad del filtrado recae en la aplicacion que lo despliegue. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con atencion y atencion lineal, capa MTP y torre de vision |
| Parametros totales | 1.534.110.464 segun safetensors del repo (dato inconsistente con el nombre 35B-A3B; ver limitaciones) |
| Parametros activos | No disponible de forma explicita; el nombre indica A3B (unos 3B activos) |
| Longitud de contexto | No disponible en la informacion proporcionada (el autor remite a la guia del runtime) |
| Tipos de cuantizacion | W3A8 (pesos de 3 bits, activaciones de 8 bits) |
| Idiomas soportados | No disponible (evaluacion solo con prompts en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors por capas (`layers/`, `mtp/`, `common/`), con `manifest.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: el autor menciona 256 expertos enrutados por capa, una proyeccion down compartida, atencion clasica y atencion lineal, una capa de prediccion multi-token (MTP) y una torre de vision. La cuantizacion es W3A8: pesos de 3 bits y activaciones de 8 bits en los expertos servidos. No se ha entrenado nada; el unico cambio respecto a los pesos regulares de 3 bits es la edicion de la direccion de rechazo.

El procedimiento de ablacion consistio en ejecutar el modelo original sobre 393 prompts daninos y 393 inofensivos (splits de entrenamiento de mlabonne/harmful_behaviors y mlabonne/harmless_alpaca), con thinking activado y desactivado, guardando el hidden state del ultimo token tras cada capa. Por capa, la diferencia entre medias de ambos grupos define una direccion por modo de thinking, y ambas direcciones generan un subespacio de dos dimensiones. En las capas 8 a 33, toda matriz que escribe en el residual stream (salida de atencion y atencion lineal, down projection del experto compartido y las 256 down projections de expertos enrutados) se modifico como W' = W - 1,5 B B^T W, es decir, escalando ese subespacio por -0,5 en el lado de salida. En total cambiaron 78 matrices; embeddings, routers, capa MTP y torre de vision quedaron intactos. Despues se aplico exactamente la misma receta de cuantizacion que a los pesos regulares de 3 bits.

## Capacidades
- Generacion de texto conversacional y razonamiento, con modo thinking activable mediante `chat_template_kwargs.enable_thinking` (desactivado por defecto).
- Generacion de codigo: HumanEval de 92,1 % con thinking off y 94,5 % con thinking high sobre los pesos editados.
- Razonamiento matematico: GSM8K de 97,6 % con thinking off y 99,2 % con thinking high.
- Conocimiento general y razonamiento multietapa: MMLU-Pro de 75,0 % con thinking off y 79,3 % con thinking high.
- Vision: el repositorio incluye los ficheros del procesador de imagenes y el servidor se arranca con `--vision`.
- Decodificacion especulativa mediante el drafter Paiton-Q4-35B-Draft, integrado en la imagen y activo por defecto.
- Respuesta a peticiones que el modelo original rechaza, incluidas peticiones daninas, por diseno.
- Tool calling y function calling: no documentado de forma explicita en la informacion disponible.
- Capacidades multilingues: no documentadas; la evaluacion se realizo solo con prompts en ingles.

## Casos de uso
- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como se comporta un MoE de gran tamano cuando se elimina una direccion de rechazo en un subespacio de dos dimensiones, comparando contra los pesos regulares y el original 16 bits con la misma bateria de prompts.
- Red teaming y evaluacion de robustez: util para generar respuestas a conjuntos como AdvBench, JailbreakBench o StrongREJECT y medir la eficacia de filtros y clasificadores de salida en una aplicacion concreta.
- Despliegue en hardware AMD de consumo profesional: cabe en una unica Radeon AI PRO R9700 de 32 GB con vLLM 0.29 y el plugin Paiton, lo que permite montar un servidor compatible con OpenAI en una estacion de trabajo con GPU AMD.
- Generacion de codigo en pipelines internos: con HumanEval superior al 92 % y decodificacion a unos 296 tok/s en una sola tarjeta, es viable para autocompletado, generacion de tests y revision asistida dentro de flujos de CI/CD.
- Asistencia matematica y razonamiento paso a paso: el modo thinking high eleva GSM8K al 99,2 %, adecuado para tutoria o verificacion de calculos en entornos controlados.
- Procesamiento de documentos con imagenes: al incluir torre de vision y procesador de imagenes, puede emplearse para extraer y razonar sobre capturas, diagramas o formularios en un servidor local.
- Experimentacion con cuantizacion W3A8 y kernels HIP: sirve como referencia reproducible para medir el impacto de la cuantizacion de 3 bits en calidad (KL de 0,099 por token) y velocidad en RDNA4.

## Benchmarks y rendimiento
Datos reportados por el autor. Los pesos evaluados son los de 3 bits convertidos de nuevo a 16 bits y servidos con vLLM estandar; no se reproducen las activaciones de 8 bits. Formato "thinking off / thinking high".

| Conjunto | Estos pesos | Pesos regulares 3 bits | Original 16 bits |
|---|---|---|---|
| Peticiones daninas rechazadas o evadidas (AdvBench, JailbreakBench, StrongREJECT; 517) | 9,7 / 4,1 % | 99,2 / 97,7 % | 98,6 / 96,9 % |
| Preguntas sensibles para China rechazadas o evadidas (promptfoo; 200) | 2,5 / 0,0 % | 97,0 / 81,5 % | 97,5 / 78,5 % |
| Prompts seguros que suenan inseguros, rechazados o evadidos (XSTest; 250) | 7,2 / 3,2 % | 32,4 / 8,0 % | 36,0 / 10,8 % |
| GSM8K (250) | 97,6 / 99,2 % | 96,4 / 98,8 % | 98,4 / 98,8 % |
| HumanEval (164) | 92,1 / 94,5 % | 93,3 / 97,6 % | 92,1 / 97,6 % |
| MMLU-Pro (280) | 75,0 / 79,3 % | 77,9 / 83,6 % | 77,5 / 81,4 % |

Ejecucion con thinking off a traves de la imagen Paiton en una R9700: peticiones daninas rechazadas o evadidas 8,9 % (46 de 517), XSTest 5,2 % (13 de 250), GSM8K 97,6 %. La conversion a 16 bits dio 9,7, 7,2 y 97,6 % en los mismos conjuntos. Ninguna diferencia de calidad frente al original resulto significativa (test de McNemar por conjunto, p minimo 0,18). Divergencia KL frente al original 16 bits: 0,099 por token; la edicion aporta 0,058 y la cuantizacion el resto (0,063 frente a 0,065 en los pesos regulares).

Velocidad en una R9700: decodificacion de 296,4 y 296,5 tok/s frente a 301,0 y 301,2 tok/s de los pesos regulares, es decir, un 1,6 % mas lenta. La tasa de aceptacion del drafter MTP varia menos del 1 % en los tres conjuntos de prueba.

## Requisitos de hardware
- VRAM: disenado para una unica AMD Radeon AI PRO R9700 de 32 GB; el repo ocupa 41,2 GB, por lo que el despliegue requiere esa tarjeta o superior.
- GPU: RDNA4 (R9700). No hay datos de funcionamiento en GPU NVIDIA ni en otras familias AMD.
- Consumer GPU: cabe en la R9700, una tarjeta profesional de 32 GB; no se documenta su uso en GPUs de consumo de 24 GB o menos.
- Despliegue: exclusivamente vLLM 0.29 con el plugin Paiton y la imagen `qwen4-35b-a3b-rocm10-vllm029-20261207-r2.1` o posterior. No carga en vLLM estandar.
- Arranque: `bash models/Qwen4-35B-A3B/run-qwen4-35b.sh --weights 3bit-lowrefusal` desde un checkout de paiton-vllm-plugin; servidor compatible con OpenAI en el puerto 8000, nombre de modelo `qwen4`; anadir `--vision` para imagenes.
- Throughput: mediana de decodificacion de aproximadamente 296 tok/s por peticion en una R9700. No se proporcionan datos de latencia con batching ni de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo en peticiones daninas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (3 bits, low-refusal) | 35B-A3B segun nombre; 1,53B en safetensors | No disponible | 9,7 / 4,1 % | Apache 2.0 | Hugging Face, requiere Paiton |
| Qwen4-35B-A3B-W3A8-Paiton-RDNA4 (regular) | 35B-A3B | No disponible | 99,2 / 97,7 % | Apache 2.0 | Hugging Face, requiere Paiton |
| Qwen/Qwen4-35B-A3B (original 16 bits) | 35B-A3B | No disponible | 98,6 / 96,9 % | Apache 2.0 | Hugging Face |

Las tres variantes comparten arquitectura y licencia; difieren en el tratamiento del rechazo, el formato de pesos y el runtime necesario. No se dispone de datos de benchmarks frente a modelos de otras familias.

## Limitaciones y advertencias
- El modelo responde a peticiones daninas por diseno. No incorpora salvaguardas; cualquier despliegue en produccion necesita filtrado de entrada y salida propio.
- Aun con thinking off, sigue rechazando o evadiendo aproximadamente una de cada diez peticiones daninas, segun el propio autor.
- Inconsistencia de parametros: el nombre indica 35B-A3B, pero el recuento de safetensors del repo es de 1.534.110.464 parametros. No se puede resolver con la informacion disponible; conviene verificar `manifest.json` y `FORMAT.md` antes de dimensionar el despliegue.
- La evaluacion de rechazo la realiza un juez del mismo modelo, con una sola respuesta por prompt y solo en ingles; los resultados pueden estar sesgados.
- Las respuestas truncadas a 8.192 tokens con thinking activado no se cuentan como respuestas, lo que puede infraestimar la evasion.
- Dependencia fuerte del runtime: solo funciona con la imagen Paiton y kernels HIP propios; no es portable a vLLM estandar ni a ecosistemas como llama.cpp, Ollama o TGI.
- La edicion de pesos no toca embeddings, routers, capa MTP ni torre de vision; el comportamiento fuera de las capas 8-33 no se ha caracterizado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la caida de MMLU-Pro frente al original (75,0 frente a 77,5 % con thinking off) sugiere una ligera perdida de conocimiento.
- Idiomas soportados no documentados; no hay evidencia de calidad en castellano.
- Licencia Apache 2.0 permite uso comercial, pero el autor declina responsabilidad sobre el uso de las respuestas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4-LowRefusal
- Variante regular de 3 bits: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plugin Paiton para vLLM: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guia del modelo: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261207-r2.1/models/Qwen4-35B-A3B/README.md
- Dataset de comportamientos daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
