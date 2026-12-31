# forkjoin-ai/inkling-2-mini-knot

## Resumen

Inkling-2-Mini (KNOT, IQ4_NL) es una conversión de formato del modelo base thinkingmachines/Inkling-2-Mini, publicada por forkjoin-ai para su uso con el runtime de inferencia distribuida Aether / Gnosis en despliegues edge. No se trata de un fine-tune ni de un modelo nuevo: es un repackaging del GGUF upstream Inkling-2-Mini-IQ4_NL.gguf en el contenedor KNOT, con verificación de integridad tensor a tensor y controles de admisión de dos lados.

El modelo subyacente es un mixture-of-experts en bucle (inkling2_loop) de 26.400 millones de parámetros totales con 3.400 millones activos por pasada, 24 capas físicas y una ventana de contexto declarada de 1.048.576 tokens. El artefacto ocupa unos 17,62 GB, contiene 704 tensores y se distribuye bajo licencia Apache 2.0. Su relevancia radica en habilitar inferencia con sharding por capas y despliegue en dispositivos edge mediante un formato propio, aunque el soporte GPU está sin validar de extremo a extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2_loop (mixture-of-experts en bucle) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por pasada |
| Longitud de contexto | 1.048.576 tokens declarados (el limite real depende de la configuracion de servicio) |
| Tipos de cuantizacion | IQ4_NL |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | KNOT (contenedor propio; no es GGUF) |

Datos adicionales del artefacto: 24 capas fisicas, 704 tensores, tamano aproximado de 17,62 GB, sha256 del fichero `inkling-2-mini-iq4nl.knot` igual a `c4631b9fbe6e4e8ecfb1564c1a36923e2fe106a87cf291827034f8244e7b27b2`.

## Arquitectura y entrenamiento

La arquitectura es un mixture-of-experts con capas en bucle: el modelo tiene 24 capas fisicas y ejecuta las 12 capas centrales tres veces, lo que da 48 visitas efectivas de capa por inferencia. Con 26,4B de parametros totales y 3,4B activos por pasada, el coste computacional por token se mantiene en el rango de un modelo denso de ~3-4B, mientras la capacidad de almacenamiento corresponde a un modelo de 26B.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de los datos ni sobre si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco hay detalles publicados sobre innovaciones de decodificacion especulativa en este artefacto; de hecho, el drafter DSpark/MTP no esta incluido en la release. La conversion KNOT se realizo con `gguf-to-knot.py` y se verifico convirtiendo 704 de 704 tensores, con round-trip identico en tres tensores muestreados y coincidencia del top-8 de tokens predichos con llama.cpp b13844 en CPU.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Razonamiento con etiquetas think y control de esfuerzo mediante `reasoning_effort`. El modelo sigue emitiendo razonamiento aunque `reasoning_effort` sea `none`, igual que ocurre en llama.cpp.
- Soporte de tool calling y function calling a traves del runtime `fat-station`.
- Salida separada de razonamiento y de respuesta final.
- Plantilla de chat compatible con la del modelo base (17 prompts de prueba produjeron los mismos tokens que llama.cpp).
- Capacidades de agente y razonamiento multi-paso derivadas del modelo base, aunque no se documentan metricas especificas en esta release.
- No incluye proyector de vision ni drafter DSpark/MTP: solo se distribuye el backbone de texto.

## Casos de uso

- Servicio de chat en dispositivos edge: el artefacto de 17,62 GB y el runtime Aether permiten servir conversaciones multi-turno en hardware local con sharding por capas, sin depender de un servidor central.
- Inferencia distribuida entre varias maquinas: el formato KNOT admite particionado por capas, de modo que un despliegue puede repartir los 704 tensores entre nodos y mantener el modelo completo accesible.
- Asistentes con tool calling: el soporte de `fat-station` para llamadas a herramientas permite integrar el modelo en flujos donde debe consultar APIs o ejecutar acciones estructuradas.
- Razonamiento con traza separada: la salida independiente de razonamiento y respuesta facilita auditar el proceso de decision en aplicaciones de analisis o soporte tecnico.
- Procesamiento de documentos largos: la ventana declarada de 1.048.576 tokens permite, si la configuracion de servicio lo soporta, resumir o consultar corpus extensos en una sola pasada.
- Evaluacion y comparacion de runtimes: el receipt de conversion, el qspec de admision y la coincidencia con llama.cpp b13844 lo convierten en un artefacto util para validar implementaciones de inferencia propias frente a una referencia.
- Prototipado de despliegues edge en CPU: al haberse probado el servicio solo en CPU, es adecuado para entornos sin GPU donde se quiera validar el pipeline completo antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion numerica documentada es la admision del prompt "The capital of France is": el token ` Paris` (id 152717) obtiene logit +27,265036 y queda primero, mientras el control negativo ` London` (id 153629) es rechazado.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto pesa 17,62 GB en IQ4_NL; se necesita al menos esa cantidad de memoria mas overhead de KV cache, que crece con la longitud de contexto efectiva. Para contexto completo de 1.048.576 tokens el requisito de memoria es muy superior y no esta cuantificado en la documentacion.
- GPU recomendadas: no disponibles. El autor indica que el servicio se ha probado solo en CPU y que el servicio GPU de extremo a extremo no esta validado.
- Cabe en GPU consumer: no confirmado. Por tamano de pesos, una GPU de 24 GB podria alojar el modelo con contexto corto, pero no hay validacion publicada.
- Opciones de despliegue: runtime Aether / Gnosis (`model_inkling2.rs`, `Inkling2Pipeline`) con `fat-station` para chat, razonamiento y tool calls. No es un checkpoint GGUF, por lo que no se carga directamente en llama.cpp, Ollama, vLLM ni TGI; el tokenizer si se toma del GGUF upstream mediante `TOKENIZER_GGUF_PATH`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| forkjoin-ai/inkling-2-mini-knot | 26,4B totales / 3,4B activos | 1.048.576 declarados | KNOT (IQ4_NL) | apache-2.0 | Conversion verificada, runtime Aether, solo CPU probado |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / 3,4B activos | 1.048.576 declarados | no disponible | apache-2.0 | Modelo base original de Thinking Machines Lab |
| ggml-org/Inkling-2-Mini-GGUF (IQ4_NL) | 26,4B totales / 3,4B activos | 1.048.576 declarados | GGUF | apache-2.0 | Fuente de la conversion; ejecutable en llama.cpp |

Los tres artefactos comparten arquitectura y pesos; las diferencias estan en el formato, el runtime y el nivel de verificacion publicado.

## Limitaciones y advertencias

- Solo ingles: el modelo no declara soporte de otros idiomas.
- El modelo emite razonamiento aunque `reasoning_effort` sea `none`, lo que puede incrementar latencia y consumo de tokens en produccion.
- No incluye proyector de vision ni drafter DSpark/MTP, por lo que no hay capacidades multimodales ni decodificacion especulativa en esta release.
- El servicio GPU de extremo a extremo no esta probado; solo hay validacion en CPU.
- El fichero `.knot` no es un GGUF y requiere el runtime Aether / Gnosis; el tokenizer debe obtenerse por separado del GGUF upstream.
- El qspec publicado espera el fichero en `~/.edgework/models/inkling-2-mini-iq4nl.knot`; si se ubica en otra ruta hay que editar el campo `knot`.
- La ventana de 1.048.576 tokens es declarada; el limite real depende de la configuracion de servicio y no se documenta el coste de memoria asociado.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en esta release; se remite a la documentacion del modelo base.
- Licencia Apache 2.0, pero el autor enlaza la Model Acceptable Use Policy de Thinking Machines, que puede imponer restricciones adicionales de uso.
- Publicado por AFFECTIVELY / forkjoin-ai; el modelo original es de Thinking Machines Lab y la conversion GGUF de ggml-org.

## Enlaces

- Hugging Face: https://huggingface.co/forkjoin-ai/inkling-2-mini-knot
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF upstream: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- GGUF IQ4_NL concreto: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF/blob/main/Inkling-2-Mini-IQ4_NL.gguf
- Runtime Aether: https://github.com/forkjoin-ai/aether
- Organizacion en GitHub: https://github.com/forkjoin-ai
- Edgework.ai: https://edgework.ai
- Perfil del publicador: https://huggingface.co/forkjoin-ai
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
