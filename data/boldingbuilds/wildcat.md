# BoldingBuilds/Wildcat

## Resumen

Wildcat es una versión comprimida y "reparada" de d3-ultra, un modelo de decisión de 27B parámetros de la familia Qwen3.5. Lo desarrolla BoldingBuilds y su propósito es responder preguntas de decisión (elegir una opción, sí/no, puntuar en una escala) devolviendo una probabilidad para cada respuesta, en lugar de generar texto libre. La innovación principal es que reduce el modelo original de aproximadamente 54 GB en bf16 a unos 13 GB mediante cuantización de 3 bits con HQQ, manteniendo una calidad cercana al original.

El modelo está pensado para ejecutarse en una única GPU de 24 GB, lo que lo hace accesible en hardware consumer de gama alta (probado en una RTX 3090). Para recuperar la calidad perdida por la cuantización agresiva, se aplica una LoRA de reparación entrenada para imitar las distribuciones de probabilidad de tres modelos maestros: el propio d3-ultra, Jeffan y Fastino GLiDE.

Es relevante porque demuestra que es posible llevar un modelo de decisión de 27B a un formato de 3 bits con pérdidas mínimas (0,9 puntos en el índice público de Decision Index 0.3) y desplegarlo en hardware asequible. La licencia es la Fastino Community License, con restricciones para uso comercial en empresas de más de 10 millones de dólares de facturación anual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con capas lineales cuantizadas a 3 bits y resto en bf16 |
| Parametros totales | 27B (heredados de d3-ultra) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits HQQ (group size 64) en 400 capas lineales de texto; resto bf16 |
| Idiomas soportados | no disponible |
| Licencia | Fastino Community License (derivada de GLiDE); pesos base d3-ultra Apache-2.0 |
| Formato de pesos | safetensors (q3.safetensors empaquetado, model-rest.safetensors bf16, lora.safetensors) |

## Arquitectura y entrenamiento

Wildcat parte de d3-ultra, un transformer de 27B parámetros de la familia Qwen3.5 especializado en tareas de decisión y clasificación. La compresión se realiza en dos fases. Primero, las 400 capas lineales de texto se cuantizan a 3 bits con HQQ (group size 64), almacenando los códigos empaquetados en dos planos (2 bits + 1 bit) que un kernel Triton descomprime justo antes de cada matmul, con equivalencia bit a bit respecto al dequantize de HQQ. El vision tower, embeddings, norms y las proyecciones `in_proj_a`/`in_proj_b` permanecen en bf16.

Segundo, se entrena una LoRA de reparación (rank 32, dos semillas) sobre el modelo cuantizado congelado para igualar las probabilidades de respuesta de tres maestros: d3-ultra, Jeffan y Fastino GLiDE. Las preguntas de entrenamiento provienen únicamente de splits públicos de datasets con licencias permisivas, verificadas contra el Decision Index para evitar fugas. Finalmente, se promedian dos adaptadores entrenados con semillas distintas, cada uno a media intensidad. El modelo se construyó con Fastino GLiDE.

## Capacidades

- Clasificación zero-shot y preguntas de decisión: elegir una opción entre varias, responder sí/no y puntuar en una escala, devolviendo una probabilidad por respuesta.
- Clasificación y recuperación (retrieval & classification): buen rendimiento en tareas de emparejamiento y categorización.
- Herramientas y automatización: puntuación destacada en el área de Tools & automation del Decision Index (87,2).
- Comprensión del lenguaje: tareas de lenguaje natural con ganancias notables gracias a la LoRA de reparación (por ejemplo, +8,7 en iSarcasmEval).
- Capacidades multimodales heredadas de d3-ultra (vision tower en bf16), aunque no evaluadas en Wildcat para tareas de localización de imágenes y vídeo (Box y Track).
- No es un modelo generativo de texto libre: su salida es una distribución de probabilidad sobre opciones.
- Soporte de tool calling y agentes: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Enrutamiento de consultas en pipelines de IA: Wildcat puede decidir a qué modelo o herramienta derivar una petición (clasificación entre opciones) con una probabilidad asociada, lo que permite umbrales de confianza y fallback. Su bajo consumo (13 GB) lo hace viable en una GPU de 24 GB junto a otros servicios.
- Moderación y filtrado de contenido: formular preguntas binarias (sí/no) sobre textos para decidir si requieren revisión, aprovechando la salida probabilística para calibrar el umbral de sensibilidad.
- Clasificación de tickets de soporte: asignar categorías o prioridades a incidencias mediante preguntas de elección múltiple, con la probabilidad como medida de incertidumbre para escalar casos ambiguos.
- Evaluación automática de respuestas: puntuar en una escala la calidad de respuestas generadas por otros modelos, usando la distribución de probabilidad como señal continua en lugar de una etiqueta discreta.
- Extracción de entidades y relaciones: tareas de clasificación de entidades financieras (FinEntity) y similares, donde la LoRA de reparación mejora el rendimiento sobre la cuantización base.
- Automatización de decisiones en agentes: integrar Wildcat como componente de decisión (system-one) en un agente multi-paso, donde responde rápidamente qué acción tomar entre un conjunto predefinido, con latencia mediana de 157 ms por petición en una RTX PRO 6000.
- Investigación sobre cuantización extrema: servir como caso de estudio reproducible de compresión a 3 bits con reparación LoRA para investigadores que evalúan el equilibrio entre memoria y calidad.

## Benchmarks y rendimiento

Resultados en el índice público Decision Index 0.3 (140.620 peticiones, una RTX PRO 6000):

| Área (índice público, skill) | Wildcat | d3-ultra (board) |
|---|---|---|
| Knowledge & reasoning | 58,9 | 62,3 |
| Language understanding | 73,7 | 72,4 |
| Retrieval & classification | 71,9 | 71,8 |
| Tools & automation | 87,2 | 87,8 |
| Arts & human taste | 60,7 | 63,5 |
| **Index** | **70,66** | **71,57** |

El modelo pierde entre 3 y 10 puntos en tareas de razonamiento multi-paso y conocimiento difícil (MuSR, GPQA Diamond, CRUXEval, MMLU-Pro, GSM8K). La LoRA de reparación aporta ganancias en tareas de lenguaje (iSarcasmEval +8,7, FinEntity +2,7).

Rendimiento de velocidad sobre la ejecución pública completa en una RTX PRO 6000 (una petición a la vez): mediana de 157 ms, p80 de 351 ms por petición. La media es de 1.258 ms debido a unas 1.000 peticiones largas de ToolRet que tardan minutos cada una; sin ToolRet, la media es de 438 ms. En 750 filas muestreadas, Wildcat y d3-ultra quedaron a la par (media 818 vs 932 ms).

## Requisitos de hardware

- VRAM estimada: 13,19 GiB cargado; descarga de 13,6 GiB. Requiere GPU NVIDIA con 24 GB o más.
- GPU recomendadas: RTX 3090 (probada), RTX 4090, RTX PRO 6000, A100, H100. En tarjetas de más de 72 GB se descomprime a bf16 y se fusiona la LoRA para mayor velocidad.
- Cabe en GPU consumer: sí, en RTX 3090, RTX 4090 y modelos con 24 GB o más.
- En tarjetas de menos de 40 GB el motor responde una pregunta a la vez (batch size 1) para que quepan peticiones con muchas preguntas largas.
- Opciones de despliegue: motor propio `d3_q3` sobre transformers, con Triton y accelerate; integración con el kit Decision Index. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 157 ms y p80 de 351 ms por petición en RTX PRO 6000; peticiones muy largas pueden recurrir a una ruta más lenta.
- El kernel empaquetado es Triton y solo se ha ejecutado en NVIDIA (CUDA); AMD no está probado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Índice público | Licencia | Memoria |
|---|---|---|---|---|---|
| Wildcat | 27B (3 bits) | no disponible | 70,66 | Fastino Community License | 13,19 GiB |
| d3-ultra | 27B (bf16) | no disponible | 71,57 | Apache-2.0 | ~54 GB |
| Jeffan | no disponible | no disponible | no disponible | no disponible | no disponible |
| Fastino GLiDE | no disponible | no disponible | no disponible | no disponible | no disponible |

Wildcat es una versión comprimida de d3-ultra: misma arquitectura y parámetros, pero con cuantización de 3 bits y LoRA de reparación. La diferencia de calidad es de 0,9 puntos en el índice público a cambio de reducir el requisito de memoria de ~54 GB a ~13 GB. Jeffan y Fastino GLiDE se usaron como maestros de entrenamiento, pero no se dispone de sus especificaciones ni resultados en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad en razonamiento multi-paso y conocimiento difícil: entre 3 y 10 puntos menos que d3-ultra en MuSR, GPQA Diamond, CRUXEval, MMLU-Pro y GSM8K.
- Tareas de localización de imágenes y vídeo (Box y Track) no evaluadas; se espera que sean más débiles que en d3-ultra.
- Solo probado en GPU NVIDIA con CUDA; el kernel Triton no se ha validado en AMD.
- No es un modelo generativo de texto libre: su uso está limitado a tareas de decisión y clasificación.
- Licencia Fastino Community License: uso comercial permitido con atribución ("Built with Fastino GLiDE"); empresas con más de 10 millones de dólares de facturación anual necesitan un acuerdo separado con Fastino para uso en producción. Evaluación, pruebas, benchmarking e investigación no cuentan como producción.
- Riesgo de alucinación en las probabilidades: al ser un modelo de decisión, puede asignar alta confianza a opciones incorrectas en dominios fuera de su distribución de entrenamiento.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingüe.
- Longitud de contexto no documentada.
- El ranking del board usa pruebas privadas no vistas por los autores, por lo que el índice público puede no reflejar el rendimiento real en la clasificación oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BoldingBuilds/Wildcat
- Modelo base d3-ultra: https://huggingface.co/vllm-sr/d3-ultra
- Fastino GLiDE: https://huggingface.co/fastino/GLiDE
- Jeffan (maestro): https://huggingface.co/tattrongvu
- Licencia Fastino Community: https://huggingface.co/BoldingBuilds/Wildcat-d3-ultra-3bit/blob/main/LICENSES/FASTINO-LICENSE.txt
