# alphaedge-ai/gemma-3-4b-it-epo-16384

## Resumen

`alphaedge-ai/gemma-3-4b-it-epo-16384` es una version podada (*trimmed*) de `google/gemma-3-4b-it` optimizada para esperanto mediante la reduccion del vocabulario del tokenizador de 262.144 a 16.384 tokens, lo que elimina un 93,75 % de las entradas del vocabulario y reduce el numero total de parametros un 14,63 % (de 4.300.079.472 a 3.670.770.032). El modelo lo publica el usuario `alphaedge-ai` y deriva de forma directa del checkpoint instruct de Gemma 3 de 4.000 millones de parametros de Google, con relacion `base_model_relation: quantized` en los metadatos del Hub.

La poda se apoya en el metodo *trimming* documentado por Hugging Face y en un conjunto de minado de 200.000 textos procedentes del dataset `lbourdois/fineweb-2-trimming`. El resultado conserva la arquitectura, el contexto y las capacidades del modelo original, pero con una huella de memoria menor, lo que lo hace atractivo para despliegues en esperanto sobre GPU de consumo. Es relevante ahora porque demuestra una via practica de especializacion linguistica de sub-4B sin reentrenamiento completo: se recorta el vocabulario y se preserva el comportamiento del modelo base en el idioma objetivo.

El modelo esta etiquetado como `text-generation`, `image-text-to-text` y `conversational`, con licencia Gemma y `region: eu` en los tags del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Gemma 3 (sin detalle adicional en la informacion disponible) |
| Parametros totales | 3.670.770.032 (modelo original: 4.300.079.472) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Esperanto (`eo`) como idioma objetivo; el resto de idiomas puede degradarse al haberse eliminado tokens de su vocabulario |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria `transformers`, tamano del repo 7,3 GB) |
| Vocabulario | 16.384 tokens (original: 262.144; reduccion del 93,75 %) |
| Modelo base | google/gemma-3-4b-it |

## Arquitectura y entrenamiento

El modelo hereda integramente la arquitectura de `google/gemma-3-4b-it`, un transformer decoder-only de la familia Gemma 3 descrita en el informe tecnico arXiv:2503.19786. La unica modificacion es la reduccion del vocabulario del tokenizador y de las matrices de embedding y de proyeccion de salida asociadas, pasando de 262.144 a 16.384 tokens. Segun la model card, la seleccion de tokens se realizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, de modo que se conservan los tokens mas frecuentes en esperanto y se descartan los que no se usan en ese idioma.

No se documenta reentrenamiento adicional, ajuste fino posterior ni proceso de RLHF/DPO especifico para esta version podada: el autor indica que el modelo podado deberia comportarse de forma similar al original con solo 16.384 tokens y una huella de memoria mucho menor. El metodo de *trimming* esta descrito en el blog de Hugging Face enlazado en la model card. No se proporcionan datos sobre numero de tokens de entrenamiento del modelo base, composicion del dataset original ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en esperanto, con plantilla de chat aplicada mediante `apply_chat_template`.
- Hereda las capacidades del modelo base Gemma 3 4B instruct, aunque la model card no las detalla de forma explicita.
- El tag `image-text-to-text` sugiere soporte multimodal heredado del modelo base, no verificado en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al esperanto; el autor advierte explicitamente de que el rendimiento puede degradarse en otros idiomas al haberse eliminado tokens de sus vocabularios.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada; el tag `image-text-to-text` apunta a vision heredada del base.

## Casos de uso

- Generacion de texto en esperanto para comunidades y publicaciones: el modelo puede redactar articulos, resumenes y respuestas conversacionales en esperanto con una huella de memoria un 14,63 % menor que el modelo original, lo que facilita su despliegue en infraestructura modesta.
- Chatbots y asistentes en esperanto: la plantilla de chat y el pipeline `text-generation` permiten integrar el modelo en aplicaciones conversacionales multi-turno orientadas a la comunidad esperantista.
- Traduccion y normalizacion de contenidos hacia esperanto: al conservar solo los tokens relevantes del idioma, el modelo es adecuado para tareas de reescritura y adaptacion de textos en esperanto.
- Despliegue en GPU de consumo: con 3,67 mil millones de parametros y pesos safetensors, el modelo cabe en GPUs consumer con cuantizacion, lo que permite prototipos locales de procesamiento de lenguaje en esperanto.
- Investigacion sobre trimming de vocabularios: el modelo sirve como caso de estudio reproducible del metodo de poda de vocabulario aplicado a un modelo instruct de 4B, con dataset de minado publico.
- Evaluacion comparativa de especializacion linguistica: util para medir la degradacion o preservacion de capacidades del modelo base tras eliminar el 93,75 % del vocabulario, en experimentos controlados sobre esperanto.
- Servicio de generacion de texto via TGI: el tag `text-generation-inference` y `endpoints_compatible` indican compatibilidad con despliegues gestionados y servidores TGI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.670.770.032 parametros y pesos safetensors de 7,3 GB en el repo, la inferencia en fp16/bf16 requiere aproximadamente 7,3 GB de pesos mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, GPUs con 16 GB o mas de VRAM (por ejemplo, RTX 4090, A100, H100) son compatibles con el modelo en precision completa.
- Cabe en consumer GPU: si, en GPUs consumer con al menos 16 GB de VRAM en fp16; con cuantizacion a 8 o 4 bits cabria en GPUs de 8-12 GB, aunque no se listan variantes cuantizadas en el repo.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag `text-generation-inference`), endpoints compatibles (`endpoints_compatible`); no se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-epo-16384 | 3.670.770.032 | 16.384 | No disponible | Gemma Terms of Use | Hugging Face (39 descargas) |
| google/gemma-3-4b-it | 4.300.079.472 | 262.144 | No disponible en esta ficha | Gemma Terms of Use | Hugging Face |
| Otros modelos podados para esperanto | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa mas relevante es con el modelo base `google/gemma-3-4b-it`: misma arquitectura y licencia, pero el modelo podado reduce parametros un 14,63 % y vocabulario un 93,75 %, a cambio de perder cobertura multilingue fuera del esperanto. No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del esperanto puede degradarse notablemente, ya que se eliminaron tokens de sus vocabularios; el autor lo advierte de forma explicita.
- No se han publicado benchmarks que verifiquen la preservacion de capacidades del modelo base tras la poda.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo instruct de 4B, es esperable un riesgo no despreciable en tareas factuales.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Gemma 3.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- El modelo esta etiquetado con `region: eu` y solo 39 descargas, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- No se documentan variantes cuantizadas oficiales ni soporte verificado en motores de inferencia distintos de `transformers` y TGI.
- La longitud de contexto no se especifica en la informacion disponible, por lo que no debe asumirse la del modelo base sin verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-epo-16384
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
