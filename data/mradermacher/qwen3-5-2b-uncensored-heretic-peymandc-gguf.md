# mradermacher/Qwen3.5-2B-Uncensored-Heretic-Peymandc-GGUF

## Resumen

Qwen3.5-2B-Uncensored-Heretic-Peymandc-GGUF es la distribucion en formato GGUF, realizada por mradermacher, del modelo Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc. Se trata de una variante "abliterated" o "decensored" del modelo Qwen3.5 de 2B parametros (1.881.825.088 parametros reales segun safetensors), en la que se han eliminado total o parcialmente los mecanismos de rechazo y alineacion de seguridad del modelo original. El autor del modelo base es Peymandc, y esta version GGUF esta pensada para ejecucion local con llama.cpp y derivados.

El modelo se presenta como vision-language-model en las etiquetas del repositorio, e incluye ficheros mmproj (multi-modal supplement) en cuantizaciones Q8_0 y f16, lo que sugiere soporte de entrada de imagenes. La arquitectura subyacente es la de Qwen3.5, de tipo transformer, aunque no se detalla en la informacion disponible ni el contexto maximo ni la composicion del entrenamiento.

La relevancia de esta ficha es practica: ofrece un paquete de cuantizaciones estaticas (de Q2_K a f16, mas IQ4_XS) listas para descargar y usar en entornos con recursos limitados, con licencia Apache 2.0. Es importante advertir que el caracter "uncensored/abliterated" implica la ausencia de filtros de seguridad, lo que condiciona fuertemente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); no se detalla variante exacta en la informacion disponible |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-2B, un transformer de la familia Qwen3.5 con aproximadamente 1,88 mil millones de parametros. Sobre el se ha aplicado un proceso de "abliteration" o "decensoring" (etiquetas heretic, uncensored, decensored, abliterated) que, en la practica habitual de estas tecnicas, consiste en identificar y neutralizar las direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder a ciertos contenidos. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens utilizados, ni si hubo fases de RLHF o DPO adicionales.

La innovacion tecnica destacable de este repositorio no esta en el modelo en si, sino en el trabajo de cuantizacion de mradermacher: se ofrecen cuantizaciones estaticas (sin imatrix) y se remite a un repositorio separado con cuantizaciones ponderadas/imatrix (Qwen3.5-2B-Uncensored-Heretic-Peymandc-i1-GGUF). La presencia de ficheros mmproj confirma que el modelo base incorpora un componente de vision, aunque no se detalla su arquitectura interna ni el codificador visual empleado.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Capacidades de vision: el repositorio incluye ficheros mmproj (multi-modal supplement) en Q8_0 y f16, lo que permite procesar imagenes junto con texto en llama.cpp.
- Comportamiento "uncensored": el modelo no aplica los filtros de rechazo del modelo original, respondiendo a peticiones que el Qwen3.5 base rechazaria.
- Ejecucion local en CPU y GPU mediante llama.cpp y ecosistema GGUF.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, modo thinking ni capacidades de audio en la informacion proporcionada.
- Capacidades multilingues limitadas segun la model card (solo se declara "en").

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un modelo abliterated frente al original, comparando tasas de rechazo y calidad de respuesta en tareas controladas.
- Experimentacion con modelos de vision locales: gracias a los ficheros mmproj, se puede desplegar un pipeline de descripcion de imagenes o VQA en local con llama.cpp, sin dependencia de APIs externas.
- Prototipado de asistentes conversacionales en ingles: con cuantizaciones Q4_K_M o Q5_K_M (1,4-1,5 GB) se puede montar un chatbot local en un portatil para pruebas de concepto.
- Generacion creativa sin restricciones de contenido: escritura de ficcion, guiones o dialogos que aborden tematicas que los modelos alineados rechazan, siempre en entornos controlados y con revision humana.
- Evaluacion de cuantizaciones: el repositorio ofrece doce variantes de cuantizacion, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad para tareas especificas.
- Despliegue en hardware de bajos recursos: con Q2_K (1,1 GB) o Q3_K_S (1,1 GB) cabe en dispositivos con 2-3 GB de RAM, util para demos en Raspberry Pi o moviles.
- Analisis de sesgos y contenido danino: al carecer de filtros, es util como caso de estudio de los riesgos de distribuir modelos sin alineacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (solo pesos, sin contar KV cache): Q2_K ~1,1 GB; Q3_K_S ~1,1 GB; Q4_K_M ~1,4 GB; Q5_K_M ~1,5 GB; Q6_K ~1,7 GB; Q8_0 ~2,1 GB; f16 ~3,9 GB. Para vision, anadir el mmproj (0,5 GB en Q8_0 o 0,8 GB en f16).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) puede ejecutar las cuantizaciones Q4-Q8 con comodidad. En A100/H100 el modelo es sobredimensionado para su tamano; se usarian solo en escenarios de muchas peticiones concurrentes.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4 GB o mas, e incluso en CPU pura.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, y servidores compatibles con la API de OpenAI via llama-server. vLLM y TGI no soportan GGUF de forma nativa para este modelo sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen fuertemente del hardware y la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored-Heretic-Peymandc-GGUF (este) | ~1,88 B | no disponible | si (mmproj) | Apache 2.0 | GGUF en HF |
| Qwen3.5-2B (base original) | ~1,88 B | no disponible | si | Apache 2.0 | safetensors en HF |
| Gemma 2 2B | ~2,6 B | 8k | no | Gemma license | safetensors/GGUF |
| Llama 3.2 1B | ~1,2 B | 128k | no | Llama license | safetensors/GGUF |

La comparativa se limita a datos de parametros y licencia; no se dispone de resultados de benchmarks del modelo en la informacion proporcionada, por lo que no es posible comparar rendimiento numerico.

## Limitaciones y advertencias

- Ausencia de filtros de seguridad: al ser un modelo abliterated, puede generar contenido danino, ilegal, ofensivo o sexualmente explicito. No es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo elevado de alucinacion: los modelos de 2B parametros tienen menor fiabilidad factual que modelos mayores; las respuestas pueden ser plausibles pero incorrectas.
- Idioma: la model card solo declara ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Contexto: no se especifica la longitud de contexto; no se debe asumir una ventana larga sin verificacion empirica.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume toda la responsabilidad legal y etica sobre el contenido generado sin filtros.
- Calidad de cuantizaciones bajas: Q2_K y Q3_K_S degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- Modelo base de terceros: la trazabilidad del proceso de abliteration no esta documentada en la informacion disponible, lo que dificulta auditar que comportamientos se han modificado.
- No hay datos de benchmarks: no se puede garantizar un nivel de rendimiento concreto en tareas especificas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-2B-Uncensored-Heretic-Peymandc-GGUF
- Modelo base: https://huggingface.co/Peymandc/Qwen3.5-2B-Uncensored-Heretic-Peymandc
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen3.5-2B-Uncensored-Heretic-Peymandc-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.5-2B-Uncensored-Heretic-Peymandc-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
