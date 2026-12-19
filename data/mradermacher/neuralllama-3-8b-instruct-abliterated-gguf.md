# mradermacher/NeuralLlama-3-8B-Instruct-abliterated-GGUF

## Resumen

NeuralLlama-3-8B-Instruct-abliterated-GGUF es la version cuantizada en formato GGUF del modelo NeuralLlama-3-8B-Instruct-abliterated, un modelo de lenguaje de 8.030.261.248 parametros derivado de Llama-3-8B-Instruct. La cuantizacion la realiza mradermacher, un conocido generador de quants GGUF para la comunidad, y el modelo base fue desarrollado por mlabonne mediante una tecnica de abliteration (ablacion de direcciones de rechazo) seguida de un ajuste fino con el dataset mlabonne/orpo-dpo-mix-40k.

El modelo resuelve la necesidad de disponer de un Llama-3-8B-Instruct con las restricciones de rechazo reducidas, ofreciendo respuestas menos evasivas ante peticiones que el modelo original rechazaria. Su relevancia radica en que permite ejecutar un modelo de 8B en hardware de consumo mediante las multiples cuantizaciones GGUF incluidas (desde Q2_K de 3,3 GB hasta f16 de 16,2 GB), facilitando su despliegue local con llama.cpp, Ollama y otras herramientas compatibles con GGUF.

El repositorio contiene 12 variantes de cuantizacion estatica, con un tamano total de 71,8 GB, y esta etiquetado como compatible con endpoints. El idioma principal es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama-3-8B-Instruct) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es una derivacion de Llama-3-8B-Instruct, un transformer decoder-only de 8.030.261.248 parametros. Sobre ese modelo se aplico una tecnica de abliteration, que consiste en identificar y ablacionar las direcciones en el espacio de activaciones responsables de los comportamientos de rechazo, reduciendo la tendencia del modelo a negarse a responder ciertas peticiones. Posteriormente, mlabonne realizo un ajuste fino con el dataset mlabonne/orpo-dpo-mix-40k, una mezcla de datos de ORPO (Odds Ratio Preference Optimization) y DPO (Direct Preference Optimization) destinada a recuperar y mejorar la calidad conversacional tras la ablacion.

La cuantizacion en este repositorio ha sido realizada por mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). Se ofrecen tanto quants estaticos en este repositorio como quants ponderados/imatrix en un repositorio separado (NeuralLlama-3-8B-Instruct-abliterated-i1-GGUF), que suelen ofrecer mejor calidad a igual tamano. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni sobre innovaciones tecnicas adicionales como decodificacion especulativa o attention linear.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a instrucciones.
- Razonamiento y respuesta a instrucciones generales, con las restricciones de rechazo reducidas respecto al modelo original.
- Capacidad conversacional multi-turno (etiqueta conversational).
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- Ejecucion local mediante el formato GGUF en multiples niveles de cuantizacion.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio o modo de razonamiento extendido (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Ejecucion local en hardware de consumo: gracias a las cuantizaciones desde Q2_K (3,3 GB) hasta Q8_0 (8,6 GB), el modelo puede ejecutarse en GPU consumer como una RTX 3060 de 12 GB o incluso en CPU con llama.cpp, lo que permite desplegar un asistente conversacional sin depender de la nube.
- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio de la tecnica de abliteration y de sus efectos sobre el comportamiento del modelo, permitiendo a investigadores comparar respuestas frente al Llama-3-8B-Instruct original.
- Generacion de texto creativo sin restricciones excesivas: para aplicaciones de escritura creativa o generacion de contenido donde el modelo original resulta demasiado restrictivo, el ajuste con ORPO/DPO busca mantener la calidad conversacional con menos rechazos.
- Chatbots de proposito general en ingles: el modelo puede gestionar conversaciones multi-turno en ingles con un despliegue ligero mediante Ollama o llama.cpp, adecuado para prototipos y demos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion que permiten a desarrolladores medir el compromiso entre tamano, calidad y velocidad de inferencia en su propio hardware.
- Integracion en pipelines de inferencia compatibles con GGUF: al estar etiquetado como endpoints_compatible, puede servirse a traves de servidores de inferencia que acepten este formato para aplicaciones de generacion de texto en produccion ligera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,3 GB; Q3_K_S ~3,8 GB; Q3_K_M ~4,1 GB; Q3_K_L ~4,4 GB; IQ4_XS ~4,6 GB; Q4_K_S ~4,8 GB; Q4_K_M ~5,0 GB; Q5_K_S ~5,7 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB (tamanos de archivo; la VRAM necesaria es algo superior por el contexto y los buffers de inferencia).
- Cabe en GPU consumer: si, practicamente todas las cuantizaciones hasta Q8_0 caben en GPUs de 8-12 GB (RTX 3060, RTX 4060 Ti, RTX 4070, RTX 4090); f16 requiere ~16 GB o mas (RTX 4080/4090 o GPU de datacenter).
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M/Q5_K_M; RTX 4090 o A100/H100 para f16 y contextos largos.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NeuralLlama-3-8B-Instruct-abliterated-GGUF (este) | 8,03B | no disponible | other | GGUF | Abliterated, ajuste ORPO/DPO, 12 quants |
| mlabonne/NeuralLlama-3-8B-Instruct-abliterated | 8,03B | no disponible | other | safetensors (transformers) | Modelo base sin cuantizar |
| Llama-3-8B-Instruct (Meta) | 8,03B | 8.192 tokens (segun documentacion publica de Llama 3) | Llama 3 Community License | safetensors, GGUF | Modelo original con rechazos estandar |
| mradermacher/NeuralLlama-3-8B-Instruct-abliterated-i1-GGUF | 8,03B | no disponible | other | GGUF (imatrix) | Quants ponderados/imatrix del mismo modelo base |

## Limitaciones y advertencias

- La abliteration reduce los mecanismos de rechazo del modelo, lo que implica un mayor riesgo de generar contenido inapropiado, danoso o no seguro; no se recomienda su uso en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de 8B, agravado potencialmente por el ajuste fino tras la ablacion.
- El modelo solo soporta ingles de forma declarada; el rendimiento en castellano no esta garantizado ni documentado.
- La licencia es "other": no se especifican en la informacion proporcionada los terminos exactos de uso comercial, por lo que es necesario consultar la licencia del modelo base y del autor antes de desplegarlo en produccion.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse la ventana de 8.192 tokens de Llama 3 sin verificacion.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan notablemente la calidad; para uso serio se recomienda Q4_K_M o superior.
- El modelo se publica como cuantizacion estatica; para mayor calidad a igual tamano pueden preferirse los quants imatrix del repositorio i1.
- El numero de descargas (269) y likes (1) es bajo, lo que indica una validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/NeuralLlama-3-8B-Instruct-abliterated-GGUF
- Modelo base: https://huggingface.co/mlabonne/NeuralLlama-3-8B-Instruct-abliterated
- Quants imatrix: https://huggingface.co/mradermacher/NeuralLlama-3-8B-Instruct-abliterated-i1-GGUF
- Pagina de descargas del modelo: https://hf.tst.eu/model#NeuralLlama-3-8B-Instruct-abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss
