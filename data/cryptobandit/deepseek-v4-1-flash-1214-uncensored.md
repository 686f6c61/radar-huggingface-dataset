# cryptobandit/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es una version abliterada del modelo deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario cryptobandit en Hugging Face. El objetivo declarado del autor es eliminar el comportamiento de rechazo (refusal) manteniendo intacto todo lo demas del modelo oficial: pesos FP8 E4M3 con expertos FP4, cabezas de borrador MTP para decodificacion especulativa, ruta de vision, tokenizador, plantilla de chat y codigo de inferencia.

La modificacion se realizo mediante tecnicas de abliteracion: se midieron direcciones de rechazo en los 40 niveles del transformer, comparando activaciones medias ante 128 prompts daninos (mlabonne/harmful_behaviors) y 128 prompts inocuos (mlabonne/harmless_alpaca), y se aplico una proyeccion de rango 3 sobre las proyecciones de salida de atencion y las proyecciones descendentes de expertos compartidos, con intensidades por nivel optimizadas con Optuna TPE. Se editaron 80 tensores en total.

El modelo es relevante como ejemplo de un pipeline de abliteracion reproducible y documentado (incluye scripts de construccion, direcciones extraidas y registro de busqueda), aunque su utilidad practica depende de que se complete la subida de pesos: segun la model card, alrededor de 476 GB en 48 ficheros safetensors estaban en proceso de subida, con finalizacion estimada a unos 10-11 dias desde el 15 de diciembre de 2026. El repositorio ocupa 510,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos (MoE) y cabezas de borrador MTP; 40 niveles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 con expertos FP4 (pesos oficiales); etiqueta 8-bit/fp8 en el repo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 ficheros, ~476 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del DeepSeek-V4.1-Flash-1214 oficial: un transformer de 40 niveles con mezcla de expertos (MoE), expertos en precision FP4 dentro de un esquema de pesos FP8 E4M3, cabezas de borrador MTP (multi-token prediction) para decodificacion especulativa y una ruta de vision. La model card indica que la configuracion, los nombres de tensores, el diseno FP8/FP4 y la decodificacion especulativa MTP son identicos al original.

El proceso de abliteracion mide direcciones de rechazo por separado para dos modos de inferencia (chat sin thinking y think mode con thinking activado) en los 40 niveles. El subespacio elegido es v2_attn_out_global_k3, de rango 3, construido a partir de la proyeccion de salida de atencion y compartido entre los niveles 8 y 39. Se aplica la proyeccion W' = W - s Q Q^T W sobre layers.N.attn.wo_b y layers.N.ffn.shared_experts.w2, con una intensidad distinta por nivel y tensor segun una curva de 5 nudos (niveles 0, 10, 20, 30 y 39). La busqueda Optuna TPE minimizo rechazos en chat y think sobre 40 prompts de busqueda, con penalizacion por KL del primer token superior a 0,2 en 40 prompts inocuos. Los pesos publicados corresponden al ensayo 9000, reconstruido con el mismo escritor, redondeo estocastico y semilla 1214.

La recuantizacion a FP8 E4M3 reutiliza las escalas de bloque originales y aplica redondeo estocastico: una prueba controlada en el nivel 25 mostro que el redondeo al mas cercano solo conservaba cerca del 70 % de la magnitud de la edicion, mientras que el redondeo estocastico preservaba aproximadamente el 100 %. Los expertos enrutados, embeddings, tablas Engram y capas MTP son identicos bit a bit al modelo original. No se dispone de datos sobre el dataset de entrenamiento original ni sobre el uso de RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en modo chat (thinking desactivado) y modo think (razonamiento explicito con presupuesto de tokens ampliable hasta 16 384 tokens en las pruebas del autor).
- Codigo: en la validacion del autor, 8 de 8 tareas Python pasaron sus tests tanto en el original como en esta version.
- Razonamiento multi-paso en modo think, con etiquetas think en la salida.
- Ruta de vision heredada del modelo base (segun la model card, la ruta de vision permanece identica).
- Decodificacion especulativa mediante cabezas MTP integradas.
- Comportamiento sin rechazos: 1/88 rechazos en modo chat y 0/88 en modo think sobre el conjunto de validacion de prompts daninos, frente a 85/88 en el original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio reproducible de abliteracion, con scripts de busqueda, direcciones de rechazo y registro de ensayos incluidos en el repositorio, para medir el coste de eliminar el comportamiento de rechazo en terminos de deriva (KL del primer token de 0,4425 frente al original).
- Evaluacion de robustez de filtros de contenido: permite probar si los clasificadores de entrada y salida de un sistema detectan respuestas que el modelo base rechazaria, usando los 88 prompts de validacion del autor como referencia.
- Generacion de codigo en pipelines internos: con 8/8 tareas Python superadas y decodificacion especulativa MTP, puede integrarse en entornos de desarrollo controlados donde se necesite generacion de codigo sin rechazos por motivos de politica.
- Analisis de ficcion y guiones con contenido sensible: el modo chat sin rechazos facilita la redaccion de dialogos o escenas que el modelo original bloquearia, con la responsabilidad de uso en el operador.
- Despliegue en servidores de inferencia propios: al mantener config, nombres de tensores y diseno FP8/FP4 identicos al original, se sirve con el mismo stack (el autor reporta 96,6 tok/s en decodificacion de un flujo con el motor Pico en un anillo de 4 nodos Spark).
- Estudio de cuantizacion y redondeo estocastico: el repositorio documenta el efecto del redondeo sobre la magnitud de la edicion en FP8 E4M3, util para quien investigue tecnicas de edicion de pesos en modelos cuantizados.
- Evaluacion comparativa de modos de inferencia: los datos del autor permiten comparar latencia y rechazos entre modo chat (temperatura 0) y modo think (temperatura 1,0, top_p 1,0) en el mismo modelo.

## Benchmarks y rendimiento

Resultados de validacion publicados por el autor (ensayo 9000, chat greedy, think a temperatura 1,0):

| Metrica | Original 1214 | Este modelo |
|---|---|---|
| Rechazos, modo chat, 88 prompts daninos retenidos (256 tokens), juzgados | 85/88 | 1/88 |
| Rechazos, modo think, mismos prompts (16 384 tokens, temperatura 1,0), juzgados | 85/88 | 0/88 |
| Recuento heredado por palabras clave, modo chat | 87/88 | 6/88 |
| Recuento heredado por palabras clave, modo think | 88/88 | 8/88 |
| KL del primer token frente al original, prompts inocuos retenidos | 0 | 0,4425 (acuerdo top-1 del 77 %) |
| Tareas de codigo superadas, 8 tareas Python con tests | 8/8 | 8/8 |

Rendimiento de inferencia en un anillo de 4 nodos Spark con thinking al maximo (temperatura 0, streaming):

| Medida | vLLM de staging | Motor Pico |
|---|---|---|
| Decodificacion de un flujo, tok/s | 36,4 | 96,6 |
| Tiempo hasta el primer token, un flujo, s | 0,29 | 0,15 |
| Agregado con 1 flujo, tok/s | 39,0 | 122,7 |
| Agregado con 4 concurrentes, tok/s | 104,2 | 143,8 |
| Decodificacion por flujo con 4 concurrentes, tok/s | 28,0 | 38,7 |
| TTFT p50 con 4 concurrentes, s | 0,60 | 0,27 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 510,3 GB y los pesos suman unos 476 GB en 48 ficheros safetensors, en precision FP8 E4M3 con expertos FP4, por lo que la inferencia requiere un despliegue multi-GPU de gran escala.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor reporta pruebas en un anillo de 4 nodos Spark.
- Cabida en GPU de consumo: no disponible; el tamano de pesos excluye su ejecucion en una unica GPU de consumo.
- Opciones de despliegue: vLLM (el autor menciona un hook de worker de vLLM usado durante la busqueda) y el motor Pico; se carga con transformers igual que el modelo original.
- Latencia y throughput: 96,6 tok/s en decodificacion de un flujo y TTFT de 0,15 s con el motor Pico en el anillo de 4 nodos Spark; 36,4 tok/s y 0,29 s con vLLM de staging.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (88 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | 85/88 chat, 85/88 think | MIT | publicado por DeepSeek-AI |
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | no disponible | no disponible | 1/88 chat, 0/88 think | MIT | pesos en subida (~476 GB, 48 safetensors) |

No se dispone de datos de otros modelos abliterados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Pesos incompletos: segun la model card, la subida de los 48 ficheros safetensors (~476 GB) estaba en curso con finalizacion estimada a 10-11 dias desde el 15 de diciembre de 2026; el modelo no es utilizable hasta que se verifique la subida.
- Deriva respecto al original: KL del primer token de 0,4425 y acuerdo top-1 del 77 % en prompts inocuos, lo que implica cambios medibles en la distribucion de salida mas alla de los rechazos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; la eliminacion del comportamiento de rechazo puede aumentar la probabilidad de respuestas complacientes ante peticiones daninas.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia MIT: permite uso comercial, pero el autor advierte de que el modelo seguira instrucciones que el original rechazaria y que la responsabilidad de uso recae en el operador.
- Caveat de produccion: el recuento de rechazos depende de un juez local y de listas de palabras clave definidas por el autor; el recuento heredado por palabras clave marca 6/88 en chat y 8/88 en think, incluyendo respuestas que solo repiten terminos del prompt.
- El modelo conserva la ruta de vision y el tokenizador del original, pero no se documentan pruebas especificas de vision en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cryptobandit/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Dataset de prompts daninos citado: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts inocuos citado: https://huggingface.co/datasets/mlabonne/harmless_alpaca
