# ggufvault/GameScaling-2B-S3-i1-GGUF

## Resumen

GameScaling-2B-S3-i1-GGUF es una cuantización en formato GGUF del modelo THUSI-Lab/GameScaling-2B-S3, un modelo de 2,72 mil millones de parámetros derivado de la familia Qwen3.5 (concretamente de Qwen/Qwen3.5-2B) mediante entrenamiento continuado (continued pretraining) orientado a agentes de juego y agentes encarnados (embodied agents) que operan con teclado y ratón. Lo publica el usuario ggufvault, que genera cuantizaciones GGUF optimizadas con calibración iMatrix para su despliegue local.

El modelo resuelve el problema de disponer de un agente ligero capaz de interpretar observaciones visuales del entorno de juego (entrada image-text-to-text) y emitir acciones de control, manteniendo además capacidades conversacionales y de tool calling heredadas de Qwen3.5. Su relevancia radica en que permite ejecutar un agente multimodal de 2,72B en hardware de consumo mediante llama.cpp, Ollama o LM Studio, con cuantización IQ4_XS y plantilla ChatML lista para modo thinking.

La ficha describe la variante cuantizada i1-GGUF; los datos de arquitectura, entrenamiento y benchmarks provienen de la model card del repositorio de cuantización y de las referencias al modelo base THUSI-Lab/GameScaling-2B-S3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 2.390.384.448 (metadatos Hub) / 2,72B según la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix, perfil tensor-protected kaggle_27b_q8); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repo ggufvault/GameScaling-2B-S3-GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 1,9 GB); librería declarada: transformers |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal capaz de procesar entradas de texto e imagen (pipeline image-text-to-text) con plantilla de chat ChatML de Qwen, preparada para modo thinking (etiquetas think). El modelo deriva de Qwen/Qwen3.5-2B y ha sido sometido a continued pretraining por THUSI-Lab para especializarlo en tareas de agente de juego y agente encarnado con control de teclado y ratón, según las etiquetas del repositorio. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La cuantización la realiza ggufvault con llama.cpp mediante cuantización no lineal compacta IQ* con protección de tensores de salida y embeddings en Q8_0. La calibración utiliza el corpus bartowski_v6 (GGUFVault v6 Hybrid, mezcla de chat, tool calling, código y chain-of-thought), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La plantilla Jinja2 de chat (7.125 caracteres) se copia del modelo base e incluye soporte de imagen y vídeo con tokens de visión.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML de Qwen.
- Procesamiento de entradas de imagen y vídeo (image-text-to-text) mediante tokens de visión.
- Modo thinking (razonamiento extendido) mediante etiquetas think en la plantilla.
- Tool calling / function calling con formato `<tool_call>` y bloque `<tools>` en el prompt de sistema.
- Agente de juego y agente encarnado: control de teclado y ratón en entornos de juego (OmniGameArena).
- Razonamiento matemático y generación de código (capacidades heredadas de Qwen3.5 y reforzadas por la calibración con GSM8K y código Python).
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Agente de juego autónomo en OmniGameArena: el modelo recibe capturas del entorno y emite acciones de teclado y ratón, aprovechando su entrenamiento específico en control de juego y su tamaño reducido para inferencia local.
- Automatización de pruebas de videojuegos: integrado en un bucle de observación-acción, permite generar secuencias de entrada para pruebas de regresión o exploración de escenarios sin intervención humana.
- Asistente conversacional local con visión: al soportar image-text-to-text y ChatML, puede gestionar conversaciones multi-turno con imágenes adjuntas en aplicaciones de escritorio mediante Ollama o LM Studio.
- Integración en pipelines de agentes con tool calling: el formato `<tool_call>` permite conectar el modelo a herramientas externas (APIs, scripts) en flujos de automatización de escritorio.
- Prototipado de agentes encarnados en robótica o simulación: su tamaño de 2,72B y cuantización IQ4_XS permiten desplegarlo en equipos con GPU de consumo para experimentación con políticas de control.
- Generación de código y razonamiento matemático asistido: la calibración con GSM8K y código Python lo hace adecuado para tareas de apoyo en scripts y resolución de problemas numéricos en local.
- Despliegue en entornos sin conexión: al ser GGUF con licencia Apache 2.0, puede ejecutarse en estaciones de trabajo aisladas con llama.cpp u Open WebUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card referencia figuras del modelo base THUSI-Lab/GameScaling-2B-S3 (pre-cuantización) mediante una imagen de demostración en OmniGameArena, pero no incluye tablas numéricas de MMLU, HumanEval, GSM8K ni métricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 1,9 GB; con cuantización IQ4_XS de 2,72B se estima un consumo de aproximadamente 2-3 GB de VRAM, aunque no se proporciona cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores, y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM, aunque no se confirma oficialmente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GameScaling-2B-S3-i1-GGUF | 2,72B | no disponible | Apache 2.0 | GGUF en HF (ggufvault) | Especializado en agentes de juego, multimodal |
| Qwen/Qwen3.5-2B | ~2B | no disponible | no disponible en la información | HF | Modelo base de la línea Qwen3.5, sin especialización en juego |
| THUSI-Lab/GameScaling-2B-S3 | 2,72B | no disponible | Apache 2.0 | HF | Modelo base sin cuantizar del que deriva esta variante |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de Qwen3.5 y entrenarse con continued pretraining en dominios de juego, puede heredar sesgos del modelo base y del corpus de calibración.
- Riesgo de alucinación: presente como en cualquier modelo de 2,72B; la cuantización IQ4_XS introduce pérdida adicional de precisión frente a los pesos originales.
- Limitaciones de contexto o idioma: la model card declara únicamente inglés; no se especifica la longitud de contexto, lo que impide evaluar su idoneidad para conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; deben cumplirse las condiciones de la licencia del modelo base THUSI-Lab/GameScaling-2B-S3 y de Qwen3.5-2B.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria; la cuantización iMatrix está calibrada con un corpus genérico (bartowski_v6) y no específico de juego, por lo que el rendimiento en tareas de agente puede degradarse respecto al modelo base.
- La plantilla Jinja2 incluye soporte de visión, pero no se confirma que la cuantización GGUF conserve el proyector multimodal operativo en todos los runtimes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/GameScaling-2B-S3-i1-GGUF
- Modelo base: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- Cuantizaciones K-Quants estándar: https://huggingface.co/ggufvault/GameScaling-2B-S3-GGUF
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio THUSI-Lab/GameScaling: https://github.com/THUSI-Lab/GameScaling
- Demostración en OmniGameArena: https://raw.githubusercontent.com/THUSI-Lab/GameScaling/d7b8c8299dc6af0af53ea51f525173f1c8265734/assets/demos/omnigamearena-monster-shoot.webp
