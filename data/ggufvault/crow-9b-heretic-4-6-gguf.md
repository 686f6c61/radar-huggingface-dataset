# ggufvault/Crow-9B-HERETIC-4.6-GGUF

## Resumen

Crow-9B-HERETIC-4.6-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Crownelius/Crow-9B-HERETIC-4.6, publicada por el usuario ggufvault. Se trata de un modelo de vision-lenguaje (pipeline image-text-to-text) de aproximadamente 9.410 millones de parametros segun la model card (8.953.803.264 en los metadatos del Hub), construido sobre la arquitectura Qwen3_5ForConditionalGeneration y con una plantilla de chat ChatML compatible con modo thinking y con llamadas a herramientas.

El modelo deriva de la linea trohrbaugh/Qwen3.5-9B-heretic-v2, una variante "abliterada" del Qwen3.5-9B de Alibaba orientada a reducir rechazos: la model card reporta 6 rechazos sobre 100 frente a 100 sobre 100 del modelo original, con una divergencia KL de 0,0793 respecto a la referencia. El fine-tuning se ha realizado con mezclas de escritura creativa, razonamiento, matematicas y codigo (Creative_Writing_ShareGPT_Enhanced, rStar-Coder, Opus-4.6-Reasoning-3300x, UltraData-Math, entre otros).

La relevancia de esta publicacion radica en que permite ejecutar un modelo multimodal de 9B en hardware de consumo mediante llama.cpp, Ollama, LM Studio o Jan, con cuantizaciones Q6_K, Q5_K_M y Q4_K_M y un proyector multimodal (mmproj) para las capacidades de vision. La licencia Apache 2.0 facilita el uso comercial, aunque conviene revisar las condiciones heredadas del modelo base y de los datasets empleados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision mmproj) |
| Parametros totales | 9,41 B segun model card; 8.953.803.264 segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | en, zh, ru, es, fr, it, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); plantilla Jinja2 embebida en tokenizer.chat_template |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5: el modelo base Crownelius/Crow-9B-HERETIC-4.6 procede de trohrbaugh/Qwen3.5-9B-heretic-v2, que a su vez deriva de Qwen/Qwen3.5-9B. La plantilla de chat es ChatML (Qwen / Thinking-Ready), de 7.756 caracteres, con soporte para --jinja, tokens de parada `<|im_end|>` y `<|im_start|>`, y tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`). La model card no detalla el numero de capas, dimensiones ni la ventana de contexto.

El proceso de ajuste descrito emplea varios datasets: crownelius/Creative_Writing_ShareGPT_Enhanced (escritura creativa), microsoft/rStar-Coder (codigo), peteromallet/dataclaw-peteromallet, crownelius/Opus-4.6-Reasoning-3300x (razonamiento), openbmb/UltraData-Math (matematicas) y un dataset etiquetado como Unreleased/Dataset. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO. La cuantizacion se realizo con llama.cpp mediante K-Quants estaticos, usando un corpus de calibracion bartowski_v6 (mezcla de chat, tool calling, CoT y codigo: calibration_datav5, OpenHermes-2.5, gsm8k y python_code_instructions_18k_alpaca).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y modo thinking.
- Razonamiento y cadena de pensamiento (el fine-tuning incluye datos de Opus-4.6-Reasoning-3300x).
- Generacion y comprension de codigo (datos de rStar-Coder y python_code_instructions_18k_alpaca).
- Matematicas (datos de UltraData-Math y gsm8k).
- Escritura creativa (Creative_Writing_ShareGPT_Enhanced).
- Capacidades multimodales de vision: entrada image-text-to-text y, segun la plantilla, tambien soporte de video mediante `<|video_pad|>`.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con JSON de argumentos.
- Compatibilidad con flujos de agentes y razonamiento multi-paso (tag "agent").
- Multilingue en ocho idiomas: ingles, chino, ruso, espanol, frances, italiano, japones y coreano.
- Endpoints compatibles y ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con plantilla ChatML y tool calling para consultar sistemas internos (pedidos, tickets) mediante el formato `<tool_call>`.
- Agentes locales con acceso a herramientas: integrable en entornos donde los datos no deben salir del equipo, usando Ollama o llama.cpp y function calling para ejecutar acciones estructuradas.
- Analisis de imagenes y documentos escaneados: al ser image-text-to-text con mmproj, permite describir imagenes, extraer texto de capturas o clasificar contenido visual en local.
- Asistente de programacion en IDE o CI/CD: genera codigo y puede invocarse desde pipelines para revisiones, generacion de tests o explicaciones de fragmentos, gracias al entrenamiento con rStar-Coder.
- Tutoria y resolucion de problemas matematicos: el ajuste con UltraData-Math y gsm8k lo hace adecuado para explicar pasos intermedios en ejercicios.
- Generacion de contenido creativo: guiones, relatos o textos de marketing a partir de prompts largos, aprovechando los datos de Creative_Writing_ShareGPT_Enhanced.
- Traduccion y asistencia multilingue entre los ocho idiomas soportados (en, zh, ru, es, fr, it, ja, ko).
- Prototipado de investigacion sobre modelos "abliterados": util para estudiar el efecto de reducir rechazos (6/100 frente a 100/100) con una divergencia KL de 0,0793.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni similares para esta cuantizacion. Solo incluye dos metricas comparativas respecto al modelo original Qwen/Qwen3.5-9B:

| Metrica | Este modelo | Modelo original (Qwen/Qwen3.5-9B) |
|---|---|---|
| Divergencia KL | 0,0793 | 0 (por definicion) |
| Rechazos | 6/100 | 100/100 |

Ademas, la model card enlaza una figura de resultados de la familia Qwen3.5 de tamano pequeno (qwen3.5_small_size_score.png) sin desglose numerico en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del repo de 22,0 GB con varios ficheros): Q6_K en torno a 7-8 GB, Q5_K_M en torno a 6-7 GB y Q4_K_M en torno a 5-6 GB, mas overhead de contexto y del proyector mmproj para vision.
- GPU recomendadas: A100 40/80 GB o H100 para servidor y lote alto; RTX 4090 (24 GB) para ejecucion comoda con contexto amplio y vision.
- Cabe en GPU de consumo: si, en GPUs de 8-12 GB con Q4_K_M o Q5_K_M (por ejemplo RTX 3060 12 GB, RTX 4070); en 6-8 GB conviene Q4_K_M con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; los endpoints son compatibles con APIs tipo OpenAI. Para vision es necesario cargar tambien el fichero mmproj.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Crow-9B-HERETIC-4.6-GGUF (este) | ~9,4 B | no disponible | Si (vision/video) | apache-2.0 | Variante heretic/abliterada, 6/100 rechazos, KL 0,0793 |
| Crownelius/Crow-9B-HERETIC-4.6 | ~9,4 B | no disponible | Si | apache-2.0 | Modelo base sin cuantizar del que deriva esta version |
| trohrbaugh/Qwen3.5-9B-heretic-v2 | ~9 B | no disponible | Si | no disponible | Linea upstream heretic v2 |
| Qwen/Qwen3.5-9B | ~9 B | no disponible | Si | no disponible | Modelo original de Alibaba, 100/100 rechazos |

## Limitaciones y advertencias

- Al ser una variante "heretic" con rechazos muy reducidos (6/100), es mas probable que genere contenido sensible o inapropiado sin filtros; requiere moderacion adicional en produccion.
- Riesgo de alucinacion propio de modelos de 9B, agravado por el ajuste con datasets no verificados (Unreleased/Dataset).
- No se documenta la longitud de contexto; conviene validar el limite real antes de usarlo en tareas de contexto largo.
- La cuantizacion introduce perdida adicional respecto al modelo base; la divergencia KL de 0,0793 se refiere al ajuste heretic, no a la cuantizacion GGUF.
- La model card no detalla los datos de entrenamiento exactos ni el proceso de RLHF/DPO, lo que dificulta auditar sesgos.
- Aunque la licencia declarada es Apache 2.0, deben revisarse las condiciones del modelo base Qwen3.5-9B y de los datasets utilizados, especialmente para uso comercial.
- El soporte de video aparece en la plantilla pero no se documenta su calidad ni requisitos de memoria.
- El repo ocupa 22,0 GB por incluir varias cuantizaciones; descargar solo el fichero deseado y el mmproj correspondiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Crow-9B-HERETIC-4.6-GGUF
- Modelo base: https://huggingface.co/Crownelius/Crow-9B-HERETIC-4.6
- Linea upstream: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B
- Variantes iQuant: https://huggingface.co/ggufvault/Crow-9B-HERETIC-4.6-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
