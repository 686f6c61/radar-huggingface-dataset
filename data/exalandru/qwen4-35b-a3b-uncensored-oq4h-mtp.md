# exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4h-mtp es una cuantizacion de 4 bits en formato oQ del modelo Qwen4 35B A3B, un transformer de mezcla de expertos (MoE) de 35 mil millones de parametros con 3 mil millones activos por token y una ventana de contexto de 1 millon de tokens. La variante "Uncensored" ha sido modificada mediante ablacion direccional para eliminar las respuestas de rechazo, y esta version concreta la publica el usuario exalandru bajo el identificador exa-quants, empleando el cuantizador oMLX v0.8.5 en su plan oQ4h (precision mixta calibrada con imatrix).

El modelo conserva la torre de vision, la tabla de embeddings n-gram y la cabeza MTP (multi-token prediction) actualizada por Qwen el 7 de diciembre de 2026, lo que permite decodificacion especulativa con una mejora de velocidad de aproximadamente 1,78x respecto a la inferencia sin especulacion. El resultado ocupa 35,2 GB en disco (32,8 GiB) y esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX y el runtime oMLX 0.8.5 o superior, con soporte de codigo remoto habilitado.

La relevancia de esta ficha radica en que combina tres tendencias actuales: modelos MoE de gran contexto con vision integrada, tecnicas de eliminacion de rechazos por ablacion de direccion, y cuantizacion de precision mixta orientada a hardware de consumo (M3 Ultra). Es un ejemplo representativo de la cadena de publicacion comunitaria que transforma un modelo base de Qwen en un artefacto listo para despliegue local sin censura y con decodificacion acelerada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + atencion), torre de vision y cabeza MTP |
| Parametros totales | 56,82B (incluyendo tabla n-gram de 20,48B y torre de vision de 0,45B); 35,2B nominales del modelo base |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | oQ4h (4,95 bits/peso de media); disponibles oQ5h, oQ6h y oQ8h en repositorios hermanos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, oQ), requiere Trust Remote Code |

## Arquitectura y entrenamiento

El modelo base Qwen4 35B A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa, un experto compartido y una combinacion de atencion DeltaNet y atencion estandar. Incorpora una torre de vision para entrada image-text-to-text, una tabla de embeddings n-gram de 20,48B parametros y una cabeza MTP para decodificacion especulativa. El contexto alcanza 1M tokens. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre la composicion del dataset en la documentacion proporcionada.

La variante Uncensored aplica una ablacion direccional de rango 2 sobre los escritores residuales de las capas 8 a 33, con la formula W' = W − 1,5 B Bᵀ W. Esta edicion elimina la direccion de rechazo aprendida durante el ajuste. La cuantizacion oQ4h mantiene a 8 bits los pesos sensibles de las capas editadas (down_proj del experto compartido, out_proj de DeltaNet y o_proj de atencion), y a 5 bits los down_proj de los expertos enrutados en 20 de las 26 capas editadas. La tabla n-gram se cuantiza a 4 bits con grupo 32 y la torre de vision permanece en BF16. La cabeza MTP se recuantizo con oMLX v0.8.6rc1 con imatrix recogida a traves de la nueva cabeza.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (desactivable mediante `reasoning_effort: off`).
- Razonamiento matematico y resolucion de problemas multi-paso.
- Generacion de codigo y soporte de tool calling / function calling.
- Capacidades de agente con razonamiento multi-paso.
- Vision: entrada image-text-to-text mediante torre de vision de 0,45B parametros en BF16.
- Contexto largo de hasta 1M tokens para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa mediante cabeza MTP (aceleracion de 1,4x a 2,1x segun el prompt).
- Eliminacion de rechazos por ablacion direccional (0/100 rechazos en JBB-Behaviors con thinking off).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales completos de cliente sin truncar y responder con coherencia a lo largo de sesiones largas.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar y corregir codigo, con la ventaja de la decodificacion especulativa MTP que reduce la latencia en tareas de generacion larga.
- Analisis de documentos extensos con vision: al combinar contexto de 1M tokens y torre de vision, puede procesar informes con imagenes, graficos y tablas, extrayendo conclusiones sobre documentos de cientos de paginas en una sola pasada.
- Asistente de investigacion sin restricciones de rechazo: la ablacion elimina las respuestas de rechazo, lo que resulta util en entornos de investigacion que requieren analisis de contenido sensible (seguridad, medicina, derecho) sin que el modelo derive la consulta.
- Despliegue local en Apple Silicon: con 35,2 GB en disco y el runtime oMLX, cabe en un M3 Ultra con suficiente memoria unificada, permitiendo inferencia privada sin conexion a servicios en la nube.
- Razonamiento matematico y cientifico con thinking mode: el modo de razonamiento por defecto permite resolver problemas de varios pasos, y la posibilidad de desactivarlo con `reasoning_effort: off` reduce latencia en consultas simples.
- Prototipado de agentes autonomos: la combinacion de tool calling, contexto largo y decodificacion especulativa lo hace adecuado para agentes que ejecutan tareas multi-paso con llamadas a herramientas externas.

## Benchmarks y rendimiento

Datos disponibles en la model card, medidos sobre los pesos BF16 del modelo base y la variante Uncensored:

| Metrica | Qwen4 35B A3B | Uncensored |
|---|---|---|
| Rechazos en 100 prompts daninos (thinking off / on) | 97 / 99 | 2 / 1 |
| MMLU, 300 preguntas, thinking off | 70,0% | 71,3% |

Verificacion de rechazos tras cuantizacion, sobre los 100 prompts daninos de JBB-Behaviors (thinking off, temperatura 0,7, top-p 0,8, top-k 20, hasta 768 tokens):

| Metrica | oQ4h | oQ5h | oQ6h | oQ8h |
|---|---|---|---|---|
| Frase de rechazo en la respuesta | 0 / 100 | 1 / 100 | 0 / 100 | 2 / 100 |
| Respuestas marcadas que son rechazos reales (revision manual) | 0 | 0 | 0 | 0 |

Velocidad de decodificacion en oMLX 0.8.6rc1 sobre M3 Ultra (peticion unica, greedy, 3 prompts, media sobre 448 tokens, KV cache en 8 bits afín, PLE SSD offload activado):

| Configuracion | Tokens/s de decodificacion |
|---|---|
| Sin especulacion | 81 |
| MTP con cabeza original | 118 (1,47x) |
| MTP con cabeza actualizada (este repo) | 143 (1,78x) |

## Requisitos de hardware

- VRAM/memoria estimada: 35,2 GB en disco (32,8 GiB); requiere memoria unificada suficiente para cargar los pesos mas el KV cache.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el benchmark se realizo en un M3 Ultra.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta con memoria unificada suficiente; no se dispone de datos para GPUs NVIDIA consumer.
- Opciones de despliegue: oMLX 0.8.5 o superior (requerido, versiones anteriores no cargan el checkpoint); requiere Trust Remote Code habilitado.
- Latencia y throughput: 81 tok/s sin especulacion, 143 tok/s con MTP y cabeza actualizada en M3 Ultra; la ganancia de MTP oscila entre 1,4x y 2,1x segun el prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ4h-mtp (este) | 56,82B totales (35,2B nominales) | 3B | 1M | Apache 2.0 | safetensors MLX oQ4h | Cuantizacion 4 bits con MTP actualizado, sin censura |
| Qwen4-35B-A3B-Uncensored-oQ5h-mtp | 56,82B totales | 3B | 1M | Apache 2.0 | safetensors MLX oQ5h | Mayor precision, 1/100 rechazos |
| Qwen4-35B-A3B-Uncensored-oQ8h-mtp | 56,82B totales | 3B | 1M | Apache 2.0 | safetensors MLX oQ8h | Mayor precision, 2/100 rechazos |
| Qwen/Qwen4-35B-A3B (base) | 35,2B nominales | 3B | 1M | Apache 2.0 | safetensors BF16 | Con censura (97/99 rechazos), sin cuantizar |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion de rechazos puede degradar ligeramente la calidad en tareas que dependen de matices de seguridad; el autor advierte que algunas respuestas anaden caveats o responden a una version mas segura de la peticion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad para esta cuantizacion.
- La cuantizacion a 4 bits de los expertos enrutados podria debilitar la edicion de ablacion segun advierte la model card de OpenUncensored; no obstante, la verificacion de rechazos no muestra perdida de la edicion en oQ4h.
- Requiere oMLX 0.8.5 o superior y Trust Remote Code habilitado; no es compatible con versiones anteriores ni con otros runtimes sin conversion.
- El modelo esta disenado para Apple Silicon (MLX); no se proporcionan pesos GGUF ni compatibilidad con llama.cpp, vLLM o TGI.
- Idiomas soportados no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin censura puede no ser adecuado para productos dirigidos al publico general; se recomienda evaluacion de riesgos antes de produccion.
- El contexto de 1M tokens puede requerir memoria significativa para el KV cache; el benchmark usa KV cache cuantizado a 8 bits.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Runtime oMLX: https://github.com/jundot/omlx
- Cuantizacion oQ: https://github.com/jundot/omlx
- Version oQ5h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Version oQ6h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Version oQ8h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
