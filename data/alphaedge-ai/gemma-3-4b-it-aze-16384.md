# alphaedge-ai/gemma-3-4b-it-aze-16384

## Resumen

`alphaedge-ai/gemma-3-4b-it-aze-16384` es una variante podada (trimmed) del modelo multimodal `google/gemma-3-4b-it` de Google, optimizada especificamente para el idioma azerbaiyano. El autor, alphaedge-ai, ha aplicado la tecnica de trimming descrita por Hugging Face para reducir el vocabulario del tokenizador de 262.144 a 16.384 tokens, eliminando los tokens poco frecuentes en azerbaiyano y conservando los relevantes.

El resultado es un modelo un 14,63% mas pequeno en numero de parametros (de 4.300.079.472 a 3.670.770.032) y con una huella de memoria notablemente inferior, manteniendo la arquitectura y el comportamiento del modelo base para el idioma objetivo. La reduccion del vocabulario implica una matriz de embeddings mucho menor, lo que acelera la inferencia y reduce los requisitos de VRAM.

Es relevante para desarrolladores que necesiten desplegar un modelo conversacional de ~3,7B parametros en azerbaiyano con recursos limitados, aunque el modelo pierde capacidades multilingues del original al haber eliminado tokens de otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3), derivado de google/gemma-3-4b-it |
| Parametros totales | 3.670.770.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo "16384" sugiere 16.384 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior posible via llama.cpp/GGUF, no publicada por el autor) |
| Idiomas soportados | azerbaiyano (az) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 (transformer multimodal, segun el tag `image-text-to-text` y el informe tecnico arXiv:2503.19786), pero con el tokenizador y la matriz de embeddings recortados. No se ha realizado un reentrenamiento completo: la model card indica que es una version "trimmed" del modelo base, es decir, se han eliminado filas del embedding y de la capa de salida correspondientes a los tokens descartados, y se ha ajustado el vocabulario.

El proceso de seleccion de tokens se realizo sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, identificando los tokens mas frecuentes en azerbaiyano para conservar los 16.384 mas relevantes. No se mencionan fases de RLHF, DPO ni ajuste fino adicional en la informacion disponible. La innovacion tecnica principal es precisamente el metodo de trimming, que reduce el tamano del modelo sin cambiar la arquitectura interna.

## Capacidades

- Generacion de texto conversacional en azerbaiyano.
- Razonamiento y respuesta a instrucciones heredados del modelo base Gemma 3 4B IT.
- Capacidad multimodal (image-text-to-text) segun los tags del repositorio, aunque no se detalla su rendimiento tras el trimming.
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- Compatible con text-generation-inference y endpoints.
- Capacidades multilingues muy limitadas: al eliminar tokens de otros idiomas, el rendimiento fuera del azerbaiyano se degrada severamente.
- No se documentan capacidades de tool calling, agentes o modo thinking en la informacion disponible.

## Casos de uso

- Atencion al cliente en azerbaiyano: el modelo puede gestionar conversaciones multi-turno mediante la plantilla de chat, con una huella de memoria reducida que permite desplegarlo en infraestructura modesta.
- Generacion de contenido en azerbaiyano: redaccion de textos, resumenes y respuestas en un unico idioma con un modelo de ~3,7B parametros.
- Despliegue en entornos con VRAM limitada: al ser un 14,63% mas pequeno que el original, cabe en GPUs consumer con cuantizacion adecuada.
- Prototipado rapido de asistentes conversacionales en azerbaiyano usando transformers y `device_map="auto"`.
- Traduccion o adaptacion de contenido dentro del ecosistema azerbaiyano, aprovechando el vocabulario especializado.
- Integracion en pipelines de text-generation-inference o endpoints compatibles para servir la API de generacion.
- Experimentacion academica con tecnicas de trimming de vocabulario y evaluacion de su impacto en modelos multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7-8 GB (3,67B parametros x 2 bytes + overhead).
- VRAM estimada con cuantizacion 4-bit: en torno a 2-3 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100, H100 para produccion; RTX 4090, RTX 3090 y GPUs con >=8 GB para fp16.
- Cabe en GPUs consumer: si, en RTX 3060 12GB, RTX 4070, RTX 4090 en fp16; en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (safetensors), text-generation-inference, endpoints compatibles; no se publican versiones GGUF/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-aze-16384 | 3,67B | no disponible | az | Gemma Terms | Hugging Face |
| google/gemma-3-4b-it | 4,30B | no disponible | multilingue | Gemma Terms | Hugging Face |
| Gemma 3 4B trimmed (otro idioma) | ~3,7B | no disponible | idioma objetivo | Gemma Terms | Hugging Face |

La ventaja del modelo frente al original es su menor tamano y especializacion en azerbaiyano; la desventaja es la perdida de capacidades multilingues y la ausencia de benchmarks publicados.

## Limitaciones y advertencias

- Rendimiento degradado fuera del azerbaiyano: los tokens de otros idiomas fueron eliminados del vocabulario.
- No se han publicado benchmarks que confirmen el rendimiento tras el trimming.
- Riesgo de alucinacion inherente al modelo base Gemma 3 4B, no evaluado tras la poda.
- Restricciones de licencia: uso comercial sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- La longitud de contexto real no se documenta de forma explicita en la model card.
- El modelo tiene muy pocas descargas (38) y 0 likes, lo que reduce la validacion comunitaria.
- No se ofrecen versiones cuantizadas (GGUF, AWQ, GPTQ) por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-aze-16384
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso Gemma: https://ai.google.dev/gemma/terms
