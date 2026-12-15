# mradermacher/Liberation-Qwen3.5-9B-i1-GGUF

## Resumen

Liberation-Qwen3.5-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo TeskesLab/Liberation-Qwen3.5-9B, un modelo de 9.197 millones de parametros derivado de la familia Qwen3.5 y ajustado con tecnicas de abliteration para eliminar los mecanismos de rechazo (uncensored). La cuantizacion la firma mradermacher, un conocido autor de repositorios GGUF en el ecosistema Hugging Face, y utiliza el metodo i1 (imatrix) para mejorar la calidad de las cuantizaciones de baja precision.

El modelo esta pensado para inferencia local mediante llama.cpp y sus derivados (Ollama, LM Studio, etc.), y la model card indica que se trata de un modelo de vision, con ficheros mmproj disponibles en el repositorio estatico. La licencia declarada es Apache 2.0 y el idioma principal es el ingles.

Su relevancia radica en ofrecer un modelo de ~9B con capacidad multimodal y sin filtros de contenido, distribuido en un rango muy amplio de cuantizaciones (desde IQ1_S de 3.1 GB hasta Q6_K de 7.7 GB), lo que permite ejecutarlo en hardware muy diverso, desde GPUs de consumo con 6-8 GB de VRAM hasta equipos de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, detalles exactos no disponibles) |
| Parametros totales | 9.197.093.888 (~9.2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles) segun la model card; no se detallan otros |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base TeskesLab/Liberation-Qwen3.5-9B mas alla de pertenecer a la familia Qwen3.5 y estar etiquetado como instruction-tuned. El proceso de abliteration (eliminacion de direcciones de rechazo en los pesos) es la tecnica clave que diferencia a este modelo de su base: se aplica para reducir la tendencia del modelo a negarse a responder peticiones, manteniendo el resto de capacidades.

La cuantizacion i1 de mradermacher emplea ficheros imatrix (importance matrix) generados a partir de datos de calibracion, lo que permite que las cuantizaciones de baja precision (especialmente las de la familia IQ) conserven mejor la perplejidad que las cuantizaciones estaticas equivalentes en tamano. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta conversational).
- Modelo instruction-tuned: sigue instrucciones en formato chat.
- Capacidad multimodal de vision: la model card indica explicitamente que es un modelo de vision y que los ficheros mmproj se encuentran en el repositorio estatico.
- Comportamiento uncensored: la abliteration reduce los rechazos ante peticiones sensibles.
- Compatible con endpoints (etiqueta endpoints_compatible) y con el ecosistema transformers/llama.cpp.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.

## Casos de uso

- Inferencia local en equipos de consumo: con cuantizaciones Q4_K_M (5.9 GB) o IQ4_XS (5.5 GB) el modelo cabe en GPUs de 8 GB de VRAM, lo que permite ejecutar un modelo de ~9B con vision en un portatil o una RTX 3060/4060.
- Analisis de imagenes en local: al ser un modelo de vision con ficheros mmproj, puede emplearse para describir imagenes, extraer texto de capturas o responder preguntas sobre fotografias sin enviar datos a la nube.
- Asistentes conversacionales sin filtros: la abliteration lo hace adecuado para aplicaciones donde se requiere una politica de contenido permisiva, como generacion creativa de ficcion o investigacion sobre seguridad de modelos.
- Prototipado rapido con Ollama o LM Studio: el formato GGUF y la amplia gama de cuantizaciones permiten descargar y probar el modelo en minutos en cualquier maquina.
- Evaluacion de cuantizaciones: el repositorio incluye el fichero imatrix y 25 cuantizaciones distintas, lo que lo convierte en un banco de pruebas para comparar calidad frente a tamano en un modelo de 9B.
- Despliegue en entornos con VRAM limitada: las cuantizaciones IQ2/IQ3 (3.4-4.9 GB) permiten ejecutar el modelo en GPUs de 4-6 GB o incluso en CPU con llama.cpp, a costa de perdida de calidad.
- Generacion de codigo y tareas tecnicas en ingles: aunque no hay benchmarks publicados, un modelo instruction-tuned de 9B de la familia Qwen es adecuado para autocompletado y asistencia de codigo en local, siempre que se valide su calidad empíricamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): ~3.1 GB (IQ1_S) hasta ~7.7 GB (Q6_K). Con contexto largo y KV cache en FP16 hay que anadir entre 1 y 3 GB adicionales segun la longitud de contexto.
- Cuantizaciones recomendadas: Q4_K_M (5.9 GB) o IQ4_XS (5.5 GB) para el mejor equilibrio calidad/tamano; Q5_K_M (6.8 GB) si hay margen de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q6 con contexto amplio; A100/H100 solo si se necesita servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: si, desde una GPU de 6 GB con cuantizaciones IQ3/Q4 bajas, y comodamente en 8 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; el modelo base en transformers puede servirse con vLLM o TGI, pero esta version GGUF esta orientada a llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Liberation-Qwen3.5-9B-i1-GGUF | ~9.2B | no disponible | Apache 2.0 | GGUF (i1) | Abliterated, vision, 25 cuantizaciones |
| TeskesLab/Liberation-Qwen3.5-9B | ~9.2B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| mradermacher/Liberation-Qwen3.5-9B-GGUF | ~9.2B | no disponible | Apache 2.0 | GGUF (estatico) | Cuantizaciones estaticas y mmproj |
| Qwen3.5-9B (original) | ~9B | no disponible | no disponible | safetensors | Modelo sin abliteration; no confirmado en la informacion |

La comparativa con otros modelos de la misma categoria (por ejemplo, Llama 3.1 8B o Mistral 7B en versiones GGUF) no puede completarse con datos verificados en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que implica que el modelo puede generar contenido sensible, ofensivo o inseguro sin filtros; no es adecuado para aplicaciones orientadas al publico sin una capa de moderacion externa.
- La abliteration tambien puede degradar ligeramente capacidades como el razonamiento o la adherencia a instrucciones; no hay benchmarks publicados que cuantifiquen este efecto.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) pierden calidad de forma notable; la propia model card las etiqueta como "for the desperate" o "very low quality".
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proceso de abliteration pueden tener implicaciones legales o eticas que el usuario debe evaluar.
- Al ser un modelo de vision, es necesario descargar los ficheros mmproj del repositorio estatico para usar la entrada de imagenes; no estan incluidos en este repositorio i1.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion; como cualquier modelo de 9B, es esperable un riesgo moderado-alto en tareas factuales.
- El repositorio ocupa 114.7 GB por incluir todas las cuantizaciones; descargar solo el fichero GGUF deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Liberation-Qwen3.5-9B-i1-GGUF
- Modelo base: https://huggingface.co/TeskesLab/Liberation-Qwen3.5-9B
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Liberation-Qwen3.5-9B-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Liberation-Qwen3.5-9B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
