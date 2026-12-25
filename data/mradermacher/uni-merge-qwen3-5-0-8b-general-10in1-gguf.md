# mradermacher/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF es la version cuantizada en formato GGUF de Uni-Merge-Qwen3.5-0.8B-General-10in1, un modelo de lenguaje de 0,8 mil millones de parametros publicado por inclusionAI y convertido a GGUF por mradermacher. Se trata de un modelo de tipo merge ("10in1"), es decir, una fusion de pesos de diez variantes derivadas de la familia Qwen3.5-0.8B, orientada a conversacion general en un tamano muy reducido.

El modelo cuenta con 772.845.888 parametros y se distribuye en un repositorio de 8,0 GB que agrupa multiples cuantizaciones estaticas (desde Q2_K hasta F16), lo que permite ejecutarlo en hardware muy modesto, incluidos portatiles sin GPU dedicada. Su relevancia practica radica en ofrecer un modelo conversacional de baja latencia y huella minima para despliegues en local, edge computing y prototipado rapido.

La informacion disponible es escasa: la model card solo indica que son cuantizaciones estaticas del modelo original y no detalla licencia, idiomas, contexto ni datos de entrenamiento, por lo que buena parte de las especificaciones figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5, transformer; detalles no confirmados) |
| Parametros totales | 772.845.888 (aproximadamente 0,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion v2, convertida desde Hugging Face) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la informacion proporcionada. La model card unicamente identifica el modelo como una conversion a GGUF del checkpoint inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1, con cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf).

El nombre del modelo original sugiere una fusion de diez modelos derivados de Qwen3.5-0.8B ("10in1") con fines de proposito general, pero no se especifican la tecnica de merge empleada (por ejemplo, SLERP, TIES, DARE o linear), el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno (el repositorio esta etiquetado como conversational).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere uso via API de inferencia.
- Razonamiento basico y generacion de codigo: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente conversacional local en equipos de sobremesa o portatiles: con cuantizaciones Q4_K_M o Q4_K_S el modelo cabe en pocos GB de memoria y puede ejecutarse en CPU mediante llama.cpp u Ollama, lo que permite prototipar chatbots sin depender de la nube.
- Clasificacion y enrutado de consultas en pipelines de atencion al cliente: su tamano reducido permite desplegar muchas instancias en paralelo para tareas de triaje, deteccion de intencion o generacion de respuestas cortas con baja latencia.
- Generacion de texto en entornos edge o dispositivos con recursos limitados: al disponer de cuantizaciones Q2_K y Q3_K, puede integrarse en aplicaciones de escritorio o moviles que requieran inferencia offline.
- Prototipado rapido de aplicaciones de IA generativa: los desarrolladores pueden evaluar el comportamiento conversacional de la familia Qwen3.5-0.8B antes de escalar a modelos mayores, usando el mismo formato GGUF y herramientas de despliegue estandar.
- Generacion de borradores o resumenes en aplicaciones de productividad: tareas de redaccion asistida de baja complejidad donde la velocidad y el coste importan mas que la precision maxima.
- Evaluacion comparativa de tecnicas de merge de modelos: al tratarse de un "10in1", sirve como referencia para investigar el efecto de la fusion de pesos en modelos pequenos y medir su impacto frente a los checkpoints originales.
- Despliegue en entornos con GPU de gama baja (por ejemplo, RTX 3060 o superiores): las cuantizaciones Q5_K_M o Q6_K ofrecen un equilibrio razonable entre calidad y memoria para inferencia interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en F16; alrededor de 0,6-1,2 GB en cuantizaciones Q4_K_M, Q5_K_M o Q6_K; menos de 0,6 GB en Q2_K o Q3_K (estimaciones basadas en los 772,8 M de parametros; no confirmadas por el autor).
- GPU recomendadas: no se especifican; por tamano, el modelo puede ejecutarse en cualquier GPU consumer con 2 GB o mas de VRAM, incluidas GTX 1650, RTX 3050, RTX 3060 o superiores. En GPUs de datacenter (A100, H100) el modelo estaria infrautilizado.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna; tambien es viable en CPU con llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (por ejemplo, llama-cpp-python o LM Studio). vLLM y TGI no soportan GGUF de forma nativa; requeririan los pesos originales en safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF | 0,77 B | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Qwen3.5-0.8B (base) | aproximadamente 0,8 B | no disponible | no disponible | safetensors / GGUF | Hugging Face (Qwen) |
| Llama 3.2 1B Instruct | 1,24 B | 128 K | Llama 3.2 Community License | safetensors / GGUF | Hugging Face (Meta) |
| Gemma 3 1B IT | 1 B | 32 K | Gemma Terms of Use | safetensors / GGUF | Hugging Face (Google) |

No se dispone de datos de benchmarks del modelo evaluado, por lo que la comparacion se limita a parametros, formato y disponibilidad. El modelo base Qwen3.5-0.8B es la referencia directa; Llama 3.2 1B y Gemma 3 1B son alternativas de tamano comparable en la categoria de modelos pequenos conversacionales.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un merge de modelos de la familia Qwen, es previsible que herede los sesgos del modelo base, pero no hay documentacion al respecto.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en modelos de 0,8 B el riesgo de alucinacion suele ser elevado en tareas factuales, aunque no hay datos confirmados para este checkpoint.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados; no debe asumirse un contexto largo ni un multilingue completo.
- Restricciones de licencia: la licencia no esta disponible en el repositorio, por lo que no se puede confirmar el uso comercial sin consultar la licencia del modelo original (inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1) y la de la familia Qwen3.5.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad; al tratarse de un merge no oficial, el comportamiento puede diferir del modelo base y no hay garantias de calidad. Las cuantizaciones muy agresivas (Q2_K, Q3_K_S) degradan notablemente la calidad en modelos pequenos.
- La model card no documenta el pipeline de inferencia ni la plantilla de chat recomendada; conviene verificar la del modelo base Qwen3.5-0.8B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF
- Modelo original: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
