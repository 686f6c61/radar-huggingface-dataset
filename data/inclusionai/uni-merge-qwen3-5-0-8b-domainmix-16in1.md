# inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1

## Resumen

Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 es un checkpoint multimodal de 0,8B parámetros obtenido por fusión de modelos (model merging) sobre la base Qwen/Qwen3.5-0.8B. Lo publica inclusionAI (Ant Group) el 24 de diciembre de 2026 y combina 16 especialistas independientes con licencia Apache-2.0 —10 de propósito general y 6 verticales, repartidos entre LLM y MLLM— en un único modelo de 1,75 GB en bfloat16.

El problema que resuelve es el de consolidar en un solo juego de pesos capacidades que normalmente exigen mantener varios modelos especializados: razonamiento matemático y de código, OCR multilingüe (incluido tailandés), comprensión médico-clínica, comercio electrónico, decisión espacial para agentes encarnados y control de interfaces gráficas. La fusión se realiza mediante ModuleFit, un método de ajuste jerárquico de activaciones en FP64 que, según el autor, no requiere reentrenamiento ni añade sobrecarga en inferencia.

La relevancia actual está en que permite desplegar en hardware muy modesto un modelo multimodal con ventana de 16K y capacidades de razonamiento que, en la base sin fusionar, quedaban inutilizadas: la model card indica que Qwen3.5-0.8B base entra en bucle sin cerrar las etiquetas think, mientras que el modelo fusionado restaura la terminación normal y pasa de 0,0 a 49,0 en GSM8K o de 3,9 a 52,8 en MMLU. El repositorio incluye pesos BF16 y cuantizaciones GGUF oficiales (Q8_0, Q4_K_M) con proyector multimodal F16, lo que facilita su uso en llama.cpp, Ollama o LM Studio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM + MLLM) derivado de Qwen3.5-0.8B; fusión de 16 modelos especializados mediante ModuleFit (ajuste jerárquico de activaciones en FP64) |
| Parámetros totales | 0,8B (según nomenclatura del modelo; recuento de parámetros no verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 16K (ventana evaluada en Thinking y MATH-500) |
| Tipos de cuantización | BF16 (pesos completos en raíz), GGUF Q8_0 y Q4_K_M con imatrix, proyector multimodal mmproj-F16.gguf |
| Idiomas soportados | Inglés (en), chino (zh), francés (fr), tailandés (th) y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es resultado de una fusión de pesos (model merging), no de un entrenamiento adicional. Su base es Qwen/Qwen3.5-0.8B, sobre la que se han afinado previamente los 16 especialistas que se integran: occ-ai/Qwen3.5-0.8B-Unloop, apodex/Apodex-1.0-0.8B-SFT, qvac/BotPsy-0.8B, rahul7star/Qwen3.5-0.8B-Coder-Calude-Full, rilixai/Qwen3.5-0.8B-Beaker-math-all-fixes, qvac/TranslatePsy-AfriSLM-0.8B, qvac/VisionPsy2-850M, Hcompany/Holo-3.1-0.8B, ATH-MaaS/OvisOCR3, internlm/Sage-Decision-1.5-0.8B, OmniJev/OneJev1.6-0.8B, kurakurai/Luth-2-0.8B, OpenMed/Qwen3.5-0.8B-WSP-Clinical-Direct, typhoon-ai/typhoon-ocr2-0.8b, tencent/WeMM-Ecom-0.8B y THUSI-Lab/GameScaling-0.8B-S3.

La innovación técnica es ModuleFit, un método descrito en el artículo arXiv:2612.38977 que ajusta activaciones de forma jerárquica y en precisión FP64 para alinear los módulos de los especialistas antes de fusionarlos. El autor afirma que esto evita el reentrenamiento y no introduce coste adicional en inferencia. No se dispone de datos sobre el número de tokens de entrenamiento de cada especialista, la composición exacta de sus datasets ni sobre el uso de RLHF o DPO. Un detalle relevante: bajo el protocolo de thinking por defecto, la base Qwen3.5-0.8B no cierra las etiquetas think en benchmarks de razonamiento, problema que la fusión corrige.

## Capacidades

- Generación de texto, instrucciones y razonamiento general (MMLU, ARC-Challenge, BBH).
- Razonamiento matemático (GSM8K, MATH-500 con contexto de 16K) y código (LiveCodeBench, aunque con resultados bajos).
- Capacidades multimodales de visión y texto: imagen-texto-a-texto declarado como pipeline oficial; MMBench-EN, MMMU, MMStar.
- OCR multilingüe, con soporte específico para tailandés (ThaiOCRBench) y chino.
- Interacción con interfaces gráficas y agentes GUI (ScreenSpot-Pro).
- Decisión y planificación para agentes encarnados (EmbSpatial, Jev-Decisions) y control de juegos.
- Conocimiento médico-clínico (MedQA, MedMCQA).
- Comprensión de dominios de comercio electrónico (Chinese-EcomQA).
- Multilingüismo multirregional (AfriMMLU) y traducción.
- Soporte de instrucción de alto nivel (IFEval) y uso de herramientas, a partir de los especialistas de tool use incluidos en la fusión.
- Modo thinking con control de etiquetas think.

## Casos de uso

- OCR y digitalización de documentos: el modelo incorpora dos especialistas de OCR (OvisOCR3 y typhoon-ocr2-0.8b) y proyector multimodal F16; puede extraer texto de imágenes y PDF escaneados en inglés, chino y tailandés con un único checkpoint.
- Automatización de agentes GUI: con soporte de ScreenSpot-Pro y las marcas de agente de los especialistas de agente, permite construir scripts que interpretan capturas de pantalla y generan acciones sobre la interfaz.
- Robótica y agentes encarnados: las capacidades de EmbSpatial y Jev-Decisions lo hacen útil para razonar sobre relaciones espaciales y tomar decisiones de bajo nivel en simulación o sistemas embebidos.
- Asistencia clínica preliminar: con MedQA y MedMCQA por encima de la base (41,95 y 40,20 respectivamente), puede utilizarse en triaje de preguntas médicas o resumen de informes dentro de sistemas con supervisión humana.
- Chat de comercio electrónico: la especialización en dominios de e-commerce y el multilingüismo permiten atender consultas de producto en varios idiomas sobre un solo modelo de 0,8B.
- Tutoría y resolución de problemas matemáticos: GSM8K pasa de 0,0 a 48,98; sirve para generar explicaciones paso a paso y comprobación de resultados en Educación.
- Despliegue en el borde con GGUF: la disponibilidad de Q4_K_M y mmproj-F16 permite ejecutar el modelo multimodal en portátiles, dispositivos móviles o Raspberry Pi con llama.cpp.

## Benchmarks y rendimiento

Resultados publicados en la model card comparando el modelo fusionado con la base Qwen/Qwen3.5-0.8B:

| Benchmark | Base | Uni-Merge | Δ vs Base |
|---|---:|---:|---:|
| ARC-Challenge | 43,43 | 66,30 | +22,87 |
| MMBench-EN | 62,70 | 80,20 | +17,50 |
| MMMU | 22,33 | 37,78 | +15,45 |
| BBH | 31,26 | 38,37 | +7,11 |
| IFEval | 52,50 | 57,30 | +4,80 |
| C-Eval | 42,35 | 46,73 | +4,38 |
| MMStar | 50,20 | 51,93 | +1,73 |
| GSM8K | 0,00 | 48,98 | +48,98 |
| MMLU | 3,86 | 52,84 | +48,98 |
| AfriMMLU | 24,40 | 29,60 | +5,20 |
| MedQA | 38,65 | 41,95 | +3,30 |
| MedMCQA | 38,30 | 40,20 | +1,90 |
| Jev-Decisions | 35,00 | 37,20 | +2,20 |
| ScreenSpot-Pro | 17,58 | 18,72 | +1,14 |
| EmbSpatial | 57,90 | 65,50 | +7,60 |
| ThaiOCRBench | 24,03 | 28,90 | +4,87 |
| Chinese-EcomQA | 67,05 | 69,36 | +2,31 |
| MATH-500 (16K) | 0,00 | 30,60 | +30,60 |
| LiveCodeBench | 0,00 | 6,29 | +6,29 |
| GPQA-Diamond | 0,00 | 4,04 | +4,04 |
| Media Common-8 (7 benchmarks) | 43,54 | 54,09 | +10,55 |
| Media Specialist (13 benchmarks) | 23,60 | 36,48 | +12,88 |

No se han publicado resultados de benchmarks de terceros ni comparaciones con modelos ajenos a la familia Qwen3.5-0.8B en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 y 2,5 GB según cuantización y longitud de contexto (Q4_K_M en torno a 0,5 GB de pesos, más mmproj-F16 y memoria de activaciones; BF16 requiere aproximadamente 1,75 GB de pesos).
- GPU recomendadas: adecuado para cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090); en GPU de servidor (A100, H100) el modelo queda fuertemente infrautilizado, por lo que se recomienda agrupar peticiones o empaquetar con vLLM.
- Cabe en GPU consumer y en hardware débil: sí, inclusa en CPU con GGUF Q4_K_M y en dispositivos Apple Silicon.
- Opciones de despliegue: transformers (pesos BF16 en raíz), llama.cpp, Ollama y LM Studio mediante los GGUF oficiales, vLLM y TGI para servidores; el pipeline declarado es image-text-to-text.
- Latencia y throughput estimados: no disponible. Al no haber coste adicional de fusión (sin cambio de arquitectura), el rendimiento esperado se aproxima al de Qwen3.5-0.8B estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 | 0,8B | 16K | Sí | Apache-2.0 | HF, GGUF oficial |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | 16K | Sí | Apache-2.0 | HF |
| Uni-Merge-Qwen3.5-2B/4B/9B-DomainMix-16in1 | 2B/4B/9B | no disponible | Sí | Apache-2.0 | HF |
| Uni-Merge-Qwen3.5-0.8B-General-10in1 | 0,8B | no disponible | Sí | Apache-2.0 | HF |

No se dispone de comparaciones de rendimiento detalladas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; la nomenclatura 0,8B puede no coincidir exactamente con el número de parámetros del checkpoint.
- Sesgos conocidos: no disponibles en la model card. Al derivar de Qwen3.5-0.8B y de 16 especialistas heterogéneos, es probable que herede los sesgos de todos ellos.
- Riesgo de alucinación: elevado por tamaño (0,8B) y por la naturaleza de la fusión; los resultados Low en LiveCodeBench (6,29) y GPQA-Diamond (4,04) indican poca fiabilidad en tareas complejas de razonamiento y código.
- Limitaciones de contexto y idioma: la ventana declarada es de 16K; el multilingüismo está sesgado a inglés, chino, francés y tailandés. No hay datos sobre rendimiento en castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución; debe conservarse el aviso de licencia y los avisos de atribución.
- Caveats para producción: el modelo fusiona especialistas de dominios muy distintos y no se documentan tasas de regresión por tarea tras la fusión; la corrección del bucle de etiquetas think solo se garantiza bajo el protocolo por defecto de la familia, no bajo variantes alternativas de razonamiento.
- La model card no detalla la composición de datos de los 16 especialistas ni protocolos de seguridad, por lo que se recomienda evaluación propia antes de uso clínico o de cara al usuario.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- GGUF: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1/tree/main/gguf
- Página del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio GitHub: https://github.com/inclusionAI/Uni-merge
- Artículo arXiv: https://arxiv.org/abs/2612.38977
- PDF: https://arxiv.org/pdf/2612.38977
- Colección en Hugging Face: https://huggingface.co/collections/inclusionAI/uni-merge
- Base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Contacto: yelan.lj@antgroup.com, yanhong.sjtu@gmail.com
