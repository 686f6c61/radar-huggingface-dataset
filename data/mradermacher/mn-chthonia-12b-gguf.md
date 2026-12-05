# mradermacher/MN-Chthonia-12B-GGUF

## Resumen

MN-Chthonia-12B-GGUF es la distribucion en formato GGUF del modelo MN-Chthonia-12B, un modelo de lenguaje de 12.247.782.400 parametros (~12,2 B) generado mediante la tecnica de fusion de modelos (model merging) con la herramienta mergekit. El modelo original fue publicado por la comunidad mergekit-community y esta cuantizado por mradermacher, un autor habitual en la publicacion de versiones GGUF de modelos abiertos para su uso con llama.cpp y herramientas compatibles.

El modelo esta orientado a conversacion (etiqueta "conversational") y declarado unicamente para el idioma ingles. Al tratarse de una fusion, no dispone de una model card tecnica detallada con informacion sobre arquitectura interna, datos de entrenamiento o proceso de alineacion; la informacion disponible se limita a los metadatos de la publicacion y a la lista de cuantizaciones ofrecidas.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~12 B en hardware de consumo mediante cuantizaciones que van desde 4,9 GB (Q2_K) hasta 13,1 GB (Q8_0). Sin embargo, la ausencia de licencia declarada, de benchmarks publicados y de documentacion sobre el proceso de fusion limita seriamente su uso en entornos de produccion sin una evaluacion previa propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de fusion generado con mergekit; no se especifica la arquitectura base) |
| Parametros totales | 12.247.782.400 (~12,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones con imatrix en el repo i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. Los metadatos indican que el modelo base es mergekit-community/MN-Chthonia-12B y que se ha generado mediante mergekit, una herramienta de fusion de modelos que combina los pesos de dos o mas modelos existentes (por ejemplo, mediante tecnicas como SLERP, TIES, DARE o passthrough) sin un entrenamiento adicional desde cero. El resultado es un checkpoint con el mismo numero de parametros que los modelos de origen, en este caso ~12,2 B.

No se documenta en la informacion disponible que modelos se fusionaron, con que metodo, ni si hubo fases posteriores de fine-tuning, RLHF o DPO. Tampoco se especifica el numero de tokens de entrenamiento ni la composicion del dataset. La unica informacion tecnica adicional es la relativa al proceso de cuantizacion: el autor indica que las cuantizaciones son estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) y que existe una version alternativa con cuantizaciones ponderadas/imatrix en el repositorio MN-Chthonia-12B-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" de la publicacion.
- Razonamiento y generacion de texto general: no hay documentacion especifica que confirme capacidades destacadas en codigo, matematicas o razonamiento multi-paso.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos (language: en).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede desplegarse en infraestructuras compatibles con la API de Hugging Face.

## Casos de uso

- Prototipado de chatbots en ingles: al ser un modelo de ~12 B con cuantizaciones de 7-8 GB, puede desplegarse en una GPU de consumo para experimentar con conversaciones multi-turno antes de invertir en modelos mayores.
- Evaluacion de tecnicas de model merging: util para investigadores que quieran estudiar el comportamiento de modelos fusionados con mergekit y comparar su calidad frente a los modelos de origen.
- Inferencia local con llama.cpp u Ollama: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en estaciones de trabajo sin GPU dedicada de gama alta, con un equilibrio razonable entre tamano y calidad.
- Generacion de texto asistida en entornos con requisitos de privacidad: al poder ejecutarse en local, los datos no salen del equipo, lo que encaja en escenarios con informacion sensible y flujos en ingles.
- Fine-tuning ligero o experimentacion con LoRA: el checkpoint base en safetensors (~12,2 B) puede servir como punto de partida para adaptaciones especificas, siempre que se aclare la licencia.
- Pruebas de integracion en pipelines de Hugging Face: la etiqueta endpoints_compatible facilita desplegarlo como endpoint gestionado para pruebas de concepto.
- Comparacion de cuantizaciones: el repositorio ofrece 11 variantes GGUF, lo que permite medir el impacto de la cuantizacion en la perplejidad y en la calidad de las respuestas para un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~4,9 GB
  - Q3_K_M: ~6,2 GB
  - Q4_K_M: ~7,6 GB
  - Q5_K_M: ~8,8 GB
  - Q6_K: ~10,2 GB
  - Q8_0: ~13,1 GB
- GPU recomendadas: para Q4_K_M y Q5_K_M, una RTX 3060 de 12 GB o RTX 4070 de 12 GB es suficiente para los pesos; con contexto largo conviene una RTX 4090 (24 GB) o una A100/H100 en entornos de servidor.
- Cabe en GPU de consumo: si, en tarjetas con 8-16 GB de VRAM segun la cuantizacion elegida (Q4_K_S/Q4_K_M en 8-12 GB; Q8_0 requiere 16 GB o mas).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; para el modelo base en safetensors, transformers con aceleracion CUDA o vLLM (si la arquitectura subyacente es compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MN-Chthonia-12B-GGUF | ~12,2 B | no disponible | no disponible | GGUF | Fusion via mergekit; solo ingles; sin benchmarks |
| Mistral Nemo 12B (referencia de tamano) | ~12 B | 128k (segun model card oficial) | Apache 2.0 | safetensors, GGUF | Modelo base ampliamente usado; multilingue |
| Gemma 2 9B (referencia de tamano) | ~9 B | 8k | Gemma license | safetensors, GGUF | Buen rendimiento en benchmarks publicos |
| Qwen2.5 14B (referencia de tamano) | ~14 B | 32k+ | Apache 2.0 (segun variante) | safetensors, GGUF | Multilingue y con soporte de tool calling |

La comparacion es orientativa por tamano; no se dispone de datos de rendimiento del modelo fusionado que permitan una comparacion cuantitativa real.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del modelo ni del checkpoint base, lo que impide confirmar si el uso comercial esta permitido. Es un riesgo critico para produccion.
- Ausencia de benchmarks: no hay resultados publicados de MMLU, HumanEval, GSM8K ni de perplejidad, por lo que no se puede estimar su calidad frente a alternativas.
- Solo ingles: los metadatos declaran unicamente el idioma ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Origen opaco: al ser una fusion sin model card tecnica, se desconoce que modelos se combinaron, con que metodo y con que datos, lo que dificulta evaluar sesgos y riesgos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin datos de alineacion (RLHF/DPO) documentados, no hay garantias sobre la fiabilidad factual.
- Contexto desconocido: no se indica la longitud de contexto soportada, lo que impide planificar casos de uso con documentos largos.
- Modelo de comunidad con pocas descargas (345) y un solo like: senal de baja validacion por parte de la comunidad.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia; se recomienda Q4_K_M o superior para uso real.
- Fecha de actualizacion del repositorio (2026-12-05) posterior a la de creacion; conviene verificar que los archivos corresponden a la version esperada.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/MN-Chthonia-12B-GGUF
- Repositorio con cuantizaciones imatrix: https://huggingface.co/mradermacher/MN-Chthonia-12B-i1-GGUF
- Modelo base: https://huggingface.co/mergekit-community/MN-Chthonia-12B
- Pagina de resumen del autor: https://hf.tst.eu/model#MN-Chthonia-12B-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
