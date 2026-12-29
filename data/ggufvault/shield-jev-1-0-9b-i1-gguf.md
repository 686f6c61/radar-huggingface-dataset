# ggufvault/Shield-Jev-1.0-9B-i1-GGUF

## Resumen
Shield-Jev-1.0-9B es un modelo de generación de texto de orientación conversacional y de razonamiento, desarrollado por ant-intl, afinado para tareas de gestión de riesgos, cumplimiento y toma de decisiones documentada. Esta ficha corresponde a la cuantización comunitaria i1-GGUF (formato IQ4_XS con protección de tensores de embedding y salida en Q8_0) publicada por ggufvault, derivada del modelo base ant-intl/Shield-Jev-1.0-9B, cuya ascendencia se sitúa en baselabs/elephant-1.

El modelo presenta 8.953.803.264 parámetros en los metadatos del Hub (la model card declara 9,41B) y emplea la arquitectura Qwen3_5ForConditionalGeneration, con plantilla de chat ChatML en versión "thinking-ready" y soporte de llamada a herramientas mediante bloques tool_call. Está orientado a despliegue local: los pesos GGUF funcionan directamente en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que permite ejecutar un modelo específico de cumplimiento en hardware de consumo.

Su relevancia actual radica en la combinación de un propósito vertical (informes técnicos, evaluación de riesgos, cumplimiento normativo) con un formato de cuantización de bajo bit y calibración híbrida (chat, herramientas, código y cadena de pensamiento), que reduce el coste de inferencia sin salir del ecosistema GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, familia Qwen 3.5) |
| Parámetros totales | 8.953.803.264 según metadatos del Hub; 9,41B según la model card |
| Parámetros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ4_XS (edición i1-GGUF con iMatrix); en el repo hermano ggufvault/Shield-Jev-1.0-9B-GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | other |
| Formato de pesos | GGUF (también compatible con transformers, según los tags del Hub) |

## Arquitectura y entrenamiento
La arquitectura declarada es Qwen3_5ForConditionalGeneration, un transformer denso de aproximadamente 9B parámetros. La plantilla de chat embebida en el GGUF (7.756 caracteres, compatible con `--jinja`) incluye ramas para contenido multimodal (imágenes y vídeos con tokens `<|vision_start|>`, `<|image_pad|>` y `<|video_pad|>`), aunque el modelo se publica como text-generation y los pesos cuantizados del repo no declaran componentes de visión. La plantilla es de tipo ChatML y admite bloques de razonamiento (etiquetas think) y llamadas a herramientas en JSON.

No se dispone de detalles sobre el volumen de tokens de entrenamiento, la composición del corpus ni sobre si hubo etapas de RLHF o DPO. Lo que sí documenta la model card es el proceso de cuantización: método i1-GGUF con iMatrix y perfil de protección de tensores (`kaggle_27b_q8`, corpus de referencia `bartowski_v6`), calibrado sobre una mezcla estratificada de conversación multi-turno, llamadas a funciones, matemáticas con cadena de pensamiento y código (Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca). Los tensores de embedding y de salida se mantienen en Q8_0 para preservar precisión en esos puntos críticos.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla ChatML y tokens de parada `<|im_end|>` y `<|im_start|>`.
- Razonamiento explícito mediante modo "thinking" (etiquetas think incluidas en la plantilla).
- Llamada a herramientas y funciones: formato JSON en bloques tool_call con sección `# Tools` en el mensaje de sistema.
- Redacción y análisis de informes técnicos, evaluación de riesgos y cumplimiento normativo (tags technical-report, risk-management, compliance, decision-model).
- Capacidad matemática y de cadena de pensamiento indirectamente reforzada por el corpus de calibración (gsm8k).
- Generación y manejo de fragmentos de código, igualmente reflejado en el corpus de calibración.
- Soporte de contenido estructurado en la plantilla (texto, imagen y vídeo) a nivel de formato; no se confirma capacidad visual efectiva en esta cuantización.
- Multilingüe limitado: solo inglés declarado.

## Casos de uso
- Evaluación de riesgos documentada en entornos regulados: el modelo, entrenado y etiquetado para risk-management y compliance, genera análisis estructurados de riesgo por escenario con justificación paso a paso usando el modo thinking, útil como borrador revisable por un analista.
- Asistencia a equipos de cumplimiento normativo: redacta resúmenes de políticas, checklists de control y respuestas a cuestionarios de auditoría a partir de documentación aportada en el prompt, aprovechando la plantilla conversacional para iterar sobre el mismo caso.
- Automatización de informes técnicos: integrado en pipelines que reciben telemetría o logs y producen un informe con secciones de hallazgos, impacto y recomendación; la salida JSON de tool_call permite encadenar la generación con herramientas internas de ticketing o bases de datos.
- Triaje de decisiones con criterios múltiples: se le presentan opciones y restricciones y el modelo elabora una matriz de decisión razonada; el modo thinking hace trazable el proceso, algo relevante cuando la decisión debe quedar auditada.
- Despliegue local en estaciones de trabajo sin conexión: al ser GGUF IQ4_XS, cabe en GPU de consumo y puede ejecutarse con Ollama o LM Studio en equipos de analistas donde no se permite enviar datos a la nube, escenario habitual en banca, seguros o sanidad.
- Generación asistida de código de validación y scripts de cumplimiento: el corpus de calibración incluye código Python y matemáticas, por lo que puede escribir scripts de comprobación de reglas o transformaciones de datos junto con su explicación.
- Chatbot interno de consulta sobre normativa y procedimientos: con la plantilla ChatML y contexto conversacional, responde preguntas de empleados sobre políticas internas cuando el texto relevante se inyecta en el prompt.

## Benchmarks y rendimiento
La model card no publica resultados numéricos de benchmarks. Remite a tres figuras del modelo base (vistas generales del paradigma, del framework CMDA y resultados duales del 9B por pilares), pero los valores no están transcritos en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Tamaño del repositorio: 6,1 GB, coherente con una cuantización IQ4_XS de un modelo de ~9B parámetros.
- VRAM estimada para inferencia: aproximadamente 6-7 GB para los pesos IQ4_XS más overhead de contexto; el repo hermano con Q8_0 requeriría del orden de 10-11 GB.
- GPU recomendadas: NVIDIA RTX 4090, RTX 4080, RTX 4070 Ti o superiores para ejecución cómoda con contexto amplio; A100 o H100 para despliegue servidor con alto throughput.
- GPU de consumo: sí cabe en tarjetas con 8 GB de VRAM o más (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 3070/3080) usando IQ4_XS o Q4_K_M; en 6 GB conviene reducir la ventana de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio también declara compatibilidad con transformers y endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Shield-Jev-1.0-9B (i1-GGUF) | ~9B (8,95B en metadatos) | No disponible | Riesgo, cumplimiento, decisión | other | GGUF IQ4_XS |
| baselabs/elephant-1 (ascendencia) | No disponible | No disponible | Base de la que deriva | No disponible | No disponible |
| ggufvault/Shield-Jev-1.0-9B-GGUF | ~9B | No disponible | Misma familia, cuantizaciones K estáticas | other | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| Otros modelos Qwen 3.5 cuantizados en GGUF | ~8-9B | No disponible | Propósito general | No disponible | GGUF |

No se dispone de datos verificados de otros modelos comparables en la información proporcionada; las dos primeras filas de la tabla son variantes o ascendientes directos del mismo modelo, no alternativas independientes.

## Limitaciones y advertencias
- Solo se declara inglés como idioma soportado: la calidad en castellano no está garantizada y probablemente será inferior.
- Es un modelo de propósito vertical (riesgo, cumplimiento, decisiones): su uso como asistente general no está respaldado por ninguna evaluación publicada en la información disponible.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de errores factuales; en contextos de cumplimiento toda salida debe revisarse por un humano.
- La cuantización IQ4_XS introduce pérdida de precisión frente al modelo base en fp16/bf16; los resultados pueden degradarse en tareas de razonamiento matemático o generación de código.
- Licencia "other": las condiciones de uso comercial deben consultarse en la model card de ant-intl/Shield-Jev-1.0-9B, ya que esta cuantización hereda la licencia del modelo base.
- La plantilla incluye ramas de imagen y vídeo, pero no hay evidencia en la información disponible de que esta cuantización GGUF conserve pesos de visión; conviene no asumir capacidad multimodal.
- La discrepancia entre los 8,95B de los metadatos del Hub y los 9,41B de la model card debe tenerse en cuenta al dimensionar hardware.
- No se especifica longitud de contexto: hay que validar experimentalmente el tamaño máximo de ventana soportado antes de llevarlo a producción.
- Los benchmarks anunciados están solo como imágenes en el repositorio del modelo base y no se han podido transcribir; no hay cifras verificables de rendimiento.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Shield-Jev-1.0-9B-i1-GGUF
- Modelo base: https://huggingface.co/ant-intl/Shield-Jev-1.0-9B
- Ascendencia declarada: https://huggingface.co/baselabs/elephant-1
- Cuantizaciones K estáticas del mismo modelo: https://huggingface.co/ggufvault/Shield-Jev-1.0-9B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Assets de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
