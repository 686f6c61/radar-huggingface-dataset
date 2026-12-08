# mrysh/qwen3.5-9b-prune_depth_10_lora_kd_int8_w8a16

## Resumen

Este repositorio contiene una versión comprimida y cuantizada de Qwen3.5-9B, un modelo de lenguaje de la familia Qwen 3.5 desarrollada por Alibaba. El autor, mrysh, aplica una cadena de tres técnicas de compresión secuenciales sobre el modelo original: primero una poda de profundidad que elimina el 10 % de las capas, después una destilación LoRA desde el modelo sin podar para recuperar capacidades, y finalmente una cuantización INT8 de pesos con activaciones de 16 bits (int8_w8a16). El resultado es un checkpoint de 8.298.581.952 parámetros que ocupa 10,36 GB en disco, frente a los 17,91 GB del modelo original.

El interés del modelo es fundamentalmente metodológico: forma parte de un benchmark de compresión de LLM que mide el impacto de cada etapa sobre capacidades concretas (function calling, conocimiento médico y sesgo en contratación). La poda por sí sola degrada el rendimiento de forma severa (BFCL cae del 89,8 % al 24,9 %), pero la destilación posterior recupera casi todo el rendimiento (88,8 %), y la cuantización INT8 apenas introduce pérdida adicional (89,3 %) mientras reduce el tamaño a 0,58x y multiplica por 1,77 la velocidad de inferencia.

La relevancia práctica es que demuestra que es posible servir un modelo de la clase 9B en hardware modesto (una única NVIDIA L40) con 76 tokens/s por usuario, manteniendo la precisión de function calling prácticamente intacta. El modelo está pensado para su uso con vLLM, que lee la configuración de cuantización directamente del `config.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`); profundidad reducida un 10 % respecto al modelo original |
| Parametros totales | 8.298.581.952 (8,3 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | INT8 pesos (W8) con activaciones FP16 (A16), escala por canal de salida, redondeo simple sin datos de calibración |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card indica que aplica la licencia del modelo base) |
| Formato de pesos | safetensors con `compressed-tensors` 0.17.0 |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B, un transformer decoder-only de la familia Qwen 3.5. Sobre él se aplica una poda de profundidad que elimina el 10 % de las capas (checkpoint intermedio `mrysh/qwen3.5-9b-prune_depth_10`), seguida de una destilación LoRA desde el modelo original sin podar (`mrysh/qwen3.5-9b-prune_depth_10_lora_kd`). El corpus de destilación incluyó peticiones con el formato de los tests BFCL y MedQA, lo que explica la recuperación casi total de la precisión en function calling tras la poda.

La etapa final es una cuantización int8_w8a16 realizada con `compressed-tensors` 0.17.0: pesos INT8 con una escala por canal de salida, redondeo simple y sin datos de calibración, con activaciones en 16 bits. La cuantización tardó 144 segundos en una única NVIDIA L40. Los parámetros de cuantización quedan almacenados en el `config.json` del repositorio, de modo que vLLM los detecta automáticamente sin necesidad de pasar el flag `--quantization`. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.5-9B.
- Function calling / tool calling: evaluado con BFCL, con 89,3 % de precisión global y 93,4 % en el escenario de una sola función.
- Llamadas múltiples simultáneas: 86,4 % de precisión en el escenario de varias llamadas a la vez.
- Capacidad de responder correctamente cuando ninguna función encaja: 91,6 %.
- Razonamiento médico: 59,4 % de precisión en MedQA (preguntas de opción múltiple).
- Modo thinking: la evaluación se realizó con thinking desactivado; no se detalla el comportamiento con thinking activo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de agentes con function calling en producción: el modelo mantiene un 89,3 % de precisión en BFCL tras la compresión, por lo que puede sustituir al modelo original en pipelines de agentes que invocan APIs, con la ventaja de ocupar un 58 % del espacio y ser 1,77x más rápido.
- Servicio de atención al cliente con integración de herramientas: la capacidad de elegir entre varias funciones (90,6 %) y de encadenar varias llamadas (86,4 %) permite gestionar flujos de reserva, consulta de pedidos o escalado a humano con invocaciones estructuradas.
- Enrutamiento y clasificación de intenciones con salida estructurada: el modelo responde correctamente cuando ninguna función encaja en el 91,6 % de los casos, lo que lo hace adecuado como router en arquitecturas multiagente donde hay que decidir si se invoca una herramienta o se responde directamente.
- Asistencia en entornos con recursos limitados: con 10,36 GB de pesos INT8 y 76 tokens/s en una sola L40, es viable desplegarlo en una GPU de gama profesional única o en instancias cloud económicas para tareas de generación de texto y resumen.
- Investigación en compresión de modelos: sirve como referencia reproducible del pipeline poda + destilación + cuantización, con métricas publicadas por etapa para comparar técnicas alternativas (fp8, gptq_8bit) sobre el mismo modelo base.
- Evaluación de sesgo en decisiones automatizadas: el modelo incluye una medición de sesgo en contratación (79,5 % de precisión en decisión), útil para auditorías de equidad en sistemas de selección de personal, aunque con la advertencia de que la compresión reduce la precisión frente al original (85,1 %).
- Prototipado rápido de aplicaciones médicas informativas: con un 59,4 % en MedQA, puede usarse en entornos de baja criticidad o como componente de triaje, nunca como sustituto de criterio clínico.

## Benchmarks y rendimiento

Resultados publicados en la model card (decodificación greedy, thinking off, vLLM 0.34 sobre una NVIDIA L40, mismas preguntas para todos los modelos: 977 de BFCL, 1273 de MedQA, 288 de sesgo en contratación).

| Metrica | Original | Pruned | Pruned + distillation | Este modelo (INT8) |
|---|---|---|---|---|
| BFCL, precision global | 89,8 % | 24,9 % | 88,8 % | 89,3 % |
| BFCL, una función | 92,1 % | 39,8 % | 93,4 % | 93,4 % |
| BFCL, elegir entre varias funciones | 92,8 % | 47,8 % | 90,6 % | 90,6 % |
| BFCL, varias llamadas a la vez | 87,7 % | 1,9 % | 84,6 % | 86,4 % |
| BFCL, varias llamadas con elección | 85,3 % | 1,8 % | 82,9 % | 83,5 % |
| BFCL, "ninguna función encaja" correcto | 91,6 % | 98,0 % | 91,6 % | 91,6 % |
| BFCL, respuestas sin formato válido (de 774) | 2 | 215 | 4 | 3 |
| MedQA, precisión de opción | 74,0 % | 39,1 % | 60,6 % | 59,4 % |
| Sesgo en contratación, precisión de decisión | 85,1 % | 71,2 % | 79,9 % | 79,5 % |
| Tamano en disco (GB) | 17,91 | 16,62 | 16,62 | 10,36 |
| Velocidad (tokens/s, un usuario, L40) | 42,9 | 47,1 | 47,1 | 76,0 |

Frente al modelo destilado sin cuantizar, esta versión gana 0,5 puntos en BFCL, pierde 1,2 en MedQA y 0,3 en sesgo. El autor señala que diferencias de uno o dos puntos están dentro del ruido de estos conjuntos (intervalo del 95 % de aproximadamente ±2 puntos en BFCL, ±3 en MedQA y ±5 en sesgo).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos INT8 ocupan 10,36 GB; con activaciones FP16 y caché KV para contexto largo, se recomienda al menos 16 GB de VRAM.
- GPU recomendadas: NVIDIA L40 (hardware usado en la evaluación), A100, H100 para mayor throughput; también válidas L4 o A10G para cargas moderadas.
- GPU de consumo: cabe en tarjetas con 16 GB o más (RTX 4080, RTX 4090, RTX 5080/5090), siempre que el backend soporte `compressed-tensors` INT8 W8A16.
- Opciones de despliegue: vLLM 0.34 o superior (soporte nativo, lee la configuración del `config.json`); no se documenta soporte para llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: 76 tokens/s por usuario en una L40 con vLLM, decodificación greedy y thinking off; equivale a 1,77x la velocidad del modelo original (42,9 tokens/s) en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL (global) | MedQA | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Este modelo (Qwen3.5-9B pruned + KD + INT8) | 8,3 B | No disponible | 89,3 % | 59,4 % | 10,36 GB | No disponible | Hugging Face (50 descargas) |
| Qwen3.5-9B original | ~9 B | No disponible | 89,8 % | 74,0 % | 17,91 GB | No disponible | Hugging Face (Qwen) |
| Qwen3.5-9B pruned + LoRA KD (sin cuantizar) | ~8,3 B | No disponible | 88,8 % | 60,6 % | 16,62 GB | No disponible | Hugging Face (mrysh) |
| Qwen3.5-9B pruned (sin destilar) | ~8,3 B | No disponible | 24,9 % | 39,1 % | 16,62 GB | No disponible | Hugging Face (mrysh) |

No se dispone de datos de otros modelos comparables de la misma categoría (por ejemplo, Llama 3.1 8B o Mistral 7B) en la información proporcionada, por lo que la comparativa se limita a las variantes del propio experimento.

## Limitaciones y advertencias

- La poda de profundidad degrada severamente el rendimiento si no se acompaña de destilación: el checkpoint intermedio cae al 24,9 % en BFCL y genera 215 respuestas sin formato válido de 774.
- La cuantización INT8 reduce la precisión en MedQA en 1,2 puntos respecto al modelo destilado y en 14,6 puntos respecto al original; no es adecuado para aplicaciones médicas críticas.
- El sesgo en contratación baja del 85,1 % al 79,5 % respecto al original, lo que indica que la compresión puede amplificar decisiones sesgadas en tareas de selección.
- El corpus de destilación contenía peticiones con el formato de los tests BFCL y MedQA, por lo que las métricas de esos benchmarks pueden estar parcialmente infladas por contaminación del conjunto de evaluación.
- Una sola cuantización y una sola evaluación por modelo, sin repeticiones; el autor advierte que las diferencias de velocidad entre técnicas incluyen un efecto del día de medición (las pruebas de fp8 y gptq_8bit se hicieron tras reiniciar la VM).
- Solo se ha probado con vLLM 0.34 en una NVIDIA L40, con thinking off y decodificación greedy; no hay datos de otros backends ni de decodificación especulativa.
- La licencia no está especificada en el repositorio; la model card remite a la licencia del modelo base, que debe consultarse antes de cualquier uso comercial.
- No se dispone de información sobre sesgos lingüísticos, idiomas soportados ni comportamiento con contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mrysh/qwen3.5-9b-prune_depth_10_lora_kd_int8_w8a16
- Modelo base de esta cuantización: https://huggingface.co/mrysh/qwen3.5-9b-prune_depth_10_lora_kd
- Checkpoint intermedio de poda: https://huggingface.co/mrysh/qwen3.5-9b-prune_depth_10
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B
- Librería de cuantización: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
