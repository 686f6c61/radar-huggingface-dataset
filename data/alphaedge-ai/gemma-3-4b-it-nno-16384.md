# alphaedge-ai/gemma-3-4b-it-nno-16384

## Resumen

`alphaedge-ai/gemma-3-4b-it-nno-16384` es una version podada (*trimmed*) del modelo multimodal `google/gemma-3-4b-it`, publicada por el usuario `alphaedge-ai` y optimizada para noruego nynorsk (`nn`) mediante reduccion del vocabulario. El proceso de *trimming* recorta el vocabulario original de 262.144 tokens a 16.384, lo que reduce el numero de parametros totales de 4.300.079.472 a 3.670.770.032 (un 14,63 % menos) y el tamano del repositorio a 7,3 GB. El modelo conserva la arquitectura y el resto de pesos del Gemma 3 4B instruct original; solo cambian las matrices de embeddings y la cabeza de salida.

La relevancia practica esta en el ahorro de memoria y en la especializacion linguistica: al eliminar los tokens poco frecuentes en nynorsk, el modelo reduce su huella sin tocar el resto de la red. El precio es una perdida importante de cobertura linguistica fuera del nynorsk, ya que los tokens eliminados no pueden generarse ni interpretarse. El modelo se publica con licencia Gemma y con la etiqueta `region:eu`, y esta pensado para despliegues en infraestructura europea o para entornos con restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 3 4B (image-text-to-text) |
| Parametros totales | 3.670.770.032 (frente a 4.300.079.472 del original) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no publica variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Noruego nynorsk (`nn`); cobertura degradada en el resto de idiomas |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 4B instruct: un transformer multimodal capaz de procesar texto e imagenes, con el mismo esquema de atencion y las mismas capas que el modelo base de Google. No se ha reentrenado ni afinado: la unica modificacion es la reduccion del vocabulario a 16.384 tokens, aplicada con la tecnica de *trimming* descrita en el blog de Hugging Face "Introduction to Trimming". El vocabulario reducido se selecciono minando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` en nynorsk para identificar los tokens mas frecuentes en ese idioma.

El resultado es un modelo con 629.309.440 parametros menos que el original (mayoritariamente en las matrices de embedding y en la proyeccion de salida), manteniendo intactas las capas internas del transformer. Al no haber reentrenamiento, no hay datos sobre nuevos pasos de RLHF, DPO ni composicion de dataset de preentrenamiento: todo el conocimiento proviene del Gemma 3 4B original. La innovacion tecnica destacable es precisamente el metodo de trimming, que permite especializar un modelo multilingue a un idioma concreto sin reentrenar, a costa de sacrificar cobertura en otros idiomas.

## Capacidades

- Generacion de texto conversacional en noruego nynorsk, con plantilla de chat compatible con `apply_chat_template`.
- Razonamiento y respuesta a instrucciones heredados del Gemma 3 4B instruct original.
- Procesamiento de imagenes y texto (`image-text-to-text`), ya que conserva la torre visual del modelo base.
- Generacion de codigo y matematicas, aunque con cobertura reducida fuera del nynorsk por el recorte de vocabulario.
- Soporte de tool calling y function calling heredado del modelo base (no documentado explicitamente en la model card).
- Capacidades de agente y razonamiento multi-paso, limitadas por la longitud de contexto no documentada.
- Capacidades multilingues muy restringidas: solo el nynorsk esta garantizado; otros idiomas pueden fallar por tokens ausentes.
- Modo de pensamiento (*thinking mode*) no documentado en la informacion disponible.

## Casos de uso

- Generacion de texto en nynorsk para medios locales o administracion publica noruega: el modelo puede redactar articulos, comunicados o resumenes en nynorsk con una huella de memoria un 14,63 % menor que el Gemma 3 4B original, lo que facilita su despliegue en servidores modestos.
- Asistentes conversacionales en nynorsk: al conservar la plantilla de chat y el formato instruct, puede integrarse en chatbots de atencion ciudadana o educacion en nynorsk sin necesidad de reentrenar.
- Procesamiento de documentos con imagenes en nynorsk: la torre visual heredada permite extraer texto de formularios o capturas y responder en nynorsk, util en digitalizacion de archivos administrativos noruegos.
- Despliegue en entornos con memoria limitada: con 3.670.770.032 parametros y 7,3 GB de repo, cabe en GPUs de 16-24 GB en precision completa o en GPUs de 8-12 GB con cuantizacion (aunque el autor no publica variantes GGUF), lo que lo hace apto para edge o servidores europeos con restricciones.
- Investigacion sobre trimming y especializacion linguistica: sirve como caso de estudio reproducible para evaluar el impacto del recorte de vocabulario en el rendimiento por idioma, con el dataset `lbourdois/fineweb-2-trimming` como referencia.
- Generacion de codigo y documentacion tecnica en nynorsk: para equipos de desarrollo noruegos que documentan en nynorsk, el modelo puede generar comentarios, docstrings y explicaciones tecnicas con menor coste de memoria que el original.
- Traduccion y resumen dentro del dominio nynorsk: util para resumir textos largos en nynorsk o normalizar contenido, siempre que el contexto lo permita (longitud no documentada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario, parametros y reduccion porcentual) y no incluye evaluaciones de MMLU, HumanEval, GSM8K ni comparativas numericas con el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,3 GB en fp16 (3.670.770.032 parametros x 2 bytes), mas overhead de activaciones y cache KV; en torno a 4 GB en cuantizacion de 8 bits y 2-3 GB en 4 bits (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para fp16 sin problemas; RTX 3090/4080 con cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090, 4080, 3090 y potencialmente en GPUs de 8-12 GB con cuantizacion (aunque no hay GGUF oficial publicado).
- Opciones de despliegue: `transformers` (documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama solo si se generan conversiones GGUF propias, ya que el autor no las publica.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-4b-it-nno-16384` | 3.670.770.032 | no disponible | nynorsk (`nn`) | Gemma Terms of Use | Hugging Face, 40 descargas |
| `google/gemma-3-4b-it` | 4.300.079.472 | no disponible | multilingue (140+ idiomas segun Gemma 3) | Gemma Terms of Use | Hugging Face, modelo oficial |
| Gemma 3 1B / 12B / 27B | 1B / 12B / 27B | no disponible | multilingue | Gemma Terms of Use | Hugging Face, modelo oficial |

La comparativa directa mas relevante es con el Gemma 3 4B original: el modelo podado reduce un 14,63 % los parametros y un 93,75 % el vocabulario, a cambio de perder cobertura multilingue. Frente a las variantes 1B y 12B/27B de la misma familia, el 4B podado se situa en un punto intermedio de tamano pero con especializacion estricta en nynorsk. No se dispone de datos de rendimiento comparado en benchmarks.

## Limitaciones y advertencias

- El recorte de vocabulario a 16.384 tokens elimina la mayor parte de tokens de otros idiomas: el modelo puede fallar, producir texto incoherente o no poder tokenizar correctamente entradas en castellano, ingles u otros idiomas.
- Al no haber reentrenamiento, el modelo hereda los sesgos y el riesgo de alucinacion del Gemma 3 4B original, sin mitigacion adicional.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse la del Gemma 3 original sin verificar.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y requiere aceptar los terminos; el modelo no esta afiliado ni respaldado por Google.
- No se publican variantes cuantizadas (GGUF, AWQ, GPTQ), lo que obliga a generar conversiones propias para despliegues en GPU de consumo.
- El modelo tiene solo 40 descargas y 0 likes, sin validacion comunitaria ni evaluaciones independientes; su calidad en produccion no esta contrastada.
- El tag de idioma `nn` y la etiqueta `region:eu` sugieren un enfoque europeo, pero no hay garantia de cumplimiento normativo especifico (por ejemplo, AI Act) documentada por el autor.
- La model card advierte explicitamente de que el rendimiento en otros idiomas puede degradarse; no se recomienda su uso fuera del nynorsk sin evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-nno-16384
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report (arXiv:2503.19786): https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
