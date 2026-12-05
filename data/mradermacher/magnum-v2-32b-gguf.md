# mradermacher/magnum-v2-32b-GGUF

## Resumen

Magnum v2 32B es un modelo de lenguaje conversacional de 32.500 millones de parámetros, desarrollado originalmente por anthracite-org y cuantizado a formato GGUF por mradermacher. Se trata de un fine-tuning del modelo Qwen2-32B, orientado a diálogo multi-turno y a seguir instrucciones con un estilo de escritura cuidado. La versión aquí descrita es una recopilación de cuantizaciones estáticas (Q2_K hasta Q8_0) pensada para ejecución local con llama.cpp y herramientas compatibles.

El modelo resuelve el problema de desplegar un LLM de 32B en hardware de consumo o en servidores sin GPUs de gran VRAM, ofreciendo un abanico de cuantizaciones que van desde los 12,3 GB (Q2_K) hasta los 34,7 GB (Q8_0). Su relevancia actual radica en que combina la calidad del base Qwen2-32B con un ajuste fino conversacional y una licencia Tongyi Qianwen que permite uso comercial con condiciones.

La arquitectura subyacente es un transformer decoder-only denso de Qwen2, con 32.500 millones de parámetros, contexto nativo de 32.768 tokens (heredado de Qwen2-32B) y soporte para inglés y chino. Esta ficha se centra en la versión GGUF, si bien las capacidades técnicas derivan del modelo base anthracite-org/magnum-v2-32b.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parámetros totales | 32.512.218.112 (32,5B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2-32B; no confirmado en la model card) |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | tongyi-qianwen (other) |
| Formato de pesos | GGUF (cuantizaciones estáticas); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base magnum-v2-32b es un fine-tuning de Qwen2-32B, un transformer decoder-only denso con atención de tipo grouped-query attention (GQA) y RoPE, tal como corresponde a la familia Qwen2. El ajuste fino de anthracite-org está orientado a conversación y a un estilo de prosa más elaborado, partiendo de los pesos preentrenados y ajustados de Qwen2-32B. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el ajuste.

La contribución específica de esta ficha es la cuantización: mradermacher ha generado cuantizaciones estáticas (no imatrix) en formato GGUF, con versiones ponderadas/imatrix disponibles en un repositorio separado (magnum-v2-32b-i1-GGUF). Las cuantizaciones IQ (como IQ4_XS) suelen ofrecer mejor relación calidad/tamaño que las K-quants de tamaño similar, según las notas del propio autor.

## Capacidades

- Generación de texto conversacional multi-turno con estilo de prosa cuidado.
- Razonamiento general e instrucciones complejas (heredado de Qwen2-32B).
- Generación de código y tareas de programación (capacidad del base Qwen2-32B).
- Matemáticas y razonamiento lógico de nivel medio-alto (base Qwen2-32B).
- Soporte multilingüe limitado a inglés y chino según la model card.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta modo thinking ni capacidades de visión o audio.
- Compatible con endpoints (tag endpoints_compatible) para despliegue como API.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener diálogos multi-turno con hasta 32K tokens de contexto, adecuado para atención al cliente o asistentes personales ejecutados en hardware propio sin depender de APIs externas.
- Generación de texto creativo y redacción: el ajuste fino de anthracite-org prioriza un estilo de escritura elaborado, útil para redacción de artículos, guiones o correspondencia.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantización Q4_K_M (19,8 GB) permite ejecutar el modelo en GPUs con 24 GB de VRAM como la RTX 4090, con buena calidad.
- Prototipado e investigación: al ser GGUF, se integra fácilmente en llama.cpp, Ollama y LM Studio para experimentación rápida con distintos niveles de cuantización.
- Procesamiento de documentos largos en inglés o chino: con 32K de contexto puede resumir o analizar contratos, informes o hilos de conversación extensos.
- Servicio de inferencia autoalojado: combinado con vLLM o TGI (usando el modelo base en safetensors) o llama.cpp server (usando GGUF), permite montar un endpoint compatible con la API de OpenAI para aplicaciones internas.
- Traducción y asistencia bilingüe inglés-chino: aunque no es su especialidad, el soporte nativo de ambos idiomas permite tareas de traducción y revisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (GGUF): Q2_K ~12,3 GB; Q4_K_M ~19,8 GB; Q5_K_M ~23,2 GB; Q6_K ~26,8 GB; Q8_0 ~34,7 GB (tamaños de fichero; la VRAM necesaria es similar más overhead de contexto).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_S; A100 40 GB o H100 para Q6_K y Q8_0; RTX 3090 (24 GB) para cuantizaciones Q4.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con Q4_K_M o Q5_K_S; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| magnum-v2-32b-GGUF (este) | 32,5B | 32K (base) | tongyi-qianwen | GGUF | Fine-tuning conversacional de Qwen2-32B |
| Qwen2-32B-Instruct | 32,5B | 32K | tongyi-qianwen | safetensors, GGUF | Base oficial; referencia de calidad |
| Mistral-7B-Instruct (GGUF) | 7,2B | 32K | Apache 2.0 | GGUF | Menor tamaño y VRAM, menor calidad |
| Yi-34B-Chat (GGUF) | 34B | 4K/32K | Apache 2.0 | GGUF | Tamaño similar, contexto menor en algunas variantes |

La comparación con Qwen2-32B-Instruct es la más directa, ya que magnum-v2-32b parte de él; las diferencias se centran en el estilo conversacional del ajuste fino. Frente a modelos de 7B, magnum ofrece mayor calidad a costa de más VRAM. No se dispone de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: al derivar de Qwen2-32B, puede heredar sesgos presentes en los datos de entrenamiento originales; no se documentan evaluaciones de sesgo específicas.
- Riesgo de alucinación: como todo LLM, puede generar información falsa con apariencia de veracidad, especialmente en dominios especializados.
- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano no está garantizado y probablemente sea inferior.
- Contexto: la longitud de 32K se hereda del base, pero no se confirma explícitamente en la model card de esta cuantización.
- Licencia: la licencia tongyi-qianwen impone condiciones para uso comercial (consultar el enlace de licencia de Qwen2-72B-Instruct incluido en la model card); no es una licencia permisiva tipo Apache 2.0.
- Producción: las cuantizaciones de baja calidad (Q2_K, Q3_K_M) degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior.
- Tool calling: no se documenta soporte nativo, lo que limita su uso en pipelines de agentes que dependan de function calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/magnum-v2-32b-GGUF
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/magnum-v2-32b-i1-GGUF
- Modelo base: https://huggingface.co/anthracite-org/magnum-v2-32b
- Página de descargas del autor: https://hf.tst.eu/model#magnum-v2-32b-GGUF
- Licencia Tongyi Qianwen: https://huggingface.co/Qwen/Qwen2-72B-Instruct/blob/main/LICENSE
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
