# alphaedge-ai/gemma-3-1b-it-cat-16384

## Resumen

`alphaedge-ai/gemma-3-1b-it-cat-16384` es una version "trimmed" (podada) del modelo instructivo `google/gemma-3-1b-it`, optimizada especificamente para catalan mediante la reduccion del vocabulario del tokenizador de 262.144 a 16.384 tokens. El resultado es un modelo un 28,31% mas pequeno en numero de parametros (716.770.432 frente a 999.885.952 del original) y con una huella de memoria notablemente menor, manteniendo la arquitectura y los pesos del modelo base salvo las filas de embedding y proyeccion de salida correspondientes a los tokens eliminados.

Lo desarrolla el usuario `alphaedge-ai` aplicando la metodologia de trimming documentada por Hugging Face (blog de Loick Bourdois y colaboradores) sobre el dataset `lbourdois/fineweb-2-trimming`, usando 200.000 textos en catalan para seleccionar los tokens mas frecuentes del idioma. El modelo conserva la licencia Gemma y esta pensado para despliegues en catalan donde el ahorro de memoria y el tamano reducido del vocabulario compensan la perdida de cobertura multilingue.

Su relevancia actual radica en que demuestra una via practica de especializacion linguistica de sub-1B sin reentrenamiento completo: al eliminar el 93,75% de los tokens del vocabulario, se reduce el coste de embedding, la memoria del modelo y el tamano del repo (1,4 GB), lo que facilita la inferencia en hardware modesto y en entornos de produccion con presupuesto limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 716.770.432 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Gemma 3 1B soporta 32K tokens, pero no se confirma para esta variante) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantizacion posterior via transformers, llama.cpp u otras herramientas, no documentado por el autor) |
| Idiomas soportados | Catalan (`ca`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (frente a 262.144 del original, reduccion del 93,75%) |
| Modelo base | google/gemma-3-1b-it |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3 en su variante de 1B parametros, heredado directamente de `google/gemma-3-1b-it`. No ha sido reentrenado: la intervencion consiste en un proceso de trimming del vocabulario, que elimina del tokenizador y de las matrices de embedding (input y output) los tokens no relevantes para el catalan, seleccionados a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Tras la poda, el vocabulario queda en 16.384 tokens y el numero total de parametros baja un 28,31%.

No se documentan datos sobre el numero de tokens de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en esta variante; el modelo hereda el ajuste instructivo del original de Google. La innovacion tecnica principal es precisamente el metodo de trimming, que permite reducir el coste de embedding y la memoria sin tocar el resto de los pesos. El autor advierte de que el rendimiento debe ser similar al original en catalan, pero puede degradarse en otros idiomas porque se han eliminado tokens poco frecuentes en la lengua objetivo.

## Capacidades

- Generacion de texto conversacional en catalan, con plantilla de chat compatible con `apply_chat_template`.
- Razonamiento y respuesta a instrucciones heredados del ajuste instructivo de Gemma 3 1B.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas especificamente tras el trimming).
- Soporte de conversaciones multi-turno mediante la plantilla de chat del tokenizador.
- Capacidad multilingue muy limitada: el vocabulario podado esta orientado al catalan, por lo que el rendimiento en otros idiomas puede degradarse.
- No se documenta soporte de tool calling, function calling, agentes, vision ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en catalan: el modelo puede gestionar conversaciones multi-turno en catalan con una huella de memoria reducida, adecuado para despliegues en entornos con recursos limitados donde el publico objetivo es catalanoparlante.
- Generacion de contenido editorial en catalan: redaccion de resumenes, descripciones de producto o textos corporativos en catalan, aprovechando el vocabulario especializado que reduce el numero de tokens por palabra y acelera la generacion.
- Chatbots embebidos en aplicaciones web o moviles: con 716M de parametros y un vocabulario de 16.384 tokens, el modelo cabe en GPUs consumer y puede servirse con baja latencia para asistentes conversacionales en catalan.
- Prototipado rapido de aplicaciones NLP en catalan: ideal para experimentar con pipelines de generacion de texto en catalan sin necesidad de infraestructura de gran escala.
- Clasificacion y etiquetado de textos en catalan: uso como base para tareas de generacion condicionada (resumen, extraccion, reescritura) en corpus catalanes.
- Educacion y tutoria en catalan: asistente de apoyo para explicaciones y ejercicios en catalan, desplegable en entornos educativos con hardware modesto.
- Pruebas de concepto de especializacion linguistica: util como referencia para equipos que quieran aplicar la metodologia de trimming a otros idiomas o dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en fp16/bf16 (716M de parametros), y por debajo de 1 GB con cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU con cuantizacion.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 2 GB o mas de VRAM.
- Opciones de despliegue: transformers (documentado por el autor), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), y potencialmente llama.cpp/Ollama tras conversion a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-cat-16384 | 716.770.432 | 16.384 | No disponible | Catalan | Gemma Terms of Use |
| google/gemma-3-1b-it | 999.885.952 | 262.144 | No disponible en la informacion | Multilingue | Gemma Terms of Use |
| Otras variantes trimmed de Gemma 3 1B | No disponible | No disponible | No disponible | Segun variante | Gemma Terms of Use |

El modelo comparado mas directo es su base `google/gemma-3-1b-it`: mismo ajuste instructivo, misma arquitectura, pero con un vocabulario 16 veces mayor y un 28,31% mas de parametros. La variante catalana sacrifica cobertura multilingue a cambio de menor huella de memoria y mayor eficiencia en catalan. No se dispone de datos de benchmarks para comparar el rendimiento real frente al original.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del catalan puede degradarse significativamente, ya que se han eliminado tokens poco frecuentes en la lengua objetivo.
- Riesgo de alucinacion inherente a los modelos de 1B parametros del modelo base; no se han publicado evaluaciones especificas tras el trimming.
- Sesgos conocidos: hereda los sesgos del modelo base Gemma 3 1B; no se documentan analisis de sesgo especificos para esta variante.
- Restricciones de licencia: el uso esta sujeto a los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial. El modelo no esta afiliado ni respaldado por Google.
- La longitud de contexto no se documenta en la informacion proporcionada; conviene verificar la configuracion del modelo base antes de usarlo en produccion con contextos largos.
- No se documenta soporte de tool calling, vision ni modo de razonamiento; no asumir estas capacidades sin validacion.
- El modelo tiene solo 70 descargas y 0 likes en el Hub, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-cat-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report (arXiv): https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
