# mradermacher/PhigRange-2.7B-slerp-GGUF

## Resumen

PhigRange-2.7B-slerp-GGUF es la versión cuantizada en formato GGUF del modelo PhigRange-2.7B-slerp, un merge de modelos de la familia Phi-2 realizado con la técnica SLERP mediante mergekit y lazymergekit. El repositorio lo publica mradermacher, un conocido cuantizador de la comunidad de Hugging Face que distribuye versiones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles. El modelo original lo desarrolla johnsnowlabs y combina los pesos de liminerity/Phigments12 y rhysjones/phi-2-orange-v2.

El modelo cuenta con 2.779.683.840 parámetros (aproximadamente 2,7 mil millones), lo que lo sitúa en la categoría de modelos pequeños optimizados para inferencia en hardware de consumo. Al tratarse de un merge de Phi-2, hereda la arquitectura transformer decoder-only de Microsoft, con un contexto nativo de 2.048 tokens en la familia original, aunque este dato no se confirma en la información disponible para este merge concreto.

La relevancia de esta ficha radica en que ofrece un modelo compacto en formato GGUF con 11 niveles de cuantización distintos (desde Q2_K de 1,2 GB hasta f16 de 5,7 GB), lo que permite desplegarlo en GPUs de consumo modestas o incluso en CPU. Es un ejemplo típico de modelo comunitario derivado de Phi-2, útil para experimentación y prototipado rápido en inglés, aunque sin benchmarks publicados ni licencia claramente especificada en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Phi-2, merge SLERP) |
| Parametros totales | 2.779.683.840 (2,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la familia Phi-2 usa 2.048 tokens, no confirmado para este merge) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (también existe el modelo base en safetensors en johnsnowlabs/PhigRange-2.7B-slerp) |

## Arquitectura y entrenamiento

El modelo es el resultado de un merge de tipo SLERP (Spherical Linear Interpolation) realizado con mergekit y lazymergekit sobre dos modelos derivados de Phi-2: liminerity/Phigments12 y rhysjones/phi-2-orange-v2. La técnica SLERP interpola esféricamente los tensores de pesos de ambos modelos padre, produciendo un modelo híbrido que combina características de ambos sin necesidad de entrenamiento adicional. No se trata, por tanto, de un modelo entrenado desde cero ni de un fine-tuning, sino de una fusión de pesos.

La arquitectura subyacente es la de Phi-2 de Microsoft: un transformer decoder-only de 2,7 mil millones de parámetros con atención multi-cabeza estándar. No se dispone de información sobre el número de tokens de entrenamiento de los modelos padre, la composición del dataset ni si hubo fases de RLHF o DPO en su alineamiento. Tampoco se documentan innovaciones técnicas específicas en la model card más allá del propio proceso de merge.

## Capacidades

- Generación de texto en inglés: el modelo está etiquetado únicamente con el idioma `en`, por lo que su uso principal es la generación de texto en inglés.
- Razonamiento y conocimiento general: al derivar de Phi-2, hereda parcialmente las capacidades de razonamiento y conocimiento del modelo original de Microsoft, aunque el merge puede alterar su comportamiento.
- Generación de código: Phi-2 fue entrenado con datos de código, por lo que es esperable cierta competencia en programación, no verificada para este merge concreto.
- Matemáticas: capacidades básicas de razonamiento matemático heredadas de la familia Phi-2, sin benchmarks que lo confirmen.
- Tool calling / function calling: no disponible; no se documenta soporte nativo.
- Soporte de agentes y multi-step reasoning: no disponible; no se documenta.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Prototipado rápido de chatbots en inglés: el modelo cabe en cuantizaciones Q4_K_M de 1,8 GB, lo que permite desplegarlo en una GPU de consumo como una RTX 3060 o incluso en CPU con llama.cpp para pruebas de concepto de asistentes conversacionales.
- Generación de texto en aplicaciones de escritorio: al ser un GGUF pequeño, puede integrarse en aplicaciones locales (por ejemplo, vía Ollama) para autocompletado, resumen o redacción asistida sin depender de la nube.
- Experimentación con técnicas de merge: investigadores interesados en evaluar el efecto de SLERP sobre modelos Phi-2 pueden usar este modelo como caso de estudio comparándolo con sus modelos padre.
- Fine-tuning ligero sobre el modelo base: el repositorio original en safetensors (johnsnowlabs/PhigRange-2.7B-slerp) permite partir de los pesos completos para aplicar LoRA o QLoRA en tareas específicas en inglés.
- Educación y divulgación: útil para demostrar el flujo completo de cuantización GGUF y despliegue local en talleres o tutoriales sobre IA open source.
- Generación de código asistida en entornos con recursos limitados: si se confirma su competencia en código (heredada de Phi-2), podría usarse como autocompletado local en editores, aunque sin garantías por falta de benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,2 GB (Q2_K) y 5,7 GB (f16); las cuantizaciones recomendadas Q4_K_M (1,8 GB) y Q5_K_M (2,1 GB) son las más equilibradas.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre para cuantizaciones Q4/Q5; una RTX 3060, RTX 4060, GTX 1660 o similar es suficiente. Para f16 se recomienda una GPU con 6 GB o más.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU de consumo modernas, e incluso en iGPUs con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| PhigRange-2.7B-slerp-GGUF | 2,7B | no disponible | no disponible | GGUF | Hugging Face |
| microsoft/phi-2 | 2,7B | 2.048 | MIT (modelo original) | safetensors | Hugging Face |
| rhysjones/phi-2-orange-v2 | 2,7B | 2.048 (heredado) | no disponible | safetensors | Hugging Face |
| liminerity/Phigments12 | 2,7B | no disponible | no disponible | safetensors | Hugging Face |

La comparativa se limita a los modelos padre del merge, ya que no se dispone de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría. El modelo original phi-2 de Microsoft es la referencia natural por tamaño y arquitectura, pero las diferencias de rendimiento con este merge no están documentadas.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de Phi-2, es probable que herede sesgos presentes en los datos de entrenamiento del modelo original; no se documentan evaluaciones de sesgo para este merge.
- Riesgo de alucinación: como todo modelo de 2,7B, presenta un riesgo elevado de generar información incorrecta o inventada, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: el modelo está etiquetado solo en inglés y el contexto no está confirmado; la familia Phi-2 usa 2.048 tokens, insuficiente para tareas que requieran ventanas largas.
- Restricciones de licencia: la licencia no está especificada en el repositorio, lo que impide confirmar si el uso comercial está permitido. Es imprescindible verificar la licencia del modelo base original antes de usarlo en producción.
- Caveat de producción: al ser un merge SLERP sin benchmarks publicados, su calidad es incierta y puede degradarse respecto a los modelos padre en determinadas tareas. No se recomienda para producción sin una evaluación previa.
- El repositorio tiene muy pocas descargas (255) y cero likes, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PhigRange-2.7B-slerp-GGUF
- Modelo base: https://huggingface.co/johnsnowlabs/PhigRange-2.7B-slerp
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/PhigRange-2.7B-slerp-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#PhigRange-2.7B-slerp-GGUF
- Modelo padre 1: https://huggingface.co/liminerity/Phigments12
- Modelo padre 2: https://huggingface.co/rhysjones/phi-2-orange-v2
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ del cuantizador: https://huggingface.co/mradermacher/model_requests
