# ggufvault/OpenFrogNano-4B-GGUF

## Resumen

OpenFrogNano-4B-GGUF es la versión cuantizada del modelo multimodal Tiiny/OpenFrogNano-4B, generada por ggufvault mediante llama.cpp en formato GGUF con cuantizaciones estáticas de tipo K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M). El modelo base deriva, según la model card, de la línea upstream Qwen/Qwen3.5-4B y utiliza la arquitectura Qwen3_5ForConditionalGeneration, con capacidad de entrada imagen-texto (pipeline image-text-to-text) y soporte de visión mediante mmproj.

Con aproximadamente 4,2-4,54 mil millones de parámetros (según metadatos del Hub y model card), el modelo está pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con plantilla de chat ChatML compatible con modo razonamiento (etiquetas think) y function calling. La relevancia actual reside en que ofrece un modelo multimodal de tamaño contenido y licencia Apache 2.0, cuantizado y listo para ejecutar en hardware de consumo, con un corpus de calibración híbrido orientado a chat, tool calling, código y cadena de pensamiento.

La model card menciona entrenamiento con técnicas de refuerzo (DPPO, GRPO) y orientación a agentes de tipo swe-agent, aunque no se detallan cifras de tokens de entrenamiento ni resultados numéricos de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal imagen-texto) |
| Parámetros totales | 4.205.751.296 según metadatos del Hub; 4,54B según la model card |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticos); variantes IQ adicionales en repositorio separado i1-GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para visión) |

## Arquitectura y entrenamiento

El modelo base Tiiny/OpenFrogNano-4B emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que acepta entradas de texto e imagen (y referencias a vídeo en la plantilla de chat) mediante tokens especiales de visión (vision_start, image_pad, video_pad, vision_end). El repositorio GGUF incluye archivos mmproj para el proyector multimodal, lo que permite usar el modelo en el ecosistema llama.cpp con soporte de visión.

Esta versión concreta no ha sido entrenada por ggufvault, sino cuantizada a partir del modelo base. La cuantización se realizó con llama.cpp mediante K-Quants estáticos sobre un corpus de calibración denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de mezclar chat multiturno, tool calling, razonamiento matemático y código. La model card del modelo base menciona técnicas de reinforcement learning (DPPO, GRPO) y orientación a swe-agent, pero no se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset original ni detalles del pipeline RLHF/DPO.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML y modo razonamiento (etiquetas think).
- Comprensión de imágenes en tareas imagen-texto (pipeline image-text-to-text) con soporte de mmproj en llama.cpp.
- Soporte de tool calling / function calling mediante formato de herramientas en el prompt y etiquetas tool_call.
- Orientación a agentes de software (swe-agent) según las etiquetas del modelo, aunque sin benchmarks publicados en la información disponible.
- Razonamiento matemático y de cadena de pensamiento, reflejado en el corpus de calibración (GSM8K).
- Generación de código Python, reflejado en el corpus de calibración.
- Referencias a entrada de vídeo en la plantilla de chat (video_pad), aunque no se confirma su rendimiento.
- Capacidades multilingües: solo inglés declarado (en).

## Casos de uso

- Despliegue local en estación de trabajo para asistente multimodal: ejecutar el GGUF con el mmproj correspondiente en llama.cpp u Ollama permite describir imágenes, responder preguntas sobre capturas o diagramas y mantener conversaciones en inglés sin depender de la nube.
- Automatización de soporte técnico en inglés: la plantilla ChatML y el soporte de tool calling permiten construir asistentes que consultan APIs o bases de conocimiento mediante function calling en respuestas multi-turno.
- Generación y revisión de código Python en local: el corpus de calibración incluye instrucciones de código y el modelo base está orientado a tareas de agente de software, útil para autocompletar, explicar o refactorizar fragmentos en entornos con privacidad de datos.
- Prototipado de agentes de software: con las etiquetas swe-agent y el formato de tool calling, se puede integrar en bucles de agente que invocan herramientas y razonan en varios pasos, siempre validando resultados por la falta de benchmarks publicados.
- Análisis de documentos con imágenes: extraer información de capturas, gráficos o tablas en flujos de trabajo locales mediante la entrada de imagen y el proyector mmproj.
- Educación y prototipado de razonamiento matemático: usar el modo pensamiento (etiquetas think) para generar explicaciones paso a paso en problemas de matemáticas de nivel escolar, con el modelo ejecutado en GPU de consumo con cuantización Q4_K_M.
- Integración en LM Studio, Jan u Open WebUI como backend GGUF para pruebas de usabilidad y evaluación cualitativa antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card referencia una imagen de rendimiento del modelo base (benchmark_overview.png) sin incluir cifras numéricas en el texto, por lo que no se pueden presentar valores de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF ocupa 14,9 GB en total con todas las cuantizaciones; un Q4_K_M de un modelo de ~4,5B suele situarse en torno a 2,5-3 GB de pesos, Q8_0 en torno a 4,5-5 GB, más el proyector mmproj para visión (no se indican tamaños exactos en la información disponible).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPU de consumo con 6-8 GB de VRAM en cuantizaciones Q4_K_M o Q5_K_M, y en 8-12 GB para Q8_0 con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card; también compatible con endpoints (etiqueta endpoints_compatible) y con transformers para el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFrogNano-4B-GGUF | 4,2-4,54B | no disponible | Sí (imagen/vídeo en plantilla) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (upstream citado) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Tiiny/OpenFrogNano-4B (base) | 4,54B | no disponible | Sí | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de otras alternativas cuantizadas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara inglés como idioma soportado; el rendimiento en castellano u otros idiomas no está garantizado.
- No hay benchmarks numéricos publicados para el modelo base ni para las cuantizaciones; la calidad real debe validarse empíricamente.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de precisión respecto al modelo original, especialmente sensible en tareas de código y matemáticas.
- Riesgo de alucinación inherente a modelos de ~4B, agravado en modo razonamiento si no se aplica verificación de salidas.
- La model card no detalla la longitud de contexto efectiva ni el impacto de las cuantizaciones en el contexto.
- El uso comercial está permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base Tiiny/OpenFrogNano-4B y de Qwen/Qwen3.5-4B.
- La plantilla de chat rechaza imágenes en mensajes de sistema y vídeos en mensajes de sistema; tenerlo en cuenta al construir pipelines.
- El repositorio incluye mmproj para visión, pero no se documenta en la información disponible el procedimiento exacto de carga en cada runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/OpenFrogNano-4B-GGUF
- Modelo base: https://huggingface.co/Tiiny/OpenFrogNano-4B
- Upstream citado: https://huggingface.co/Qwen/Qwen3.5-4B
- Variantes iQuant: https://huggingface.co/ggufvault/OpenFrogNano-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
