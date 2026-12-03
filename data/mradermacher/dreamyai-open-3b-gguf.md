# mradermacher/DreamyAI-Open-3B-GGUF

## Resumen

DreamyAI-Open-3B es un modelo de lenguaje de 3.212.749.888 parámetros (aproximadamente 3,2 mil millones) desarrollado por Sepeix y publicado en Hugging Face bajo licencia CC-BY-SA-4.0. La ficha que nos ocupa corresponde a la versión cuantizada en formato GGUF elaborada por mradermacher, un conocido generador de cuantizaciones estáticas para llama.cpp, lo que permite ejecutar el modelo en hardware de consumo sin necesidad de GPU de datacenter.

El modelo está etiquetado por su autor como orientado a generación de texto conversacional, razonamiento, tool calling y generación de código, y se distribuye con la arquitectura declarada "llama" en la model card. Al tratarse de una cuantización, la información técnica disponible se limita a lo que el autor original expone; no se detallan en la información proporcionada datos como longitud de contexto, composición del dataset de entrenamiento ni resultados de benchmarks.

Su relevancia práctica radica en que ofrece un modelo de 3B con etiquetas de tool calling y razonamiento en un rango de tamaño que cabe en GPUs de consumo (desde 1,5 GB en Q2_K hasta 6,5 GB en f16), lo que lo hace útil para prototipado local, asistentes embebidos y pipelines con recursos limitados. No obstante, la ausencia de benchmarks publicados y de documentación detallada obliga a validarlo empíricamente antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | llama (según tags de la model card) |
| Parámetros totales | 3.212.749.888 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como de arquitectura "llama", lo que en la práctica implica un transformer decoder-only con atención multi-cabeza estándar, aunque no se detallan en la información proporcionada el número de capas, dimensiones ocultas, número de cabezas ni el mecanismo exacto de atención (por ejemplo, si emplea GQA o atención lineal). Tampoco se especifica la longitud de contexto nativa del modelo base.

En cuanto al entrenamiento, la información disponible no incluye el número de tokens utilizados, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. Las etiquetas de la model card (reasoning, tool-calling, coding, conversational) sugieren que el autor realizó algún tipo de ajuste instructivo orientado a estas capacidades, pero no se aportan detalles verificables sobre el proceso. La cuantización de mradermacher es estática (quantize_version 2, output_tensor_quantised 1) y se generó a partir de los pesos en formato HF del modelo base Sepeix/DreamyAI-Open-3B.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta "conversational".
- Razonamiento (etiqueta "reasoning"), aunque sin benchmarks que cuantifiquen su nivel.
- Tool calling / function calling, según la etiqueta "tool-calling".
- Generación de código, según la etiqueta "coding".
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible, aunque la combinación de tool calling y reasoning lo hace plausible.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en inglés ejecutándose en una GPU de consumo con la cuantización Q4_K_M (2,1 GB), adecuado para prototipos de chatbots sin conexión a la nube.
- Automatización de tareas con tool calling: gracias a su etiqueta de tool-calling, puede integrarse en flujos donde el modelo decida qué función invocar (por ejemplo, consultas a APIs internas), aunque requiere validación empírica de la fiabilidad de las llamadas.
- Generación de código asistida en entornos con recursos limitados: útil para autocompletado o generación de fragmentos en editores locales, donde un modelo de 3B cuantizado a Q5_K_M (2,4 GB) ofrece un equilibrio razonable entre calidad y huella de memoria.
- Razonamiento paso a paso en pipelines de agentes: su etiqueta de reasoning permite emplearlo como componente de un sistema mayor que descompone tareas, siempre que se valide su tasa de acierto en el dominio concreto.
- Despliegue en dispositivos edge o embebidos: las cuantizaciones Q2_K (1,5 GB) y Q3_K_S (1,6 GB) permiten ejecución en hardware con poca VRAM o incluso CPU, para tareas de clasificación o generación breve.
- Educación e investigación: modelo ligero para experimentar con técnicas de cuantización, evaluación de tool calling o estudio de sesgos en modelos pequeños, dado su bajo coste de inferencia.
- Filtrado y resumen de texto en inglés: con contexto limitado (no documentado), puede usarse para tareas de resumen de documentos cortos en pipelines de preprocesamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo GGUF más overhead. Q4_K_M (2,1 GB) requiere en torno a 3-4 GB de VRAM; Q8_0 (3,5 GB) en torno a 4,5-5 GB; f16 (6,5 GB) en torno a 7-8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. Para f16, se recomienda 8 GB o más (RTX 3070/4060 Ti en adelante).
- Cabe en GPU de consumo: sí, en todas las cuantizaciones; incluso Q2_K y Q3_K_S pueden ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que se recomienda usar el modelo base en safetensors para esos motores.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DreamyAI-Open-3B (esta ficha) | 3,2B | no disponible | CC-BY-SA-4.0 | GGUF, safetensors | Etiquetas de tool calling y reasoning; sin benchmarks publicados |
| Llama 3.2 3B Instruct | 3,2B | 128k | Llama 3.2 Community License | GGUF, safetensors | Ampliamente validado, benchmarks publicados, multilingüe |
| Qwen2.5 3B Instruct | 3,1B | 32k | Apache 2.0 | GGUF, safetensors | Buen rendimiento en código y matemáticas, multilingüe |
| Phi-3.5-mini | 3,8B | 128k | MIT | GGUF, safetensors | Fuerte en razonamiento y código, benchmarks publicados |

La comparativa se basa en características generales de modelos de tamaño similar; no se dispone de datos de rendimiento de DreamyAI-Open-3B para una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de su rendimiento en MMLU, HumanEval, GSM8K ni otras pruebas, lo que impide compararlo objetivamente con alternativas.
- Idiomas: solo inglés declarado; su uso en castellano u otros idiomas no está garantizado y probablemente degrade la calidad.
- Longitud de contexto desconocida: no se documenta la ventana de contexto, lo que limita su uso en tareas que requieran contexto largo sin validación previa.
- Riesgo de alucinación: como todo modelo de 3B, la tasa de alucinación es previsiblemente alta en tareas de conocimiento factual; requiere verificación en producción.
- Sesgos: no se documentan evaluaciones de sesgo; los modelos pequeños entrenados con datos no filtrados pueden reproducir estereotipos.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Tool calling no verificado: la etiqueta existe, pero no hay documentación sobre el formato de llamadas ni su fiabilidad; es necesario probarlo antes de integrarlo en agentes.
- Modelo cuantizado: las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad; para producción se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/DreamyAI-Open-3B-GGUF
- Modelo base: https://huggingface.co/Sepeix/DreamyAI-Open-3B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/DreamyAI-Open-3B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#DreamyAI-Open-3B-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
