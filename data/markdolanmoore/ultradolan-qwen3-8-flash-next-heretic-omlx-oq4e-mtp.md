# markdolanmoore/UltraDolan-Qwen3.8-Flash-Next-Heretic-oMLX-oQ4e-mtp

## Resumen

UltraDolan-Qwen3.8-Flash-Next-Heretic-oMLX-oQ4e-mtp es una cuantizacion del modelo XopMC513/Swift-1.5-Qwen3.8-Flash-Next-Heretic, publicada por el usuario markdolanmoore. Se trata de un build en formato oQ de oMLX, pensado especificamente para ejecutarse en Macs con Apple Silicon dentro del runtime oMLX. No anade entrenamiento ni modifica pesos: es una conversion de precision del checkpoint BF16 original (360 GB) a un formato calibrado de 4 bits mixtos que ocupa 107,7 GB.

El modelo subyacente es un fine-tune de Qwen3.8-Flash-Next, un transformer de tipo mixture-of-experts con 180.000 millones de parametros totales, 48 capas y 512 expertos enrutados por capa, de los cuales 10 se activan por token. La variante Heretic reduce la tasa de rechazos mediante una edicion pequena de algunas proyecciones residuales, sin tocar expertos, routers, embeddings, vision ni la cabeza MTP. El fine-tune Swift 1.5 de UkisAI esta orientado a razonamiento eficiente en tokens, codigo y uso de herramientas.

La relevancia de este build concreto es practica: permite ejecutar un modelo de 180B en hardware de consumo de Apple mediante cuantizacion calibrada (oQe con importance matrix) y decodificacion especulativa nativa a traves de la cabeza MTP conservada. Es una pieza de infraestructura para quien quiera probar un MoE grande con vision y tool calling en local, no un modelo nuevo con benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_exp` (Qwen3.8-Flash-Next), mixture-of-experts |
| Parametros totales | 179.999.981.459 (180B) |
| Parametros activos | 10 expertos de 512 por capa (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | oQ4e: 4 bits mixtos con calibracion oQe, grupo 64 por defecto; 745 tensores a 8 bits, 128 tensores a 4 bits con grupo 32; media de 4,79 bits por parametro |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | swift-open-license-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (21 shards), libreria MLX |
| Capas | 48 |
| Cabeza MTP | 1 capa, conservada |
| Tamano del repo | 107,7 GB (100,3 GiB) |
| Entradas | Texto, imagenes y video |
| Modo thinking | Activado por defecto; `reasoning_effort` en `low`, `medium` o `xhigh` (por defecto) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de 48 capas con 512 expertos enrutados por capa y 10 activos por token, identificada como `qwen4_exp` en la configuracion. El modelo incorpora un encoder de vision para entradas de imagen y video, una cabeza de prediccion multi-token (MTP) de una capa y una plantilla de chat con soporte de tool calling. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base Qwen3.8-Flash-Next.

La cadena de derivacion es: base Qwen/Qwen3.8-Flash-Next, fine-tune ukisai/Swift1.5-Qwen3.8-Flash-Next (razonamiento eficiente, codigo y tool use), edicion Heretic de XopMC513/Strata sobre unas pocas proyecciones residuales para reducir rechazos, y finalmente esta cuantizacion. El proceso de cuantizacion uso el cuantizador oQ de oMLX 0.8.5.dev1 con nivel 4 y oQe activado, calibrado con el conjunto `oqe_code_multilingual` (1.024 muestras de 512 tokens, procesadas capa a capa desde el checkpoint BF16). Una pasada de refinamiento sobre 866 tensores redujo el error de cuantizacion ponderado por Hessiano un 10,4%. No se reporta RLHF ni DPO especifico de esta edicion.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable en tres niveles de esfuerzo (`low`, `medium`, `xhigh`).
- Generacion de codigo y matematicas, heredadas del fine-tune Swift 1.5 orientado a eficiencia de tokens.
- Vision e imagen-a-texto: procesa imagenes y video mediante el encoder multimodal incluido.
- Tool calling y function calling a traves de la plantilla de chat del modelo.
- Razonamiento multi-paso y flujos de agente, con contexto de hasta 262.144 tokens.
- Decodificacion especulativa nativa mediante la cabeza MTP, que acelera la generacion sin alterar las salidas.
- Multilinguee limitado a ingles y ruso segun la model card.
- Comportamiento menos restrictivo que el modelo base por la edicion Heretic (menos rechazos).

## Casos de uso

- Asistente de codigo en local sobre Mac: el modelo puede integrarse en oMLX y servirse por su API compatible con OpenAI para autocompletado, refactorizacion y explicacion de codigo, aprovechando el fine-tune orientado a codigo y el modo thinking para tareas complejas.
- Analisis de documentos con imagenes: al aceptar imagen-a-texto, sirve para extraer informacion de capturas, diagramas o fotogramas de video en flujos de documentacion tecnica, con contexto largo para adjuntar multiples paginas.
- Agente con tool calling: la plantilla de chat y el soporte de function calling permiten construir agentes que consulten APIs, ejecuten comandos o encadenen pasos multi-turno dentro de la ventana de 262.144 tokens.
- Razonamiento tecnico asistido: con `reasoning_effort` en `xhigh` se puede usar para depuracion de problemas complejos, revision de arquitectura de software o analisis de trazas largas, donde el contexto extendido evita truncar informacion.
- Procesamiento de video para resumenes: el soporte de entrada de video permite generar descripciones o extraer acciones de clips en pipelines de monitorizacion o catalogacion, ejecutandose en local sin enviar datos a la nube.
- Prototipado de investigacion en Apple Silicon: util para estudiar el comportamiento de un MoE de 180B cuantizado a 4 bits, medir el impacto de la decodificacion especulativa MTP y comparar calidades frente al BF16 original.
- Atencion al cliente multilinguee (en/ru): conversaciones multi-turno con contexto largo para historiales extensos, aunque limitado a esos dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que este build no ha sido evaluado con benchmarks.

## Requisitos de hardware

- Memoria unificada estimada por oMLX: unos 105 GiB solo para cargar los pesos, antes de asignar contexto. Un Mac con 192 GB o mas es el entorno comodo.
- El repo pesa 107,7 GB en disco (21 shards safetensors).
- Requiere Apple Silicon; el runtime objetivo es oMLX 0.8.5.dev1 o superior.
- En Macs con menos memoria, oMLX ofrece offload de expertos MoE compatible con esta arquitectura y con MTP, a costa de menor velocidad.
- No es compatible con mlx-lm en el momento de publicacion (no soporta `qwen4_exp`); otras apps MLX necesitan soporte propio de `qwen4_exp` y de MTP.
- Para runtimes tipo llama.cpp o NVIDIA, la model card remite a los paquetes GGUF o NVFP4 del repo de origen.
- No se dispone de datos de latencia ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| UltraDolan-Qwen3.8-Flash-Next-Heretic-oQ4e-mtp (este) | 180B (MoE, 10 activos) | 262.144 | safetensors MLX, oMLX | swift-open-license-1.0 | Cuantizado a 4,79 bits, MTP conservado, vision |
| XopMC513/Swift-1.5-Qwen3.8-Flash-Next-Heretic | 180B (MoE) | 262.144 | BF16, GGUF, NVFP4 | swift-open-license-1.0 | Modelo de origen sin cuantizar; 360 GB en BF16 |
| Qwen/Qwen3.8-Flash-Next | 180B (MoE) | 262.144 | no disponible en la informacion | no disponible en la informacion | Base sin edicion Heretic ni fine-tune Swift |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No hay benchmarks publicados de este build; la calidad tras la cuantizacion a 4,79 bits no esta medida y puede diferir del BF16 original.
- La edicion Heretic reduce rechazos de forma deliberada; el modelo puede producir contenido que el base rechazaria. Requiere filtros y politicas propias en produccion.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en esta ficha.
- Idiomas soportados limitados a ingles y ruso; el rendimiento en castellano no esta documentado.
- La licencia swift-open-license-1.0 esta etiquetada como `other`; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Dependencia estricta de oMLX 0.8.5.dev1 o superior; versiones anteriores pueden no cargar el modelo, y mlx-lm no lo soporta.
- El requisito de memoria (unos 105 GiB) lo excluye de la mayoria de equipos de consumo; solo Macs de gama alta con 192 GB o mas lo ejecutan con comodidad.
- El offload de expertos en Macs con menos memoria reduce la velocidad de forma significativa.
- Es una cuantizacion, no un modelo entrenado: no corrige sesgos ni limitaciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/markdolanmoore/UltraDolan-Qwen3.8-Flash-Next-Heretic-oMLX-oQ4e-mtp
- Modelo de origen (Heretic): https://huggingface.co/XopMC513/Swift-1.5-Qwen3.8-Flash-Next-Heretic
- Fine-tune Swift 1.5: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime oMLX: https://github.com/jundot/omlx
