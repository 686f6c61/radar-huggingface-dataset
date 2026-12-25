# ggufvault/OpenSkydive-9B-preview-i1-GGUF

## Resumen
OpenSkydive-9B-preview-i1-GGUF es una cuantización en formato GGUF del modelo approximatelabs/OpenSkydive-9B-preview, realizada por ggufvault mediante llama.cpp con el perfil de cuantización no lineal i1 (IQ4_XS) y protección de tensores de salida/embedding en Q8_0. El modelo base pertenece a la familia Lumine2 (LumineResearch/Lumine2) y está orientado a agentes de uso de ordenador (computer-use), control de GUI de escritorio y políticas motoras ("motor-policy"), además de ser un modelo de lenguaje y visión (vision-language) listado también para generación de texto.

Arquitectónicamente se corresponde con Qwen3_5ForConditionalGeneration, con 9,41B parámetros (9.197.093.888 pesos según metadatos del Hub) y un tamaño de repositorio de 6,2 GB, lo que lo sitúa en la categoría de modelos de ~9B aptos para despliegue local. Es relevante ahora porque permite ejecutar en equipos de consumo una política de agente de escritorio con capacidad de visión en tiempo real, algo que normalmente requiere modelos de mayor tamaño o infraestructura en la nube.

Se trata de un research-preview: no hay datos publicados de benchmarks cuantitativos en la información disponible y la licencia es "other", por lo que su uso comercial requiere revisar los términos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, vision-language) |
| Parametros totales | 9,41B (9.197.093.888 pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix, i1); cuantizaciones K estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (con tokenizer.chat_template Jinja2 embebido) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal con soporte de visión (plantilla de chat con marcadores `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), heredada de la línea Lumine2. Los metadatos indican 9,41B parámetros densos; no se especifica si hay componentes MoE ni parámetros activos.

Esta versión concreta no reentrena el modelo: aplica cuantización IQ4_XS con iMatrix sobre el corpus de calibración bartowski_v6 (mezcla de chat multi-turno, tool calling, CoT matemático y código: Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca). El perfil de cuantización se denomina kaggle_27b_q8, con protección Q8_0 de tensores de salida y embedding. No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades
- Control de interfaz gráfica de escritorio y agentes GUI (computer-use), incluyendo políticas motoras para interacción con entornos de escritorio.
- Modelo vision-language: procesa imágenes y vídeo mediante tokens de visión, con soporte de conversaciones que combinan texto e imagen (las imágenes no pueden ir en el mensaje de sistema).
- Generación de texto conversacional multi-turno con plantilla ChatML (Qwen), con etiquetas think para razonamiento.
- Tool calling / function calling: plantilla documentada con bloque `<tools>` y salida `<tool_call>` en JSON.
- Evaluación de juegos: el modelo base indica 35 juegos evaluados (según las figuras de Lumine2).
- Modo de razonamiento opcional (chat template "Thinking-Ready").
- Capacidad de agente de varios pasos derivada de las etiquetas que mencionan multi-step y motor-policy.
- Idiomas: no confirmados en los metadatos.

## Casos de uso
- Agente de automatización de escritorio: el modelo puede recibir capturas de pantalla y emitir acciones de ratón/teclado, integrándose como política en entornos tipo OSWorld; los 9,41B y la cuantización IQ4_XS permiten ejecutarlo en GPU de consumo.
- Asistente de operaciones con GUI en tiempo real: para soporte remoto o monitorización de pantallas donde el modelo analiza el estado visual y propone pasos concretos; la capacidad vision-language es imprescindible aquí.
- Orquestación con tool calling: en pipelines de automatización que invocan herramientas mediante el formato `<tool_call>` JSON documentado, p. ej. lanzar scripts o consultar APIs desde el agente.
- Prototipado de investigación sobre agentes multimodal: al ser research-preview y GGUF, permite experimentar localmente con llama.cpp/Ollama sin depender de la nube.
- Evaluación de políticas motoras en simulación: se puede usar como base para pruebas de entornos interactivos (juegos o simuladores), como sugiere la evaluación de 35 juegos del modelo base.
- Despliegue en estación local con privacidad: mediante LM Studio, Jan u Open WebUI, útil cuando los datos de pantalla no pueden salir del equipo del usuario.
- Asistente con visión para documentación: análisis de capturas para generar instrucciones o extraer datos estructurados mediante chat multi-turno.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona únicamente figuras del modelo base (Lumine2) sobre 35 juegos evaluados, sin cifras numéricas.

## Requisitos de hardware
- VRAM estimada: con un fichero GGUF IQ4_XS de ~5,5–6 GB (el repo ocupa 6,2 GB), la inferencia requiere aproximadamente 6–8 GB de VRAM para el modelo más memoria para el contexto y el procesador de visión; con Q8_0/K-quants sube a ~10–12 GB.
- GPU recomendadas: RTX 4060 Ti 16 GB, RTX 4090, RTX 3090 para local; A100/H100 si se quiere mayor throughput sin cuantización agresiva o con contextos largos.
- Cabe en GPU de consumo: sí, en GPUs con ≥8 GB (RTX 4060/4070, RTX 3060 12 GB) usando IQ4_XS; en 8 GB puede requerir contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; también transformers con soporte GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSkydive-9B-preview-i1-GGUF | 9,41B | no disponible | sin benchmarks publicados | other | GGUF (Ollama/llama.cpp/LM Studio) |
| approximatelabs/OpenSkydive-9B-preview | 9,41B | no disponible | no disponible | other | Hugging Face (pesos completos) |
| LumineResearch/Lumine2 | no disponible | no disponible | 35 juegos evaluados (sin cifras) | no disponible | Hugging Face |
| ggufvault/OpenSkydive-9B-preview-GGUF (K-quants) | 9,41B | no disponible | no disponible | other | GGUF (Q8_0/Q6_K/Q5_K_M/Q4_K_M) |

## Limitaciones y advertencias
- Es un research-preview: no hay validación publicada de robustez ni cifras de benchmarks; no debería usarse como política de producción sin evaluación propia.
- Riesgo de alucinación inherente a modelos de 9B sin datos de alineación publicados.
- La licencia es "other": hay que revisar los términos del modelo base y de Lumine2 antes de uso comercial.
- El sistema de mensajes no admite imágenes ni vídeo (la plantilla lanza excepción si se intenta).
- No se conocen idiomas soportados; no hay confirmación de castellano.
- La cuantización IQ4_XS introduce degradación adicional frente a los pesos originales, especialmente en tareas de percepción visual o salida estructurada de tool calling.
- La longitud de contexto no está documentada; en GGUF dependerá de la configuración de `n_ctx` en tiempo de ejecución.
- No se dispone de requisitos mínimos de VRAM para el procesador de visión del modelo.

## Enlaces
- Repo GGUF: https://huggingface.co/ggufvault/OpenSkydive-9B-preview-i1-GGUF
- Modelo base: https://huggingface.co/approximatelabs/OpenSkydive-9B-preview
- Linaje Lumine2: https://huggingface.co/LumineResearch/Lumine2
- Repo de K-quants: https://huggingface.co/ggufvault/OpenSkydive-9B-preview-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
