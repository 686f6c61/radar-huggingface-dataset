# ggufvault/SingVL_S1_4B-i1-GGUF

## Resumen

SingVL_S1_4B-i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal SingVL_S1_4B, desarrollado originalmente por inclusionAI. Esta publicacion, a cargo de ggufvault, ofrece pesos en cuantizacion no lineal IQ4_XS con proteccion de tensores de embedding y salida en Q8_0, generada con llama.cpp y calibrada con un corpus hibrido de chat, herramientas, codigo y razonamiento. La arquitectura declarada es Qwen3_5ForConditionalGeneration, con 4,54 mil millones de parametros (4.205.751.296 segun los metadatos del Hub).

El modelo esta orientado a tareas de decision tipada y generacion de texto con capacidad multimodal de imagen-texto a texto, segun las etiquetas del repositorio. Al estar empaquetado en GGUF, puede ejecutarse en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que lo hace relevante para despliegues en maquina personal o entornos sin GPU de centro de datos.

La ficha se centra en esta variante cuantizada concreta; los datos de entrenamiento del modelo base no se detallan en la informacion disponible y se indicaran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal imagen-texto) |
| Parametros totales | 4,54B (4.205.751.296 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (perfil i1-GGUF con iMatrix); Q8_0 para embedding y salida; Q8_0/Q6_K/Q5_K_M/Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (con plantilla de chat Jinja2 embebida) |
| Modelo base | inclusionAI/SingVL_S1_4B |
| Cuantizado por | ggufvault |
| Tamano del repositorio | 2,7 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.756 caracteres, compatible con --jinja |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, es decir, un transformer multimodal de la familia Qwen 3.5 capaz de procesar contenido de imagen y vídeo mediante tokens especiales (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`) integrados en la plantilla de chat. El modelo base es inclusionAI/SingVL_S1_4B, con 4,54B de parametros; los detalles del entrenamiento del modelo base (volumen de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada.

La cuantizacion i1-GGUF se realiza con llama.cpp usando cuantizaciones no lineales IQ* combinadas con iMatrix y proteccion de tensores de embedding y salida en Q8_0. El corpus de calibracion es GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el perfil de tensor `kaggle_27b_q8` y corpus de referencia `bartowski_v6`. Tambien se incluye una plantilla de chat reproducible con `--jinja` embebida en los tokens de chat del GGUF.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML (Qwen / Thinking-Ready).
- Procesamiento multimodal imagen-texto y vídeo-texto a texto segun la plantilla de chat (tokens `image_pad` y `video_pad`).
- Modelo de decision tipada ("decision-model", "typed-decisions"), orientado a respuestas estructuradas.
- Soporte de tool calling / function calling con el formato `<tools>`, `<tool_call>` y `<parameter>`.
- Modo de razonamiento ("Thinking-Ready"), compatible con cadenas de pensamiento en la plantilla.
- Compatibilidad de ejecucion en llama.cpp, Ollama, LM Studio y otros entornos basados en GGUF.
- Compatible con endpoints de inferencia estandar (tag `endpoints_compatible`).

## Casos de uso

- Asistente conversacional multilingue en local: el modelo se puede ejecutar con Ollama o LM Studio como chat personal en CPU o GPU de consumo, usando la plantilla ChatML embebida sin configuracion adicional.
- Agente con function calling: integrable en pipelines locales que necesiten invocar herramientas estructuradas mediante `<tool_call>`, por ejemplo consultas a bases de datos o control de APIs.
- Analisis de imagenes en portabilidad: al soportar contenido de imagen con `image_pad`, puede integrarse en flujos de inspeccion visual simple en entornos de escritorio con llama.cpp.
- Generacion de decisiones estructuradas: el perfil "decision-model" y "typed-decisions" lo orienta a producir respuestas con formato estricto, util en validacion de formularios o enrutado de tickets.
- Prototipado de razonamiento con cadena de pensamiento: la plantilla es "Thinking-Ready", lo que permite usar el modelo para tareas de analisis con trazas de pensamiento en entornos de investigacion.
- Inferencia en entornos con restricciones de memoria: al ocupar 2,7 GB en el repositorio en IQ4_XS, es adecuado para equipos con 8-16 GB de RAM o VRAM, algo que los modelos sin cuantizar de 4,5B no permiten en esas configuraciones.
- Despliegue en CPU con llama.cpp: la cuantizacion no lineal IQ4_XS reduce el ancho de banda de memoria y permite servir el modelo en servidores sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Se menciona que el corpus de calibracion incluye `openai/gsm8k` (matematicas), `OpenHermes-2.5` (chat) y `python_code_instructions_18k_alpaca` (codigo), pero no se aportan metricas de evaluacion resultantes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7-3 GB para los pesos IQ4_XS, mas overhead de contexto y KV cache; el tamaño exacto depende de la longitud de contexto (no disponible).
- Compatible con GPU de consumo: cabe en tarjetas con 4 GB o mas de VRAM (por ejemplo GTX 1650 SUPER, RTX 3050, RTX 4060) en cuantizacion IQ4_XS.
- GPU recomendadas para produccion: RTX 4090, RTX 3090 o A10/A100 para mayor throughput; H100 solo si se escala el servicio.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; los formatos K-quant estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en el repositorio ggufvault/SingVL_S1_4B-GGUF.
- Latencia y throughput: no disponibles. Se puede esperar un rendimiento mayor al usar GPU, pero no hay cifras publicadas.
- También ejecutable en CPU, ya que el formato GGUF y llama.cpp permiten inferencia sin GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Estado |
|---|---|---|---|---|
| SingVL_S1_4B-i1-GGUF (esta ficha) | 4,54B | GGUF (IQ4_XS) | other | Publicado, 0 descargas |
| inclusionAI/SingVL_S1_4B (base) | 4,54B | safetensors (transformers) | other | Modelo base sin cuantizar |
| ggufvault/SingVL_S1_4B-GGUF | 4,54B | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | other | Variante estandar K-quant |

No se dispone de datos sobre modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other": no se detallan los terminos concretos, por lo que debe revisarse el documento de licencia del modelo base inclusionAI/SingVL_S1_4B antes de usar comercialmente.
- El modelo base no especifica los idiomas soportados, lo que dificulta estimar el rendimiento multilingue.
- No se ha publicado la longitud de contexto; el uso en produccion debe validarse empiricamente.
- Las cuantizaciones de baja precision (IQ4_XS) pueden introducir degradacion de calidad frente a los pesos originales, especialmente en tareas de codigo y matemáticas.
- Riesgo de alucinacion inherente a modelos de 4,5B; no se aportan datos de mitigacion (RLHF/DPO) en la informacion disponible.
- El repositorio no tiene descargas ni likes, y la version de Qwen3.5 subyacente no esta detallada en la ficha, lo que reduce la evidencia empirica sobre su comportamiento en produccion.
- La plantilla exige `<|im_start|>` y `<|im_end|>` como tokens de parada; un uso incorrecto puede degradar la generacion.
- Los flujos multimodales con imagen y vídeo dependen del soporte completo de la plantilla y del runtime (llama.cpp puede no implementar todas las capacidades de vision).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/SingVL_S1_4B-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_4B
- Variante K-quant estandar: https://huggingface.co/ggufvault/SingVL_S1_4B-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
