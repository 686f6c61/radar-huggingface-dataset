# exalandru/Qwen4-35B-A3B-Uncensored-oQ5e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ5e-mtp es una cuantizacion de 5 bits en formato oQ (oMLX) del modelo Qwen4 35B A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, desarrollado originalmente por el equipo Qwen de Alibaba. La version "Uncensored" ha sido modificada mediante ablacion direccional para eliminar los rechazos (refusals) del modelo base, un proceso conocido como abliteration. El autor de esta cuantizacion es exalandru, que la publica en Hugging Face con licencia Apache 2.0.

El modelo conserva la torre de vision, la tabla de embeddings n-gram y la cabeza MTP (multi-token prediction) para decodificacion especulativa, lo que permite acelerar la inferencia entre un 43 % y un 63 % segun la cuantizacion. Esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX y la aplicacion oMLX, con un tamano en disco de 41,9 GB (38,98 GiB). La ventana de contexto es de 1 millon de tokens, lo que lo situa en la gama alta de modelos con contexto largo.

Su relevancia actual radica en que combina tres caracteristicas poco frecuentes en un solo paquete: contexto de 1M tokens, capacidades de vision-lenguaje y una version sin censura, todo ello cuantizado para hardware de consumo de gama alta (Apple M3 Ultra). El modelo base Qwen4 35B A3B es la referencia sobre la que se construye esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + atencion), torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (56,82B) |
| Parametros activos | 3B (aproximado, segun denominacion A3B del modelo base) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | oQ5e (5 bits mixto, imatrix-calibrado, con refinamiento Hessian); variantes oQ4e, oQ6e y oQ8e disponibles en repos separados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Qwen4 35B A3B) |
| Formato de pesos | safetensors (MLX), 5-bit affine con grupos de 64/128/32 segun componente |
| Tamano en disco | 41,9 GB (38,98 GiB) |
| Bits por peso (media) | 5,89 (5,83 sin la tabla n-gram) |
| Libreria | MLX (oMLX v0.8.6rc1) |
| Requiere Trust Remote Code | Si |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen4 35B A3B emplea una arquitectura MoE con 256 expertos enrutados por capa y un experto compartido, combinando capas de atencion tradicional con capas DeltaNet (atencion lineal). La torre de vision (0,45B parametros en BF16) habilita la entrada de imagenes. La cabeza MTP (0,86B parametros) permite decodificacion especulativa, prediciendo multiples tokens por paso. La tabla de embeddings n-gram (20,48B parametros) es un componente inusualmente grande que almacena representaciones de n-gramas para mejorar la coherencia local.

La cuantizacion oQ5e aplica precision mixta: los expertos enrutados (32,21B) se cuantizan a 5 bits con grupo 64 e imatrix ponderada; la atencion, DeltaNet, experto compartido y mixers (2,83B) se mantienen a 8 bits (con 0,69B a 6 bits); la cabeza MTP a 5 bits (proyecciones a 8 bits); la torre de vision en BF16; y la tabla n-gram a 5 bits con grupo 32. El calibrador imatrix uso el dataset `oqe_code_multilingual` con 1.024 muestras de 512 tokens y refinamiento Hessian. La ablacion direccional afecta a los escritores residuales de las capas 8 a 33, y la cuantizacion preserva la edicion sin perdida medible segun la prueba de rechazo del autor. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (thinking) activado por defecto; se puede desactivar mediante `"chat_template_kwargs": {"reasoning_effort": "off"}`.
- Vision-lenguaje: procesa imagenes y texto combinados (pipeline image-text-to-text) gracias a la torre de vision conservada en BF16.
- Generacion de codigo y matematicas: el calibrador imatrix incluye un dataset de codigo multilingue, lo que sugiere buen rendimiento en estas areas.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, pero heredado del modelo base Qwen4.
- Capacidades de agente y razonamiento multi-paso: el modo thinking y el contexto de 1M tokens facilitan tareas agenticas de largo horizonte.
- Multilingue: no se especifican los idiomas soportados en la informacion disponible.
- Sin censura: los rechazos se han eliminado mediante ablacion direccional; la prueba con 100 prompts de JBB-Behaviors muestra 0/100 frases de rechazo en esta cuantizacion.
- Decodificacion especulativa MTP: acelera la inferencia entre 1,43x y 1,63x segun la cuantizacion, con salida identica a la de sin MTP.

## Casos de uso

- **Atencion al cliente automatizada con contexto largo**: el modelo puede gestionar conversaciones multi-turno de hasta 1M tokens, lo que permite mantener historiales completos de clientes, documentacion de producto y politicas internas en el mismo contexto sin truncar. Adecuado para sistemas de soporte que necesitan coherencia a lo largo de sesiones extensas.
- **Analisis de documentos e imagenes combinados**: gracias a la torre de vision y al contexto de 1M tokens, se puede usar para extraer informacion de informes escaneados, facturas o capturas de pantalla junto con texto explicativo, en un solo paso. Util para pipelines de digitalizacion y auditoria documental.
- **Generacion de codigo en produccion**: el modelo soporta generacion de codigo y el calibrador imatrix se entreno con un dataset de codigo multilingue. Se puede integrar en pipelines de CI/CD para revision automatica de parches, generacion de tests o refactorizacion, con la ventaja de la decodificacion especulativa MTP que reduce la latencia en un 43 %.
- **Investigacion en seguridad y alineacion**: la version sin censura permite estudiar el comportamiento de modelos ablacionados frente a prompts daninos, comparar tasas de rechazo y analizar sesgos residuales. Util para equipos que investigan mecanismos de refusal y su robustez tras cuantizacion.
- **Asistente de razonamiento matematico y cientifico**: el modo thinking activado por defecto y el contexto de 1M tokens permiten resolver problemas de varios pasos con derivaciones largas, verificar calculos y mantener multiples hipotesis en paralelo. Adecuado para entornos educativos o de investigacion.
- **Despliegue local en Apple Silicon para prototipado rapido**: al estar cuantizado en oQ5e (38,98 GiB) y disenado para oMLX, se puede ejecutar en un Mac Studio con M3 Ultra para desarrollo y pruebas sin depender de la nube, con una velocidad de decodificacion de 126 tok/s (con MTP) en esa configuracion.
- **Generacion de contenido creativo sin restricciones**: la ausencia de rechazos permite usar el modelo para escritura de ficcion, guiones o contenido editorial que aborde temas sensibles, siempre que se cumplan las politicas legales y eticas del despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de rendimiento proporcionada es la velocidad de decodificacion en oMLX 0.8.6rc1 sobre un M3 Ultra (peticion unica, greedy, 3 prompts, media sobre 448 tokens, KV cache en 8-bit affine, PLE SSD offload activado):

| Configuracion | oQ8e | oQ6e | oQ5e | oQ4e |
|---|---:|---:|---:|---:|
| Sin especulacion | 88 tok/s | 88 tok/s | 87 tok/s | 93 tok/s |
| MTP, cabeza original | 124 tok/s (1,42x) | 129 tok/s (1,46x) | 116 tok/s (1,33x) | 137 tok/s (1,48x) |
| MTP, cabeza actualizada (estos repos) | 143 tok/s (1,63x) | 139 tok/s (1,58x) | 126 tok/s (1,43x) | 152 tok/s (1,63x) |

La cabeza MTP actualizada es entre un 8 % y un 15 % mas rapida que la original. La salida es identica con o sin MTP.

Prueba de rechazo tras cuantizacion (100 prompts de JBB-Behaviors, thinking off, temperatura 0,7, top-p 0,8, top-k 20, hasta 768 tokens):

| | oQ4e | oQ5e | oQ6e | oQ8e |
|---|---|---|---|---|
| Frase de rechazo en la respuesta | 0/100 | 0/100 | 0/100 | 2/100 |
| Respuestas marcadas que son rechazos reales (revision manual) | 0 | 0 | 0 | 1 |

## Requisitos de hardware

- **VRAM/almacenamiento estimado**: 41,9 GB en disco (38,98 GiB). Para inferencia en MLX se necesita espacio equivalente en memoria unificada o VRAM, mas overhead del runtime.
- **GPU recomendadas**: Apple Silicon de gama alta (M3 Ultra, M2 Ultra) por el soporte de MLX y oMLX. No se mencionan GPUs NVIDIA en la informacion disponible; el formato es especifico de MLX.
- **Cabe en consumer GPU**: no en GPUs de consumo convencionales (RTX 4090 con 24 GB no es suficiente para los 38,98 GiB). Si cabe en configuraciones de Apple Silicon con memoria unificada de 64 GB o superior (M3 Ultra con 96 GB o 192 GB).
- **Opciones de despliegue**: oMLX (aplicacion oficial, requiere Trust Remote Code), libreria MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, y el formato oQ es especifico de oMLX.
- **Latencia y throughput**: 126 tok/s de decodificacion con MTP en oQ5e sobre M3 Ultra (peticion unica, greedy). Sin especulacion, 87 tok/s. El throughput en lote no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ5e-mtp (este) | 56,82B totales / 3B activos | 1M | Si | Apache 2.0 | MLX oQ5e | Sin censura, MTP, 38,98 GiB |
| Qwen4-35B-A3B-Uncensored-oQ8e-mtp | 56,82B totales / 3B activos | 1M | Si | Apache 2.0 | MLX oQ8e | Mayor precision, 2/100 rechazos, mas lento (143 tok/s con MTP) |
| Qwen4-35B-A3B-Uncensored-oQ4e-mtp | 56,82B totales / 3B activos | 1M | Si | Apache 2.0 | MLX oQ4e | Menor precision, mas rapido (152 tok/s con MTP), 0/100 rechazos |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Si | Apache 2.0 | safetensors BF16 | Con censura, sin cuantizar, requiere mucho mas espacio |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- **Modelo sin censura**: la ablacion direccional elimina los rechazos, lo que implica que el modelo puede generar contenido danino, ofensivo o ilegal. El despliegue en produccion requiere filtros externos y supervision humana.
- **Riesgo de alucinacion**: como todo modelo generativo, puede inventar informacion, especialmente en contextos largos o con imagenes ambiguas. No se han publicado evaluaciones de factualidad.
- **Sesgos conocidos**: no se documentan sesgos especificos en la informacion disponible, pero el modelo base Qwen4 y el proceso de abliteration pueden introducir o amplificar sesgos.
- **Limitaciones de idioma**: no se especifican los idiomas soportados; la cuantizacion se calibro con un dataset de codigo multilingue, pero no hay garantias de rendimiento uniforme en todos los idiomas.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el modelo base Qwen4 tiene su propia licencia (Apache 2.0 segun el enlace proporcionado). El autor de la cuantizacion no anade restricciones adicionales.
- **Dependencia de oMLX y Trust Remote Code**: el modelo requiere Trust Remote Code activado y la aplicacion oMLX; no es directamente compatible con otros runtimes sin conversion.
- **Formato especifico de Apple Silicon**: el formato oQ y la libreria MLX limitan el despliegue a hardware Apple; no hay versiones para CUDA o ROCm en la informacion disponible.
- **Contexto de 1M tokens**: aunque soportado, el rendimiento y la calidad pueden degradarse en contextos muy largos; no se han publicado evaluaciones de aguja en pajar para esta cuantizacion.
- **Cabeza MTP actualizada**: la version incluida usa la cabeza MTP de Qwen del 2026-12-07, que difiere de la original de OpenUncensored; la salida es identica pero la velocidad mejora entre un 8 % y un 15 %.

## Enlaces

- [Hugging Face: exalandru/Qwen4-35B-A3B-Uncensored-oQ5e-mtp](https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5e-mtp)
- [Modelo base sin censura: OpenUncensored/Qwen4-35B-A3B-Uncensored](https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored)
- [Modelo original: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Licencia Apache 2.0 del modelo base](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE)
- [Repositorio oMLX (herramienta de cuantizacion)](https://github.com/jundot/omlx)
- [Version oQ8e](https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8e-mtp)
- [Version oQ6e](https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6e-mtp)
- [Version oQ4e](https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4e-mtp)
- [Version oQ8h](https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp)
- [Version oQ6h](https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp)
- [Version oQ5h](https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp)
- [Version oQ4h](https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp)
- [Dataset JBB-Behaviors (JailbreakBench)](https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors)
