# ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF

## Resumen

`ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato compacto no lineal (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) generadas con llama.cpp por el usuario ggufvault a partir del modelo base `RikiyaT/Qwen3.5-0.8B-weight-space-programming`, que a su vez deriva de la familia Qwen3.5 de Qwen. El objetivo es ofrecer una versión de muy bajo peso (873 millones de parámetros) lista para ejecutarse en local con Ollama, llama.cpp, LM Studio, Jan o Open WebUI sin necesidad de GPU de gama alta.

La relevancia de esta ficha radica en que la cuantización utiliza un perfil de protección de tensores (`sota_protect`) calibrado con el corpus híbrido `bartowski_v6`, que combina chat multi-turno, llamadas a herramientas, razonamiento matemático de cadena de pensamiento y fragmentos de código. Además, el modelo conserva la plantilla ChatML de Qwen con soporte de etiquetas think y de contenido multimodal (imagen y vídeo) en la plantilla Jinja2, lo que permite usar el mismo artefacto en flujos conversacionales, de tool calling y de visión según el runtime lo soporte.

Al tratarse de un modelo de menos de mil millones de parámetros, su uso principal es la inferencia en dispositivos con recursos limitados (portátiles, mini-PC, Raspberry Pi de gama alta, móviles) y como componente auxiliar en pipelines de agentes donde la latencia y el consumo de memoria son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, multimodal image-text-to-text) |
| Parametros totales | 772.845.888 (metadatos Hub); 873M segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (perfil i1-GGUF con proteccion Q8_0 en tensores de salida y embedding) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien disponible en safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.5 y se instancia como `Qwen3_5ForConditionalGeneration`, una arquitectura transformer multimodal con soporte de entrada de texto e imagen (y vídeo según la plantilla Jinja2). El repositorio aquí descrito no entrena el modelo: aplica cuantización GGUF con llama.cpp usando el método `i1-GGUF` de ggufvault, que emplea cuantizaciones no lineales compactas `IQ*` con protección en tensores sensibles (salida y embedding en Q8_0) y un perfil `sota_protect` calibrado con el corpus `bartowski_v6`.

La calibración del corpus es híbrida y estratificada: `bartowski calibration_datav5.txt` junto con `teknium/OpenHermes-2.5` (chat multi-turno), `openai/gsm8k` (matemáticas con cadena de pensamiento) e `iamtarun/python_code_instructions_18k_alpaca` (código Python). El objetivo declarado es preservar la calidad en conversación, tool calling, razonamiento matemático y generación de código tras la cuantización. No se documentan detalles sobre el entrenamiento original del modelo base (número de tokens, uso de RLHF/DPO, innovaciones como decodificación especulativa o atención lineal); esa información no está disponible en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML de Qwen y soporte de etiquetas think (modo de razonamiento).
- Soporte de tool calling / function calling mediante el formato `<tools>...</tools>` y `<tool_call>` documentado en la plantilla.
- Capacidades multimodales declaradas en la plantilla Jinja2 (imagen y vídeo mediante `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`), sujetas al soporte del runtime.
- Generación de código, con calibración específica sobre instrucciones de Python.
- Razonamiento matemático de cadena de pensamiento, calibrado con GSM8K.
- Capacidades multilingües: no disponibles (no se documentan idiomas soportados).
- Compatible con endpoints de inferencia (`endpoints_compatible`) y con el ecosistema llama.cpp/Ollama/LM Studio.

## Casos de uso

- Asistente conversacional local en portátil o mini-PC: con 873M de parámetros y cuantización IQ4, el modelo cabe en menos de 1 GB de RAM/VRAM y responde con baja latencia en Ollama o llama.cpp, adecuado para chat privado sin conexión.
- Agente ligero con tool calling: la plantilla incluye el formato `<tools>`/`<tool_call>`, por lo que puede integrarse en pipelines de agentes que invocan APIs externas (búsqueda, cálculo, consultas a bases de datos) en entornos con memoria limitada.
- Clasificación y enrutado en pipelines de CI/CD: como modelo auxiliar para etiquetar issues, resumir diffs o generar mensajes de commit, su tamaño permite ejecutarlo en runners sin GPU.
- Generación asistida de código Python en IDE: la calibración sobre `python_code_instructions_18k_alpaca` busca mantener calidad en autocompletado y explicación de fragmentos, útil en extensiones locales tipo Continue o similares.
- Razonamiento matemático paso a paso: el modo think y la calibración con GSM8K lo hacen apto para tutoría básica o resolución de problemas aritméticos en aplicaciones educativas offline.
- Prototipado multimodal en local: la plantilla soporta imagen y vídeo, por lo que puede emplearse en demos de descripción de imágenes o extracción de texto de capturas si el runtime (por ejemplo, llama.cpp con soporte multimodal) lo permite.
- Evaluación de cuantizaciones: útil como banco de pruebas para comparar IQ4_NL, IQ4_XS e IQ3_M frente a los K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) disponibles en el repositorio hermano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 0,5 GB y 1 GB según cuantización (IQ3_M es la más compacta; IQ4_XS e IQ4_NL ligeramente mayores). El tamaño total del repositorio es de 1,8 GB porque incluye las tres variantes.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) es suficiente. En entornos de servidor, A100 o H100 son sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna y en muchas integradas (iGPU con memoria unificada).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repositorio declara compatibilidad con `endpoints_compatible` y con el formato GGUF estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF | 873M (772.845.888 en Hub) | no disponible | apache-2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantización iMatrix con proteccion Q8_0 |
| ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF | 873M | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estándar del mismo modelo base |
| RikiyaT/Qwen3.5-0.8B-weight-space-programming | 873M | no disponible | apache-2.0 | safetensors | Modelo base sin cuantizar |
| Qwen/Qwen3.5-0.8B | 873M | no disponible | no disponible | safetensors | Modelo original de Qwen |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3.5, hereda los sesgos del modelo original, que no se detallan.
- Riesgo de alucinación: propio de modelos de menos de mil millones de parámetros, especialmente en tareas de conocimiento factual y razonamiento complejo; la cuantización IQ3_M puede incrementar la degradación.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados; no asumir cobertura multilingüe sin verificación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base `RikiyaT/Qwen3.5-0.8B-weight-space-programming` y del original `Qwen/Qwen3.5-0.8B` por si imponen condiciones adicionales.
- Caveat de producción: las cuantizaciones IQ* no lineales pueden degradar más que las K-quants estándar en tareas sensibles (matemáticas, código); para producción se recomienda validar con un conjunto propio y, si hay margen de memoria, usar Q5_K_M o Q6_K del repositorio hermano.
- Soporte multimodal dependiente del runtime: la plantilla incluye marcadores de imagen y vídeo, pero el soporte real depende de la versión de llama.cpp/Ollama y del procesador multimodal; sin él, el modelo actúa solo como text-generation.
- El repositorio no incluye información sobre el entrenamiento original ni benchmarks, por lo que no se puede garantizar el rendimiento en tareas específicas sin evaluación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF
- Modelo base: https://huggingface.co/RikiyaT/Qwen3.5-0.8B-weight-space-programming
- Modelo original Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio hermano con K-quants estándar: https://huggingface.co/ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
