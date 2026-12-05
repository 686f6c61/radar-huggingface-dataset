# CMSManhattan/JiRack_10b

## Resumen

JiRack 10B es un modelo orientado a asistencia de programación distribuido por CMS Manhattan, un desarrollador que comercializa el modelo bajo suscripción. Según la model card, parte de los pesos de Meta Llama 3.1 8B Instruct con una arquitectura "refactorizada" para escalar a un tamaño de 10B, y se ofrece en formatos FP32, INT8 e INT4, además de una variante ternaria experimental (Llama3 Ternary 10B) ejecutable con kernels de llama.cpp o bitnet.cpp. El repositorio incluye además una interfaz web propia (JiRack UI) y contenedores Docker listos para CPU y GPU.

La propuesta del autor se centra en el despliegue económico en la nube y en entornos con hardware modesto: el modelo se distribuye en ONNX e INT8/INT4 para inferencia en CPU, y la documentación menciona soporte de instrucciones AVX2 y AVX-512 mediante bitnet.cpp. La model card está redactada en tono comercial, con planes de suscripción de pago, y no incluye información técnica verificable sobre el proceso de entrenamiento, la composición del dataset ni resultados de evaluación.

Es relevante ahora por su enfoque en cuantización agresiva (incluido formato ternario) y en el despliegue como servicio autocontenido, si bien la falta de transparencia técnica y las restricciones de licencia limitan seriamente su adopción en investigación y en producción a gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Llama 3.1 8B Instruct, "refactorizada" a escala 10B (detalles no disponibles) |
| Parámetros totales | 10B (según nombre y model card) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP32, FP16, INT8, INT4, ternaria (experimental, vía llama.cpp/bitnet.cpp) |
| Idiomas soportados | en, ru, fr, de, pt, es, hi, th |
| Licencia | cms-manhattan-jirack-v1.4 (comercial, con suscripción; los tags indican bsl-1.0) |
| Formato de pesos | safetensors, ONNX, GGUF (variante ternaria), contenedores Docker |

## Arquitectura y entrenamiento

La model card indica que JiRack 10B se basa en los pesos de Llama 3.1 8B Instruct con una arquitectura "completamente refactorizada" optimizada para un modelo de escala 10B. No se especifica si se trata de un transformer denso convencional, de una variante con atención lineal o de una arquitectura híbrida; tampoco se detalla el número de capas, dimensión oculta, cabezas de atención ni el vocabulario. El autor menciona que las cuantizaciones actuales se generaron a partir del modelo en FP16 y que la arquitectura ternaria permite mayor compresión mediante QAT (quantization-aware training) bajo encargo.

No hay información pública sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO o el proceso de alineación. La model card afirma que el fine-tuning o QLoRA es viable en una GPU Blackwell con 96 GB de VRAM e incluso en tarjetas de consumo, pero no se publican recetas, hiperparámetros ni código de entrenamiento (el autor lo ofrece previa solicitud). Tampoco se documentan innovaciones como decodificación especulativa o atención lineal; la única innovación declarada es el soporte de kernels ternarios I2S_0 en bitnet.cpp con AVX2/AVX-512.

## Capacidades

- Generación de texto y asistencia de programación (el modelo se presenta explícitamente como "coding assistant").
- Conversación multi-turno a través de la JiRack UI incluida en los contenedores Docker.
- Ejecución en CPU con cuantización INT8/INT4 y en GPU con contenedores específicos.
- Variante ternaria experimental para compresión extrema y ejecución con kernels de llama.cpp/bitnet.cpp.
- Soporte multilingüe declarado en ocho idiomas (en, ru, fr, de, pt, es, hi, th).
- Integración como modelo experto en despliegues RAG en la nube, según la model card.
- Clientes Android (voz + API Ollama) y Windows 11 (API Ollama) distribuidos por el autor.
- Soporte de tool calling / function calling: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistencia de programación en local: el modelo puede usarse como autocompletado y chat de código en estaciones de trabajo sin GPU dedicada, aprovechando la cuantización INT8 en CPU con AVX2/AVX-512.
- Despliegue en contenedores para equipos pequeños: los Docker de JiRack permiten levantar un servicio de chat con interfaz web en un solo comando, adecuado para prototipos internos y demos.
- RAG sobre documentación corporativa: la model card lo posiciona como modelo experto en despliegues RAG en la nube, donde el coste por token es crítico y se prefiere inferencia en CPU.
- Análisis y respuesta de correo electrónico: el autor muestra una demo de "Email Reply + Document and Email Analytics", útil para triaje y borradores automáticos en bandejas de entrada.
- Cliente móvil de chat con voz: la app Android con API Ollama permite consultas por voz en movilidad, con el modelo ejecutándose en un servidor local o remoto.
- Fine-tuning específico de dominio: el autor ofrece QAT ternario adaptado a datasets del cliente, orientado a tareas concretas con requisitos de latencia y memoria muy bajos.
- Sustitución de modelos de mayor tamaño en entornos con restricciones de VRAM: con INT4 en CPU y 16 GB de RAM asignados al contenedor, puede cubrir tareas de generación de texto de baja complejidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye estimaciones de velocidad para hardware AMD: 50-75 tokens/s en Ryzen 7 7700/9700X con RX 7900 XTX (24 GB VRAM), 65-90 tokens/s en Ryzen 9 7950X/9950X con RX 7900 XTX, y 90-140 tokens/s en EPYC 7003/9004 con MI300X o 2x RX 7900 XTX (48 GB+ VRAM). No se aportan cifras de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 GB en FP16 para 10B parámetros; unos 10-11 GB en INT8 y 5-6 GB en INT4 (estimación a partir del tamaño, no confirmada por el autor).
- GPU recomendadas según la model card: RX 7900 XTX/XT (24 GB) para INT8 en ROCm; MI300X o 2x RX 7900 XTX para el modelo de 32B.
- GPU NVIDIA: la model card menciona entrenamiento en Blackwell con 96 GB de VRAM, pero no detalla requisitos de inferencia en A100/H100/RTX 4090.
- CPU: contenedor INT8 con 16 GB de RAM y 12 CPUs; INT4 con menor huella. Soporte de AVX2 y AVX-512 mediante bitnet.cpp para la variante ternaria.
- Cabe en GPU de consumo: sí, en INT4/INT8 en tarjetas con 8-12 GB de VRAM (estimación), aunque el autor no lo confirma explícitamente.
- Opciones de despliegue: Docker (cmsmanhattan/jirack_10b_int8, jirack_10b_int4, jirack_10b_gpu_int8), ONNX Runtime, llama.cpp y bitnet.cpp para la variante ternaria, y API compatible con Ollama en los clientes Android/Windows.
- Latencia y throughput: 50-140 tokens/s según la tabla de hardware AMD de la model card; no hay datos para NVIDIA ni para CPU sola.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| JiRack 10B | 10B | no disponible | cms-manhattan-jirack-v1.4 (suscripción) | Hugging Face + Docker | Basado en Llama 3.1 8B, cuantización ternaria experimental |
| Meta Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | Hugging Face, amplio ecosistema | Referencia directa; pesos abiertos y benchmarks públicos |
| Qwen2.5-Coder 7B | 7B | 32K (128K en variantes) | Apache 2.0 | Hugging Face, Ollama, vLLM | Especializado en código, benchmarks publicados |
| DeepSeek-Coder-V2-Lite | 16B (2.4B activos, MoE) | 128K | DeepSeek License | Hugging Face | MoE eficiente para código, con evaluación pública |

La comparación directa con JiRack es difícil por la ausencia de benchmarks y de especificaciones de contexto; Llama 3.1 8B Instruct y Qwen2.5-Coder 7B ofrecen transparencia técnica y licencias más permisivas para uso comercial.

## Limitaciones y advertencias

- Ausencia total de benchmarks públicos: no es posible verificar la calidad del modelo frente a Llama 3.1 8B o alternativas especializadas en código.
- Licencia comercial con suscripción (1 USD/mes por usuario individual, 3 USD/mes por usuario corporativo, o 12/36 USD/año según plan): el uso comercial requiere pago y la licencia no es de código abierto pese al tag bsl-1.0.
- La model card mezcla información de producto, marketing y especificaciones técnicas, lo que dificulta evaluar el proceso de entrenamiento y la procedencia exacta de los pesos.
- Riesgo de alucinación no cuantificado: sin evaluaciones publicadas, no hay datos sobre fidelidad factual ni tasas de error en código.
- Contexto no documentado: se desconoce la ventana máxima, lo que impide planificar su uso en tareas de contexto largo (RAG extenso, análisis de repositorios).
- Idiomas declarados sin evaluación: el soporte de ocho idiomas no está respaldado por métricas.
- Dependencia del proveedor: la UI, los contenedores y los clientes Android/Windows son propietarios y su uso gratuito está condicionado a no redistribuirlos por separado.
- El repositorio ocupa 2.717 GB, lo que implica una descarga muy pesada y un almacenamiento considerable para las distintas variantes.
- La variante ternaria requiere kernels específicos (llama.cpp/bitnet.cpp) y el autor ofrece el QAT bajo encargo, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CMSManhattan/JiRack_10b
- Variante ternaria 10B: https://huggingface.co/CMSManhattan/Llama3Ternary_10b
- Variante ternaria 2B: https://huggingface.co/CMSManhattan/Llama3Ternary_2b
- Demo JiRack-36B-Chat: https://huggingface.co/spaces/CMSManhattan/JiRack-36B-Chat
- Demo JiRack-16B-Chat: https://huggingface.co/spaces/CMSManhattan/JiRack-16B-Chat
- Demo JiRack-8B-Chat: https://huggingface.co/spaces/CMSManhattan/JiRack-8B-Chat
- Demo JiRack-2B-Chat: https://huggingface.co/spaces/CMSManhattan/JiRack-2B-Chat
- Demo cliente Android: https://www.youtube.com/watch?v=SaO6Jfb8R68
- Demo RAG y análisis de correo: https://www.youtube.com/watch?v=KRu2nLEh_6g&t=78s
- Cliente Android (APK): https://huggingface.co/kgrabko/JiRackTernary_1b/resolve/main/app-release.apk
- Cliente Windows 11: https://huggingface.co/kgrabko/JiRackTernary_1b/resolve/main/jirack-chat.zip
- Contacto del autor: support@cmsmanhattan.com
