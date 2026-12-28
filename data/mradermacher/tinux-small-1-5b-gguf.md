# mradermacher/tinux-small-1.5b-GGUF

## Resumen

Este repositorio contiene las cuantizaciones estáticas en formato GGUF de tinux-small-1.5b, un modelo de lenguaje conversacional de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) publicado por tinuxcorporationofficial. Las cuantizaciones han sido generadas por mradermacher, un autor habitual en el ecosistema de cuantización GGUF, el 25 de diciembre de 2026, apenas minutos después de la publicación del modelo base original.

El repositorio está pensado para facilitar el despliegue del modelo base en entornos con recursos limitados: ofrece desde versiones de 0,8 GB (Q2_K) hasta una versión f16 de 3,2 GB, pasando por las recomendadas Q4_K_S y Q4_K_M de 1,0 y 1,1 GB respectivamente. Con ese tamaño, el modelo cabe en GPUs de consumo muy modestas e incluso en CPU, lo que lo hace adecuado para inferencia local y prototipado rápido.

La relevancia de este repositorio radica en que permite utilizar el modelo base sin necesidad de herramientas de conversión propias, aunque la información pública sobre el modelo original (arquitectura, licencia, contexto, benchmarks) es muy escasa en los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.543.714.304 (aprox. 1,5B) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (según la model card); otros no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas), modelo base en transformers |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo original (transformer, MoE, híbrido, etc.), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card del repositorio de cuantizaciones solo indica que se trata de "static quants" del modelo tinuxcorporationofficial/tinux-small-1.5b, es decir, cuantizaciones estáticas generadas con la versión 2 del pipeline de cuantización de mradermacher (marcado como `quantize_version: 2` y `output_tensor_quantised: 1`).

Según los comentarios de la model card, las cuantizaciones ponderadas o con imatrix (weighted/imatrix quants) no estaban disponibles en el momento de la publicación y no hay planes confirmados de generarlas. Tampoco se incluyen cuantizaciones IQ de mayor tamaño salvo IQ4_XS. Se recomienda consultar la model card del modelo base para obtener detalles de arquitectura y entrenamiento.

## Capacidades

- Generación de texto en inglés, orientada a uso conversacional (la model card etiqueta el modelo base como `conversational`).
- Compatible con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Capacidades de razonamiento, código, matemáticas, visión, tool calling o agentes: no disponibles en la información proporcionada.
- Capacidades multilingües: solo inglés documentado; no hay datos de otros idiomas.
- Modos especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Inferencia local en equipos con poca VRAM: gracias a las cuantizaciones Q4_K_S (1,0 GB) y Q4_K_M (1,1 GB), el modelo puede ejecutarse en GPUs integradas o tarjetas de gama media-baja con 4-8 GB de VRAM, así como en CPU con llama.cpp u Ollama.
- Prototipado rápido de chatbots conversacionales: el modelo está etiquetado como conversacional y en inglés, por lo que sirve para iterar sobre prompts y flujos de conversación antes de pasar a un modelo mayor.
- Despliegue en entornos con memoria muy restringida: la versión Q2_K (0,8 GB) permite ejecutar el modelo en dispositivos con menos de 1 GB de memoria libre, útil para tests de integración o demos en contenedores pequeños.
- Evaluación comparativa de calidad de cuantización: el repositorio ofrece doce variantes de cuantización, lo que permite medir el compromiso entre tamaño y calidad (por ejemplo, comparar Q2_K frente a Q8_0) antes de fijar una versión para producción.
- Integración en pipelines de transformers y servidores compatibles con GGUF: el repositorio declara compatibilidad con endpoints, por lo que puede servirse mediante herramientas que consumen GGUF (llama.cpp, Ollama, entre otras) para pruebas de carga.
- Aplicaciones de texto corto en inglés: generación de respuestas, resúmenes breves o clasificación de texto conversacional en inglés donde el coste computacional es crítico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ≈ 0,8 GB de pesos; Q4_K_S ≈ 1,0 GB; Q4_K_M ≈ 1,1 GB; Q8_0 ≈ 1,7 GB; f16 ≈ 3,2 GB. A ello hay que sumar la memoria del contexto KV y el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar las cuantizaciones Q4 y superiores; el modelo cabe holgadamente en RTX 4090, RTX 3090, RTX 3060 o incluso iGPU recientes. En A100 o H100 el modelo está ampliamente sobredimensionado.
- Cabe en consumer GPU: sí, en prácticamente todas las GPU de consumo actuales, y también en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier servidor compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay datos de rendimiento ni de licencia del modelo original que permitan una comparativa rigurosa. A continuación se indica únicamente la equivalencia de tamaño, que es la única dimensión contrastable con los datos disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| tinux-small-1.5b (este repo, GGUF) | ~1,5B | no disponible | no disponible | GGUF | Hugging Face |
| Alternativas ~1,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia del modelo no está disponible: no se puede confirmar si se permite uso comercial. Es imprescindible consultar la licencia del modelo base antes de desplegarlo en producción.
- Solo se documenta inglés como idioma; el rendimiento en castellano u otros idiomas no está verificado.
- No hay información sobre sesgos, riesgo de alucinación ni evaluación de seguridad del modelo.
- El modelo base tiene apenas 1,5B de parámetros, por lo que es esperable una capacidad limitada de razonamiento y conocimiento del mundo frente a modelos de mayor tamaño (no confirmado con benchmarks).
- Las cuantizaciones Q2_K y Q3_K_M están marcadas por el autor como de menor calidad; para producción se recomienda Q4_K_S, Q4_K_M o superiores.
- El repositorio ocupa 14,2 GB en total porque agrupa todas las variantes; descargar solo el archivo GGUF deseado.
- Las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/tinux-small-1.5b-GGUF
- Modelo base: https://huggingface.co/tinuxcorporationofficial/tinux-small-1.5b
- Página de descargas del cuantizador: https://hf.tst.eu/model#tinux-small-1.5b-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Sitio de nethype GmbH: https://www.nethype.de/
