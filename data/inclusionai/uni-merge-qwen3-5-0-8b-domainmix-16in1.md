# inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1

## Resumen

Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 es un modelo multimodal de 0,8B parámetros desarrollado por inclusionAI que fusiona 16 especialistas de código abierto (10 generales y 6 verticales, tanto LLM como MLLM) todos ellos afinados sobre Qwen/Qwen3.5-0.8B. La fusión se realiza mediante ModuleFit, una técnica de ajuste jerárquico de activaciones en FP64 que no requiere reentrenamiento ni añade sobrecoste de inferencia. El checkpoint resultante ocupa 1,75 GB en bfloat16.

El modelo resuelve un problema clásico de los modelos pequeños: la especialización estrecha. Al combinar expertos en razonamiento, código, matemáticas, OCR, GUI, medicina, comercio electrónico y multilingüismo, el modelo pasa de un comportamiento degenerado en el base (GSM8K 0,0, MMLU 3,86) a resultados utilizables (GSM8K 48,98, MMLU 52,84, MMMU 37,78). Es relevante ahora porque demuestra que el model merging estructurado puede recuperar capacidad funcional en modelos sub-1B sin coste adicional de cómputo, algo crítico para despliegue en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen3.5-0.8B (image-text-to-text) |
| Parametros totales | ~0,8B (segun nombre del modelo; el recuento oficial esta sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se evalua MATH-500 con ventana de 16K en el informe del autor) |
| Tipos de cuantizacion | GGUF (tag gguf, imatrix); bfloat16 en safetensors |
| Idiomas soportados | Ingles, chino, frances, tailandes y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen/Qwen3.5-0.8B (pipeline image-text-to-text). Sobre esa base no hay entrenamiento adicional: los 16 expertos se combinan mediante ModuleFit, un procedimiento de model merging que realiza un ajuste jerárquico de activaciones en precisión FP64 para alinear módulos de los distintos fine-tunes.

Los especialistas fusionados provienen de 17 repositorios base (16 expertos más el base), entre ellos Qwen3.5-0.8B-Unloop, Apodex-1.0-0.8B-SFT, BotPsy-0.8B, Qwen3.5-0.8B-Coder-Calude-Full, Qwen3.5-0.8B-Beaker-math-all-fixes, VisionPsy2-850M, Holo-3.1-0.8B, OvisOCR3, Sage-Decision-1.5-0.8B, OneJev1.6-0.8B, Luth-2-0.8B, TranslatePsy-AfriSLM-0.8B, Qwen3.5-0.8B-WSP-Clinical-Direct, typhoon-ocr2-0.8b, WeMM-Ecom-0.8B y GameScaling-0.8B-S3. Todos son Apache-2.0. No se especifica el volumen de tokens de entrenamiento de los expertos ni si hubo RLHF/DPO; la model card tampoco proporciona detalles internos de la arquitectura del backbone.

## Capacidades

- Generacion de texto, razonamiento, matematicas y resolucion de problemas (GSM8K 48,98; MATH-500 30,60).
- Generacion y comprension de codigo (LiveCodeBench 6,29 con ventana de 16K; el informe menciona HumanEval+ dentro del experto de codigo).
- Vision multimodal: MMMU 37,78, MMStar 51,93, MMBench-EN 80,20.
- OCR de documentos (olmOCR-Bench), OCR en tailandes (ThaiOCRBench 28,90).
- Grounding de interfaz grafica y razonamiento espacial (ScreenSpot-Pro 18,72; EmbSpatial 65,50).
- Dominio medico (MedQA 41,95; MedMCQA 40,20), comercio electronico en chino (Chinese-EcomQA 69,36) y multilingue africano (AfriMMLU 29,60).
- Soporte de etiquetas think para protocolo de razonamiento unificado con el resto de la familia (2B, 4B, 9B).
- Uso de herramientas y seguimiento de instrucciones (IFEval 57,30), segun el experto BotPsy incluido.
- Capacidades agenticas y de decision multi-paso (BBH 38,37, Jev-Decisions 37,20).
- Capacidades multilingues en ingles, chino, frances, tailandes y multilingue.

## Casos de uso

- Extraccion de informacion de documentos: el modelo puede procesar imagenes de facturas o formularios y devolver texto estructurado gracias a la combinacion de capacidades OCR y textuales en un solo checkpoint de 1,75 GB.
- Automatizacion de tareas GUI: el grounding espacial permite localizar botones y elementos de interfaz para agentes de automatizacion de escritorio o navegador.
- Clasificacion y QA en dominio medico: los especialistas clinicos permiten preguntas sobre casos y seleccion de respuestas en entornos de formacion, con la advertencia de que no sustituye criterio profesional.
- Traduccion y procesamiento de idiomas de bajos recursos: la integracion del experto AfriSLM y del modelo tailandes habilita tareas multilingues en un unico modelo sin servidor adicional.
- Generacion de codigo asistida en entornos con recursos limitados: adecuado para autocompletado o generacion de fragmentos en portatiles o dispositivos embebidos, con la limitacion de la baja puntuacion en LiveCodeBench.
- Atencion al cliente de comercio electronico en chino: la especializacion EcomQA permite responder consultas sobre productos y pedidos en un despliegue de baja latencia.
- Prototipado de agentes multimodales: al combinar vision, tool use y decision multi-paso en 0,8B, sirve para validar pipelines agenticos en GPU consumer antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Categoria | Benchmark | Base | UniMerge | Delta |
|---|---|---:|---:|---:|
| General LLM | ARC-Challenge | 43,43 | 66,30 | +22,87 |
| General LLM | BBH | 31,26 | 38,37 | +7,11 |
| General LLM | IFEval | 52,50 | 57,30 | +4,80 |
| General LLM | C-Eval | 42,35 | 46,73 | +4,38 |
| General MLLM | MMBench-EN | 62,70 | 80,20 | +17,50 |
| General MLLM | MMMU | 22,33 | 37,78 | +15,45 |
| General MLLM | MMStar | 50,20 | 51,93 | +1,73 |
| LLM General | GSM8K | 0,00 | 48,98 | +48,98 |
| LLM General | MMLU | 3,86 | 52,84 | +48,98 |
| LLM Vertical | AfriMMLU | 24,40 | 29,60 | +5,20 |
| LLM Vertical | MedQA | 38,65 | 41,95 | +3,30 |
| LLM Vertical | MedMCQA | 38,30 | 40,20 | +1,90 |
| MLLM Vertical | EmbSpatial | 57,90 | 65,50 | +7,60 |
| MLLM Vertical | ThaiOCRBench | 24,03 | 28,90 | +4,87 |
| MLLM Vertical | Chinese-EcomQA | 67,05 | 69,36 | +2,31 |
| MLLM General | Jev-Decisions | 35,00 | 37,20 | +2,20 |
| MLLM General | ScreenSpot-Pro | 17,58 | 18,72 | +1,14 |
| Thinking 16K | MATH-500 | 0,00 | 30,60 | +30,60 |
| Thinking 16K | LiveCodeBench | 0,00 | 6,29 | +6,29 |
| Thinking 16K | GPQA-Diamond | 0,00 | 4,04 | +4,04 |

El promedio de los 7 benchmarks generales (Common-8) sube de 43,54 a 54,09 (+10,55), y el promedio de los 13 benchmarks especialistas pasa de 23,60 a 36,48 (+12,88). El informe del autor atribuye los 0,00 del modelo base en GSM8K, MMLU, MATH-500, LiveCodeBench y GPQA-Diamond a un bucle de generacion sin cierre de las etiquetas think, que la fusion corrige.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 GB en bfloat16 (checkpoint de 1,75 GB mas activaciones y KV cache) y aproximadamente 0,6-1 GB en cuantizaciones GGUF de 4-6 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060 y superiores funcionan sin problemas; en servidor tambien A100, H100 y L40S, aunque el modelo esta sobredimensionado para ellas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas, e incluso en CPU con GGUF.
- Opciones de despliegue: transformers (safetensors), llama.cpp y Ollama via GGUF (hay tag imatrix para calibracion de cuantizacion); el servicio dispone de endpoints compatibles.
- Latencia y throughput: no se han publicado mediciones de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 | ~0,8B | no disponible | MMLU 52,84; GSM8K 48,98; MMMU 37,78 | Apache-2.0 |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | MMLU 3,86; GSM8K 0,00; MMMU 22,33 | Apache-2.0 |
| Uni-Merge-Qwen3.5-0.8B-General-10in1 | ~0,8B | no disponible | No disponible en la informacion encontrada | Apache-2.0 |
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | 2B | no disponible | No disponible en la informacion encontrada | Apache-2.0 |

La comparativa se limita a los miembros de la propia familia Uni-Merge y al modelo base, ya que no se han facilitado datos de modelos comparables de terceros.

## Limitaciones y advertencias

- Riesgo de alucinacion: los benchmarks de razonamiento con ventana larga son bajos (GPQA-Diamond 4,04; LiveCodeBench 6,29), por lo que no es fiable en tareas de codigo competitivo o ciencia avanzada.
- Sesgos conocidos: no se han publicado analisis de sesgo en la informacion disponible.
- Cobertura idiomatica limitada a ingles, chino, frances, tailandes y multilingue; el resto de idiomas no esta verificado y puede degradarse.
- El contexto maximo no se especifica en la model card; aunque se evalue MATH-500 con 16K, no conviene asumir que la ventana completa este certificada para todos los idiomas y modalidades.
- Al ser una fusion sin reentrenamiento, el comportamiento puede ser mas susceptible a interferencias entre especialistas que un modelo afinado de forma conjunta; conviene validar la tarea objetivo con datos propios.
- La puntuacion de ScreenSpot-Pro (18,72) y Chinese-EcomQA (69,36) sugiere margen de mejora; no es apto para automatizacion GUI en produccion sin verificación.
- Licencia Apache-2.0 permite uso comercial, pero el recuento de parametros esta sin verificar y el modelo base depende de terceros (expertos de distintos autores) cuyos terminos deberian revisarse individualmente.
- Modelo multimodal pequeno: la calidad de vision se limita a tareas ligeras; para OCR de documentos densos o diagramas complejos se recomienda validar frente a modelos mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Pagina del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio del toolkit: https://github.com/inclusionAI/Uni-merge
- Paper arXiv: https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Coleccion Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Contacto: mailto:yanhong.sjtu@gmail.com
