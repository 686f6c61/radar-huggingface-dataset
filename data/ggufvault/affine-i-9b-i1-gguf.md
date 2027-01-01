# ggufvault/Affine-I-9B-i1-GGUF

## Resumen
Affine-I-9B-i1-GGUF es la cuantización GGUF del modelo Affine-I-9B, publicada por tres personas/entidades en el repositorio comunitario ggufvault. Se distribuye únicamente en formato GGUF con cuantización IQ4_XS generada mediante llama.cpp y calibración imatrix, pensada para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo base es affine-sn120/Affine-I-9B, derivado a su vez de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B.

La arquitectura declarada es Qwen3_5ForConditionalGeneration con 8.953.803.264 parámetros en los metadatos del Hub y 9,41B según la model card, y plantilla de chat ChatML de estilo Qwen con soporte de razonamiento. Los tags incluyen image-text-to-text, conversational, long-context, coding y agent, por lo que se posiciona como un modelo multimodal de texto e imagen orientado a agentes y programación. La licencia es MIT, lo que facilita su uso comercial y su despliegue en entornos de producción locales.

Su relevancia actual radica en que ofrece una variante cuantizada de bajo peso (repositorio de 6,1 GB) de un modelo de ~9B con capacidades agénticas y de visión, lista para hardware de consumo. La información pública disponible no detalla la longitud de contexto, los idiomas ni los resultados de benchmarks del modelo base cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal texto-imagen) |
| Parametros totales | 8.953.803.264 (metadatos Hub); 9,41B según model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (imatrix), con protección de tensores de salida/embedding en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); compatible con Ollama, LM Studio, Jan y Open WebUI |

## Arquitectura y entrenamiento
El modelo base es un transformer multimodal de la familia Qwen3.5, identificado como Qwen3_5ForConditionalGeneration, que integra procesamiento de texto e imagen. La model card del GGUF no describe el número de capas, dimensión de atención ni mecanismos de attention lineal, decodificación especulativa u otras innovaciones internas; únicamente confirma la arquitectura, la plantilla de chat ChatML y los valores por defecto de muestreo (temperature 0,6, top_p 0,95, top_k 20).

El proceso de cuantización emplea el método i1-GGUF de ggufvault con calibración imatrix sobre el corpus bartowski_v6, compuesto por datos de conversación multi-turno, llamadas a herramientas, matemáticas con chain-of-thought y fragmentos de código (Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k y python_code_instructions_18k_alpaca). La card indica que el modelo base se origina en MiMo-V2.6-Distill-Qwen-9B, entrenado con SFT de destilación, aunque no aporta detalles sobre el volumen de tokens, composición del dataset original ni uso de RLHF/DPO.

## Capacidades
- Generación de texto y razonamiento conversacional multi-turno mediante plantilla ChatML.
- Capacidad de razonamiento con soporte de "thinking" (plantilla thinking-ready).
- Programación y tareas de ingeniería de software, incluyendo corrección de repositorios y terminales.
- Soporte de tool calling / function calling con formato estructurado de etiquetas tool_call.
- Capacidad multimodal de texto e imagen (tag image-text-to-text y tokenizador de visión en la plantilla).
- Capacidad de contexto largo (tag long-context), aunque la longitud exacta no está documentada.
- Operación como agente en flujos multi-paso (tags agent y reasoning).
- Compatibilidad con endpoints compatibles y despliegue local vía llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso
- Asistencia de programación en local: el modelo puede generar y corregir código y conversar sobre repositorios, aprovechando su orientación a coding y tool calling, integrándose en editores o IDEs con interfaz compatible con OpenAI.
- Agentes autónomos de automatización de terminal: con soporte de función y reasoning multi-paso, puede planificar y ejecutar tareas en entornos Bash mediante llamadas a herramientas.
- Atención al cliente o asistente interno: la plantilla ChatML y el formato multi-turno permiten construir chatbots conversacionales desplegables en Ollama o Open WebUI sin depender de la nube.
- Análisis de documentos e imágenes: la capacidad image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados en pipelines de extracción locales.
- Automatización de tareas ofimáticas: el rendimiento reportado en OfficeQA y JobBench en el modelo base sugiere uso en procesamiento de hojas de cálculo, informes y tareas administrativas.
- Evaluación e investigación de cuantizaciones: el perfil IQ4_XS calibrado permite comparar la degradación frente a k-quants estándar (Q4_K_M, Q5_K_M) en entornos de bajo presupuesto de VRAM.
- Despliegue en estaciones de trabajo con GPU de consumo: su tamaño de repositorio de 6,1 GB lo hace apto para equipos con 8-12 GB de VRAM encajando en pipelines de prototipado rápido.

## Benchmarks y rendimiento
La model card incluye cifras de referencia del modelo base (MiMo-V2.6-Distill-Qwen-9B) antes de la cuantización, no del GGUF publicado:

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---:|---:|---:|
| Codigo | SWE Verified | avg@3 | 60.0 | 61.1 |
| Codigo | SWE Pro | avg@3 | 32.0 | 44.6 |
| Codigo | MiMo Code (mini) | avg@3 | 19.5 | 51.6 |
| Cyber | MiMo Cyber (mini) | avg@3 | 5.7 | 31.3 |
| General | AutomationBench v1.0.6 | avg@1 | 5.0 | 30.3 |
| General | Terminal Bench 2.1 | avg@1 | 27.0 | 37.1 |
| General | Toolathlon-Verified | avg@1 | 25.9 | 35.2 |
| General | OfficeQA | avg@1 | 9.0 | 19.5 |
| General | JobBench | avg@1 | 2.6 | 18.3 |
| General | MiMo General (mini) | avg@1 | 28.5 | 62.2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61.7 | 64.0 |

No se han publicado resultados de benchmarks específicos del GGUF IQ4_XS en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo IQ4_XS (~4,5-5 GB para 9B de pesos) permite ejecución con 6-8 GB de VRAM si se permite partial offload o 8-12 GB para carga completa.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 16-24 GB; A10G, L4, A100 o H100 para inferencia en servidor.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090), y puede ejecutarse incluso en Apple Silicon con memoria unificada de 8-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; compatible con endpoints compatibles OpenAI.
- Latencia y throughput estimados: no disponible; dependerá del hardware y de la parte del modelo que quede en memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---:|---|---|---|
| ggufvault/Affine-I-9B-i1-GGUF | 8.95B-9.41B | no disponible | MIT | GGUF IQ4_XS | Cuantización imatrix, orientado a agentes y visión |
| ggufvault/Affine-I-9B-GGUF | 8.95B-9.41B | no disponible | MIT | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Variante estándar k-quants del mismo modelo base |
| affine-sn120/Affine-I-9B | no disponible | no disponible | MIT | safetensors | Modelo base original sin cuantizar |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | no disponible | no disponible | no disponible | safetensors | Base upstream; benchmarks de referencia |
| Qwen3.5-9B | ~9B | no disponible | no disponible | no disponible | Comparativa reportada en la model card original |

## Limitaciones y advertencias
- Las cuantizaciones IQ4_XS de 4 bits introducen pérdida de precisión frente al modelo en BF16/FP16; puede degradar tareas sensibles como razonamiento matemático o generación de código complejo.
- Los benchmarks publicados corresponden al modelo base sin cuantizar, no al GGUF distribuido.
- No se documentan idiomas soportados oficialmente; el uso en castellano no está garantizado por la ficha, aunque el modelo base proviene de una familia Qwen multilingüe.
- La longitud exacta de contexto no está confirmada; el tag "long-context" no especifica cifra y la cuantización puede limitar el rendimiento en ventanas muy amplias.
- Riesgo de alucinación inherente a modelos de 9B, especialmente en tareas abiertas y sin herramientas externas.
- Uso de la ventana multimodal: la plantilla admite tokens de imagen, audio y vídeo, pero el GGUF IQ4_XS está orientado a texto e imagen; el soporte de audio/vídeo no está validado en la ficha.
- La licencia MIT del GGUF no cubre directamente la del modelo base si esta difiriera; conviene verificar términos de affine-sn120/Affine-I-9B y XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B antes de uso comercial.
- El repositorio tiene 0 likes y 1.726 descargas; su adopción y mantenimiento son limitados y no hay mención a pruebas de regresión frente a otras cuantizaciones.

## Enlaces
- GGUF publicado: https://huggingface.co/ggufvault/Affine-I-9B-i1-GGUF
- Variante k-quants: https://huggingface.co/ggufvault/Affine-I-9B-GGUF
- Modelo base: https://huggingface.co/affine-sn120/Affine-I-9B
- Lineage upstream: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
