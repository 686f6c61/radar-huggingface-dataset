# ggufvault/LFM2.5-VL-1.6B-i1-GGUF

## Resumen
LFM2.5-VL-1.6B-i1-GGUF es una colección de cuantizaciones GGUF generadas por ggufvault a partir del modelo multimodal LiquidAI/LFM2.5-VL-1.6B, un vision-language model de 1,6B parámetros desarrollado por LiquidAI (Liquid AI). El modelo resuelve tareas de image-text-to-text: descripción de imágenes, OCR, razonamiento visual, respuesta a preguntas sobre documentos y conversación multimodal de varios turnos.

Esta variante concreta está pensada para despliegue local en hardware modesto (GPU de consumo, portátiles, dispositivos edge) mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI. Las cuantizaciones se han construido con imatrix (ponderación de importancia) y una matriz de protección de tensores específica para módulos de visión (`vlm_mmproj_sota`), con el objetivo de preservar la calidad del proyector multimodal al reducir el peso.

Su relevancia actual radica en que permite ejecutar un VLM de 1,6B en cuantizaciones de 3 y 4 bits por parámetro con soporte de tool calling, ocho idiomas y plantilla ChatML lista para usar, todo dentro de un repositorio de 2,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2VlForConditionalGeneration (`lfm2_vl`), configuración multimodal de LiquidAI; detalles internos de la capa de atención no disponibles en la información proporcionada |
| Parametros totales | 1.170.340.608 (metadatos del Hub); 1,60B según la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (estáticas K-Quants Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo separado ggufvault/LFM2.5-VL-1.6B-GGUF) |
| Idiomas soportados | en, ja, ko, fr, es, de, ar, zh |
| Licencia | other |
| Formato de pesos | GGUF (incluye mmproj para la torre de visión); llama.cpp |

## Arquitectura y entrenamiento
El modelo base es un vision-language model de la familia LFM2 de Liquid AI, con arquitectura `lfm2_vl` implementada en Transformers como `Lfm2VlForConditionalGeneration`. Su linaje ascendente es LiquidAI/LFM2.5-1.2B-Base. Al formato GGUF se añade un archivo `mmproj` que contiene el proyector multimodal cuantizado de forma protegida.

No se proporcionan en la información disponible detalles del número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base. Lo que sí se documenta es el proceso de cuantización: calibración con el corpus `bartowski_v6` (mezcla híbrida de chat, herramientas, código y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, aplicando imatrix ponderado y protección de tensores del proyector de visión (`vlm_mmproj_sota`).

## Capacidades
- Generación de texto y descripción de imágenes en formato image-text-to-text.
- Reconocimiento óptico de caracteres (OCR) y lectura de documentos, con especial orientación a preguntas sobre imágenes (InfoVQA).
- Razonamiento visual y comprensión de escenas cotidianas (RealWorldQA, MMStar, MMMU).
- Conversación multimodal multiturno mediante plantilla ChatML, con tokens de parada `<|im_start|>` y `<|im_end|>`.
- Tool calling / function calling con formato `<tool_call>` (JSON con nombre y argumentos) integrado en la plantilla Jinja2.
- Multilingüe en ocho idiomas (inglés, japonés, coreano, francés, español, alemán, árabe y chino).
- Compatible con `--jinja` en llama.cpp y con los endpoints de Hugging Face (`endpoints_compatible`).
- Gestión de historial de razonamiento mediante la variable `keep_past_thinking` de la plantilla (equivalente a las etiquetas think del modelo base).

## Casos de uso
- Digitalización de documentos: extracción de texto y preguntas sobre facturas, tickets o informes escaneados aprovechando OCRBench e InfoVQA como métricas de referencia del modelo base.
- Accesibilidad: generación automática de descripciones alternativas para imágenes en una CMS o app móvil, con latencia baja por el tamaño de 1,6B y cuantización IQ4.
- Chatbot multimodal en atención al cliente: el modelo acepta imágenes adjuntas junto a texto y mantiene el contexto de la conversación mediante ChatML con historial de mensajes.
- Asistente local en equipos sin GPU: despliegue con Ollama o llama.cpp sobre CPU o GPU integrada usando IQ3_M o IQ4_XS, sin enviar datos a la nube.
- Agente con herramientas para automatización de escritorio: el soporte de `<tool_call>` permite encadenar acciones (abrir archivos, consultar APIs) disparadas por el contenido de una captura de pantalla.
- Verificación visual en pipelines de control de calidad: clasificación y respuesta a preguntas sobre fotos de producto o imágenes de cámara en línea de producción en un dispositivo edge.
- Soporte multilingüe en comercio electrónico: análisis de imágenes y consultas en español, francés, alemán, árabe o chino con el mismo modelo y plantilla.
- Prototipado e investigación en NLP multimodal: punto de partida ligero para estudios de cuantización con imatrix y comparación de calidad entre perfiles IQ3_M, IQ4_XS e IQ4_NL.

## Benchmarks y rendimiento

Datos del modelo base antes de cuantizar, copiados del autor (LiquidAI/LFM2.5-VL-1.6B); no hay métricas del GGUF cuantizado en la información disponible.

| Modelo | MMStar | MM-IFEval | BLINK | InfoVQA (Val) | OCRBench (v2) | RealWorldQA | MMMU (Val) | MMMB (avg) | Multilingual MMBench (avg) |
|---|---|---|---|---|---|---|---|---|---|
| LFM2.5-VL-1.6B | 50,67 | 52,29 | 48,82 | 62,71 | 41,44 | 64,84 | 40,56 | 76,96 | 65,90 |
| LFM2-VL-1.6B | 49,87 | 46,35 | 44,50 | 58,35 | 35,11 | 65,75 | 39,67 | 72,13 | 60,57 |
| InternVL3.5-1B | 50,27 | 36,17 | 44,19 | 60,99 | 33,53 | 57,12 | 41,89 | 68,93 | 58,32 |
| FastVLM-1.5B | 53,13 | 24,99 | 43,29 | 23,92 | 26,61 | 61,56 | 38,78 | 64,84 | 50,89 |

Nota: LFM2.5-VL-1.6B mejora a FastVLM-1.5B en MM-IFEval, BLINK, InfoVQA, OCRBench, MMMU, MMMB y Multilingual MMBench, aunque se queda por debajo en MMStar y RealWorldQA. No se han publicado resultados de benchmarks específicos de las versiones cuantizadas GGUF.

## Requisitos de hardware
- VRAM estimada: alrededor de 1,5-2 GB para pesos en IQ4_XS o IQ4_NL de un modelo de 1,6B; aproximadamente 1,2-1,4 GB en IQ3_M. Hay que añadir la memoria del `mmproj` y de la caché KV, que dependen de la longitud de contexto (no publicada).
- GPU recomendadas: tarjetas con 4 GB o más de VRAM, como GTX 1650, RTX 3050, RTX 4060 o superiores. En entornos profesionales, cualquier A100, H100 o L40S ejecuta el modelo con holgura, pero es sobredimensionada para este tamaño.
- Cabe en GPU de consumo: sí, en GTX 1060 6 GB, RTX 2060, RTX 3060 12 GB, RTX 4090 y en Apple Silicon (M1/M2/M3) con memoria unificada.
- Opciones de despliegue: llama.cpp (runtime de referencia), Ollama, LM Studio, Jan, Open WebUI y Transformers con el GGUF mediante el modelo base `LiquidAI/LFM2.5-VL-1.6B`. Compatible con `--jinja` en llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada. En términos orientativos, el tamaño reducido permite ejecución en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fortaleza multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-1.6B (i1-GGUF) | 1,6B | no disponible | MM-IFEval 52,29, Multilingual MMBench 65,90 | other | GGUF de ggufvault y base de LiquidAI |
| LFM2-VL-1.6B | 1,6B | no disponible | Mismo linaje, cifras inferiores en casi todas las métricas | other | Hugging Face |
| InternVL3.5-1B | 1B | no disponible | MMMU 41,89 ligeramente superior | no disponible | Hugging Face |
| FastVLM-1.5B | 1,5B | no disponible | MMStar 53,13 superior, pero muy débil en InfoVQA (23,92) | no disponible | Hugging Face |

La ventaja diferencial del modelo frente a sus comparables es el rendimiento en Multilingual MMBench (65,90 frente a 60,57 de LFM2-VL-1.6B o 58,32 de InternVL3.5-1B) y en MM-IFEval, junto con la disponibilidad de cuantizaciones GGUF con imatrix de ggufvault. Las cifras de FastVLM-1.5B solo superan al modelo en MMStar y RealWorldQA.

## Limitaciones y advertencias
- Alucinaciones: es un VLM de 1,6B; la precisión en OCR y en preguntas sobre documentos puede degradarse en imágenes de baja resolución o texto poco nítido. Las métricas del modelo base (OCRBench 41,44) indican un margen amplio de mejora.
- Sesgos: no se documentan análisis de sesgo ni filtros de seguridad para el modelo base.
- Idioma: la información no permite confirmar la calidad relativa por idioma fuera de los ocho listados; el modelo base declara soporte multilingüe, pero las métricas se centran en inglés y Multilingual MMBench.
- Contexto: la longitud de contexto no está publicada, lo cual es un riesgo en producción si se esperan conversaciones o documentos largos.
- Licencia: la licencia figura como `other`; debe consultarse la licencia del modelo base LiquidAI/LFM2.5-VL-1.6B antes de uso comercial. No se garantiza gratuidad ni permisividad para uso empresarial en la información proporcionada.
- Cuantización: los perfiles IQ3_M e IQ4_XS reducen el tamaño a costa de la calidad, especialmente en el proyector de visión. Los benchmarks publicados corresponden al modelo base en precisión completa, no a estos GGUF.
- Repositorio nuevo: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de la comunidad sobre la calidad de estas cuantizaciones.
- Uso en producción: al tratarse de una cuantización de terceros (ggufvault, no LiquidAI), conviene validar la calidad frente al original antes de desplegarla en entornos críticos.

## Enlaces
- [ggufvault/LFM2.5-VL-1.6B-i1-GGUF](https://huggingface.co/ggufvault/LFM2.5-VL-1.6B-i1-GGUF)
- [LiquidAI/LFM2.5-VL-1.6B (modelo base)](https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B)
- [LiquidAI/LFM2.5-1.2B-Base (linaje ascendente)](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base)
- [ggufvault/LFM2.5-VL-1.6B-GGUF (K-Quants estáticas)](https://huggingface.co/ggufvault/LFM2.5-VL-1.6B-GGUF)
- [Repositorio ggufvault en Hugging Face](https://huggingface.co/ggufvault)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [teknium/OpenHermes-2.5](https://huggingface.co/teknium/OpenHermes-2.5)
- [openai/gsm8k](https://huggingface.co/datasets/openai/gsm8k)
- [iamtarun/python_code_instructions_18k_alpaca](https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca)
