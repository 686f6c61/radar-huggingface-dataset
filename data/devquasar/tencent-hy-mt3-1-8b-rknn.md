# DevQuasar/tencent.Hy-MT3-1.8B-RKNN

## Resumen

DevQuasar/tencent.Hy-MT3-1.8B-RKNN es una conversion del modelo de traduccion tencent/Hy-MT3-1.8B (familia HunYuanDenseV1) al formato RKNN3 de Rockchip, pensada para ejecutarse sobre coprocesadores NPU RK182x. El modelo original es un decoder-only denso de 1.8B parametros y 32 capas, especializado en tareas de traduccion mediante instrucciones y con soporte de mas de 33 idiomas.

La relevancia de esta variante radica en que permite desplegar un modelo de traduccion de 1.8B parametros en hardware de bajo consumo (modulos NPU Rockchip RK1828) mediante cuantizacion W4A16 con grupo 32 y cache KV en FP16, con una ventana de contexto de 16384 tokens. No es un checkpoint generico: solo funciona con el runtime RKNN3 (rkllm3-server o rknn3_llm_cli) y no puede cargarse en vLLM, llama.cpp ni Ollama.

El repo ocupa 1.7 GB e incluye el modelo compilado (.rknn), los pesos cuantizados (.weight), la tabla de embeddings en FP16 (.embed.bin), el tokenizador en GGUF y un config.json. La licencia y los idiomas no estan declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (HunYuanDenseV1), 32 capas |
| Parametros totales | 1.8B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16384 tokens |
| Tipos de cuantizacion | W4A16, normal, group32 (pesos en 4 bits, activaciones en 16 bits) |
| Idiomas soportados | 33+ idiomas segun la model card del modelo base; no disponibles en la ficha de HF |
| Licencia | No disponible |
| Formato de pesos | RKNN3 (.rknn compilado + .weight + .embed.bin + tokenizer.gguf) |
| Plataforma objetivo | Rockchip RK1828 (familia RK182x), 1 tarjeta, 8 nucleos NPU |
| Cache KV | Float16 |
| Toolkit de conversion | RKNN3 Toolkit 1.1.0 |
| Runtime probado | RKNN3 runtime 1.2.0 |
| Plantilla de chat | Hy-MT3 chat template (etiquetas hy_begin_of_sentence, hy_User, hy_Assistant) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-1.8B emplea una arquitectura transformer decoder-only densa de la familia HunYuanDenseV1, con 32 capas y 1.8B parametros. Esta especializado en traduccion mediante instrucciones, con soporte para prompts de terminologia, estilo y datos estructurados, y cubre mas de 33 idiomas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La variante RKNN es una conversion, no un reentrenamiento: el modelo se compila con RKNN3 Toolkit 1.1.0 para el acelerador NPU RK1828 y se cuantiza a W4A16 con tamano de grupo 32, manteniendo la cache KV en FP16. La cuantizacion es con perdida, por lo que las salidas pueden diferir ligeramente respecto al modelo original. El tokenizador se distribuye como GGUF junto con la plantilla de chat de Hy-MT3.

## Capacidades

- Traduccion automatica entre mas de 33 idiomas mediante instrucciones en lenguaje natural.
- Traduccion con control de terminologia, estilo y datos estructurados (prompts especificos del modelo base).
- Generacion de texto y conversacion de un solo turno o multiturno con la plantilla de chat Hy-MT3.
- Ventana de contexto de 16384 tokens, adecuada para documentos de longitud media.
- Inferencia en NPU Rockchip RK1828 con 8 nucleos por tarjeta.
- Exposicion mediante API compatible con OpenAI a traves de rkllm3-server.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de documentacion tecnica en el borde: el modelo puede traducir parrafos de hasta varios miles de tokens en un dispositivo con NPU RK1828, sin conexion a la nube, usando la ventana de 16384 tokens para mantener contexto de documento.
- Localizacion de interfaces y cadenas de producto: con prompts de estilo y terminologia, se puede integrar en un pipeline que traduzca ficheros de recursos manteniendo glosarios consistentes.
- Traduccion en dispositivos industriales o embebidos: al ejecutarse sobre RK182x, encaja en equipos con restricciones de consumo y sin GPU dedicada, donde no es viable desplegar modelos mayores.
- Servicio de traduccion interno con API OpenAI-compatible: rkllm3-server expone /v1/chat/completions, lo que permite conectar clientes existentes sin adaptar el codigo de integracion.
- Traduccion de correos y mensajes en aplicaciones de escritorio o edge: la cuantizacion W4A16 reduce el peso del modelo (repo de 1.7 GB) y permite cargarlo en memoria de dispositivos con recursos limitados.
- Procesamiento por lotes de textos multilingues en un nodo con varias tarjetas RK1828: cada tarjeta aporta 8 nucleos NPU y se pueden levantar varias sesiones (--n-session) para aumentar el rendimiento agregado.
- Traduccion de datos estructurados (JSON, tablas) con prompts especificos del modelo base, util en integraciones de comercio electronico o catalogos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU: un modulo Rockchip RK1828 (familia RK182x), con 8 nucleos NPU por tarjeta.
- Runtime: RKNN3 runtime 1.2.0 (paquete rknn3-rk182x-m2: librknn3_api, rkllm3_server, rknn3_llm_cli). El modelo se compilo con toolkit 1.1.0 y se verifico contra el runtime 1.2.0.
- VRAM/RAM: no se especifica un requisito de memoria; el repo ocupa 1.7 GB y los pesos estan cuantizados a W4A16, con embeddings en FP16 y cache KV en FP16 para 16384 tokens.
- GPU: no aplica; el modelo no esta pensado para GPU NVIDIA/AMD ni para ejecucion en CPU generica.
- Compatibilidad consumer: no es compatible con llama.cpp, Ollama, vLLM ni TGI; solo funciona con el stack RKNN3 sobre RK182x.
- Despliegue: rkllm3-server (API OpenAI-compatible en el puerto 8100) o rknn3_llm_cli (CLI con modo --once).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| DevQuasar/tencent.Hy-MT3-1.8B-RKNN | 1.8B | 16384 | RKNN3 (RK182x NPU) | No disponible | Conversion W4A16 de Hy-MT3-1.8B |
| tencent/Hy-MT3-1.8B | 1.8B | No disponible en esta ficha | Safetensors (modelo base) | No disponible | Modelo original de traduccion, 33+ idiomas |
| Otros modelos de traduccion de ~1-2B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia directo es el modelo base tencent/Hy-MT3-1.8B, del que esta variante es una conversion cuantizada.

## Limitaciones y advertencias

- La cuantizacion W4A16 es con perdida: las salidas pueden diferir ligeramente del modelo original, lo que puede afectar a la fidelidad en traduccion de matices.
- El modelo solo se ejecuta en NPU Rockchip RK182x con el runtime RKNN3; no es portable a otros backends.
- La licencia no esta declarada en la ficha de Hugging Face: es imprescindible consultar la licencia del modelo base tencent/Hy-MT3-1.8B antes de cualquier uso comercial.
- Los idiomas soportados no estan listados en la ficha; la model card del modelo base menciona 33+ idiomas, pero no se detallan.
- No hay benchmarks publicados para esta conversion, por lo que no se puede cuantificar la degradacion frente al modelo original.
- El modelo esta especializado en traduccion; su rendimiento en tareas generales de razonamiento o codigo no esta documentado.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible; como en cualquier modelo de traduccion, conviene validar terminologia sensible y nombres propios.
- Requiere mantener todos los ficheros (.rknn, .weight, .embed.bin, tokenizer.gguf) en el mismo directorio, ya que las herramientas derivan los nombres companion del nombre base del .rknn.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face (variante RKNN): https://huggingface.co/DevQuasar/tencent.Hy-MT3-1.8B-RKNN
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Sitio del autor de la conversion: https://devquasar.com
- Repositorio del autor (logo y utilidades): https://github.com/csabakecskemeti/devquasar
- Apoyo al autor: https://ko-fi.com/L4L416YX7C
