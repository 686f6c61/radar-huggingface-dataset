# Fendrix-Studio/Stera-AI

## Resumen

Stera-AI es un modelo multimodal (visión-lenguaje) publicado por Fendrix Studio, un equipo no lucrativo francés formado por menores de 17 años. Se distribuye como un ajuste sobre Qwen/Qwen3-VL-4B-Instruct, el modelo de visión-lenguaje de 4B parámetros de Alibaba Qwen, y se ofrece únicamente en formato GGUF cuantizado (Q4_K_M para el modelo de lenguaje y F16 para el proyector visual), lo que lo orienta a inferencia local en hardware de consumo mediante LM Studio o llama.cpp.

El modelo declara 4.022.468.096 parámetros totales (4B) y se presenta como un modelo personal de la组织, con versiones numeradas (la ficha corresponde a la versión 14.0.8, actualizada el 3 de diciembre de 2026). La model card incluye una tabla de benchmarks "estimados" frente a Qwen3-32B, DeepSeek-V4-Flash y Claude Opus 5, sin indicar metodología de evaluación, por lo que esos datos deben tratarse con cautela.

Su relevancia práctica es la de un modelo pequeño, multimodal y de licencia Apache 2.0 que puede ejecutarse en local con cuantización de 4 bits, útil para prototipos de análisis de imágenes y conversación en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), derivada de Qwen3-VL-4B-Instruct; detalles internos no disponibles |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje), F16 (proyector visual, mmproj) |
| Idiomas soportados | no disponible (la model card está en inglés; no se declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (model-Stera_V14-Q4_K_M.gguf, mmproj-Stera_V14-f16.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje de 4B parámetros. Stera-AI se distribuye con dos artefactos GGUF: el modelo de lenguaje cuantizado en Q4_K_M y un proyector visual (mmproj) en F16 que es necesario cargar para habilitar la comprensión de imágenes. No se especifica en la información disponible qué tipo de ajuste se aplicó sobre el modelo base (fine-tuning supervisado, DPO, RLHF u otro), ni el volumen o composición de los datos de entrenamiento.

Tampoco se documentan innovaciones técnicas propias, número de tokens de entrenamiento, ni detalles sobre la tokenizador o la ventana de contexto. La model card se limita a describir los ficheros incluidos y las formas de uso (aplicación propia "próximamente" y LM Studio), por lo que la mayor parte de las características arquitectónicas deben atribuirse al modelo base Qwen3-VL-4B-Instruct y no a este ajuste.

## Capacidades

- Generación de texto conversacional en formato chat (tag "conversational").
- Comprensión de imágenes: análisis visual y respuesta multimodal, siempre que se cargue el proyector mmproj en F16.
- Razonamiento y respuesta a preguntas sobre contenido visual y textual combinado.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que sugiere uso a través de APIs compatibles con el formato de chat.
- Capacidades de tool calling, agentes o razonamiento multi-paso: no documentadas en la información disponible (la model card incluye benchmarks de agentes, pero no confirma soporte funcional de herramientas).
- Capacidades multilingües: no disponibles; no se declara lista de idiomas.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Análisis de imágenes en local: cargando el modelo Q4_K_M junto con el mmproj F16 en LM Studio, se puede describir, clasificar o extraer información de capturas, fotos o documentos escaneados sin enviar datos a la nube.
- Asistente conversacional de escritorio: al ser un GGUF de ~3,3 GB, encaja en equipos con GPU modesta y permite un chatbot multi-turno con entrada de texto e imagen.
- Prototipado rápido de aplicaciones de visión: útil para validar ideas de producto (por ejemplo, un asistente que interpreta diagramas o gráficos) antes de invertir en modelos mayores.
- Procesamiento de documentación visual: extracción de texto y contexto de capturas de pantalla o formularios en flujos internos, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Educación y experimentación: modelo accesible para estudiantes e investigadores que quieran estudiar el comportamiento de un VLM de 4B cuantizado en hardware de consumo.
- Integración en pipelines con endpoints compatibles: al declararse compatible con endpoints, puede conectarse a servidores de inferencia que expongan una API de chat compatible, para tareas de moderación visual o generación asistida.
- Evaluación comparativa de cuantizaciones: sirve como banco de pruebas para medir la pérdida de calidad de Q4_K_M frente al modelo base en tareas de visión.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento "estimado" del autor. No se indica metodología, versión de evaluación ni fecha, por lo que los valores deben considerarse no verificados. Se reproducen a continuación tal como aparecen:

| Benchmark | Stera-AI (4B) | Qwen3-32B | DeepSeek-V4-Flash | Claude Opus 5 |
|---|---|---|---|---|
| Agentic coding (DeepSWE 1.1) | 21,8 | 31,5 | 54,4 | 57,2 |
| Agentic coding (SWE-bench Pro) | 31,2 | 55,8 | 56,0 | 58,1 |
| Multilingual software engineering (SWE-bench Multilingual) | 39,4 | 75,8 | -- | 79,4 |
| Repo-level code generation (NL2Repo-Bench) | 27,6 | 41,1 | 54,2 | 50,8 |
| Long-horizon office work (CoWorkBench) | 38,1 | 65,1 | 45,1 | 71,3 |
| Professional job tasks (JobBench) | 24,6 | 27,6 | 41,3 | 39,8 |
| Frontier agentic tasks (Agents' Last Exam) | 20,9 | 33,6 | -- | 38,5 |
| Real-world tool use (Toolathlon Verified) | 40,7 | 50,6 | 70,3 | 73,1 |

No se han publicado resultados de benchmarks verificables de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa aproximadamente 3,3 GB en total (repo de 3,3 GB); con overhead de contexto y el proyector F16, se recomienda al menos 5-6 GB de VRAM para una inferencia cómoda.
- GPU recomendadas: tarjetas consumer con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) y GPUs de datacenter (A100, H100) para mayor throughput; también puede ejecutarse en CPU con llama.cpp, a menor velocidad.
- Cabe en GPU de consumo: sí, en la mayoría de GPU con 6 GB o más de VRAM; en equipos con menos VRAM puede usarse offloading parcial a CPU.
- Opciones de despliegue: LM Studio (método documentado por el autor), llama.cpp y cualquier runtime compatible con GGUF y mmproj; la aplicación propia "Stera AI" está anunciada como "próximamente". No se documenta soporte de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Stera-AI | 4B | no disponible | Apache 2.0 | GGUF (Q4_K_M + mmproj F16) | Ajuste multimodal sobre Qwen3-VL-4B-Instruct |
| Qwen3-VL-4B-Instruct | 4B | no disponible en esta ficha | Apache 2.0 | safetensors (y GGUF comunitarios) | Modelo base original; referencia directa |
| Qwen3-32B | 32B | no disponible en esta ficha | Apache 2.0 | safetensors | Usado como referencia en la tabla del autor; no es multimodal |
| DeepSeek-V4-Flash | no disponible | no disponible | no disponible | no disponible | Referencia de la tabla del autor; datos no verificados |

La comparación más directa es con el propio Qwen3-VL-4B-Instruct, ya que Stera-AI es un ajuste del mismo. Para tareas de visión en 4B, también serían comparables otros VLM pequeños de la familia Qwen2.5-VL o Llava, aunque no se dispone de datos de rendimiento de Stera-AI frente a ellos en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks de la model card están etiquetados como "estimados" y no incluyen metodología; no deben usarse para decisiones de producción sin verificación independiente.
- Al ser un ajuste de un modelo de 4B, es esperable una capacidad de razonamiento y codificación inferior a modelos de 30B o superiores, como refleja la propia tabla del autor.
- Riesgo de alucinación inherente a los modelos de lenguaje pequeños, especialmente en tareas de visión con imágenes ambiguas o de baja calidad.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento en contextos largos; la longitud de contexto es desconocida.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; es un proyecto no lucrativo de un equipo de menores.
- El formato GGUF Q4_K_M introduce pérdida de precisión frente al modelo base en safetensors; para tareas sensibles conviene evaluar FP16/BF16 del modelo original.
- La aplicación propia "Stera AI" está marcada como "próximamente"; el único método de uso documentado y estable es LM Studio.
- No hay información sobre tool calling o soporte de agentes, pese a que la tabla de benchmarks incluya métricas de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fendrix-Studio/Stera-AI
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Web de Fendrix Studio: https://fendrixstudio.netlify.app/
- Aplicación Stera AI (anunciada, próximamente): https://stera-ai-fendrix-studio.netlify.app/
- LM Studio: https://lmstudio.ai/
