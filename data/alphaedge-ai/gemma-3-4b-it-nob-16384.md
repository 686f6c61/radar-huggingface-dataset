# alphaedge-ai/gemma-3-4b-it-nob-16384

## Resumen

`alphaedge-ai/gemma-3-4b-it-nob-16384` es una variante "trimmed" (podada en vocabulario) de `google/gemma-3-4b-it`, publicada por el usuario `alphaedge-ai`. El modelo conserva la arquitectura y los pesos de Gemma 3 4B instruct, pero reduce el vocabulario del tokenizador de 262.144 a 16.384 tokens, seleccionados mediante mineria sobre 200.000 textos en noruego bokmal del dataset `lbourdois/fineweb-2-trimming` (metodo de trimming descrito en el blog de Hugging Face).

El resultado es un modelo un 14,63% mas pequeno en numero de parametros (3.670.770.032 frente a 4.300.079.472) y con una huella de memoria notablemente menor, pensado para despliegues en noruego bokmal. La contrapartida es que los tokens eliminados del vocabulario degradan el rendimiento en otros idiomas, por lo que no es un modelo multilingue de proposito general.

Es relevante para desarrolladores que necesiten un modelo conversacional compacto y especializado en bokmal, con licencia Gemma y compatibilidad con el ecosistema `transformers` y text-generation-inference. La ficha se basa en la informacion publicada en el Hub; no hay resultados de benchmarks propios del modelo podado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), derivado de google/gemma-3-4b-it |
| Parametros totales | 3.670.770.032 (frente a 4.300.079.472 del original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo ocupa 7,3 GB) |
| Idiomas soportados | Noruego bokmal (nb) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (reduccion del 93,75% respecto a 262.144) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es un derivado de `google/gemma-3-4b-it` al que se le aplica la tecnica de trimming, que consiste en reducir el vocabulario del tokenizador y recortar las filas correspondientes de la matriz de embeddings y de la cabeza de salida (lm_head). La seleccion de los 16.384 tokens supervivientes se realizo minando 200.000 textos en noruego bokmal del dataset `lbourdois/fineweb-2-trimming`.

Al conservar el resto de pesos del modelo base, la arquitectura interna (bloques transformer, atencion, capas) es la de Gemma 3 4B instruct. No se documenta en la informacion disponible ningun proceso adicional de fine-tuning, RLHF o DPO tras el trimming; el modelo hereda el entrenamiento instruct del original. La innovacion tecnica destacable es precisamente la reduccion de vocabulario, que disminuye el numero de parametros y el consumo de memoria sin cambiar la profundidad de la red.

## Capacidades

- Generacion de texto conversacional en noruego bokmal, con plantilla de chat (`apply_chat_template`).
- Razonamiento y generacion de codigo heredados del modelo base Gemma 3 4B instruct, aunque degradados fuera del bokmal por la perdida de tokens.
- Capacidad de vision heredada de la arquitectura Gemma 3 (el tag del Hub incluye `image-text-to-text`), si bien la model card no la documenta de forma explicita para esta variante.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: limitadas al bokmal; el propio autor advierte que el rendimiento en otros idiomas puede ser deficiente.
- Modo thinking: no documentado en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en noruego bokmal: el modelo puede gestionar conversaciones multi-turno en bokmal con una huella de memoria reducida, adecuado para despliegues en servidores modestos o en el borde.
- Generacion de contenido editorial en bokmal: redaccion de resumenes, articulos y respuestas a partir de prompts en noruego, aprovechando el vocabulario especializado.
- Clasificacion y etiquetado de textos en bokmal: tareas de extraccion de informacion y categorizacion donde el vocabulario reducido cubre la mayoria de tokens frecuentes del idioma.
- Asistentes internos para empresas noruegas: integracion en aplicaciones corporativas con requisitos de residencia de datos en la UE (el tag `region:eu` sugiere ese enfoque).
- Prototipado rapido en entornos con VRAM limitada: al ser un 14,63% mas pequeno que el original, permite iterar en GPUs de consumo.
- Investigacion sobre trimming de vocabulario: sirve como referencia reproducible para estudiar el impacto de la reduccion de vocabulario en modelos multilingues.
- Despliegue con text-generation-inference: el tag `endpoints_compatible` facilita su uso en infraestructura de inferencia gestionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de tamano (vocabulario y parametros) y afirma que el modelo "deberia rendir de forma similar al original" en bokmal, sin cifras que lo respalden.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 7,3 GB en safetensors (probablemente en bf16/fp16); en bf16 se necesitarian aproximadamente 8-9 GB de VRAM contando overhead de activaciones y KV cache. En cuantizacion de 8 bits, en torno a 4-5 GB; en 4 bits, alrededor de 2,5-3,5 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o A10G para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 (con margen ajustado) y en tarjetas de 6-8 GB si se cuantiza a 4 bits.
- Opciones de despliegue: `transformers` (documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se documenta soporte de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-nob-16384 | 3,67 B | No disponible | nb | Gemma Terms of Use | Hugging Face (40 descargas) |
| google/gemma-3-4b-it | 4,30 B | No disponible | Multilingue | Gemma Terms of Use | Hugging Face |
| Otros modelos podados de Gemma 3 (variantes trimming) | Variable | No disponible | Segun idioma | Gemma Terms of Use | Hugging Face |

La comparativa se limita al modelo base y a otras variantes de trimming del mismo autor o del ecosistema `lbourdois/fineweb-2-trimming`, ya que no se dispone de datos de rendimiento para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El vocabulario reducido a 16.384 tokens elimina tokens poco frecuentes en bokmal; el rendimiento en otros idiomas, incluido el espanol, puede degradarse de forma significativa.
- Riesgo de alucinacion heredado de Gemma 3 4B instruct; no hay evaluaciones especificas para esta variante.
- Sesgos conocidos del modelo base Gemma 3; no se documenta ningun analisis de sesgo adicional tras el trimming.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; es necesario revisar las condiciones de uso comercial y las obligaciones de atribucion.
- El modelo no esta afiliado ni respaldado por Google, segun indica el autor.
- El modelo tiene muy poca traccion (40 descargas, 0 likes) y no se han publicado benchmarks ni evaluaciones independientes; conviene validarlo antes de usarlo en produccion.
- La longitud de contexto no esta documentada en la informacion disponible; no asumir la del modelo base sin verificarla.
- El tag `image-text-to-text` sugiere capacidad de vision, pero la model card no la documenta ni la valida para esta variante podada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-nob-16384
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
