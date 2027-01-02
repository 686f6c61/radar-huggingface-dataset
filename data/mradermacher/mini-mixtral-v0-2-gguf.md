# mradermacher/Mini-Mixtral-v0.2-GGUF

## Resumen

Mini-Mixtral-v0.2-GGUF es la version cuantizada en formato GGUF del modelo Mini-Mixtral-v0.2, un modelo de tipo MoE (Mixture of Experts) construido mediante tecnicas de fusion de modelos ("frankenmoe") con mergekit y lazymergekit. Lo publica mradermacher, un conocido cuantizador de la comunidad open source, a partir del modelo original NeuralNovel/Mini-Mixtral-v0.2, que a su vez combina pesos derivados de unsloth/mistral-7b-v0.2 y mistralai/Mistral-7B-Instruct-v0.2.

El modelo cuenta con aproximadamente 12.880 millones de parametros totales (segun los metadatos del Hub) y esta orientado a tareas de generacion de texto en ingles. Su relevancia practica radica en que ofrece una arquitectura MoE en un tamano manejable para hardware de consumo cuando se cuantiza a 4 bits (alrededor de 7,4-7,9 GB), lo que permite ejecutarlo en GPUs como una RTX 4090 o incluso GPUs de 8-12 GB con cuantizaciones mas agresivas.

La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de inferencia local con herramientas como llama.cpp, Ollama o vLLM. El repositorio incluye cuantizaciones estaticas desde Q2_K hasta Q8_0, y existe una version separada con cuantizaciones ponderadas/imatrix (i1-GGUF) de mayor calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (frankenmoe, fusion de expertos via mergekit/lazymergekit) |
| Parametros totales | 12.879.138.816 (~12,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0_4_4, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers compatible en el modelo base) |

## Arquitectura y entrenamiento

Mini-Mixtral-v0.2 es un modelo MoE creado mediante fusion de modelos ("frankenmoe") con mergekit y lazymergekit. Los tags del repositorio indican que combina componentes de unsloth/mistral-7b-v0.2 y mistralai/Mistral-7B-Instruct-v0.2, lo que sugiere una mezcla de un modelo base y su variante instruct. Los metadatos del Hub indican 12.879.138.816 parametros totales, un numero coherente con una fusion de dos modelos de aproximadamente 7B en una topologia MoE.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO sobre la fusion. La model card de esta version GGUF no detalla la arquitectura interna (numero de expertos, expertos activos por token, dimensiones de las capas), por lo que estos datos se marcan como no disponibles. La cuantizacion GGUF se ha realizado con el metodo de cuantizacion estatica de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf), y existe una version alternativa con cuantizaciones ponderadas/imatrix (i1-GGUF) para mayor fidelidad.

## Capacidades

- Generacion de texto en ingles a partir de prompts conversacionales o instructivos.
- Razonamiento basico y respuesta a preguntas, heredado de los modelos Mistral 7B y su variante instruct que componen la fusion.
- Generacion de codigo y asistencia tecnica en grado limitado, segun las capacidades de los modelos base Mistral.
- Capacidad de ejecucion local en hardware de consumo gracias a las cuantizaciones GGUF.
- Soporte de inferencia con llama.cpp, Ollama y otros runners compatibles con GGUF.
- Capacidades de tool calling, agentes o multi-step reasoning: no disponibles (no documentadas en la informacion proporcionada).
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede desplegarse con Ollama o llama.cpp en un equipo de desarrollo para prototipar chatbots y asistentes sin depender de APIs externas, gracias a su licencia Apache 2.0 y a las cuantizaciones de 4 bits que caben en GPUs de consumo.
- Generacion de texto en pipelines de investigacion: investigadores que necesitan un modelo MoE de ~12,9 B de parametros para experimentar con fusiones, destilacion o comparativas de eficiencia pueden usar estas cuantizaciones como punto de partida reproducible.
- Evaluacion de arquitecturas MoE en entornos con recursos limitados: al ofrecer cuantizaciones desde Q2_K (4,9 GB) hasta Q8_0 (13,8 GB), permite medir el compromiso entre calidad y VRAM en una misma familia de pesos.
- Sistemas de analisis y resumen de documentos en ingles: con una ventana de contexto no documentada, puede emplearse para tareas de procesamiento de texto por lotes en servidores modestos, siempre que los prompts se ajusten a la longitud de contexto real del modelo base.
- Integracion en herramientas de desarrollo de codigo: al estar basado en Mistral 7B, puede utilizarse para autocompletado y explicacion de fragmentos de codigo en entornos locales, con la cautela de que no se han publicado benchmarks especificos.
- Fine-tuning ligero y adaptacion de dominio: al estar disponible en formato GGUF y tener un modelo base en transformers (NeuralNovel/Mini-Mixtral-v0.2), se puede partir de el para investigar tecnicas de adaptacion (LoRA) sobre la version sin cuantizar y luego cuantizar los resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,9 GB; Q3_K_S ~5,7 GB; Q4_K_M ~7,9 GB; Q5_K_M ~9,2 GB; Q6_K ~10,7 GB; Q8_0 ~13,8 GB (tamanos de fichero indicados en la model card; a anadir overhead de contexto y KV cache).
- GPU recomendadas: para Q4_K_M o superiores, RTX 4090 (24 GB), RTX 3090 (24 GB), A100 o H100 sobran; para Q2_K o Q3_K, GPUs de 8-12 GB como RTX 3060 Ti, RTX 3070 o RTX 4060 Ti resultan suficientes para el peso del modelo.
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q5_K_M en GPUs de 8-12 GB, y en Q6_K/Q8_0 en GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la version sin cuantizar (NeuralNovel/Mini-Mixtral-v0.2) es compatible con transformers y, potencialmente, con vLLM o TGI si la arquitectura MoE esta soportada por dichos frameworks (no confirmado).
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mini-Mixtral-v0.2-GGUF | ~12,9 B (MoE) | no disponible | Apache 2.0 | GGUF | Fusion frankenmoe, solo ingles |
| Mistral-7B-Instruct-v0.2 | ~7,2 B | 32K (segun documentacion publica de Mistral) | Apache 2.0 | safetensors, GGUF | Modelo base de la fusion, ampliamente probado |
| unsloth/mistral-7b-v0.2 | ~7,2 B | 32K (segun documentacion publica de Unsloth/Mistral) | Apache 2.0 | safetensors | Componente base usado en la fusion |

No se dispone de datos de rendimiento comparativo ni de otras alternativas MoE equivalentes documentadas en la informacion proporcionada. La comparativa se limita a los modelos que forman parte de la genealogia de la fusion.

## Limitaciones y advertencias

- Modelo de fusion ("frankenmoe"): las tecnicas de merge pueden introducir degradaciones de calidad o comportamientos impredecibles en comparacion con modelos entrenados de forma nativa.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente a modelos base, lo que dificulta justificar su uso en produccion sin evaluacion propia.
- Solo ingles: los idiomas soportados se limitan al ingles (en), por lo que no es adecuado para aplicaciones en castellano u otros idiomas.
- Contexto no documentado: se desconoce la longitud maxima de contexto real de esta fusion; asumir valores de Mistral 7B (32K) puede ser arriesgado sin verificacion.
- Cuantizaciones agresivas (Q2_K, Q3_K_M, Q4_0_4_4): la propia model card advierte de menor calidad; para uso serio se recomienda Q4_K_M o superior, o las versiones imatrix/i1.
- Riesgo de alucinacion: inherente a modelos de 7B-12B, agravado por la falta de evaluacion especifica de esta fusion.
- El repositorio GGUF ocupa 94,9 GB en total; descargar solo el fichero de cuantizacion deseado para evitar consumir disco innecesariamente.
- Licencia Apache 2.0: permite uso comercial, pero los modelos derivados deben conservar la atribucion y las condiciones de la licencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mini-Mixtral-v0.2-GGUF
- Modelo base: https://huggingface.co/NeuralNovel/Mini-Mixtral-v0.2
- Cuantizaciones imatrix (i1-GGUF): https://huggingface.co/mradermacher/Mini-Mixtral-v0.2-i1-GGUF
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#Mini-Mixtral-v0.2-GGUF
- Referencia sobre uso de GGUF (TheBloke README): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guia sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
