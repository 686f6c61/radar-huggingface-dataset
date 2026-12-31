# ggufvault/Lumine2-GGUF

## Resumen

Lumine2-GGUF es la version cuantizada en formato GGUF de Lumine2, un modelo multimodal de tipo image-text-to-text desarrollado por LumineResearch y distribuida por el usuario ggufvault. Cuenta con 9,65 mil millones de parametros (9.197.093.888 segun los metadatos del Hub) y se construye sobre la arquitectura Qwen3_5ForConditionalGeneration, con linaje ascendente en Qwen/Qwen3.5-9B. El modelo combina comprension de imagenes y video con generacion de texto conversacional y capacidades de agente generalista, incluyendo control de teclado y raton en tiempo real para entornos de juego.

Esta publicacion concreta ofrece cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp y acompanadas de proyector multimodal mmproj, lo que permite ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de gran formato para los niveles mas bajos. El repositorio ocupa 31,7 GB e incluye la plantilla de chat ChatML de Qwen con soporte de thinking y de function calling.

Su relevancia actual radica en que traslada un modelo multimodal de 9,65B con orientacion a agentes a hardware de consumo, manteniendo licencia Apache 2.0 y disponibilidad en ingles y chino. Las cuantizaciones IQ (IQ4_NL, IQ4_XS, IQ3_M) se publican por separado en ggufvault/Lumine2-i1-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, linaje Qwen/Qwen3.5-9B) |
| Parametros totales | 9,65B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para la torre de vision |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa texto e imagenes (y video, segun la plantilla Jinja) mediante tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`, `<|video_pad|>`). La torre multimodal se distribuye como fichero mmproj compatible con llama.cpp, y el modelo emplea la plantilla ChatML de Qwen preparada para modo thinking, aunque la plantilla indica que no se anade prefijo implicito de thinking (add_non_thinking_prefix=False en el entrenamiento).

La model card de esta cuantizacion no detalla el dataset de preentrenamiento del modelo base ni si hubo RLHF o DPO; unicamente referencia el dataset LumineResearch/Lumine2-data. La calibracion para las cuantizaciones GGUF uso el corpus bartowski_v6 (GGUFVault v6 Hybrid, mezcla de chat, tool calling, codigo y chain-of-thought), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion). La cuantizacion se realizo con llama.cpp empleando iMatrix.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Comprension de imagenes (pipeline image-text-to-text) y soporte de entrada de video en la plantilla de chat.
- Razonamiento con modo thinking integrado en la plantilla ChatML.
- Tool calling y function calling mediante el formato `<tool_call>` con argumentos JSON.
- Capacidades de agente generalista y multi-paso, con enfasis en agentes de juego.
- Control de teclado y raton en tiempo real, segun las etiquetas del repositorio (game-agent, keyboard-and-mouse, real-time).
- Plantilla Jinja embebida en el GGUF lista para `--jinja`, con soporte de system prompt, herramientas y contenido mixto texto/imagen/video.

## Casos de uso

- Agentes de juego automatizados: el modelo puede interpretar capturas de pantalla del juego y emitir acciones de teclado y raton en tiempo real, gracias a su soporte multimodal y a las etiquetas especificas de game-agent.
- Asistentes visuales de escritorio: integrado en Ollama o LM Studio, permite analizar capturas de pantalla y responder preguntas sobre ellas en local, sin enviar datos a servicios externos.
- Automatizacion con tool calling: su formato nativo `<tool_call>` facilita conectar el modelo a APIs externas mediante function calling en pipelines de agentes.
- Analisis de video en local: la plantilla admite tokens de video, lo que permite resumir o etiquetar clips cortos en flujos de trabajo con llama.cpp.
- Chat conversacional multilingue ingles-chino: util para soporte o asistencia en entornos bilingues con plantilla ChatML y modo thinking.
- Prototipado de investigacion en modelos multimodales: al ser cuantizaciones GGUF de un modelo base de 9,65B con licencia Apache 2.0, sirve para experimentar con agentes multimodales en hardware de consumo.
- Despliegue en entornos sin nube: compatible con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, permite ejecutar un modelo multimodal en estaciones de trabajo locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta la calibracion (corpus bartowski_v6, 40 chunks de 512 tokens) y no incluye metricas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 31,7 GB; cada nivel de cuantizacion individual pesa menos, pero la model card no publica tamanos por fichero. Un modelo de 9,65B en Q4_K_M suele requerir del orden de 5-7 GB, en Q8_0 del orden de 10 GB, mas el proyector mmproj; estas cifras son estimaciones no confirmadas por la informacion disponible.
- GPU recomendadas: no disponibles en la documentacion; por tamano, una RTX 4090 (24 GB) o superior (A100, H100) permite nivele altos sin problemas.
- Cabe en GPU de consumo: previsiblemente si en tarjetas de 8-12 GB con Q4_K_M o Q5_K_M, aunque no esta confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados explicitamente); tambien transformers por la libreria declarada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2-GGUF (esta ficha) | 9,65B | no disponible | Si (imagen y video) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (linaje ascendente) | ~9B | no disponible | No confirmado | no disponible en esta ficha | Hugging Face |
| Qwen2.5-VL-7B | ~7B | no disponible | Si (imagen y video) | Apache 2.0 | GGUF y safetensors |
| Llama 3.2 11B Vision | ~11B | no disponible | Si (imagen) | Llama License | GGUF y safetensors |

Nota: los datos de contexto y rendimiento de los modelos comparables no estan incluidos en la informacion proporcionada y se marcan como no disponibles; la comparacion se limita a parametros, modalidad y licencia.

## Limitaciones y advertencias

- Solo soporta ingles y chino de forma declarada; el rendimiento en castellano no esta documentado.
- No se publican benchmarks, por lo que el rendimiento real frente a alternativas no puede verificarse con datos.
- La calibracion de las cuantizaciones cubre solo 20.480 tokens, lo que puede degradar la precision en dominios poco representados (por ejemplo, vision o agentes de juego).
- La longitud de contexto no se especifica en la informacion disponible, lo que dificulta planificar tareas con ventanas largas.
- Riesgo de alucinacion inherente a modelos de 9,65B sin datos publicados de evaluacion; las salidas de tool calling deben validarse antes de ejecutar acciones en produccion.
- Las cuantizaciones Q4_K_M y Q5_K_M pueden introducir perdida de calidad en razonamiento multimodal respecto al modelo original.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar la licencia del modelo base LumineResearch/Lumine2 para confirmar condiciones de atribucion.
- No se documentan sesgos conocidos; al tratarse de un modelo entrenado principalmente en ingles y chino, es esperable sesgo linguistico y cultural hacia esos idiomas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Lumine2-GGUF
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Cuantizaciones IQ separadas: https://huggingface.co/ggufvault/Lumine2-i1-GGUF
- Organizacion cuantizadora: https://huggingface.co/ggufvault
- Linaje ascendente: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: LumineResearch/Lumine2-data
- llama.cpp: https://github.com/ggml-org/llama.cpp
