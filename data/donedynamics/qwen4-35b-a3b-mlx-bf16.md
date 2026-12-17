# donedynamics/Qwen4-35B-A3B-MLX-bf16

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen de Alibaba, con 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token. Esta ficha corresponde a la conversion a formato MLX en bf16 realizada por el usuario donedynamics, optimizada para Apple Silicon. El modelo emplea una arquitectura hibrida de atencion lineal y dispersa, con una ventana de contexto de 1 048 576 tokens, y esta disenado exclusivamente para texto.

La relevancia de esta publicacion radica en que ofrece una receta de conversion y cuantizacion especifica para la arquitectura `qwen4_moe`, que la version publicada de `mlx-lm` (0.32.2) todavia no soporta de forma nativa. Ademas, incorpora la cabeza de prediccion multi-token (MTP) de Qwen, que acelera la decodificacion entre 1,88x y 3,87x segun el caso, y documenta un recetario de cuantizacion que evita la perdida de perplejidad que produce la cuantizacion uniforme a 4 bits en esta arquitectura.

El checkpoint ocupa 111,1 GB en disco en bf16 (223,8 GB de tamano total del repositorio) y esta publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida lineal/dispersa y hyper-connections |
| Parametros totales | 56 376 690 595 (metadatos del Hub); la model card indica 35B |
| Parametros activos | ~3B por token (segun la model card) |
| Longitud de contexto | 1 048 576 tokens |
| Tipos de cuantizacion | bf16 (esta build); el autor publica tambien 4-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible (la model card no lista idiomas; las pruebas de cordura incluyen turco y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con atencion hibrida que combina mecanismos lineales y dispersos, lo que permite manejar contextos de hasta 1 048 576 tokens con un coste computacional reducido. La model card menciona explicitamente la presencia de "hyper-connection mixers" que mezclan cuatro flujos residuales del modelo, un componente que resulta especialmente sensible a la cuantizacion. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de esta conversion no los incluye y no se ha proporcionado la del modelo base.

La innovacion tecnica mas destacable de esta build es la inclusion de la cabeza de prediccion multi-token (MTP) de Qwen (una capa MoE, 31 tensores, subida por Qwen el 2026-12-07), almacenada en el layout de runtime de oMLX. Esta cabeza borrador predice varios tokens por adelantado y el modelo completo los verifica en una sola pasada, de modo que los borradores aceptados cuestan un paso en lugar de varios. La model card insiste en que cada token sigue siendo eleccion del modelo completo: la cabeza solo decide cuantos se verifican a la vez. Ademas, el autor documenta una receta de cuantizacion no uniforme (mixers en bf16, embeddings y `lm_head` a 8 bits, group size 32) que reduce la perdida de perplejidad de 11,945 a 8,926 frente a la cuantizacion uniforme a 4 bits.

## Capacidades

- Generacion de texto conversacional y de proposito general, con modo de razonamiento (thinking) activado por defecto en la plantilla de chat.
- Razonamiento multi-paso mediante el modo thinking, que puede desactivarse con `enable_thinking=False` para respuestas directas.
- Generacion de codigo, aritmetica, JSON e instrucciones, segun las pruebas de cordura del autor (6/6 superadas en todas las builds).
- Capacidades multilingues parciales: las pruebas de cordura incluyen turco y ruso, aunque no se publica la lista completa de idiomas.
- Decodificacion especulativa mediante la cabeza MTP, con tasas de aceptacion de borradores del 87% en prompt de 4K y del 100% en edicion de copia.
- Soporte de contexto largo de hasta 1 048 576 tokens.
- No soporta vision: la model card remite a la variante VL para imagenes.
- No se menciona soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1 048 576 tokens, manteniendo el historial completo de la interaccion sin truncar.
- Generacion de codigo en produccion: las pruebas de cordura confirman la generacion de codigo y JSON, y el modo thinking permite razonar sobre requisitos antes de emitir la respuesta; puede integrarse en pipelines de revision o generacion asistida.
- Procesamiento de documentos extensos: la ventana de 1M tokens permite analizar contratos, informes o libros completos en una sola pasada, util para extraccion de informacion y resumenes.
- Edicion de copia y reescritura: la cabeza MTP alcanza 248,7 tok/s y 100% de aceptacion en tareas de copy edit, lo que la hace adecuada para reescritura masiva de textos en local.
- Asistente de razonamiento en local para Apple Silicon: el modo thinking y la decodificacion especulativa permiten ejecutar tareas de razonamiento en un Mac Studio con M3 Ultra sin depender de la nube.
- Traduccion y procesamiento multilingue: las pruebas de cordura en turco y ruso sugieren capacidad para tareas multilingues, aunque la lista completa de idiomas no esta documentada.
- Prototipado de agentes conversacionales: el formato de chat con plantilla y modo thinking configurable facilita construir asistentes que alternan razonamiento interno y respuesta directa.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los datos de rendimiento disponibles son mediciones de velocidad, memoria y perplejidad realizadas por el autor en un Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y `mlx` 0.32.5:

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Cordura |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,3 tok/s | 55,2 tok/s | 2608,9 tok/s | 38,3 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 45,2 GB | 53,4 tok/s | 48,4 tok/s | 2485,2 tok/s | 47,8 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,7 tok/s | 2606,3 tok/s | 61,6 GB | 8,920 (+0,007) | 6/6 |
| bf16 | 111,1 GB | 47,2 tok/s | 43,0 tok/s | 2605,9 tok/s | 113,6 GB | 8,913 (+0,000) | 6/6 |

La perplejidad se midio con 64 muestras fijas de 512 tokens y el mismo seed para todas las builds; el bf16 de la familia es 8,913 ± 0,151, por lo que diferencias inferiores a un error estandar son ruido. El autor advierte que son ejecuciones unicas en una sola maquina, no una suite de benchmarks.

Rendimiento con la cabeza MTP activada (oMLX, M3 Ultra, thinking off):

| Prompt | Thinking | MTP off | MTP on | Aceleracion | Aceptacion de borradores |
|---|---|---|---|---|---|
| 4K | off | 64,1 tok/s | 120,6 tok/s | 1,88x | 87% |
| copy edit | off | 64,3 tok/s | 248,7 tok/s | 3,87x | 100% |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 113,6 GB de pico en bf16 a 16K de contexto; 38,3 GB en la build 4-bit; 47,8 GB en 6-bit; 61,6 GB en 8-bit.
- GPU recomendadas: Apple M3 Ultra con 512 GB (entorno de las mediciones); el modelo esta orientado a Apple Silicon mediante MLX.
- Cabe en GPU consumer: no en GPUs consumer convencionales de 24 GB; las builds cuantizadas (4-bit, 35,7 GB) requieren al menos ~40 GB de memoria unificada, por lo que encajan en Mac Studio o MacBook Pro con M-series de gama alta.
- Opciones de despliegue: `mlx-lm` (rama `qwen4-moe` del PR ml-explore/mlx-lm#2140, pendiente de fusionar) y oMLX (`brew install jundot/omlx/omlx`), que expone una API compatible con OpenAI y soporta la cabeza MTP.
- Latencia y throughput estimados: 47,2 tok/s en bf16 (64,1 tok/s con MTP off en oMLX, 120,6 tok/s con MTP on en prompt de 4K); prefill de ~2600 tok/s a 16K.
- Requisito critico: la version publicada de `mlx-lm` (0.32.2) no conoce la arquitectura `qwen4_moe`; hasta que se fusione el PR es necesario instalar la rama fijada al commit `7b35ab57159442082a64f0a8282ea61b4940cd17` y pasar `trust_remote_code`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card no incluye comparativas con otras familias (Llama, DeepSeek, Mixtral, etc.) ni resultados de benchmarks estandar que permitan establecer una comparacion rigurosa. Las unicas referencias comparativas internas son las cuatro builds del mismo modelo (4-bit, 6-bit, 8-bit y bf16) que aparecen en la tabla de rendimiento.

## Limitaciones y advertencias

- La version publicada de `mlx-lm` (0.32.2) no soporta la arquitectura `qwen4_moe`; es imprescindible instalar la rama del PR ml-explore/mlx-lm#2140 fijada a un commit concreto y usar `trust_remote_code` para el tokenizer, que es codigo remoto.
- La plantilla de chat razona por defecto y la respuesta solo empieza tras cerrar las etiquetas think; con un `max_tokens` pequeno se puede devolver solo razonamiento y ninguna respuesta. Es necesario pasar `enable_thinking=False` para respuestas directas.
- La cuantizacion uniforme a 4 bits pierde aproximadamente un tercio de la perplejidad en esta arquitectura; solo la receta no uniforme del autor (mixers en bf16, embeddings y `lm_head` a 8 bits, group size 32) mantiene la calidad.
- No soporta vision; para imagenes hay que usar la variante VL.
- No se publica la lista de idiomas soportados ni datos de sesgos; las pruebas de cordura solo cubren turco y ruso ademas de ingles.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fidelidad ni evaluaciones de seguridad en la informacion disponible.
- Las mediciones de rendimiento son ejecuciones unicas en una sola maquina (M3 Ultra, 512 GB) y el propio autor las califica como orientativas, no como suite de benchmarks.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codigo remoto del tokenizer deben verificarse por separado.
- El checkpoint esta almacenado en el layout de runtime de oMLX; la rama de `mlx-lm` lo lee pero ignora la cabeza MTP, por lo que la aceleracion por decodificacion especulativa solo esta disponible en oMLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-8bit
- PR de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio de scripts y resultados: https://github.com/devrim-1283/donelabs-mlx-builds
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Resultados crudos: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
- oMLX: https://github.com/jundot/omlx
