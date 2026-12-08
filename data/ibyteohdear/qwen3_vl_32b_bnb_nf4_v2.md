# ibyteohdear/qwen3_vl_32b_bnb_nf4_v2

## Resumen

`qwen3_vl_32b_bnb_nf4_v2` es una cuantizacion de 4 bits en formato bitsandbytes NF4 del modelo `prithivMLmods/Qwen3-VL-32B-Instruct-abliterated-v1`, publicado por el usuario `ibyteohdear`. Se trata, por tanto, de una variante derivada de Qwen3-VL-32B-Instruct, el modelo vision-lenguaje de 32 mil millones de parametros de la familia Qwen3, sobre la que se ha aplicado una tecnica de "abliteration" (eliminacion de rechazos) para producir una version sin censura orientada a generacion de imagen-a-texto conversacional.

El modelo resuelve el problema de inferir un VLM de 32B en hardware con VRAM limitada: la cuantizacion NF4 con doble cuantizacion reduce el peso de los pesos de ~64 GB en bf16 a un repositorio de 21,9 GB, manteniendo en bf16 los componentes criticos (torre visual, embeddings, normalizacion y cabeza de lenguaje). El resultado es un checkpoint cargable con `transformers` y `bitsandbytes` sin configuracion de cuantizacion adicional.

Es relevante para desarrolladores que quieran experimentar con un VLM de gran tamano en una sola GPU de 24 GB o en dos GPUs consumer, o que necesiten un modelo sin filtros de rechazo para tareas de investigacion sobre alineacion, red teaming o generacion creativa sin restricciones. No es un modelo oficial de Qwen ni ha sido validado por el equipo original; es un artefacto comunitario con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre visual + modelo de lenguaje), derivada de Qwen3-VL-32B-Instruct |
| Parametros totales | 33.357.390.064 (~33,4B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit bitsandbytes NF4 con doble cuantizacion (nested absmax), almacenamiento uint8, compute dtype bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (cuantizados, cargables con `transformers` + `bitsandbytes`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-32B-Instruct, un transformer multimodal que combina una torre visual (procesador de imagenes) con un modelo de lenguaje de 32B. La variante `abliterated-v1` de `prithivMLmods` aplica abliteration, una tecnica de edicion de pesos que proyecta fuera las direcciones de activacion asociadas al rechazo de peticiones, produciendo un modelo que responde a instrucciones que el modelo original declinaria. No se dispone de informacion sobre el dataset de abliteration, el numero de tokens utilizados ni si hubo RLHF o DPO adicional en esta variante.

La cuantizacion de `ibyteohdear` aplica bitsandbytes 4-bit con `quant_type="nf4"` y doble cuantizacion activada, manteniendo en bf16 la torre visual (`model.visual`), los embeddings (`model.language_model.embed_tokens`), la normalizacion (`model.language_model.norm`) y la cabeza de lenguaje (`lm_head`). Esta decision preserva la precision en las capas mas sensibles a la cuantizacion (entrada/salida y vision) mientras comprime el cuerpo del transformer. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagen y texto combinados (pipeline `image-text-to-text`): descripcion de imagenes, respuesta a preguntas visuales, extraccion de informacion de capturas o documentos.
- Razonamiento y respuesta a instrucciones en modo instruct.
- Comportamiento sin censura (abliterated): responde a peticiones que el modelo original rechazaria, orientado a investigacion y red teaming.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Investigacion sobre alineacion y red teaming: el caracter abliterated permite estudiar como un VLM de 32B responde a prompts que el modelo original rechaza, util para analizar sesgos y mecanismos de rechazo en modelos multimodales.
- Descripcion de imagenes en pipelines de accesibilidad: el modelo puede generar texto alternativo detallado para imagenes en aplicaciones web, aprovechando la torre visual mantenida en bf16 para preservar calidad.
- Extraccion de informacion de documentos escaneados: dado un pipeline image-text-to-text, se puede usar para convertir capturas, facturas o formularios en texto estructurado en local.
- Prototipado de asistentes visuales en hardware consumer: con 21,9 GB de pesos cuantizados, cabe en una RTX 4090 (24 GB) o en dos GPUs de 16 GB, permitiendo iterar sin infraestructura de datacenter.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido artistico donde el modelo original aplicaria filtros de seguridad, en entornos controlados de investigacion.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de NF4 con doble cuantizacion frente al modelo en bf16 en tareas vision-lenguaje.
- Analisis de imagenes en entornos offline: al ser un checkpoint local cargable con `transformers`, se puede desplegar en escenarios sin conexion donde no se permite enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos cuantizados ocupan ~21,9 GB; con overhead de activaciones, cache KV y el procesador visual, se recomienda un minimo de 24 GB de VRAM para contexto corto y 32-48 GB para contextos largos o batches mayores.
- GPU recomendadas: A100 40/80 GB, H100, L40S, o dos RTX 4090/3090 en paralelo con `device_map="auto"`.
- Cabe en GPU consumer: si, en una RTX 4090 (24 GB) con margen ajustado, o en dos RTX 3090/4090 de 24 GB. En GPUs de 16 GB no cabe en una sola unidad.
- Opciones de despliegue: `transformers` con `bitsandbytes` y `accelerate` (requiere `transformers>=4.57`); vLLM, llama.cpp, Ollama y TGI no estan confirmados para este checkpoint NF4 concreto (llama.cpp y Ollama requeririan conversion a GGUF, no disponible en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ibyteohdear/qwen3_vl_32b_bnb_nf4_v2` | ~33,4B | no disponible | NF4 4-bit | no disponible | Hugging Face, 0 descargas |
| `prithivMLmods/Qwen3-VL-32B-Instruct-abliterated-v1` (base) | ~32B | no disponible | bf16 (sin cuantizar) | no disponible | Hugging Face |
| Qwen3-VL-32B-Instruct (original) | ~32B | no disponible | bf16, GPTQ, AWQ (segun publicacion oficial) | no disponible en esta ficha | Hugging Face, ampliamente descargado |

La comparativa se limita a la cadena de derivacion del propio checkpoint; no se dispone de datos de rendimiento para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo comunitario sin validacion oficial: cero descargas y cero likes en el momento de la consulta; no hay evidencia de que la cuantizacion haya sido evaluada en tareas downstream.
- Abliteration: la eliminacion de rechazos puede degradar la coherencia en tareas generales y aumenta el riesgo de generar contenido danino, sesgado o inexacto. Etiquetado como `not-for-all-audiences`.
- Riesgo de alucinacion: inherente a los VLM de esta escala, especialmente en descripcion de imagenes con texto pequeno o dominios especializados; la cuantizacion NF4 puede agravarlo.
- Perdida de calidad por cuantizacion: aunque se mantienen en bf16 la torre visual, embeddings, norm y lm_head, el cuerpo del transformer en NF4 puede degradar tareas de razonamiento y precision numerica.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; el modelo base y el original Qwen tienen sus propias condiciones que deben verificarse por separado.
- Idiomas y contexto no documentados: no se puede garantizar soporte multilingue ni una longitud de contexto concreta.
- Fecha de creacion en el repositorio (2026-12-08) posterior a la fecha actual de referencia habitual; verificar la integridad y procedencia del checkpoint antes de usarlo en produccion.
- Requiere `transformers>=4.57`, `bitsandbytes` y `accelerate`; no hay garantia de compatibilidad con vLLM, TGI o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4_v2
- Modelo base: https://huggingface.co/prithivMLmods/Qwen3-VL-32B-Instruct-abliterated-v1
- Repositorio de bitsandbytes: https://github.com/bitsandbytes-foundation/bitsandbytes
- Documentacion de transformers para Qwen3-VL: https://huggingface.co/docs/transformers
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.
