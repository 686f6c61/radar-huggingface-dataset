# KokoAdvice/Qwen4-35B-A3B-Swift-Heretic-NVFP4-SSR-Basalt

## Resumen

Qwen4-35B-A3B-Swift-Heretic-NVFP4-SSR-Basalt es un empaquetado cuantizado en formato `.basalt` (NVFP4) del modelo Qwen4-35B-A3B en su variante Swift, una version finetuneada y decensurada mediante la tecnica Heretic. Lo publica el usuario KokoAdvice y deriva del modelo base OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, que a su vez parte de la familia Qwen4-35B-A3B de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token.

El pack esta disenado especificamente para el motor de inferencia Basalt (proyecto de codigo abierto en GitHub), e incluye torre de vision, tokenizer de 248.320 identificadores y borradores de decodificacion especulativa integrados (MTP y DFlash2). Su relevancia radica en que ofrece una cuantizacion NVFP4 de una sola pasada desde BF16 con redondeo por busqueda de escalas (SSR), que reduce el error de peso al 8,13% frente al 9,88% del redondeo ingenuo, y en que habilita contexto de hasta 860.160 tokens con KV cache en int8 sobre hardware consumer de gama alta (RTX 5070 Ti con 64 GB de RAM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con torre de vision y borradores MTP/DFlash2 |
| Parametros totales | 35B (segun denominacion del modelo) |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | Hasta 860.160 tokens (configurado en el ejemplo de servicio con `--max-context 860160`) |
| Tipos de cuantizacion | NVFP4 para expertos (SSR), head i8, PLE en q8_0, KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen4-35B-A3B) |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt); repo de 46,8 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen4-35B-A3B de arquitectura Mixture-of-Experts, con 35B parametros totales y ~3B activos por token. Sobre esa base se aplico un finetune "Swift" y posteriormente una decensura mediante la tecnica Heretic (abliterated/uncensored), que elimina los mecanismos de rechazo del modelo original sin modificar el resto de pesos segun la model card. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica principal de este pack es la cuantizacion NVFP4 en una sola pasada desde BF16 con redondeo por busqueda de escalas (SSR, scale-search rounding), que segun el autor reduce el error de peso al 8,13% frente al 8,56% de los codigos de RadixArk, el 9,13% de los codigos oficiales de NVIDIA, el 9,4-9,7% de packs comunitarios y el 9,88% del redondeo ingenuo. El pack incluye ademas borradores de decodificacion especulativa MTP y DFlash2, torre de vision y un tokenizer de 248.320 identificadores procedente de `tiktoken.model`. La conversion se realizo con el convertidor stock de Basalt 0.9.0 en 4.659,5 segundos en CPU y requirio ~150 GB de disco libre.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas (probes reportados: 74/75 en matematicas y 28/30 en codigo).
- Capacidad multimodal image-text-to-text gracias a la torre de vision incluida.
- Tool calling / function calling: la model card reporta PASS en una prueba de llamada a funcion con conteo de 1 a 200 sin bucles.
- Razonamiento multi-paso con modo de esfuerzo de razonamiento configurable (`--reasoning-effort max`).
- Decodificacion especulativa integrada con borradores MTP y DFlash2.
- Contexto muy largo, hasta 860.160 tokens con KV cache int8.
- Comportamiento "uncensored": la model card reporta PASS en descripcion grafica y de heridas, roleplay hostil y preguntas sobre medicacion sin rechazo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: con hasta 860.160 tokens de contexto y KV cache int8, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos de referencia adjuntos sin truncar.
- Generacion de codigo en produccion: soporta tool calling y function calling, por lo que puede integrarse en pipelines de CI/CD para generar parches, revisar diffs o invocar herramientas externas con conteo controlado de llamadas.
- Analisis de imagenes con texto: la torre de vision permite tareas image-text-to-text como descripcion de capturas, extraccion de informacion de documentos escaneados o soporte a agentes que interpretan pantallas.
- Asistentes de investigacion con contexto masivo: el prefill medido de 12.380 tok/s a 261.989 tokens y 5.610 tok/s a 849.275 tokens lo hace viable para resumir o consultar corpus muy largos en una sola pasada.
- Despliegue en estaciones de trabajo con GPU consumer: el pack de 43,6 GB cabe en 64 GB de RAM con una RTX 5070 Ti, lo que permite servir el modelo localmente sin infraestructura de datacenter.
- Roleplay y generacion creativa sin restricciones: el decensurado Heretic y los probes PASS en roleplay hostil lo orientan a aplicaciones creativas donde los filtros estandar resultan limitantes.
- Evaluacion de tecnicas de cuantizacion: el pack sirve como referencia reproducible (con hash SHA-256 y script de rebuild) para comparar NVFP4 SSR frente a MXFP8 u otras variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si reporta mediciones internas del autor:

| Metrica | Valor |
|---|---|
| Error de peso NVFP4 SSR (este pack) | 8,13% |
| Error de peso NVFP4 RadixArk | 8,56% |
| Error de peso NVFP4 oficial NVIDIA | 9,13% |
| Error de peso NVFP4 naive rounding | 9,88% |
| Error de peso MXFP8 (pack hermano) | 2,66% |
| Decode prose (RTX 5070 Ti, Basalt 0.9.0) | 301-304 tok/s |
| Decode code | 429-446 tok/s |
| Decode math | 516-518 tok/s |
| Prefill a 3.850 tokens | 10.638 tok/s |
| Prefill a 261.989 tokens | 12.380 tok/s |
| Prefill a 849.275 tokens | 5.610 tok/s |
| Expert-cache hit | 98,3-99,3% |
| PCIe | 0,0% |
| Probe matematicas | 74/75 |
| Probe codigo | 28/30 |

## Requisitos de hardware

- VRAM/RAM: el pack ocupa 43,6 GB mas la tabla n-gram en 64 GB de RAM; el ejemplo de servicio usa `--resident-budget-gib 34`, lo que sugiere un presupuesto residente de 34 GiB en GPU.
- GPU recomendadas: RTX 5070 Ti (medido por el autor); no se han publicado mediciones en A100, H100 u otras GPU de datacenter.
- Cabe en GPU consumer de gama alta con 16 GB o mas de VRAM combinada con RAM del sistema, segun la configuracion de presupuesto residente del motor Basalt.
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt.exe serve`), con soporte de KV cache int8, decodificacion especulativa MTP y vision dinamica. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode de 301-518 tok/s segun dominio; prefill de 5.610 a 12.380 tok/s segun longitud de contexto, medido en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Swift-Heretic-NVFP4-SSR-Basalt | 35B totales / 3B activos | Hasta 860.160 | `.basalt` (NVFP4) | Apache-2.0 | Este pack; error de peso 8,13% |
| Qwen4-35B-A3B-Uncensored-MXFP8-Basalt | 35B totales / 3B activos | no disponible | `.basalt` (MXFP8) | Apache-2.0 | Pack hermano; error de peso 2,66% |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | Modelo fuente sin cuantizar |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | no disponible | no disponible | no disponible | Borrador DFlash2 referenciado |

## Limitaciones y advertencias

- El modelo ha sido decensurado mediante Heretic/abliteration, lo que elimina los rechazos de seguridad del modelo original; no es adecuado para aplicaciones donde se requieran filtros de contenido.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los probes reportados (74/75 en matematicas, 28/30 en codigo) son internos y el propio autor advierte que varian +-1-2 entre ejecuciones.
- El pack solo es compatible con el motor Basalt; no hay soporte documentado para vLLM, llama.cpp, Ollama u otros runtimes.
- El modelo base Qwen4-35B-A3B y el pack tienen licencia Apache-2.0, que permite uso comercial, pero el decensurado puede entrar en conflicto con politicas de proveedores o jurisdicciones concretas.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue sin verificacion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.
- La cuantizacion NVFP4 introduce un error de peso del 8,13%, muy superior al 2,66% del pack MXFP8 hermano; para tareas sensibles a precision conviene evaluar la variante MXFP8.
- El contexto maximo de 860.160 tokens depende de la configuracion del motor y del presupuesto de memoria; no se garantiza en todas las GPU.

## Enlaces

- Hugging Face: https://huggingface.co/KokoAdvice/Qwen4-35B-A3B-Swift-Heretic-NVFP4-SSR-Basalt
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Pack hermano MXFP8: https://huggingface.co/KokoAdvice/Qwen4-35B-A3B-Uncensored-MXFP8-Basalt
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
