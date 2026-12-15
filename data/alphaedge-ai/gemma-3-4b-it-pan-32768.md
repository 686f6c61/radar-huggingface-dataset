# alphaedge-ai/gemma-3-4b-it-pan-32768

## Resumen

`alphaedge-ai/gemma-3-4b-it-pan-32768` es una variante podada (trimming) del modelo multimodal `google/gemma-3-4b-it` de Google, publicada por el usuario `alphaedge-ai`. La modificacion consiste en reducir el vocabulario del tokenizador de 262.144 a 32.768 tokens, conservando unicamente los tokens relevantes para el panyabi (codigo de idioma `pa`), lo que reduce el numero de parametros totales un 13,66% (de 4.300.079.472 a 3.712.713.072) y el tamano del repositorio a 7,4 GB.

El modelo mantiene la arquitectura y el pipeline original de Gemma 3 (transformer multimodal con entrada image-text-to-text), pero con una huella de memoria menor, lo que facilita su despliegue en entornos con recursos limitados. Es relevante para desarrolladores que necesiten un modelo conversacional competente en panyabi con menor coste de VRAM, aceptando la contrapartida de una degradacion significativa en el resto de idiomas.

El proceso de seleccion de tokens se realizo sobre 26.653 textos del conjunto `lbourdois/fineweb-2-trimming`, siguiendo el metodo de trimming documentado en el blog de Hugging Face. La ficha se limita a los datos publicados por el autor; no hay resultados de benchmarks ni detalles adicionales de entrenamiento disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base: google/gemma-3-4b-it) |
| Parametros totales | 3.712.713.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el sufijo del nombre, 32768, corresponde al tamano del vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no publica variantes cuantizadas) |
| Idiomas soportados | panyabi (`pa`); el autor advierte de que el rendimiento en otros idiomas puede degradarse |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-4b-it`, un transformer multimodal capaz de procesar texto e imagenes (etiqueta `image-text-to-text`), con 4.300.079.472 parametros en su version original. La intervencion de `alphaedge-ai` no reentrena los pesos: aplica una poda del vocabulario del tokenizador, eliminando los tokens poco frecuentes en panyabi y reindexando las filas correspondientes de la matriz de embeddings y de la capa de salida. El resultado son 32.768 tokens de vocabulario frente a los 262.144 originales, una reduccion del 87,50%.

La seleccion de tokens se baso en el analisis de 26.653 textos del dataset `lbourdois/fineweb-2-trimming`, siguiendo la metodologia descrita en el blog "Introduction to Trimming" de Hugging Face. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset de preentrenamiento, ni si hubo etapas de RLHF o DPO; esos datos corresponden a la model card de Gemma 3 y no se reproducen aqui. Tampoco se documentan innovaciones tecnicas adicionales introducidas por el autor mas alla del propio trimming.

## Capacidades

- Generacion de texto conversacional en panyabi, con plantilla de chat aplicable mediante `apply_chat_template`.
- Procesamiento multimodal de imagen y texto, heredado de la base Gemma 3 4B IT (etiqueta `image-text-to-text`).
- Razonamiento y generacion de codigo en la medida en que la base Gemma 3 4B IT lo soporta, aunque el vocabulario reducido puede afectar a tokens de programacion poco frecuentes en panyabi.
- Capacidad multilingue muy restringida: el autor advierte explicitamente de que los tokens no comunes en el idioma seleccionado fueron eliminados, por lo que el rendimiento en otros idiomas puede degradarse.
- Compatibilidad con `text-generation-inference` y `endpoints_compatible`, segun las etiquetas del repositorio.
- No se documentan capacidades de tool calling, agentes, modo de razonamiento extendido ni audio en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en panyabi: el modelo puede gestionar conversaciones multi-turno en panyabi con una huella de memoria reducida, adecuado para despliegues en infraestructura modesta donde el idioma principal de los usuarios sea el panyabi.
- Traduccion y redaccion asistida en panyabi: generacion de respuestas, resumenes y borradores en panyabi con un modelo de 3.700 millones de parametros que cabe en GPU de consumo tras cuantizacion.
- Procesamiento de documentos con imagenes en panyabi: al conservar la naturaleza image-text-to-text de Gemma 3, puede extraer texto o describir imagenes en contextos donde el contenido este en panyabi.
- Despliegue en el borde o en servidores con VRAM limitada: la reduccion del 13,66% en parametros y del 87,50% en vocabulario disminuye el coste de la capa de embeddings y de la cabeza de salida, util en entornos con presupuesto de memoria ajustado.
- Prototipado rapido de asistentes conversacionales en panyabi: integracion sencilla via `transformers` con `device_map="auto"`, adecuada para pruebas de concepto y validacion de flujos conversacionales.
- Investigacion sobre trimming de vocabularios: el modelo sirve como caso de estudio reproducible del metodo de trimming aplicado a un modelo multimodal, con dataset y blog de referencia publicados.
- Fine-tuning ligero en panyabi: al tener un vocabulario mas pequeno, el coste de ajuste de la capa de embeddings y de la cabeza de salida es menor, lo que facilita adaptaciones especificas en panyabi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones equivalentes para esta variante podada, ni comparaciones numericas con el modelo base mas alla de las cifras de vocabulario y parametros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo de 3.712.713.072 parametros en `float16` requiere aproximadamente 7,4 GB solo para pesos, mas overhead de activaciones y cache KV; en `bfloat16` el requisito es similar.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria en GPU de consumo de gama alta con 16 GB o mas (por ejemplo, RTX 4090) en `float16`, y en GPU con 8-12 GB tras cuantizacion a 8 o 4 bits, aunque el autor no publica variantes cuantizadas.
- Cabe en consumer GPU: si, previsiblemente en GPU con 16 GB o mas en `float16`; en GPU de 8-12 GB requeriria cuantizacion no publicada por el autor.
- Opciones de despliegue: `transformers` (libreria declarada en el repositorio), `text-generation-inference` (etiqueta `text-generation-inference`) y endpoints compatibles (etiqueta `endpoints_compatible`). No se documentan despliegues con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-pan-32768 | 3.712.713.072 | no disponible | panyabi (`pa`) | Gemma Terms of Use | Hugging Face, 154 descargas |
| google/gemma-3-4b-it | 4.300.079.472 | no disponible | multilingue (segun model card de Google) | Gemma Terms of Use | Hugging Face |
| Otros modelos podados con trimming | no disponible | no disponible | segun idioma objetivo | segun modelo base | Hugging Face |

La comparativa se limita al modelo base y a la categoria generica de modelos podados mediante trimming, ya que no se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada. Frente al base, esta variante reduce parametros un 13,66% y vocabulario un 87,50%, a cambio de restringir el soporte idiomatico al panyabi.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del panyabi: el autor advierte de que los tokens no comunes en el idioma seleccionado se eliminaron del vocabulario, por lo que el modelo puede fallar o producir salidas de baja calidad en otros idiomas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base `google/gemma-3-4b-it`, no documentados aqui.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es una caracteristica general de los modelos de lenguaje de este tamano.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion proporcionada; el sufijo `32768` del nombre corresponde al tamano del vocabulario, no a la ventana de contexto.
- Restricciones de licencia: uso gobernado por los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google. Es necesario revisar los terminos antes de uso comercial.
- Caveat para produccion: el modelo es una derivacion no oficial de Google, con solo 154 descargas y 0 likes en el momento de la consulta; no hay benchmarks publicados que validen su calidad frente al base, por lo que se recomienda evaluacion propia antes de desplegarlo.
- El proceso de trimming puede introducir artefactos en la tokenizacion de textos que mezclen panyabi con otros idiomas o con codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-pan-32768
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3 (arXiv:2503.19786): https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Imagen de estadisticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/gemma-3-4b-it-32768.png
