# ggufvault/Agents-A1-4B-i1-GGUF

## Resumen
Agents-A1-4B-i1-GGUF es la edición cuantizada en GGUF del modelo multimodal Agents-A1-4B, desarrollado por InternScience. La cuantización la firma ggufvault y está pensada para inferencia local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base combina capacidades de texto, visión e imagen (pipeline de image-text-to-text) con perfil "agéntico" y soporte de tool calling mediante plantilla ChatML.

El modelo maneja aproximadamente 4,54 × 10⁹ parámetros (4,54 B) con arquitectura Qwen3_5ForConditionalGeneration, una arquitectura condicional habilitada para multimodal. El repositorio cuantizado ocupa 2,7 GB y se distribuye bajo licencia Apache 2.0. Esta edición usa cuantizaciones no lineales IQ* con protección Q8_0 en tensores de salida y embedding, calibrada con el corpus bartowski_v6.

Su relevancia radica en que permite ejecutar un modelo multimodal y orientado a agentes fuera de la nube, en hardware de consumo, conservando la plantilla de chat con soporte de razonamiento y herramientas. No obstante, la ficha del cuantizador no aporta detalles sobre idiomas soportados, longitud de contexto ni resultados de benchmarks del propio modelo cuantizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration |
| Parámetros totales | 4,54 B (metadatos del Hub: 4.205.751.296) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con cuantización IQ* no lineal, perfil i1-GGUF; incluye IQ4_XS; protección Q8_0 en proyección de salida y embeddings |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base usa la arquitectura Qwen3_5ForConditionalGeneration, propia de modelos causales con componentes condicionales para multimodalidad. La model card incluye etiquetas de visión e imagen-texto, y la plantilla Jinja2 incrusta marcadores especiales para imagen y vídeo (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`), lo que confirma la capacidad de recibir contenido visual como entrada.

La cuantización i1-GGUF de ggufvault emplea métodos no lineales IQ* con el perfil de protección de tensores "kaggle_27b_q8" y el corpus de referencia bartowski_v6. La calibración combina el dataset `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla de chat multi-turno, llamadas a herramientas, razonamiento matemático y código. Se copia la plantilla ChatML (Qwen / Thinking-Ready) del modelo base, con tokens EOS/stop `<|im_end|>` y `<|im_start|>`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus del modelo base, ni si se aplicaron RLHF o DPO.

## Capacidades
- Generación de texto conversacional en formato ChatML con soporte de razonamiento (Thinking-Ready).
- Entrada multimodal de imagen (y, según los marcadores de la plantilla, también vídeo), orientada a tareas image-text-to-text.
- Tool calling y function calling: la plantilla del prompt contempla la sección `# Tools` con `<tools>` y la emisión de bloques `<tool_call>`.
- Perfil "agentic": apta para razonamiento multietapa y uso como agente con herramientas.
- Generación de código (presente en la mezcla de calibración, aunque no hay métricas).
- Capacidad multilingüe: no disponible (no se especifica).
- Compatibilidad de plantilla con el servidor de llama.cpp (`--jinja`).
- No hay confirmación de soporte de audio en la información disponible.

## Casos de uso
- Asistente local con visión: se puede desplegar en Ollama o LM Studio para describir imágenes, extraer texto y responder preguntas sobre capturas o documentos escaneados sin salida a la nube.
- Automatización de agentes con herramientas: la plantilla nativa de tool calling permite conectar el modelo a funciones locales en un bucle de agente para consultar APIs, ejecutar búsquedas o manipular archivos.
- Atención al cliente en local: la ventana de contexto no está documentada, por lo que solo es adecuado para conversaciones multi-turno si se valida el contexto real del modelo base; el soporte de ChatML facilita el despliegue.
- Asistencia de código en el editor: la calibración incluye instrucciones de Python, lo que lo hace utilizable en plugins locales compatibles con GGUF (por ejemplo, extensiones de VS Code con llama.cpp).
- Procesamiento de documentos con imagen: OCR asistido y resumen de facturas, formularios o informes en entornos con requisitos de privacidad, usando la rama de visión.
- Prototipado de agentes de investigación: como modelo ligero en hardware de consumo para validar flujos de razonamiento con herramientas antes de escalar a modelos mayores.
- Integración en pipelines de automatización local con Open WebUI o Jan, para equipos que no pueden usar servicios en la nube.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card remite a las figuras del informe técnico del modelo base (InternScience/Agents-A1-4B), pero no incluye cifras numéricas en este repositorio. Tampoco hay métricas de degradación por cuantización para esta edición IQ4_XS.

## Requisitos de hardware
- VRAM estimada: con IQ4_XS, aproximadamente 2,5 a 3 GB para los pesos, más overhead de contexto KV; el repositorio completo ocupa 2,7 GB.
- GPU recomendadas (estimación): una RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090 ejecutan esta cuantización con holgura. En GPUs de gama de entrada con 4 a 6 GB puede caber en cuantizaciones más bajas, no disponibles en este repo.
- Cabida en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM para IQ4_XS; también en Apple Silicon con 8 GB de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la propia model card. Compatibilidad con vLLM no confirmada.
- Latencia y throughput: no disponible. No hay mediciones publicadas para esta cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Modalidad | Notas |
|---|---|---|---|---|---|
| Agents-A1-4B-i1-GGUF (IQ4_XS) | 4,54 B | no disponible | apache-2.0 | texto + visión | cuantización IQ4_XS de ggufvault |
| Agents-A1-4B-GGUF (K-Quants) | 4,54 B | no disponible | apache-2.0 | texto + visión | Q8_0, Q6_K, Q5_K_M, Q4_K_M del mismo autor |
| InternScience/Agents-A1-4B (base) | 4,54 B | no disponible | apache-2.0 | texto + visión | pesos sin cuantizar, referencia |

No se dispone de comparativas frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Es un modelo cuantizado: la cuantización IQ4_XS introduce pérdida de precisión no medida; no hay benchmarks del cuantizado que la cuantifiquen.
- La model card no documenta sesgos, riesgos de alucinación ni evaluaciones de seguridad.
- La longitud de contexto y el listado de idiomas no están disponibles; no asumir capacidades multilingües ni ventanas largas sin verificarlas en el modelo base.
- La rama de visión y vídeo depende de la plantilla y del runtime; el soporte real de imágenes puede variar según la versión de llama.cpp o Ollama utilizada.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos correspondientes; verificar términos del modelo base si el uso es crítico.
- El aviso de la model card sobre la plantilla de chat recomienda usar `--jinja` en llama.cpp para el tool calling; sin esa opción, el formato de herramientas puede no funcionar.
- La ficha no ofrece datos de contexto, benchmarks ni latencia, así que su adopción en producción debería ir precedida de pruebas propias.

## Enlaces
- Hugging Face (cuantización IQ4_XS): https://huggingface.co/ggufvault/Agents-A1-4B-i1-GGUF
- Cuantizaciones K-Quants: https://huggingface.co/ggufvault/Agents-A1-4B-GGUF
- Modelo base: https://huggingface.co/InternScience/Agents-A1-4B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
