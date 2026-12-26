# mradermacher/ferdowsi-4b-v1-GGUF

## Resumen

Ferdowsi-4b-v1 es un modelo de lenguaje bilingue (persa/farsi e ingles) de 4.300 millones de parametros desarrollado por ClueyLabs, distribuido en esta ficha como cuantizaciones GGUF estaticas por mradermacher. Segun los metadatos del repositorio, se construye sobre la arquitectura Qwen3.5 y esta orientado a tareas conversacionales, tool calling y razonamiento con etiquetas think, lo que lo sitúa como un modelo pequeno de proposito general para entornos de investigacion y despliegue local.

El modelo base es ClueyLabs/ferdowsi-4b-v1, con licencia Apache 2.0, y esta etiquetado como research-preview. Su relevancia actual radica en cubrir el nicho de modelos abiertos con buen soporte de persa, un idioma con menos oferta de modelos de calidad que el ingles, manteniendo un tamano de ~4B parametros que permite inferencia en GPU de consumo.

Esta ficha documenta el empaquetado GGUF (41,3 GB de repo, con 13 variantes de cuantizacion de entre 2,1 GB y 8,8 GB), pensado para su uso con llama.cpp, Ollama y frameworks compatibles con GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inferida de Qwen3.5 (transformer denso) |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, y variantes mmproj (Q8_0, f16) |
| Idiomas soportados | Persa (fa), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion del base en safetensors) |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no detalla la arquitectura mas alla de la etiqueta qwen3.5 y la referencia al modelo base ClueyLabs/ferdowsi-4b-v1. Los metadatos indican un backbone transformer denso de 4.326.350.848 parametros, con libreria de origen transformers y formato safetensors antes de la cuantizacion. No se dispone de informacion sobre tamano del dataset, numero de tokens de entrenamiento, composicion de datos ni fases de RLHF/DPO.

La cuantizacion la realiza mradermacher mediante su pipeline estandar (quantize_version 2, convert_type hf, con `output_tensor_quantised`), generando cuantizaciones estaticas para uso en llama.cpp. Se ofrecen tambien cuantizaciones ponderadas/imatrix en el repositorio mradermacher/ferdowsi-4b-v1-i1-GGUF. La presencia de ficheros mmproj sugiere la posible existencia de un componente multimodal en el modelo base, aunque no se detalla en la model card.

## Capacidades

- Generacion de texto conversacional en persa e ingles.
- Razonamiento con modo think (etiquetado en el repositorio como "thinking").
- Tool calling / function calling, explicitamente etiquetado.
- Uso como modelo base para agentes y razonamiento multi-paso.
- Capacidades multilingues limitadas al par fa/en.
- Compatible con endpoints y librerias del ecosistema HF (transformers, vllm, GGUF).

## Casos de uso

- Atencion al cliente en persa: el modelo puede gestionar conversaciones multi-turno en persa con capacidad de tool calling para consultar sistemas internos, aprovechando su tamano reducido para despliegue local o en GPUs economicas.
- Generacion de codigo con razonamiento: el etiquetado "thinking" permite usarlo para tareas de programacion medianas donde se requiere trazar el razonamiento antes de responder, integrable en pipelines de CI/CD.
- Asistentes para comunidades iranies: chatbots y herramientas de soporte en persa para sitios que operan en farsi, con licencia Apache 2.0 que permite uso comercial.
- Investigacion en NLP bilingue fa/en: evaluacion y fine-tuning de modelos abiertos que cubren persa con un tamano manejable para experimentos academicos.
- Despliegue en dispositivos edge: las variantes Q4_K_S (2,7 GB) y Q3_K_M (2,5 GB) permiten inferencia en portatiles con CPU y GPUs de gama media-baja.
- Agentes con function calling en produccion: el soporte explicitado de tool calling permite integrarlo en flujos con herramientas externas, con contexto conversacional segun la ventana (no disponible).
- Analisis de documentos y resumen bilingue: generacion de resumenes y extraccion de informacion en persa e ingles usando la variante Q8_0 o f16 para calidad maxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~2,1 GB, Q4_K_M ~2,9 GB, Q6_K ~3,7 GB, Q8_0 ~4,7 GB, f16 ~8,8 GB (mas overhead de contexto).
- GPU recomendadas: NVIDIA RTX 4090/3090 para cuantizaciones altas; A100/H100 sobredimensionadas para 4B, utiles si se requiere baja latencia con batching alto.
- Cabe en GPUs de consumo: si; en RTX 3060 12 GB, RTX 4070 12 GB o incluso RTX 4060 8 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, frameworks compatibles con GGUF; el base en safetensors admite vLLM y transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|
| ferdowsi-4b-v1 (este) | ~4,3B | No disponible | Apache 2.0 | Si |
| Qwen3.5-4B (base arquitectural) | ~4B | No disponible | No disponible | No disponible |
| Modelos persas alternativos (no especificados) | - | - | - | No disponible |

No se dispone de informacion suficiente para comparar benchmarks o rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Modelo etiquetado como research-preview: no destinado a produccion sin validacion previa.
- Sesgos: no documentados; se recomienda evaluar sesgos en persa y en contextos sociopoliticos iranies.
- Riesgo de alucinacion inherente a modelos de ~4B; su uso en contextos factuales requiere RAG o verificacion externa.
- Cobertura de idiomas limitada a persa e ingles: no esperar buen rendimiento en arabe, kurdo u otras lenguas regionales.
- Ventana de contexto no documentada: no asumir ventanas largas sin verificar en el modelo base.
- Componente mmproj presente pero sin documentar en la model card: no asumir capacidades multimodales sin confirmacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener terminos adicionales no incluidos en esta ficha.
- Las cuantizaciones bajas (Q2_K, Q3_K_M) degradan calidad; usar Q4_K_M o superiores para tareas sensibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ferdowsi-4b-v1-GGUF
- Modelo base: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1
- Cuantizaciones ponderadas/i-matriz: https://huggingface.co/mradermacher/ferdowsi-4b-v1-i1-GGUF
- Pagina de resumen del modelo GGUF: https://hf.tst.eu/model#ferdowsi-4b-v1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
