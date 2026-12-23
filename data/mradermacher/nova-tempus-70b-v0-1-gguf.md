# mradermacher/Nova-Tempus-70B-v0.1-GGUF

## Resumen

Nova-Tempus-70B-v0.1-GGUF es la version cuantizada en formato GGUF del modelo Nova-Tempus-70B-v0.1, un modelo de lenguaje de 70.553.706.560 parametros (~70,5 mil millones) obtenido mediante tecnicas de merge de modelos con mergekit y publicado por el usuario sophosympatheia. Esta ficha concreta corresponde al repositorio de cuantizaciones estaticas elaborado por mradermacher, que ofrece el modelo en multiples niveles de precision (desde Q2_K hasta Q8_0) para facilitar su ejecucion en hardware de consumo y servidores con recursos limitados.

El modelo esta etiquetado como conversacional, orientado a ingles y publicado bajo licencia llama3.3, lo que sugiere que deriva de la familia Llama 3.3 de Meta. Su relevancia actual radica en que permite desplegar un modelo de ~70B en GPUs de consumo o en configuraciones multi-GPU economicas mediante cuantizacion GGUF, algo inviable con los pesos completos en bfloat16 (que requeririan del orden de 140 GB de VRAM). No obstante, la informacion disponible sobre el modelo original es muy limitada: no se publican detalles de arquitectura interna, datos de entrenamiento, contexto ni benchmarks en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base derivado de merge con mergekit; probablemente transformer decoder-only de la familia Llama 3.3) |
| Parametros totales | 70.553.706.560 (~70,5B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (tambien disponibles quants ponderados/imatrix en repositorio separado) |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Los metadatos indican que Nova-Tempus-70B-v0.1 es el resultado de un merge de modelos realizado con mergekit, una herramienta que combina los pesos de varios modelos base o fine-tuned para producir un modelo fusionado. El modelo base del que deriva esta cuantizacion es sophosympatheia/Nova-Tempus-70B-v0.1, y la licencia llama3.3 apunta a que los modelos de origen pertenecen a la familia Llama 3.3 de Meta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni sobre innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. El repositorio de cuantizacion indica que las cuantizaciones se generaron con quantize_version 2 y output_tensor_quantised 1, un proceso estandar de conversion a GGUF. La model card tambien menciona la disponibilidad de cuantizaciones ponderadas por imatrix en un repositorio separado (Nova-Tempus-70B-v0.1-i1-GGUF), que suelen ofrecer mejor calidad que las cuantizaciones estaticas de tamano equivalente.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Razonamiento general y generacion de codigo: no confirmado explicitamente en la informacion disponible, aunque es esperable en un modelo de ~70B de la familia Llama 3.3.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Compatibilidad con endpoints: el repositorio esta etiquetado como "endpoints_compatible", lo que indica que puede servirse a traves de infraestructura compatible con la API de Hugging Face.

## Casos de uso

- Asistente conversacional en ingles autoalojado: al ser un modelo de ~70B cuantizado a Q4_K_M (~42,6 GB), puede desplegarse en un servidor con dos GPUs de 24 GB o una GPU de 48 GB, ofreciendo respuestas de calidad superior a modelos de 7B-13B para atencion al cliente o asistentes internos en ingles.
- Generacion de codigo en pipelines de desarrollo: aunque no se confirma tool calling, los modelos de la familia Llama 3.3 de 70B suelen rendir bien en tareas de autocompletado y generacion de codigo; la version Q4_K_M permite integrarlo en entornos de desarrollo con recursos moderados.
- Procesamiento de documentos y resumenes: con un modelo de 70B se pueden generar resumenes y extracciones de informacion de calidad en ingles; la cuantizacion Q5_K_M (~50 GB) reduce la perdida de calidad respecto a Q4.
- Fine-tuning ligero o LoRA sobre el modelo base: el repositorio original en safetensors (sophosympatheia/Nova-Tempus-70B-v0.1) permite adaptar el modelo a dominios especificos antes de cuantizarlo de nuevo.
- Evaluacion comparativa de tecnicas de merge: al ser un modelo de mergekit, es util para investigadores que estudian el efecto de distintas estrategias de fusion de pesos en el rendimiento final.
- Despliegue en entornos con VRAM limitada mediante Ollama o llama.cpp: las cuantizaciones Q2_K (~26,5 GB) y Q3_K_S (~31 GB) permiten ejecutar el modelo en una unica GPU de 32 GB o en configuraciones de dos GPUs de 16 GB, a costa de mayor degradacion de calidad.
- Experimentacion con cuantizaciones imatrix: el repositorio i1-GGUF asociado permite comparar cuantizaciones ponderadas frente a las estaticas para tareas sensibles a la precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, sin contar overhead de contexto): Q2_K ~26,5 GB; Q3_K_S ~31 GB; Q3_K_M ~34,4 GB; Q3_K_L ~37,2 GB; IQ4_XS ~38,4 GB; Q4_K_S ~40,4 GB; Q4_K_M ~42,6 GB; Q5_K_S ~48,8 GB; Q5_K_M ~50 GB; Q6_K ~58 GB; Q8_0 ~75,1 GB. Los pesos completos en bfloat16 requeririan del orden de 140 GB.
- GPU recomendadas: para Q4_K_M, dos RTX 4090 (24 GB cada una) o una A6000/RTX A6000 de 48 GB; para Q8_0, una A100 80GB o H100 80GB; para Q2_K/Q3_K_S, una RTX 3090/4090 de 24 GB no es suficiente en una sola tarjeta, pero si en configuracion de dos GPUs de 24 GB o una GPU de 32 GB.
- Cabe en consumer GPU: si, en configuraciones multi-GPU (por ejemplo, 2x RTX 4090 para Q4_K_M) o en GPUs de 48 GB como la RTX A6000; en una unica GPU de 24 GB solo caben cuantizaciones muy agresivas con offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (con soporte GGUF), TGI (si se convierte a safetensors), y servidores compatibles con la API de Hugging Face (endpoints_compatible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nova-Tempus-70B-v0.1-GGUF (este) | ~70,5B | No disponible | llama3.3 | GGUF en HF | Merge con mergekit, solo ingles |
| Llama 3.3 70B Instruct | ~70B | 128K (segun documentacion oficial de Meta) | Llama 3.3 Community License | Pesos oficiales en HF | Modelo oficial de Meta, multilingue, con benchmarks publicados |
| Qwen 2.5 72B Instruct | ~72B | 128K (segun documentacion oficial de Qwen) | Qwen License | Pesos oficiales en HF | Multilingue, con benchmarks publicados |
| Mistral Large 2 / Mixtral 8x22B | ~123B / ~141B | Variable | Apache 2.0 / Mistral Research | Pesos en HF | Alternativas de mayor tamano con licencias mas permisivas en algunos casos |

La comparativa se basa en caracteristicas generales de modelos de tamano similar; no se dispone de datos de rendimiento especificos de Nova-Tempus-70B-v0.1 para confrontar directamente con estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Llama 3.3, es esperable heredar sesgos de los datos de entrenamiento de Meta, pero no se documentan.
- Riesgo de alucinacion: no cuantificado; los modelos de ~70B tienden a alucinar menos que los pequenos, pero el merge de pesos puede introducir comportamientos impredecibles no evaluados.
- Limitaciones de contexto o idioma: el modelo esta etiquetado solo para ingles; no se especifica la longitud de contexto, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: licencia llama3.3, que impone condiciones de uso comercial (politica de uso aceptable de Meta, umbral de 700 millones de usuarios mensuales para licencias adicionales, obligacion de mostrar "Built with Llama" en ciertos casos). Es necesario revisar los terminos completos antes de uso comercial.
- Etiqueta "not-for-all-audiences": el repositorio incluye esta etiqueta, lo que advierte de que el modelo puede generar contenido no apto para todos los publicos; se recomienda moderacion en produccion.
- Caveat importante: el modelo es un merge no oficial sin benchmarks publicados; no hay garantia de calidad ni de estabilidad en produccion, y la ausencia de datos de contexto y arquitectura dificulta su integracion en sistemas que dependan de esas especificaciones.
- El repositorio de cuantizaciones tiene un tamano total de 481,3 GB, lo que refleja la suma de todas las variantes; descargar solo la cuantizacion necesaria.
- No se dispone de informacion sobre el proceso de merge (que modelos se combinaron, con que metodo), lo que limita la reproducibilidad y la evaluacion de riesgos.

## Enlaces

- Repositorio de cuantizaciones GGUF: https://huggingface.co/mradermacher/Nova-Tempus-70B-v0.1-GGUF
- Modelo base (safetensors): https://huggingface.co/sophosympatheia/Nova-Tempus-70B-v0.1
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Nova-Tempus-70B-v0.1-i1-GGUF
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#Nova-Tempus-70B-v0.1-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de README de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del autor de cuantizaciones: https://www.nethype.de/
