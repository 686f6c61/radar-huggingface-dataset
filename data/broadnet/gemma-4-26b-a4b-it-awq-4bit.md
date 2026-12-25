# Broadnet/gemma-4-26B-A4B-it-AWQ-4bit

## Resumen

Gemma 4 26B-A4B IT AWQ 4-bit es una cuantizacion en 4 bits del modelo multimodal Gemma 4 26B-A4B IT de Google, publicada por Broadnet. Se trata de un transformer con arquitectura Mixture of Experts (MoE) de 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, con soporte de entrada imagen-texto y salida de texto. La cuantizacion AWQ en grupos de 32 reduce el peso del checkpoint a 15,68 GiB, lo que permite ejecutarlo en una GPU de 24 GB (por ejemplo, una RTX 3090) con vLLM 0.32.

La peculiaridad frente a una cuantizacion AWQ convencional es que tambien cuantiza a 4 bits las capas feed-forward compartidas y la cabeza de salida, que normalmente se mantienen en 16 bits. Segun las mediciones del autor, esto reduce la memoria leida por token de 4,00 GB a 2,17 GB y aumenta la velocidad de generacion de 141 a 201 tokens por segundo en una sola peticion, con una calidad practicamente equivalente en las pruebas realizadas.

Es relevante porque combina capacidades multimodales, modo de razonamiento y tool calling en un tamano desplegable en hardware de consumo, con licencia Apache 2.0, lo que facilita su adopcion en entornos de produccion y de investigacion sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE) |
| Parametros totales | 26.000 millones (26B) |
| Parametros activos | Aproximadamente 4.000 millones (4B) |
| Longitud de contexto | 65.536 tokens (configuracion de ejemplo en vLLM) |
| Tipos de cuantizacion | AWQ 4-bit, grupos de 32 simetricos; embeddings, router de expertos y vision tower en 16-bit |
| Idiomas soportados | No disponible (calibrado con texto en 100 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es Google Gemma 4 26B-A4B IT, un transformer MoE con 26B parametros totales y ~4B activos por token, disenado para tareas de image-text-to-text y conversacion. La cuantizacion AWQ aplicada por Broadnet usa pesos de 4 bits en grupos de 32 de forma simetrica para la atencion, todos los expertos, las capas feed-forward compartidas y la cabeza de salida. Los embeddings, el router de expertos y la torre de vision se mantienen en 16 bits para preservar la precision en componentes sensibles.

El proceso de calibracion se realizo con una mezcla propia de datos de chat, codigo, razonamiento, llamadas a herramientas, documentos largos y texto en 100 idiomas. Se mantienen sin cambios el tokenizador y la plantilla de chat originales de Google. El autor no detalla el numero de tokens de entrenamiento del modelo base ni si hubo fases de RLHF o DPO; esa informacion no esta disponible en la model card. La innovacion tecnica destacable es la cuantizacion adicional de capas compartidas y cabeza de salida, que reduce a la mitad la memoria leida por token y mejora el throughput de decodificacion.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat de Google.
- Razonamiento con modo de pensamiento (etiquetas think) y parser de razonamiento `gemma4` en vLLM.
- Generacion de codigo y resolucion de problemas de programacion.
- Matematicas de nivel escolar y razonamiento numerico.
- Comprension de imagenes (pipeline image-text-to-text) gracias a la torre de vision en 16 bits.
- Tool calling y function calling con `--enable-auto-tool-choice` y parser `gemma4`.
- Salida estructurada en JSON mediante esquema enviado en la peticion.
- Capacidades multilingues (calibrado con 100 idiomas; traduccion evaluada en 12 idiomas y dialectos con COMET-22).
- Procesamiento de documentos largos (evaluado con documentos de 49.000 tokens).
- Decodificacion especulativa compatible con el modelo asistente `google/gemma-4-26B-A4B-it-assistant` (metodo MTP, 4 tokens especulativos).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 65.536 tokens, lo que permite mantener historiales largos y documentacion de referencia en la misma ventana.
- Generacion de codigo en produccion: con tool calling y salida JSON estricta (240 de 240 instrucciones JSON correctas en las pruebas del autor), puede integrarse en pipelines de CI/CD para generar parches, tests o revisiones estructuradas.
- Asistentes con razonamiento multi-paso: el modo de pensamiento con parser `gemma4` permite separar el razonamiento interno de la respuesta final, util en agentes que encadenan llamadas a herramientas.
- Analisis de documentos largos: en preguntas sobre documentos de 49.000 tokens obtuvo 57 de 84 respuestas correctas, adecuado para resumen y extraccion sobre contratos, informes o expedientes extensos.
- Procesamiento de imagenes con texto asociado: al ser image-text-to-text, sirve para describir capturas, extraer informacion de formularios escaneados o responder preguntas sobre imagenes dentro de un flujo conversacional.
- Traduccion multilingue: con COMET-22 de 82,54 en 2.400 pasajes y 12 idiomas y dialectos, es viable para traduccion automatica de soporte o localizacion de contenido.
- Despliegue en hardware de consumo: con 15,68 GiB de pesos cabe en una RTX 3090 o GPU de 24 GB, permitiendo prototipos y demos locales con vLLM y 117.000 tokens de cache KV para todos los usuarios.
- Evaluacion academica de cuantizacion: util como referencia para investigar el impacto de cuantizar capas compartidas y cabeza de salida en modelos MoE multimodales.

## Benchmarks y rendimiento

Datos medidos por el autor en vLLM 0.32 sobre una RTX 3090 (350 W), con las mismas peticiones y el muestreo recomendado por Google para Gemma 4.

| Prueba | Este archivo (15,68 GiB) | AWQ 4-bit habitual (16,01 GiB) |
|---|---:|---:|
| Problemas de codigo resueltos (de 582) | 559 | 553 |
| Matematicas escolares (de 250) | 240 | 242 |
| Instrucciones con JSON estricto (de 240) | 240 | 240 |
| Preguntas sobre documentos de 49.000 tokens, correctas (de 84) | 57 | 60 |
| Mismos documentos, respuestas que nunca terminaron (de 84) | 4 | 6 |
| Respuestas juzgadas a ciegas, 72 tareas (0-100) | 75,3 | 75,2 |
| Traduccion a 12 idiomas y dialectos, COMET-22 (2.400 pasajes) | 82,54 | 82,66 |

| Velocidad, tokens por segundo (2.048 entrada, 256 salida) | Este archivo | AWQ 4-bit habitual |
|---|---:|---:|
| Escritura, una peticion | 201 | 141 |
| Escritura, ocho simultaneas | 657 | 558 |
| Lectura del prompt | 8.962 | 9.016 |

Con el modelo borrador de Google activado, la escritura con razonamiento alcanza 254 tokens/s para un usuario, 177 por usuario con cuatro y 147 por usuario con ocho (969 en total).

## Requisitos de hardware

- VRAM estimada para inferencia: 15,68 GiB de pesos; en una GPU de 24 GB con `--gpu-memory-utilization 0.94` quedan 117.000 tokens de cache KV compartidos entre usuarios.
- GPU recomendadas: RTX 3090 (medida por el autor), cualquier GPU de 24 GB o superior; A100 y H100 para mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 3090 o RTX 4090.
- Opciones de despliegue: vLLM 0.32 (soporte nativo, libreria declarada); no se indica compatibilidad con llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 201 tokens/s en una peticion y 657 tokens/s con ocho simultaneas (2.048 entrada, 256 salida); lectura de prompt a 8.962 tokens/s. Con decodificacion especulativa MTP: 254 tokens/s para un usuario, 177 con cuatro y 147 con ocho. En una tarjeta de 24 GB, con el modelo borrador limitar a `--max-num-seqs 16`, lo que deja 77.000 tokens de cache.
- Parametros de muestreo recomendados: temperature 1.0, top_p 0.95, top_k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Broadnet/gemma-4-26B-A4B-it-AWQ-4bit | 26B totales, ~4B activos (MoE) | 65.536 tokens (config. vLLM) | AWQ 4-bit, grupos de 32 | Apache 2.0 | Hugging Face, vLLM |
| google/gemma-4-26B-A4B-it (base en 16 bits) | 26B totales, ~4B activos (MoE) | No disponible en la informacion | Sin cuantizar | Apache 2.0 | Hugging Face |
| AWQ 4-bit habitual del mismo modelo | 26B totales, ~4B activos (MoE) | No disponible en la informacion | AWQ 4-bit con capas compartidas y cabeza en 16 bits | Apache 2.0 | Hugging Face |

La diferencia frente al AWQ 4-bit habitual es el tamano (15,68 frente a 16,01 GiB), la memoria leida por token (2,17 frente a 4,00 GB) y la velocidad de escritura (201 frente a 141 tokens/s en una peticion), con calidad muy similar en las pruebas del autor. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base de Google puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier LLM; en preguntas sobre documentos de 49.000 tokens solo acerto 57 de 84 y 4 respuestas no terminaron nunca.
- Limitaciones de contexto o idioma: el contexto maximo depende de la configuracion de vLLM y de la VRAM disponible; la lista de idiomas soportados no esta disponible, aunque la calibracion cubre 100 idiomas.
- Restricciones de licencia: Apache 2.0, igual que la publicacion de Google, permite uso comercial sin restricciones adicionales conocidas.
- Caveats para produccion: es una cuantizacion de terceros (Broadnet), no oficial de Google; las mediciones provienen de una unica GPU (RTX 3090) y un unico entorno (vLLM 0.32); el rendimiento puede variar en otras configuraciones. La cuantizacion de la cabeza de salida y las capas compartidas puede degradar tareas sensibles a precision numerica.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- El modelo esta etiquetado como image-text-to-text, pero la torre de vision se mantiene en 16 bits, por lo que el ahorro de memoria se concentra en el decodificador.

## Enlaces

- Hugging Face: https://huggingface.co/Broadnet/gemma-4-26B-A4B-it-AWQ-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo borrador para decodificacion especulativa: google/gemma-4-26B-A4B-it-assistant (referenciado en la model card, sin URL directa proporcionada)
