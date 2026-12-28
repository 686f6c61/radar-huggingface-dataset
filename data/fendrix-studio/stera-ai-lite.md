# Fendrix-Studio/Stera-AI-Lite

## Resumen

Stera-AI-Lite (también publicado como Stera AI Version 16.0.2) es un modelo multimodal de vision-lenguaje desarrollado por Fendrix-Studio, un equipo sin animo de lucro con sede en Francia. Se distribuye como fine-tuning del modelo base Qwen/Qwen3-VL-4B-Instruct y esta orientado a generacion de texto, codigo y analisis de imagenes en entornos conversacionales.

El modelo se publica exclusivamente en formato GGUF cuantizado, con dos ficheros: el modelo de lenguaje en Q4_K_M y un proyector visual en F16 (`mmproj`), lo que facilita su despliegue en equipos de consumo mediante LM Studio, llama.cpp u Ollama. Los metadatos del Hub registran 1.720.574.976 parametros en los pesos y un repositorio de 15,1 GB, con 4.381 descargas y 10 likes en el momento de la consulta.

Su relevancia radica en ofrecer capacidades de vision y generacion de codigo en un paquete de ~2B parametros activos con licencia Apache 2.0, pensado para ejecucion local. No obstante, la informacion publicada por el autor es escasa en cuanto a datos de entrenamiento, contexto e idiomas, y los benchmarks presentados se etiquetan explicitamente como "estimated".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tuning de Qwen/Qwen3-VL-4B-Instruct; arquitectura transformer multimodal con proyector visual) |
| Parametros totales | 1.720.574.976 (metadatos del Hub; la model card se refiere al modelo como "2B") |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje) y F16 (proyector visual `mmproj`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Pipeline | no disponible |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Tamano del repositorio | 15,1 GB |
| Fecha de creacion | 2026-10-28 |
| Ultima actualizacion | 2026-12-27 |

## Arquitectura y entrenamiento

Stera-AI-Lite es un fine-tuning del modelo Qwen/Qwen3-VL-4B-Instruct, un transformer multimodal de la familia Qwen3-VL con capacidad de vision-lenguaje. La distribucion se realiza en dos artefactos GGUF: `model-Stera_Lite_V16-Q4_K_M.gguf` para el modelo de lenguaje y `mmproj-Stera_Lite_V16-f16.gguf` para el proyector visual, que es obligatorio para el analisis de imagenes. La model card no detalla la arquitectura interna, el numero de capas, la dimension de atencion ni si se emplea atencion lineal o decodificacion especulativa.

No se ha publicado informacion sobre el corpus de entrenamiento, el numero de tokens utilizados, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otro tipo de ajuste por preferencias. Tampoco se documenta el procedimiento de cuantizacion ni la calibracion empleada para Q4_K_M. El autor describe el modelo como "un modelo multimodal personal entrenado y desarrollado por Fendrix Studio", sin mas detalle tecnico.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (tag `conversational`).
- Generacion y asistencia de codigo (tag `code`).
- Comprension de imagenes mediante el proyector visual F16, que debe cargarse junto al modelo de lenguaje.
- Capacidades de agente y tareas agenticas, segun los benchmarks estimados publicados por el autor (DeepSWE 1.1, SWE-bench Pro, Toolathlon Verified).
- Uso de herramientas y function calling: inferido de las metricas de "Real-world tool use" y "Toolathlon Verified", aunque no se documenta el formato exacto de tool calling.
- Compatibilidad con endpoints y text-generation-inference (tags `endpoints_compatible` y `text-generation-inference`).
- Capacidades multilingues: no disponible (la model card no documenta idiomas; existe una metrica "SWE-bench Multilingual" en los benchmarks estimados, pero no especifica que idiomas cubre).
- Capacidades especiales (modo razonamiento, audio, thinking mode): no disponible.

## Casos de uso

- Asistente de vision para escritorio: el modelo puede analizar capturas de pantalla, diagramas o imagenes y responder en texto, cargando conjuntamente el GGUF Q4_K_M y el `mmproj` F16 en LM Studio. Es adecuado por su tamano reducido y su empaquetado GGUF listo para uso local.
- Generacion de codigo en local: con soporte de codigo y metricas de agentic coding, puede integrarse en editores o entornos de desarrollo para autocompletado y generacion de funciones sin enviar datos a la nube.
- Automatizacion de tareas con herramientas: las metricas de Toolathlon Verified y SWE-bench Pro indican que el modelo esta orientado a agentes que invocan herramientas; puede emplearse en pipelines de automatizacion simples donde la latencia y el coste importen mas que la precision maxima.
- Prototipado rapido de aplicaciones multimodales: al ser un fine-tuning del base Qwen3-VL-4B-Instruct con licencia Apache 2.0, es apto para experimentar con interfaces de vision-lenguaje en entornos de investigacion o docencia.
- Clasificacion y descripcion de imagenes en batch: el proyector visual F16 permite describir o etiquetar imagenes localmente, util para catalogacion de archivos o moderacion basica sin dependencia de APIs externas.
- Evaluacion comparativa de agentes: dado que el autor publica metricas estimadas frente a Qwen3-32B, DeepSeek-V4-Flash y Claude Opus 5, el modelo sirve como referencia de linea base en experimentos academicos de agentes de codigo.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse en local via llama.cpp o LM Studio, encaja en escenarios donde no se permite enviar datos a servicios en la nube.

## Benchmarks y rendimiento

Los datos publicados por el autor se presentan explicitamente como "Estimated Performance Benchmarks" y no se detalla la metodologia de estimacion. Se reproducen tal cual:

| Metrica / Benchmark | Stera-AI-Lite (2B) | Qwen3-32B | DeepSeek-V4-Flash | Claude Opus 5 |
|---|---:|---:|---:|---:|
| Agentic coding (DeepSWE 1.1) | 15,4 | 31,5 | 54,4 | 57,2 |
| Agentic coding (SWE-bench Pro) | 18,6 | 55,8 | 56,0 | 58,1 |
| Multilingual software engineering (SWE-bench Multilingual) | 24,1 | 75,8 | -- | 79,4 |
| Repo-level code generation (NL2Repo-Bench) | 16,3 | 41,1 | 54,2 | 50,8 |
| Long-horizon office work (CoWorkBench) | 22,7 | 65,1 | 45,1 | 71,3 |
| Professional job tasks (JobBench) | 16,2 | 27,6 | 41,3 | 39,8 |
| Frontier agentic tasks (Agents' Last Exam) | 14,5 | 33,6 | -- | 38,5 |
| Real-world tool use (Toolathlon Verified) | 25,9 | 50,6 | 70,3 | 73,1 |

No se han publicado resultados de benchmarks verificables de MMLU, HumanEval, GSM8K ni evaluaciones de vision en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo de ~1,7B parametros en Q4_K_M suele requerir menos de 2 GB para los pesos, a lo que se anade el proyector visual F16 (`mmproj`) y el contexto KV; el autor no publica cifras concretas.
- GPU recomendadas: no disponible. La model card no especifica GPU de referencia.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el empaquetado GGUF Q4_K_M y el tamano del modelo, pero el autor no publica requisitos verificados.
- Opciones de despliegue: LM Studio (documentado por el autor), llama.cpp y Ollama (compatibles con GGUF + mmproj), ademas de text-generation-inference (mencionado en los tags). La aplicacion propietaria "Stera AI" figura como "coming soon".
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Vision | Disponibilidad |
|---|---|---|---|---|---|---|
| Stera-AI-Lite | 1,72B (metadatos) | no disponible | Apache 2.0 | GGUF | Si (mmproj F16) | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct (base) | ~4B | no disponible en la ficha | Apache 2.0 (segun Qwen) | safetensors, GGUF | Si | Hugging Face |
| Qwen3-32B (comparativa del autor) | 32B | no disponible | Apache 2.0 (segun Qwen) | safetensors, GGUF | No | Hugging Face |

La comparativa con DeepSeek-V4-Flash y Claude Opus 5 aparece unicamente en la tabla de benchmarks estimados del autor; sus datos de licencia, contexto y disponibilidad no se han incluido por no estar en la informacion proporcionada. No se dispone de comparativas independientes.

## Limitaciones y advertencias

- Los benchmarks publicados por el autor estan etiquetados como "estimated" y no se documenta metodologia, prompts ni configuracion de evaluacion; deben tratarse con cautela y no como resultados verificados.
- La model card no documenta datos de entrenamiento ni composicion del dataset: no es posible evaluar sesgos ni contaminacion de benchmarks.
- No se especifica la longitud de contexto ni los idiomas soportados; el uso en produccion con conversaciones largas o idiomas distintos del ingles requiere validacion propia.
- El proyecto lo desarrolla un equipo de menores de 17 anos sin animo de lucro, sin soporte empresarial ni garantias de mantenimiento a largo plazo.
- La distribucion se limita a Q4_K_M y F16 (mmproj); no hay safetensors ni otras cuantizaciones, lo que limita el ajuste fino y el despliegue en servidores con requisitos de precision.
- El proyector visual `mmproj` es obligatorio y debe cargarse junto al modelo; si se omite, no habra capacidad de vision.
- La aplicacion "Stera AI" figura como "coming soon": el flujo documentado para texto y vision depende de LM Studio o de herramientas GGUF compatibles.
- Riesgo de alucinacion: no se ha evaluado de forma especifica en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; revise el texto completo de la licencia antes de redistribuir el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Fendrix-Studio/Stera-AI-Lite
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Web de Fendrix Studio: https://fendrixstudio.netlify.app/
- Pagina de la aplicacion Stera AI (coming soon): https://stera-ai-fendrix-studio.netlify.app/
- LM Studio: https://lmstudio.ai/
- Video demo Stera OS: https://huggingface.co/Fendrix-Studio/Stera-AI/resolve/main/Stera%20OS.mp4
