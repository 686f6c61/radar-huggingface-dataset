# ggufvault/Crow-9B-HERETIC-4.6-i1-GGUF

## Resumen
Crow-9B-HERETIC-4.6-i1-GGUF es la version cuantizada en formato GGUF del modelo Crownelius/Crow-9B-HERETIC-4.6, producida por ggufvault mediante llama.cpp con el perfil iMatrix (i1-GGUF). El modelo base procede de una estirpe de ajuste fino sobre Qwen3.5-9B (trohrbaugh/Qwen3.5-9B-heretic-v2) y esta orientado a generacion de texto conversacional, razonamiento y llamada a herramientas. Su relevancia radica en que permite ejecutar un modelo de 9.410 millones de parametros en hardware local de consumo, usando Ollama, llama.cpp, LM Studio, Jan o Open WebUI, sin necesidad de GPUs de centro de datos.

La cuantizacion emplea el metodo compacto no lineal IQ4_XS con proteccion de tensores de salida y embeddings en Q8_0, calibrada sobre el corpus bartowski_v6 (mezcla estratificada de chat multi-turno, tool calling, chain-of-thought matematica y codigo). El paquete soporta ocho idiomas (ingles, chino, ruso, espanol, frances, italiano, japones y coreano), licencia Apache 2.0 y una plantilla de chat ChatML compatible con modo "thinking" y con jinja2 embebido en el GGUF. Es una opcion adecuada para quien prioriza despliegue local, privacidad y coste cero de inferencia sobre un modelo conversacional de tamano medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3_5ForConditionalGeneration (familia Qwen3.5), con bloques de vision en la plantilla |
| Parametros totales | 8.953.803.264 segun metadatos del Hub; 9,41B segun la model card del cuantizador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF con perfil iMatrix kaggle_27b_q8, corpus bartowski_v6); tensiones de output y embeddings protegidas en Q8_0; variantes estandar Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en ggufvault/Crow-9B-HERETIC-4.6-GGUF |
| Idiomas soportados | en, zh, ru, es, fr, it, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado para llama.cpp); libreria declarada: transformers |

Otros datos de interes: tamano del repositorio 6,1 GB; plantilla de chat ChatML (Qwen / Thinking-Ready, 7.756 caracteres, compatible con `--jinja`); tokens de fin de secuencia `<|im_end|>` y `<|im_start|>`; pipeline text-generation.

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformador decoder-only de la familia Qwen3.5 (referencia up-stream Qwen/Qwen3.5-9B) con capacidad multimodal indicada en la plantilla jinja (bloques de texto, imagen y video con tokens `<|vision_start|>` y `<|vision_end|>`). El ajuste fino concreto (Crow-9B-HERETIC-4.6) proviene de una linea de destilacion/ajuste sobre la variante "heretic-v2" de trohrbaugh, orientada a reducir el comportamiento de rechazo de contenido: la model card reporta 6/100 negativas frente a 100/100 del Qwen3.5-9B original, y una divergencia KL de 0,0793 frente al modelo base.

Los datos de entrenamiento declarados incluyen una mezcla de corpus publicos y propietarios: crownelius/Creative_Writing_ShareGPT_Enhanced, microsoft/rStar-Coder, peteromallet/dataclaw-peteromallet, crownelius/Opus-4.6-Reasoning-3300x, openbmb/UltraData-Math y un dataset no distribuido ("Unreleased/Dataset"). No se especifica el numero total de tokens de entrenamiento ni si hubo etapas de RLHF, DPO o GRPO. La cuantizacion se ha realizado con llama.cpp aplicando un metodo de calibracion iMatrix no lineal (perfil kaggle_27b_q8 sobre corpus bartowski_v6) que protege los tensores de salida y de embeddings en Q8_0 para mitigar perdida de calidad.

## Capacidades
- Generacion de texto conversacional multi-turno con plantilla ChatML y soporte de system prompt.
- Razonamiento con modo "thinking" (la plantilla se declara Thinking-Ready; el autor del cuantizador menciona que las etiquetas think pueden emitirse en la salida del modelo).
- Tool calling y function calling estructurado: la plantilla incluye formato de tool_call con esquema `<tools>...</tools>` y respuesta JSON.
- Soporte de agentes y razonamiento multi-paso inferido de los datos de entrenamiento (agents, tool use, Opus-4.6-Reasoning).
- Programacion y generacion de codigo (dataset microsoft/rStar-Coder).
- Matematicas con cadenas de razonamiento (openbmb/UltraData-Math).
- Escritura creativa y conversacional (Creative_Writing_ShareGPT_Enhanced).
- Multilingue en 8 idiomas: ingles, chino, ruso, espanol, frances, italiano, japones y coreano.
- Soporte multimodal potencial: la plantilla jinja contempla contenido de imagen y video con tokens de vision, aunque la ficha no confirma pesos de vision en la cuantizacion GGUF.
- Compatibilidad con ecosistemas de inferencia local: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y endpoints compatibles (HTTP).

## Casos de uso
- Atencion al cliente automatizada en local: el modelo gestiona conversaciones multi-turno con system prompt y plantilla ChatML estable, manteniendo privacidad de datos porque la inferencia se ejecuta en el propio hardware sin llamadas a la nube.
- Agentes con tool calling en pipelines de automatizacion: el formato nativo de `<tool_call>` permite invocar APIs, consultar bases de datos o ejecutar acciones estructuradas desde el propio LLM, utilizable en scripts que conecten llama.cpp con un runner de funciones.
- Asistente de programacion offline: su entrenamiento con rStar-Coder le permite generar y explicar fragmentos de codigo en IDE o terminales sin conexion, mediante servidor local compatible OpenAI (llama-server).
- Razonamiento matematico y tutor explicativo: la combinacion de UltraData-Math y el modo "thinking" permite producir resoluciones paso a paso de problemas, adecuadas para plataformas educativas.
- Ensayo y escritura creativa asistida: el modelo ajustado con Creative_Writing_ShareGPT_Enhanced genera prosa y dialogos, util para escritores que necesitan un copiloto local con control de privacidad.
- Investigacion sobre seguridad y manejo de negativas: al tratarse de una variante "heretic" con solo 6/100 rechazos, permite estudiar el comportamiento de modelos alineados frente a no alineados en entornos controlados.
- Despliegue en LM Studio/Ollama para prototipado rapido: el formato GGUF IQ4_XS permite cargar el modelo en portatiles con GPU de consumo, acelerando validaciones de producto sin provisionar infraestructura.

## Benchmarks y rendimiento
Los unicos datos numericos publicados por el autor del cuantizador son los heredados del modelo base up-stream:

| Metrica | Este modelo | Qwen/Qwen3.5-9B original |
|---|---|---|
| Divergencia KL | 0,0793 | 0 (por definicion) |
| Rechazos (de 100 prompts) | 6/100 | 100/100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MATH, LiveCodeBench, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia con IQ4_XS: aproximadamente 5,3-5,8 GB para pesos, mas 1-2 GB de overhead de contexto y KV cache; en total entre 6 y 8 GB segun la longitud de contexto.
- El repositorio completo ocupa 6,1 GB, por lo que la cuantizacion cabe en GPUs de consumo con 8 GB o mas.
- GPU de consumo recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090. RTX 3060 6 GB requeriria offload parcial a CPU o reducir el contexto.
- GPU de centro de datos compatibles: A10, L4, A100 40 GB, H100 80 GB (totalmente sobredimensionadas para IQ4_XS, utiles para despliegues concurrentes con vLLM/llama.cpp server).
- Despliegue: llama.cpp (binario `llama-server` con `--jinja` para usar la plantilla ChatML), Ollama, LM Studio, Jan, Open WebUI y endpoints HTTP compatibles OpenAI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Con IQ4_XS en RTX 4090 se suele situar en decenas de tokens por segundo; no obstante, se trata de estimacion orientativa no confirmada por el autor.
- Cabecera GGUF: tokens EOS `<|im_end|>` y `<|im_start|>`; requiere version de llama.cpp que soporte la arquitectura Qwen3_5ForConditionalGeneration e iMatrix IQ4_XS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento / observaciones |
|---|---|---|---|---|---|
| Crow-9B-HERETIC-4.6-i1-GGUF (este) | ~8,95B-9,41B | no disponible | Apache 2.0 | GGUF via ggufvault, llama.cpp, Ollama, LM Studio | KL 0,0793 vs base; rechazos 6/100; 8 idiomas; tool calling |
| Qwen/Qwen3.5-9B (modelo base) | ~9,4B (referencia) | no disponible | Apache 2.0 | Hugging Face oficial | 100/100 rechazos; modelo generalista sin cuantizacion publica en este formato |
| Crownelius/Crow-9B-HERETIC-4.6 (base del cuantizador) | ~9,4B | no disponible | Apache 2.0 | Hugging Face | pesos originales sin cuantizar; requiere >18 GB en fp16 |
| trohrbaugh/Qwen3.5-9B-heretic-v2 (linea up-stream) | ~9,4B | no disponible | no disponible | Hugging Face | version "heretic" previa; referencia de las cifras KL y rechazos |
| ggufvault/Crow-9B-HERETIC-4.6-GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | ~9,4B | no disponible | Apache 2.0 | Hugging Face | cuantizacion estandar (K-quants estaticos) sin iMatrix |

## Limitaciones y advertencias
- Modelo ajustado con perfil "heretic": el autor del cuantizador reporta solo 6/100 rechazos frente a 100/100 del Qwen3.5-9B original. Esta reduccion de negativas puede implicar menor cumplimiento de politicas de seguridad o menor robustez ante solicitudes daninas; no es adecuado como modelo unico en aplicaciones expuestas a usuarios finales sin filtros adicionales.
- Riesgo de alucinacion: como todo LLM de 9B, puede inventar hechos, citas o codigo incorrecto. No se han publicado benchmarks de factualidad.
- Longitud de contexto no documentada en la informacion proporcionada: no es posible calcular el coste de KV cache sin consultar la model card del modelo base.
- Cobertura multilingue declarada en 8 idiomas, pero sin evaluaciones por idioma. El espanol esta incluido, si bien no se aportan datos de calidad especificos.
- Entrenamiento con datasets propietarios no divulgados ("Unreleased/Dataset"): la composicion exacta, el numero de tokens y posibles sesgos de estos datos son desconocidos.
- Dependencia de la plantilla jinja y del soporte de la arquitectura Qwen3_5ForConditionalGeneration en el runtime: versiones antiguas de llama.cpp, Ollama o LM Studio pueden no reconocer la cabecera GGUF.
- Aunque la plantilla contempla imagenes y videos, la model card del cuantizador no confirma que los tensores de vision esten presentes en el GGUF. No asumir multimodalidad sin validar.
- Licencia Apache 2.0 (permisiva, uso comercial y redistribucion permitidos con atribucion); sin embargo, la cadena de modelos up-stream (trohrbaugh/Qwen3.5-9B-heretic-v2) no documenta su licencia en la informacion disponible, por lo que conviene verificar compatibilidad antes de un despliegue comercial.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Crow-9B-HERETIC-4.6-i1-GGUF
- Autor del cuantizador: https://huggingface.co/ggufvault
- Modelo base cuantizado: https://huggingface.co/Crownelius/Crow-9B-HERETIC-4.6
- Linea up-stream: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Modelo original de la familia: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizaciones K-quants estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M): https://huggingface.co/ggufvault/Crow-9B-HERETIC-4.6-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de entrenamiento citados:
  - https://huggingface.co/datasets/crownelius/Creative_Writing_ShareGPT_Enhanced
  - https://huggingface.co/datasets/microsoft/rStar-Coder
  - https://huggingface.co/datasets/peteromallet/dataclaw-peteromallet
  - https://huggingface.co/datasets/crownelius/Opus-4.6-Reasoning-3300x
  - https://huggingface.co/datasets/openbmb/UltraData-Math
- Figuras de rendimiento del modelo base Qwen3.5: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
- Otros enlaces relevantes: no disponibles en la informacion proporcionada.
