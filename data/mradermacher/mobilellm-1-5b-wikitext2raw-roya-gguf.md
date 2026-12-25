# mradermacher/MobileLLM-1.5B-wikitext2raw-roya-GGUF

## Resumen

MobileLLM-1.5B-wikitext2raw-roya-GGUF es la version cuantizada en formato GGUF del modelo mia-llm/MobileLLM-1.5B-wikitext2raw-roya, publicada por el usuario mradermacher el 17 de enero de 2025. Se trata de un modelo de lenguaje de 1.562 millones de parametros derivado de la familia MobileLLM, orientado a ejecucion en dispositivos con recursos limitados, y que ha pasado por un proceso de ajuste supervisado (SFT) mediante TRL.

La relevancia de esta publicacion radica en que ofrece versiones estaticas en GGUF desde 1.0 GB (Q2_K, Q3_K_S, IQ4_XS) hasta 3.2 GB (f16), lo que facilita su despliegue en GPU de consumo, CPU y dispositivos edge mediante llama.cpp y herramientas compatibles. El modelo base esta etiquetado como entrenado sobre datos derivados de wikitext2raw y cuenta con 180 descargas en el Hub, aunque no presenta likes ni resultados de benchmarks publicados.

Al tratarse de una cuantizacion de un modelo experimental de investigacion (prefijo "roya"), su uso principal es la evaluacion tecnica y la experimentacion, no la produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (MobileLLM, segun el nombre del modelo base; detalles de capas no disponibles) |
| Parametros totales | 1.562.388.800 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizado desde safetensors/transformers) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia MobileLLM, disenada para modelos de lenguaje compactos de alrededor de 1.5B de parametros. La model card de esta cuantizacion no detalla el numero de capas, dimensiones de atencion ni mecanismos especificos (como atencion lineal o decodificacion especulativa), por lo que esos datos no estan disponibles.

El proceso de entrenamiento del modelo base incluye ajuste supervisado (SFT) mediante TRL, segun las etiquetas del Hub (`trl`, `sft`, `generated_from_trainer`). El nombre del modelo base sugiere entrenamiento sobre datos derivados de wikitext2raw, aunque no se especifica el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La cuantizacion fue realizada por mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`; no hay cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles.
- Modelo ajustado mediante SFT, orientado a tareas de continuacion y generacion condicionada.
- Soporte de inferencia local mediante llama.cpp y formatos GGUF.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles segun los metadatos.

## Casos de uso

- Evaluacion de modelos compactos en entornos de investigacion: el modelo permite probar el comportamiento de un MobileLLM de 1.5B ajustado con SFT en tareas de generacion de texto en ingles sin requerir hardware de gama alta, usando cuantizaciones Q4_K_M de 1.2 GB.
- Prototipado de aplicaciones de generacion de texto en local: con Q8_0 (1.8 GB) o f16 (3.2 GB) se puede integrar en scripts de Python mediante llama-cpp-python para generar texto en ingles en portatiles con GPU de consumo.
- Despliegue en dispositivos edge: las cuantizaciones Q2_K y Q3_K_S de 1.0 GB permiten ejecutar el modelo en Raspberry Pi o moviles con memoria limitada, aunque con perdida de calidad.
- Experimentacion con tecnicas de cuantizacion: al ofrecer 12 variantes de cuantizacion, el repositorio sirve para comparar perplejidad y calidad entre Q2_K, IQ4_XS, Q4_K_M y Q8_0 en un mismo modelo base.
- Fine-tuning posterior sobre el modelo cuantizado o base: investigadores pueden partir del modelo base mia-llm/MobileLLM-1.5B-wikitext2raw-roya para ajustes especificos en ingles y luego cuantizar con el mismo pipeline.
- Benchmarking de infraestructura de inferencia: util para medir throughput y latencia de llama.cpp, Ollama o vLLM con un modelo de 1.5B en distintas GPU y comparar con modelos de tamano similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.0 GB con Q2_K/Q3_K_S, 1.2 GB con Q4_K_M, 1.8 GB con Q8_0 y 3.2 GB con f16 (mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor velocidad; A100/H100 no son necesarias para un modelo de 1.5B.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MobileLLM-1.5B-wikitext2raw-roya-GGUF (este) | 1.56B | No disponible | No disponible | GGUF | Cuantizacion de un modelo experimental en ingles |
| MobileLLM-1.5B (base de Meta) | 1.5B | No disponible en esta ficha | No disponible | Safetensors | Modelo de referencia de la familia MobileLLM; no se dispone de datos comparativos de rendimiento |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K (segun documentacion publica) | Apache 2.0 (segun documentacion publica) | Safetensors, GGUF | Multilingue, con benchmarks publicados; alternativa mas madura para produccion |
| SmolLM2-1.7B | 1.7B | No disponible en esta ficha | Apache 2.0 (segun documentacion publica) | Safetensors, GGUF | Modelo compacto de Hugging Face con datos de entrenamiento publicados |

No hay benchmarks disponibles para este modelo que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base mia-llm/MobileLLM-1.5B-wikitext2raw-roya antes de cualquier despliegue.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Modelo de investigacion con nombre "roya" y entrenado sobre wikitext2raw: alta probabilidad de comportamiento inestable o alucinaciones en tareas fuera de dominio.
- No se han publicado benchmarks, por lo que no hay garantia de calidad frente a alternativas establecidas.
- La longitud de contexto no esta documentada, lo que limita el diseno de aplicaciones que dependan de ventanas largas.
- Las cuantizaciones Q2_K y Q3_K_S de 1.0 GB implican perdida notable de calidad; la model card recomienda Q4_K_M o superiores para uso general.
- El modelo no documenta soporte de tool calling, agentes ni modos de razonamiento, por lo que no es adecuado para pipelines que requieran esas capacidades.
- No hay cuantizaciones imatrix disponibles, lo que puede reducir la calidad respecto a otras publicaciones del mismo autor.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/MobileLLM-1.5B-wikitext2raw-roya-GGUF
- Modelo base: https://huggingface.co/mia-llm/MobileLLM-1.5B-wikitext2raw-roya
- Pagina de descargas del autor: https://hf.tst.eu/model#MobileLLM-1.5B-wikitext2raw-roya-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Perfil del autor: https://huggingface.co/mradermacher
- Perfil de nicoboss: https://huggingface.co/nicoboss
