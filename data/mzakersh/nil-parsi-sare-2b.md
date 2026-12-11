# mzakersh/NIL-Parsi-Sare-2B

## Resumen

Genave 2B (publicado en Hugging Face como `mzakersh/NIL-Parsi-Sare-2B`) es un modelo de correccion estilistica del persa (farsi) desarrollado por Neural Intelligence Labs. Se trata de un fine-tuning supervisado completo sobre Google Gemma 2 2B IT, orientado a reescribir pasajes formales o recargados hacia un registro de "farsi sare" contemporaneo y fluido, preservando el significado, el tono, los nombres propios, las cifras, las fechas y los identificadores. El modelo puede devolver sin cambios un texto que ya cumpla ese registro.

El modelo parte de la arquitectura transformer decoder-only de Gemma 2 con 2.614.341.888 parametros y una ventana de contexto nativa de 8.192 tokens en Gemma 2 2B, aunque el entrenamiento se realizo con un contexto de solo 384 tokens. Los pesos se distribuyen en formato MLX safetensors con BF16 y tensores de normalizacion en FP32, lo que lo hace directamente ejecutable en Apple Silicon mediante `mlx_lm`.

La relevancia actual es acotada pero concreta: cubre una tarea de nicho (edicion de estilo en persa) para la que existen pocos modelos especializados, y lo hace sobre una base pequena y con licencia Gemma. Su adopcion debe considerarse experimental: la evaluacion se basa en paneles sinteticos y jueces automaticos, y la fiabilidad sobre persa real no esta medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), fine-tuning supervisado completo |
| Parametros totales | 2.614.341.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en la base Gemma 2 2B; entrenado con 384 tokens |
| Tipos de cuantizacion | BF16 (pesos) y FP32 (tensores de normalizacion) en el export MLX; no se documentan otras cuantizaciones |
| Idiomas soportados | Persa (fa) |
| Licencia | Gemma (Gemma Terms of Use y Prohibited Use Policy) |
| Formato de pesos | Safetensors (MLX, BF16 + normalizacion FP32); tamano del repo 5,3 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de pesos completos sobre `google/gemma-2-2b-it`, un transformer decoder-only de 2.600 millones de parametros con atencion por ventanas alternas y contexto nativo de 8.192 tokens. El entrenamiento se ejecuto con Unsloth Studio sobre Apple Silicon usando MLX: una epoca completa con 12.000 conversaciones y 6.000 actualizaciones, optimizador SGD, tamano de lote 2, contexto de 384 tokens y perdida calculada solo sobre la completion (completion-only loss). La tasa de aprendizaje maxima fue de 1e-4, con 100 actualizaciones de calentamiento y decaimiento lineal. La perdida final sobre el split de validacion de 40 filas fue 0,8115.

Los datos de entrenamiento y evaluacion son pasajes sinteticos del dataset `mzakersh/Farsi-Sare`. No se documenta uso de RLHF ni DPO; el ajuste es puramente supervisado. El checkpoint publicado corresponde al primer checkpoint seleccionado tras el entrenamiento, exportado de forma independiente en MLX. No se mencionan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto en persa con reescritura estilistica hacia farsi sare contemporaneo.
- Edicion de textos preservando significado, tono, nombres, identificadores, citas, cifras, fechas y montos.
- Capacidad de devolver el texto sin cambios cuando ya cumple el registro objetivo.
- Conversacion multi-turno heredada de la base Gemma 2 2B IT (formato de chat con `apply_chat_template`).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso orientado a agentes.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues limitadas al persa para la tarea objetivo; el resto de idiomas de la base no se evalua.

## Casos de uso

- Edicion editorial de prensa en persa: reescribir notas y articulos con registro formal recargado hacia un persa mas claro, manteniendo cifras, fechas y citas textuales, que el modelo preserva de forma explicita en su instruccion.
- Normalizacion de documentacion administrativa: convertir circulares y avisos oficiales en textos mas legibles sin alterar identificadores de expediente ni importes, gracias a la restriccion de conservar cadenas numericas.
- Localizacion de interfaz y microcopy: pulir cadenas de UI y mensajes de ayuda en persa para que suenen contemporaneos y naturales, con la ventaja de que el modelo puede devolver sin cambios las cadenas ya correctas (7/7 en el test publicado).
- Preparacion de material didactico: adaptar textos academicos o traducciones literales a un persa mas fluido para estudiantes, revisando manualmente cualquier cambio que afecte a condiciones o procedimientos.
- Post-procesado en pipelines de traduccion automatica: pasar las salidas del traductor por el modelo para eliminar calcos y estructuras rigidas, con contexto de 384 tokens suficiente para parrafos cortos.
- Asistencia a correctores humanos: generar una primera propuesta de reescritura que el editor valida, dado que la evaluacion advierte de que el modelo puede dejar ediciones pendientes o alterar el significado.
- Filtrado de contenido ya conforme: usar el modelo como verificador que copia literalmente los pasajes que ya cumplen el registro, reduciendo cambios innecesarios en corpus existentes.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre un split de test de 40 pasajes sinteticos, con revisores ciegos a la identidad del checkpoint y una revision por pasaje:

| Medida | Gemma 2 2B IT original | Genave 2B |
|---|---:|---:|
| Significado preservado | 20/40 | 35/40 |
| Farsi sare contemporaneo adecuado | 7/40 | 19/40 |
| Significado y estilo correctos | 4/40 | 17/40 |
| Ambos en pasajes que requerían edicion | 3/33 | 10/33 |
| Pasajes ya adecuados copiados exactamente | 1/7 | 7/7 |
| Cadenas numericas exactas preservadas | 7/9 | 9/9 |

En una revision ciega separada sobre 80 pasajes nuevos, el checkpoint preservo el significado en 73/80, realizo una edicion util y fiel en 15/48 pasajes que la requerían, y copio exactamente 28/32 pasajes ya adecuados. Dos continuaciones de 200 actualizaciones (replay y entrenamiento dirigido) preservaron el significado en 66/80 y 59/80 respectivamente, con 14/48 ediciones utiles y fieles cada una, lo que motivo la eleccion del primer checkpoint. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 5,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, en torno a 6-7 GB.
- El export publicado es MLX, por lo que el destino natural son equipos Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada de 8 GB o mas.
- En GPU NVIDIA no hay pesos GGUF ni safetensors estandar publicados; seria necesario convertirlos. Con cuantizacion a 4 bits cabria en GPUs consumer de 8 GB (RTX 3060 Ti, RTX 4060), y en BF16 en RTX 4070/4080/4090 o A100/H100 sin problema de memoria.
- Despliegue recomendado: `mlx_lm` (`load` y `generate`) en Apple Silicon. Para otros entornos habria que exportar a GGUF (llama.cpp/Ollama) o a formato transformers (vLLM, TGI), conversion no documentada por el autor.
- Latencia y throughput: no disponibles. El contexto de entrenamiento de 384 tokens sugiere que el rendimiento optimo se da en generaciones cortas (el ejemplo usa `max_tokens=192`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Genave 2B (NIL Parsi Sare) | 2,6 B | 8.192 (entrenado a 384) | Edicion estilistica en persa | Gemma | Hugging Face, MLX |
| google/gemma-2-2b-it | 2,6 B | 8.192 | Generacion general, multilingue | Gemma | Hugging Face, amplio ecosistema |
| Gemma 2 2B con fine-tuning ad hoc | 2,6 B | 8.192 | Depende del dataset | Gemma | Requiere entrenamiento propio |

No se dispone de informacion sobre otros modelos especializados en edicion de persa con los que comparar directamente; ese dato figura como no disponible.

## Limitaciones y advertencias

- El modelo puede dejar sin aplicar ediciones necesarias: solo 10/33 pasajes que requerían edicion quedaron correctamente resueltos en el test principal.
- Riesgo documentado de alteracion del significado: el autor cita una reescritura que invirtio una condicion para ampliar una reserva. Cualquier edicion que afecte a condiciones factuales, financieras o procedimentales debe revisarse manualmente.
- La evaluacion se basa en paneles sinteticos pequenos y jueces automaticos; la fiabilidad sobre persa real no esta medida.
- Sesgos conocidos: no disponibles.
- Limitacion de contexto: aunque la base soporta 8.192 tokens, el entrenamiento uso 384, por lo que el comportamiento mas alla de esa longitud no esta validado.
- Idioma: orientado exclusivamente al persa; su uso en otros idiomas no esta evaluado.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use y a la Prohibited Use Policy, con obligaciones de atribucion y restricciones de uso.
- El identificador del repositorio (`mzakersh/NIL-Parsi-Sare-2B`) difiere del nombre usado en el codigo de ejemplo de la model card (`mzakersh/Genave-2B`); conviene verificar la ruta correcta antes de cargar el modelo.
- Formato MLX: requiere conversion para su uso fuera de Apple Silicon, lo que anade friccion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mzakersh/NIL-Parsi-Sare-2B
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Dataset Farsi-Sare: https://huggingface.co/datasets/mzakersh/Farsi-Sare/tree/36ba71351223ce1dfb3c2cfd84371ea0aef5e160
- Gemma Terms of Use: https://gemma.ai/resources/terms/
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited_use_policy
