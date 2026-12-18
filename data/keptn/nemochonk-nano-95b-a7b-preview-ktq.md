# keptn/nemochonk-nano-95B-a7b-preview-ktq

## Resumen

NemoChonk-Nano-95B-A7B-Preview KTQ es un empaquetado cuantizado del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de arquitectura Mixture of Experts (MoE) de 95.000 millones de parametros totales y 7.000 millones activos, con capacidad de vision y una torre Pixtral en BF16. Lo publica el usuario `keptn` como builds de vista previa orientados al runtime Radiance sobre GPU AMD RDNA 4 (`gfx1201`), con el objetivo de habilitar servicio All-VRAM en configuraciones de 2 y 4 tarjetas de 32 GiB con contextos largos de entre 640K y 1M tokens.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una distribucion cuantizada especifica para hardware AMD: combina expertos enrutados nativos MXFP4 (byte-exactos en las capas sensibles) con compresion KTQ-v1 (`mad`) en las capas MoE menos sensibles, tronco IQ8R, cabeza LM en `int8` y torre de vision BF16. Esto permite ejecutar un MoE de 95B en 48-55 GiB de peso total, algo inviable en BF16 completo.

El repositorio ocupa 165,8 GB e incluye tres ficheros `.rad` con checksums SHA256, junto con configuraciones de servicio (`--kv-cache-dtype fp8`, colocacion de la torre de vision en RAM o VRAM y especulacion MTP acoplada) publicadas en un release de Codeberg. Es un build experimental, con avisos explicitos de "rough edges" y actualizaciones activas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con torre de vision Pixtral y cabeza MTP (multi-token prediction) |
| Parametros totales | 95B |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 640K-1M tokens segun build y configuracion (h385: 640K-800K; h360 y head: 1M) |
| Tipos de cuantizacion | KTQ-v1 (`mad`), IQ8R (tronco), MXFP4 nativo (expertos enrutados), `int8` (cabeza LM), BF16 (torre de vision y `gdp_out`) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | `.rad` (runtime Radiance); repo de 165,8 GB con checksums SHA256 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 95B parametros totales con 7B activos por token, lo que reduce el coste computacional de inferencia a un modelo del orden de 7B mientras mantiene la capacidad de un modelo mucho mayor. Incluye una torre de vision Pixtral en BF16 y una cabeza MTP (multi-token prediction) nativa MXFP4, lo que permite decodificacion especulativa acoplada para acelerar la generacion.

Los builds KTQ son hibridos porque el checkpoint upstream se distribuye con expertos enrutados en MXFP4 y no existe un checkpoint base completo en BF16. Por ello, las capas MoE mas sensibles se mantienen byte-exactas en MXFP4 y solo las capas menos sensibles se comprimen con KTQ-v1 (`mad`): el build `h385-iq8r` deja 16 capas MoE en MXFP4 nativo y comprime 12; el build `h360-iq8r` deja 12 en MXFP4 y comprime 16. El tronco usa IQ8R y la cabeza LM `int8`. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 95B con 7B activos.
- Capacidad de vision mediante torre Pixtral en BF16 (multimodal imagen-texto).
- Decodificacion especulativa mediante cabeza MTP nativa MXFP4 acoplada.
- Contexto largo de 640K a 1M tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Soporte de cuantizacion hibrida con expertos nativos MXFP4 y compresion selectiva KTQ-v1.
- Despliegue optimizado para AMD RDNA 4 (`gfx1201`) con el runtime Radiance y KV cache en `fp8`.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 640K-1M tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada, algo especialmente util para resumen y extraccion de informacion de corpus largos.
- Asistencia multimodal sobre imagenes: la torre Pixtral en BF16 permite tareas de descripcion, extraccion de datos de capturas, diagramas o documentos escaneados, combinando vision con el contexto largo del tronco.
- Servicio All-VRAM en clústeres AMD modestos: los builds TP2 (`2x 32 GiB`) y TP4 (`4x 32 GiB`) permiten servir un MoE de 95B en hardware RDNA 4 sin desbordar a RAM, lo que resulta adecuado para equipos con GPU de consumo o workstation AMD.
- Evaluacion de cuantizacion hibrida: el repo sirve como banco de pruebas para comparar fidelidad MXFP4 nativo frente a KTQ-v1 (`mad`) en capas MoE, con configuraciones de servicio y un informe BetterBench incluido en el release.
- Generacion de codigo y razonamiento tecnico: el modelo base MoE de 95B/7B activos es adecuado para tareas de programacion y razonamiento multi-paso, aunque no hay benchmarks publicados que lo confirmen en esta ficha.
- Pipelines de investigacion con contexto largo: util para tareas de recuperacion aumentada sobre corpus masivos, donde el coste por token se mantiene bajo gracias a los 7B parametros activos.
- Despliegue experimental en produccion interna: con KV cache `fp8` y especulacion MTP, puede integrarse en entornos de prueba para medir latencia y throughput antes de adoptar el modelo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El release de Codeberg menciona un informe BetterBench, pero no se incluyen cifras en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada: los pesos `.rad` ocupan 48,36 GiB (`h360-iq8r`), 50,93 GiB (`h385-iq8r`) y 55,12 GiB (`head`), sin contar KV cache ni activaciones.
- GPU recomendadas: AMD RDNA 4 (`gfx1201`), en configuraciones TP2 (`2x 32 GiB`) o TP4 (`4x 32 GiB`).
- Cabe en GPU de consumo: si, en tarjetas AMD RDNA 4 de 32 GiB (por ejemplo, clase Radeon profesional de 32 GiB) usando dos o cuatro unidades; no cabe en una sola GPU de 24 GiB.
- Opciones de despliegue: runtime Radiance con el plugin KTQ (`radiance-ktq`), tarball todo-en-uno con `radiance`, `libr4d`, `ktqi`, `nemochonk_ktq` y ejemplos YAML de servicio. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card menciona especulacion MTP acoplada y KV cache `fp8` como optimizaciones, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview KTQ (este) | 95B totales / 7B activos | 640K-1M | other | Radiance, AMD RDNA 4 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible | other | Hugging Face, checkpoint MXFP4 |
| Alternativas MoE de ~100B con ~7B activos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de cifras verificables.

## Limitaciones y advertencias

- Build de vista previa: el autor advierte explicitamente de "rough edges" y actualizaciones activas; no es apto para produccion sin validacion.
- Licencia `other`: no se detallan los terminos, por lo que el uso comercial requiere revisar la licencia del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`.
- Dependencia de hardware: solo funciona con el runtime Radiance sobre AMD RDNA 4 (`gfx1201`); no hay soporte documentado para NVIDIA ni para stacks estandar.
- Cuantizacion hibrida: las capas MoE comprimidas con KTQ-v1 (`mad`) pueden introducir degradacion de calidad frente al MXFP4 nativo; no hay benchmarks que cuantifiquen la perdida.
- Contexto largo: los 1M tokens solo son alcanzables en el build `head` con TP4 y vision en VRAM; en TP2 la vision pasa a RAM y el contexto se reduce a 640K-800K en `h385`.
- Idiomas soportados: no disponible, por lo que no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica del modelo base en la documentacion proporcionada.
- Repositorio de 165,8 GB: requiere almacenamiento considerable y verificacion de checksums SHA256 antes de usar.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/nemochonk-nano-95B-a7b-preview-ktq
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Release preview: https://codeberg.org/keptn42/radiance-ktq/releases/tag/preview-nemochonk-bbf93b2
- PR del plugin KTQ: https://codeberg.org/keptn42/radiance-ktq/pulls/365
- Trabajo de arquitectura upstream: https://codeberg.org/StillDeadcode/radiance/pulls/1394
- Issues del proyecto: https://codeberg.org/keptn42/radiance-ktq/issues
