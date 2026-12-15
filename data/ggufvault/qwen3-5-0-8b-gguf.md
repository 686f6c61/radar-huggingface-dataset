# ggufvault/Qwen3.5-0.8B-GGUF

## Resumen

Qwen3.5-0.8B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal Qwen/Qwen3.5-0.8B, publicada por el usuario ggufvault. El modelo base pertenece a la familia Qwen3.5 de Alibaba (linaje Qwen/Qwen3.5-0.8B-Base) y está diseñado para tareas de image-text-to-text, es decir, entrada conjunta de imagen y texto con salida de texto. Con 772.845.888 parámetros en los metadatos del Hub (la model card indica 873M), se trata de un modelo compacto orientado a despliegue local.

La relevancia de esta publicación radica en que ofrece cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, listas para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El repositorio incluye proyector multimodal (mmproj), plantilla de chat ChatML con soporte de herramientas y etiquetas think, y una calibración híbrida orientada a chat, tool calling, código y razonamiento matemático.

Al tratarse de una cuantización de un modelo de menos de mil millones de parámetros, su interés principal es la inferencia en hardware muy limitado (CPU, GPUs de gama baja, dispositivos de borde) manteniendo capacidades multimodales y de conversación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de visión) |
| Parametros totales | 772.845.888 (metadatos del Hub); 873M según la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticas); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para visión); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-0.8B, de la familia Qwen3.5, con arquitectura declarada Qwen3_5ForConditionalGeneration. Se trata de un modelo multimodal de tipo image-text-to-text: la plantilla Jinja2 incrustada en el GGUF incluye tokens especiales de visión (`vision_start`, `image_pad`, `vision_end`) y de vídeo (`video_pad`), lo que confirma soporte de entrada de imágenes y vídeo además de texto. No se dispone de detalles sobre el número de capas, dimensión oculta, mecanismo de atención ni si emplea alguna innovación como atención lineal o decodificación especulativa.

Respecto al entrenamiento del modelo base, la información disponible no detalla el número de tokens, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Lo que sí documenta esta publicación es el proceso de cuantización: conversión estática K-Quant mediante llama.cpp con el corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada busca preservar calidad en chat multi-turno, function/tool calling, razonamiento matemático y código.

## Capacidades

- Generación de texto conversacional con plantilla ChatML y modo de razonamiento (etiquetas think) listo para usar.
- Comprensión de imágenes y vídeo (pipeline image-text-to-text, tokens de visión y vídeo en la plantilla de chat, archivo mmproj incluido).
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con funciones y parámetros estructurados.
- Razonamiento matemático y de cadena de pensamiento, reforzado en la calibración con gsm8k.
- Generación de código, con instrucciones de Python incluidas en el corpus de calibración.
- Conversación multi-turno con roles system/user/assistant.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatibilidad con endpoints y runtimes locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Asistente local en equipos de sobremesa: el modelo puede ejecutarse con llama.cpp u Ollama en una CPU moderna o GPU de gama baja gracias a sus cuantizaciones Q4_K_M/Q5_K_M, ofreciendo chat conversacional sin conexión a la nube.
- Descripción y análisis de imágenes en dispositivos de borde: con el proyector mmproj incluido, puede procesar fotografías y responder preguntas sobre su contenido en aplicaciones de accesibilidad, clasificación visual o extracción de información de capturas.
- Automatización de atención al cliente con tool calling: la plantilla de chat soporta function calling, lo que permite conectar el modelo a APIs internas (consultas de pedidos, estado de tickets) mediante el formato `<tool_call>`.
- Prototipado rápido de agentes: su tamaño reducido permite iterar sobre flujos multi-paso y validar prompts y herramientas en local antes de escalar a modelos mayores.
- Asistencia educativa en matemáticas: la calibración con gsm8k y el modo de razonamiento con etiquetas think lo hacen adecuado para explicar problemas paso a paso en entornos sin conectividad.
- Generación y revisión de fragmentos de código en editores locales: integrable en LM Studio o Jan para autocompletado y explicación de código Python en estaciones de trabajo con recursos limitados.
- Evaluación y benchmarking de cuantizaciones: el repositorio incluye la etiqueta eval-results y distintas precisiones (Q8_0 a Q4_K_M), útil para medir la degradación de calidad frente al modelo base en tareas de visión y chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `eval-results` y el corpus de calibración, pero no incluye tablas con métricas (MMLU, HumanEval, GSM8K u otras) ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~0,8B parámetros, las cuantizaciones Q4_K_M y Q5_K_M ocupan del orden de 0,5-0,7 GB de pesos; Q8_0 se aproxima a 0,9-1 GB. El proyector mmproj añade una cantidad adicional no especificada en la información disponible.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; también funciona en CPU. No se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (GTX 1060 6GB, RTX 3050, RTX 4060, RTX 4090) e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card. El repositorio está etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base Qwen/Qwen3.5-0.8B (safetensors, sin cuantizar) sería la alternativa directa para entornos con más memoria, y el repositorio ggufvault/Qwen3.5-0.8B-i1-GGUF ofrece cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M) para quienes prioricen menor tamaño. No se han facilitado cifras de parámetros, contexto o rendimiento de otras familias (Llama, Gemma, Phi) para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo pequeño, es esperable una menor robustez frente a prompts ambiguos, aunque no hay datos que lo confirmen.
- Riesgo de alucinación: no cuantificado; los modelos de menos de mil millones de parámetros suelen presentar mayor tasa de errores factuales, especialmente en modo de razonamiento.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; conviene conservar el aviso de licencia y el reconocimiento al modelo base Qwen/Qwen3.5-0.8B.
- Caveats para producción: las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de precisión frente al modelo base; para tareas sensibles a exactitud (visión fina, matemáticas complejas) se recomienda Q8_0 o el modelo sin cuantizar. La model card no documenta evaluación de la degradación por cuantización.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación.
- La model card está truncada en la información proporcionada; pueden existir secciones adicionales (instrucciones de ejecución, notas de evaluación) no recogidas aquí.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Linaje upstream (Base): https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Cuantizaciones iMatrix alternativas: https://huggingface.co/ggufvault/Qwen3.5-0.8B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python Code Instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
