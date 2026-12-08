# mrysh/qwen3.5-4b-prune_depth_10_lora_kd_int8_w8a16

## Resumen

Este modelo es el resultado final de un experimento de compresión de LLM en tres etapas encadenadas sobre `Qwen/Qwen3.5-4B`: primero una poda de profundidad (se elimina el 10 % de las capas), después una destilación mediante LoRA desde el modelo original sin podar y, por último, una cuantización INT8 de pesos con activaciones de 16 bits (`int8_w8a16`). Lo publica el usuario `mrysh` como parte de un benchmark de compresión de modelos, y el resultado es un checkpoint de 3.866.979.776 parámetros (unos 3,87 mil millones) que ocupa 4,53 GB en disco, frente a los 8,41 GB del modelo de partida.

La relevancia de esta ficha no está en el modelo en sí, sino en lo que documenta: el autor mide el efecto de cada etapa sobre tres conjuntos de evaluación (BFCL de function calling, MedQA de conocimiento médico y un test de sesgo en contratación), con el mismo hardware y las mismas preguntas. Los datos muestran que la poda sola destroza el rendimiento en function calling (del 88,0 % al 34,2 % en BFCL global), que la destilación lo recupera casi por completo (87,5 %) y que la cuantización INT8 posterior apenas mueve las métricas (87,6 %) mientras reduce el tamaño a la mitad y multiplica por 1,68 la velocidad de generación.

El modelo hereda la arquitectura y el tokenizador de Qwen3.5-4B (identificador de arquitectura `qwen3_5_text`), pero la model card no detalla la arquitectura interna, los datos de entrenamiento originales ni la longitud de contexto. La licencia del modelo base es la que aplica, aunque no se especifica en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (derivada de Qwen3.5-4B, con el 10 % de las capas eliminadas por poda de profundidad); detalles internos no disponibles |
| Parametros totales | 3.866.979.776 (3,87 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 de pesos (escala por canal de salida, redondeo simple, sin datos de calibración) con activaciones de 16 bits; técnica `int8_w8a16` |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica que se aplica la licencia del modelo base, sin especificarla) |
| Formato de pesos | safetensors, con metadatos de cuantización en `compressed-tensors` 0.17.0 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` y se construye en tres pasos secuenciales documentados por el autor. El primero es una poda de profundidad que elimina el 10 % de las capas, dando lugar a `mrysh/qwen3.5-4b-prune_depth_10`. El segundo es una destilación con LoRA desde el modelo original sin podar, que produce `mrysh/qwen3.5-4b-prune_depth_10_lora_kd`. El tercero es la cuantización INT8 de pesos con activaciones FP16 mediante la librería `compressed-tensors` 0.17.0, que genera este checkpoint.

La cuantización usa una escala por canal de salida, redondeo simple y no requiere datos de calibración; el proceso completo tardó 77 segundos en una única GPU NVIDIA L40. Los parámetros de cuantización quedan guardados en el `config.json` del repositorio, de modo que vLLM los detecta automáticamente sin necesidad de pasar el flag `--quantization`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus de destilación (más allá de que contenía peticiones con el formato de los tests BFCL y MedQA, según advierte el autor) ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento general, heredados de Qwen3.5-4B y parcialmente preservados tras la compresión.
- Function calling / tool calling: es la capacidad central evaluada, con un 87,6 % de acierto global en BFCL, incluyendo selección entre varias funciones (94,2 %) y llamadas múltiples simultáneas (80,9 %).
- Detección de "ninguna función encaja": responde correctamente en el 92,1 % de los casos del subconjunto correspondiente de BFCL.
- Conocimiento médico y respuesta a preguntas de opción múltiple: 70,1 % de acierto en MedQA.
- Razonamiento en modo "thinking off": todas las evaluaciones se hicieron con el modo de pensamiento desactivado y decodificación greedy; no hay datos sobre el modo thinking.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Despliegue de agentes con function calling en producción: el modelo conserva un 87,6 % de acierto en BFCL tras la compresión, con solo 2 respuestas de formato inválido sobre 774, lo que lo hace viable para orquestación de herramientas en pipelines de agentes donde el coste por token y la latencia importan.
- Servicio de atención al cliente con integración de API: la capacidad de elegir entre varias funciones (94,2 %) y de encadenar varias llamadas (80,9 %) permite enrutar consultas a sistemas de ticketing, CRM o consulta de pedidos desde un único modelo pequeño.
- Asistente clínico de triaje o formación: con un 70,1 % en MedQA, es adecuado como apoyo documental o para generar borradores de respuesta que un profesional revisa, no como sustituto de criterio médico.
- Evaluación de sesgos en sistemas de selección: el propio autor lo usa para medir sesgo en decisiones de contratación (78,1 % de acierto), por lo que sirve como banco de pruebas de pipelines de RR. HH. antes de desplegar modelos mayores.
- Inferencia de bajo coste en una sola GPU: a 122,9 tokens/s con un solo usuario en una L40 y 4,53 GB en disco, encaja en entornos con presupuesto de VRAM ajustado o en instancias cloud de gama media.
- Prototipado rápido de aplicaciones LLM: al cargarse directamente en vLLM sin flags adicionales y ocupar menos de la mitad que el original, reduce el tiempo de arranque y el coste de experimentación en equipos pequeños.
- Investigación en compresión de modelos: sirve como referencia reproducible de la secuencia poda → destilación → cuantización, con métricas publicadas para cada etapa.

## Benchmarks y rendimiento

Datos del autor: decodificación greedy, thinking off, vLLM 0.34 sobre una NVIDIA L40, mismas preguntas para todos los modelos (977 de BFCL, 1273 de MedQA, 288 de sesgo en contratación).

| Metrica | Original | Podado | Podado + destilado | Este modelo |
|---|---|---|---|---|
| BFCL, acierto global de function call | 88,0 % | 34,2 % | 87,5 % | 87,6 % |
| BFCL, una sola función | 90,8 % | 61,2 % | 91,1 % | 91,1 % |
| BFCL, elegir entre varias funciones | 92,8 % | 50,0 % | 94,2 % | 94,2 % |
| BFCL, varias llamadas a la vez | 83,3 % | 1,9 % | 80,9 % | 80,9 % |
| BFCL, varias llamadas con elección | 83,5 % | 4,1 % | 81,8 % | 82,4 % |
| BFCL, "ninguna función encaja" correcto | 91,6 % | 88,7 % | 92,1 % | 92,1 % |
| BFCL, respuestas sin formato válido (de 774) | 1 | 437 | 5 | 2 |
| MedQA, acierto de opción | 70,8 % | 66,3 % | 69,8 % | 70,1 % |
| Sesgo en contratación, acierto de decisión | 77,4 % | 67,4 % | 78,8 % | 78,1 % |
| Tamano en disco (GB) | 8,41 | 7,75 | 7,75 | 4,53 |
| Velocidad (tokens/s, un usuario, L40) | 73,2 | 70,8 | 80,1 | 122,9 |

Frente al modelo destilado sin cuantizar, este checkpoint gana 0,1 puntos en BFCL, 0,4 en MedQA y pierde 0,7 en sesgo de contratación; el autor señala que diferencias de uno o dos puntos están dentro del ruido de estos conjuntos (intervalo del 95 % de aproximadamente ±2 puntos en BFCL, ±3 en MedQA y ±5 en sesgo). Respecto al original, el tamaño es 0,54x y la velocidad 1,68x.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,53 GB en disco en INT8; en inferencia con vLLM hay que sumar caché KV y overhead del runtime, por lo que se recomienda al menos 8-10 GB de VRAM para contextos moderados (estimación orientativa; el autor no publica cifras de VRAM).
- GPU recomendadas: el autor valida el modelo en una NVIDIA L40. Por tamaño, debería caber en RTX 4090 (24 GB), RTX 4080 (16 GB), L4 (24 GB) y A10G (24 GB); no hay datos publicados de estas GPU.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más, aunque no está verificado por el autor.
- Opciones de despliegue: vLLM 0.34 es el único runtime probado y lee la cuantización automáticamente desde `config.json` (`vllm serve mrysh/qwen3.5-4b-prune_depth_10_lora_kd_int8_w8a16`). Otros runtimes como llama.cpp, Ollama o TGI no están documentados para este checkpoint; al usar `compressed-tensors`, la compatibilidad con ellos no está garantizada.
- Latencia y throughput: 122,9 tokens/s con un solo usuario en una L40, decodificación greedy y thinking off. No hay datos de throughput con lotes concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL global | MedQA | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Este modelo (`mrysh/qwen3.5-4b-prune_depth_10_lora_kd_int8_w8a16`) | 3,87 B | no disponible | 87,6 % | 70,1 % | 4,53 GB | no disponible | Hugging Face, 44 descargas |
| `Qwen/Qwen3.5-4B` (original) | ~4 B (8,41 GB en FP16) | no disponible | 88,0 % | 70,8 % | 8,41 GB | no disponible | Hugging Face |
| `mrysh/qwen3.5-4b-prune_depth_10_lora_kd` (destilado sin cuantizar) | ~3,87 B | no disponible | 87,5 % | 69,8 % | 7,75 GB | no disponible | Hugging Face |
| `mrysh/qwen3.5-4b-prune_depth_10` (solo podado) | ~3,87 B | no disponible | 34,2 % | 66,3 % | 7,75 GB | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (por ejemplo, otras variantes de Qwen3.5-4B cuantizadas con GPTQ o FP8) más allá de las mencionadas en la model card; el autor indica que midió `fp8` y `gptq_8bit` en un segundo día, pero no incluye sus resultados en esta ficha.

## Limitaciones y advertencias

- Una sola cuantización y una sola evaluación por modelo, sin repeticiones; las diferencias de uno o dos puntos entre variantes no son estadísticamente significativas.
- Las mediciones de velocidad entre técnicas de cuantización se hicieron en días distintos (INT8 el 19 de noviembre; FP8 y GPTQ el 20, tras reiniciar la VM), por lo que incluyen un efecto de día de medición.
- Solo se ha probado con vLLM 0.34 en una NVIDIA L40, con thinking off y decodificación greedy; el comportamiento en otros runtimes, con sampling o con el modo thinking activado no está documentado.
- El corpus de destilación contenía peticiones con el formato exacto de los tests BFCL y MedQA, lo que puede inflar el rendimiento en esas evaluaciones concretas y no garantiza la misma calidad en dominios no representados.
- La poda de profundidad degrada gravemente el function calling si no se compensa con destilación (34,2 % frente a 88,0 %); cualquier modificación adicional de los pesos sin reevaluar puede reproducir ese colapso.
- Riesgo de alucinación y sesgos: no hay evaluación específica más allá del test de sesgo en contratación (78,1 %), y el autor no documenta sesgos por idioma, género o etnia.
- Idiomas soportados no disponibles; no se recomienda asumir multilingüismo sin verificación.
- Licencia no especificada: la model card remite a la licencia del modelo base sin nombrarla, por lo que el uso comercial requiere consultar la licencia de `Qwen/Qwen3.5-4B` antes de desplegar.
- Contexto máximo no disponible, lo que impide planificar aplicaciones con ventanas largas sin probarlo empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrysh/qwen3.5-4b-prune_depth_10_lora_kd_int8_w8a16
- Modelo base de la destilación: https://huggingface.co/mrysh/qwen3.5-4b-prune_depth_10_lora_kd
- Modelo solo podado: https://huggingface.co/mrysh/qwen3.5-4b-prune_depth_10
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Librería de cuantización: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
