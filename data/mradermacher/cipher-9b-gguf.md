# mradermacher/Cipher-9B-GGUF

## Resumen

Cipher-9B-GGUF es la version cuantizada en formato GGUF del modelo Cipher-9B, desarrollado originalmente por el usuario Izumx y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 8.950 millones de parametros (8,95B) afinado mediante QLoRA sobre una base identificada con la etiqueta "qwen3.5", orientado a tareas de tipo agentico, uso de herramientas (tool-use) y ciberseguridad, con un enfoque explicitamente "uncensored" (sin filtros de rechazo). El modelo esta pensado para conversacion y generacion de texto en ingles y ruso.

La relevancia de esta publicacion es practica: mradermacher ofrece los pesos en formato GGUF listos para su uso con llama.cpp y derivados (Ollama, LM Studio, etc.), lo que permite ejecutar un modelo de casi 9B en hardware de consumo sin necesidad de GPU de datacenter. El repositorio incluye cuantizaciones estaticas que van desde Q2_K hasta f16, con la Q4_K_S (5,5 GB) marcada por el autor como "rapida y recomendada".

No obstante, la informacion publicada es escasa: la model card del repositorio GGUF es fundamentalmente la plantilla estandar de mradermacher para cuantizaciones y no detalla datos de entrenamiento, composicion del dataset, benchmarks ni innovaciones arquitectonicas. La mayor parte de las especificaciones tecnicas mas alla del tamano y la licencia deben considerarse no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base etiquetada como "qwen3.5"; detalles no disponibles) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base Izumx/Cipher-9B fue afinado mediante QLoRA (cuantizacion de bajo rango de 4 bits) sobre una arquitectura transformer cuya base se etiqueta como "qwen3.5". No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o similar. Tampoco se detalla ninguna innovacion tecnica concreta (atencion lineal, decodificacion especulativa, atencion con ventana deslizante, etc.).

El trabajo de mradermacher consiste exclusivamente en la conversion y cuantizacion estatica del modelo base a GGUF, sin modificaciones de pesos mas alla de la cuantizacion. La model card indica que las cuantizaciones ponderadas con imatrix no estaban disponibles en el momento de la publicacion, y que el proceso de conversion se realizo con "quantize_version: 2" y "output_tensor_quantised: 1" sobre pesos en formato HF.

## Capacidades

- Generacion de texto conversacional en ingles y ruso.
- Razonamiento orientado a tareas agenticas (etiqueta "agentic").
- Uso de herramientas y function calling (etiqueta "tool-use").
- Enfoque en ciberseguridad (etiqueta "cybersecurity").
- Modelo "uncensored": no incorpora rechazos por defecto ante peticiones sensibles, segun la etiqueta del autor.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Asistentes de seguridad ofensiva/defensiva en laboratorio: el modelo esta etiquetado para ciberseguridad y sin filtros, lo que permite generar explicaciones de tecnicas, analisis de configuraciones y borradores de scripts en entornos controlados de pentesting.
- Automatizacion de pipelines de agentes con tool calling: su etiqueta "tool-use" sugiere integracion en frameworks de agentes (LangChain, LlamaIndex) para orquestar llamadas a APIs y ejecutar tareas multi-paso.
- Despliegue local en estaciones de trabajo: gracias a la cuantizacion Q4_K_S (5,5 GB) puede ejecutarse en GPU de consumo o incluso en CPU con llama.cpp, util para entornos aislados sin acceso a la nube.
- Procesamiento de conversaciones en ruso e ingles: util para soporte o analisis de contenido bilingue en esos dos idiomas.
- Generacion de codigo y scripts auxiliares en contextos de automatizacion, apoyandose en el formato GGUF para integrarse en herramientas de desarrollo local.
- Prototipado rapido de chatbots sin restricciones de contenido para investigacion sobre alineamiento, sesgos y comportamiento de modelos "uncensored".
- Analisis de texto y resumen de documentacion tecnica en ingles y ruso dentro de flujos offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion):
  - f16 (18,0 GB): requiere ~20 GB de VRAM, no cabe en GPU de consumo de 16 GB o menos.
  - Q8_0 (aprox. 9,5 GB): requiere ~10-11 GB de VRAM.
  - Q4_K_S (5,5 GB): requiere ~6-7 GB de VRAM; cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090.
  - Q2_K (aprox. 3,5 GB): requiere ~4-5 GB de VRAM; cabe en GPUs de 8 GB.
- GPU recomendadas: RTX 4090 (24 GB) para f16/Q8_0; RTX 3060 12 GB o superior para Q4_K_S; A100/H100 solo si se busca maxima velocidad o servir multiples peticiones.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q4/Q5/Q6.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; el modelo base (safetensors) puede servirse con vLLM o TGI, pero el repositorio GGUF esta orientado a llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cipher-9B-GGUF | 8,95B | no disponible | apache-2.0 | GGUF | Especializado en agentic/ciberseguridad, uncensored |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | 30B totales (MoE) | no disponible | no disponible | GGUF | Mayor tamano y arquitectura MoE; mismo publicador de cuantizaciones |
| Qwen3.8-9B-Distill-uncensored-heretic (mradermacher) | ~9B | no disponible | no disponible | GGUF | Tamano comparable, tambien "uncensored" y cuantizado por mradermacher |

La comparacion cuantitativa con benchmarks no es posible con la informacion disponible.

## Limitaciones y advertencias

- Modelo "uncensored": no incorpora filtros de rechazo, lo que implica riesgo de generar contenido danino, ilegal o inseguro; requiere supervision humana y filtros externos en produccion.
- Riesgo elevado de alucinacion: no se documentan evaluaciones de fidelidad ni benchmarks que permitan estimar su fiabilidad.
- Idiomas limitados a ingles y ruso; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Longitud de contexto desconocida: no se puede garantizar el manejo de conversaciones o documentos largos.
- Sin datos de entrenamiento publicados: imposible evaluar sesgos, contaminacion de benchmarks o procedencia del dataset.
- La licencia apache-2.0 permite uso comercial, pero el caracter "uncensored" traslada al desplegador la responsabilidad legal y etica sobre el contenido generado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni reportes de calidad.
- Las cuantizaciones imatrix no estaban disponibles; las estaticas pueden degradar mas la perplejidad en tamanos bajos (Q2_K, Q3_K_S).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cipher-9B-GGUF
- Modelo base: https://huggingface.co/Izumx/Cipher-9B
- Pagina de descargas de mradermacher para este modelo: https://hf.tst.eu/model#Cipher-9B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub de mradermacher: https://github.com/mradermacher
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
