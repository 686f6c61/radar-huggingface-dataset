# IntrinsicBitsResearch/QuantSparrow-Q4-Qwen3.5-4B-GGUF

## Resumen

QuantSparrow Q4 (S4.gguf) es una conversión a GGUF y cuantización Q4_K_M del componente de texto del modelo Qwen3.5-4B, publicada por Intrinsic Bits Research el 28 de diciembre de 2026. El objetivo es ofrecer una versión de aproximadamente 4.200 millones de parámetros con pesos de 2.741.249.440 bytes (unos 2,55 GiB) que quepa en GPUs de 8 GB de VRAM, como una RTX 3070.

La ficha del autor lo presenta como una "vista previa" (preview) de pesos GGUF orientada a respuestas cortas en chino, con soporte declarado de chino (zh) e inglés (en) y licencia Apache 2.0 heredada del modelo base. Los benchmarks publicados muestran una degradación mínima frente a BF16: 160/200 en IFEval y 172/200 en GSM8K, frente a 165/200 y 174/200 respectivamente en la versión sin cuantizar.

Su relevancia radica en el despliegue local: reduce el peso de un modelo de 4B a ~2,7 GB, aunque la model card advierte de que la compatibilidad con clientes estándar de llama.cpp no está verificada y recomienda un runtime propio (QuantAll Runtime) junto con un backend personalizado de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5-4B; cuantizacion GGUF del componente de texto) |
| Parametros totales | 4.205.751.296 (metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo: `S4.gguf`) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2.741.249.440 bytes; SHA-256 `29008bdf2185b0868079c628ebaace7e3897cb7ead0f8db2e4d1c8c6b2c05115`) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura ni sobre los datos de entrenamiento del modelo base Qwen3.5-4B en la documentacion disponible. La model card explica unicamente el proceso de derivacion: Intrinsic Bits Research convirtio a GGUF el componente de texto de Qwen3.5-4B y lo cuantizo a Q4_K_M para generar `S4.gguf`. El autor advierte de que los metadatos GGUF listan Qwen3.5-4B-Base como modelo padre, mientras que la ficha del Hub referencia Qwen3.5-4B, y que la conversión no fija un id de revision (commit) concreto del modelo original.

Tampoco se documentan procesos de alineamiento (RLHF, DPO) ni innovaciones tecnicas propias del autor, salvo la propia pipeline de cuantizacion de "QuantSparrow" y la existencia de un runtime especifico denominado QuantAll Runtime. El modelo es solo de texto: el contenido multimodal del modelo base no forma parte de esta conversion.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Seguimiento de instrucciones (evaluado con IFEval con puntuacion estricta a nivel de prompt, limite de 1024 tokens).
- Razonamiento matemático basico (evaluado con GSM8K con verificacion numerica exacta, limite de 512 tokens).
- Respuestas cortas ("中文短答") como caso de uso declarado por el autor.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- No hay capacidades de vision ni audio: la publicacion es exclusivamente de texto.
- No se menciona un modo de razonamiento explicito ni el uso de etiquetas think en la documentacion disponible.

## Casos de uso

- Asistente de texto local en tarjetas graficas de 8 GB: con ~2,7 GB de archivo GGUF, el modelo se puede cargar en una RTX 3070 o similar, reservando espacio para el contexto y el runtime, lo que lo hace adecuado para demos y prototipos sin conexión.
- Evaluacion rapida de cuantizaciones: al publicar resultados comparados frente a BF16 y frente a la cuantizacion de Unsloth en los mismos 200 items por tarea, sirve de referencia para decidir entre variantes Q4_K_M.
- Chat conversacional en chino para tareas generales de baja latencia: el autor lo enmarca como un modelo de "respuestas cortas en chino", adecuado para consultas breves.
- Pruebas de integracion con runtimes experimentales: la model card recomienda el ejemplo S4 de QuantAll Runtime junto a un backend llama.cpp personalizado, util para evaluar ese stack.
- Clasificacion o generacion en pipelines offline de bajo presupuesto: la licencia Apache 2.0 permite uso comercial, sujeto a las obligaciones del NOTICE incluido.
- Verificacion y pruebas de seguridad de despliegue: al ser una publicacion reciente (28-12-2026) con 0 descargas y 0 likes, es un candidato para pruebas internas de calidad antes de adoptarlo en producción.
- No se recomienda para tareas de calculo de fechas, horarios o planificacion: el autor reporta acierto 3/20 en preguntas de tiempo y calendario.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. Cada perfil se ejecuto sobre las mismas 200 preguntas por tarea en una unica H100. IFEval se puntuo de forma estricta a nivel de prompt con limite de 1024 tokens; GSM8K con verificacion numerica exacta y limite de 512 tokens. Las respuestas truncadas se puntuaron tal cual.

| Modelo | IFEval | GSM8K |
|---|---:|---:|
| Qwen3.5-4B BF16 | 165/200 | 174/200 |
| QuantSparrow Q4_K_M | 160/200 | 172/200 |
| Unsloth Q4_K_M | 165/200 | 174/200 |

Otro dato reportado por el autor: en una evaluacion de 100 preguntas cortas en chino sobre una RTX 3070, el modelo acerto 59 en el primer intento; en preguntas de tiempo y calendario, 3/20. No se indican mas detalles de ese protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 2.741.249.440 bytes (~2,55 GiB), por lo que cabe en GPUs de 8 GB dejando espacio para el contexto y la KV cache (el tamano de la KV cache depende del contexto, no disponible).
- GPU recomendadas: el autor cita una RTX 3070 (8 GB) como equiparable para el caso de respuestas cortas en chino.
- GPU para benchmarks: una H100 por perfil.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores como la RTX 3070; no se informa sobre modelos concretos adicionales.
- Opciones de despliegue: el autor recomienda QuantAll Runtime (preview) y un backend llama.cpp personalizado que hay que obtener por separado; advierte explicitamente de que "la compatibilidad con clientes de uso estandar no esta verificada". No se documenta soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: no se informan datos medibles en tok/s; solo la puntuacion cualitativa de acierto en la RTX 3070.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | IFEval (200) | GSM8K (200) | Licencia |
|---|---:|---|---|---:|---:|---|
| QuantSparrow Q4 (Qwen3.5-4B) | 4.205.751.296 | Q4_K_M | No disponible | 160 | 172 | Apache 2.0 |
| Qwen3.5-4B BF16 | 4.205.751.296 | BF16 | No disponible | 165 | 174 | Apache 2.0 (segun ficha) |
| Qwen3.5-4B Unsloth Q4_K_M | 4.205.751.296 | Q4_K_M | No disponible | 165 | 174 | Apache 2.0 (segun ficha) |

No se dispone de datos de otras alternativas comparables (por ejemplo, versiones cuantizadas de otros modelos de ~4B) en la informacion proporcionada. La comparativa se limita a los tres perfiles que el propio autor publica.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el modelo hereda los del Qwen3.5-4B base, sin analisis publicado por el cuantizador.
- Riesgo de alucinacion: el autor advierte de que las respuestas con fechas deben verificarse de forma independiente; en preguntas de tiempo y calendario el acierto fue de solo 3/20 en su prueba.
- Limitacion notoria en calculo temporal y de planificacion: la propia model card lo califica de debil en ese dominio.
- Solo texto: no incluye las capacidades multimodales del modelo base.
- Idiomas: solo se declaran chino e ingles; no hay evidencia publicada de rendimiento en castellano.
- Compatibilidad de despliegue: no verificada con clientes estandar; se recomienda un runtime y un backend llama.cpp personalizados, lo que reduce el soporte de terceros.
- Trazabilidad del modelo origen: los metadatos GGUF listan Qwen3.5-4B-Base como padre y la ficha referencia Qwen3.5-4B, y la conversion no fija una revision concreta; conviene comprobar deltas frente al modelo original.
- Licencia: Apache 2.0 permite uso comercial, pero hay que incluir el archivo NOTICE del repo y respetar las condiciones de la licencia del modelo base.
- Adopcion temprana: 0 descargas y 0 likes en el momento de la consulta; hay poca evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/IntrinsicBitsResearch/QuantSparrow-Q4-Qwen3.5-4B-GGUF
- Archivo de pesos S4.gguf: https://huggingface.co/IntrinsicBitsResearch/QuantSparrow-Q4-Qwen3.5-4B-GGUF/blob/main/S4.gguf
- Licencia: https://huggingface.co/IntrinsicBitsResearch/QuantSparrow-Q4-Qwen3.5-4B-GGUF/blob/main/LICENSE
- Aviso legal: https://huggingface.co/IntrinsicBitsResearch/QuantSparrow-Q4-Qwen3.5-4B-GGUF/blob/main/NOTICE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Familia QuantSparrow: https://huggingface.co/IntrinsicBitsResearch/QuantSparrow
- Sitio web (chino): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantSparrow/?lang=zh
- Sitio web (ingles): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantSparrow/?lang=en
- Informe: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantSparrow/QuantSparrow-Report.pdf?v=20261228-200#page=10
- QuantAll Runtime: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=zh#sparrow
