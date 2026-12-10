# flitailabs/flitai-one-30b-a3b-fp8

## Resumen
Flitai One 30B-A3B (FP8) es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Flitai Labs, publicado en Hugging Face bajo licencia Apache 2.0. Se presenta como un motor de decisión "System-1": en lugar de generar texto de forma autorregresiva con cadenas de razonamiento, realiza una única pasada hacia delante y calcula probabilidades calibradas sobre tokens de opción (A-Z, 0-9 o 是/否), lo que lo orienta a tareas de clasificación, enrutamiento, moderación y puntuación de dificultad.

El modelo parte de una arquitectura Qwen3 MoE con 30.532.122.624 parámetros totales (30,5B) y aproximadamente 3,3B parámetros activos por token, distribuidos en 128 expertos dispersos. Se distribuye en FP8 E4M3 con cuantización por bloques de 128x128, ocupa unos 29,9 GiB de VRAM y declara una longitud de contexto de 256K tokens. La adaptación se realizó con LoRA solo en atención (13,37M parámetros entrenados sobre q_proj/k_proj/v_proj/o_proj), dejando intactos los expertos MoE.

Su relevancia actual reside en el nicho de las pasarelas de IA y orquestadores de agentes: sustituye comprobaciones costosas (500 ms a 2 s y cientos de tokens de salida por verificación) por una única pasada con max_tokens=1. Soporta únicamente chino e inglés, lo que limita su uso en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) con 128 expertos dispersos |
| Parametros totales | 30.532.122.624 (30,5B) |
| Parametros activos | ~3,3B por token |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | FP8 E4M3 con cuantizacion por bloques 128x128 (pesos nativos); variantes MLX (BF16+4-bit, 8-bit) y GGUF (Q8_0, Q4_K_M) en otros repos de la familia |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento
El modelo es un transformer MoE derivado de la familia Qwen3, con 128 expertos dispersos y solo ~3,3B parámetros activos por token sobre un total de 30,5B. La innovación principal del ajuste es el uso de Attention-Only LoRA: se entrenaron 13,37M parámetros únicamente en las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) de los 48 bloques de atención, mientras que los 128 expertos MoE se mantuvieron intactos en FP8 nativo. Según el autor, esto evita el olvido catastrófico en dominios no vistos y conserva el conocimiento del mundo del modelo base.

El entrenamiento se orienta a cuatro primitivas de decisión unificadas: clasificación multiclase y binaria (choice), guardia de seguridad de contenido (predicate en modo safety), predicados de negocio generales (predicate en modo general) y puntuación ordinal de dificultad y calidad (score). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La decodificación es de una sola pasada con max_tokens=1 sobre tokens de opción, sin sobrecarga autorregresiva.

## Capacidades
- Clasificación multiclase y binaria zero-shot: intención, sentimiento, tema y atribución de sesión mediante tokens de opción A-Z o 0-9.
- Guardia de seguridad de contenido bilingüe (chino/inglés) en modo safety, con 0,0% de falsos positivos en pruebas de empresa según el autor.
- Predicados de negocio generales: juicios sí/no agnósticos al dominio sin entrenamiento específico.
- Puntuación ordinal de dificultad y calidad (score) para enrutamiento y escalado.
- Probabilidades calibradas en una única pasada (ECE reportado entre 0,034 y 0,1399 según tarea).
- Enrutamiento y escalado en orquestadores de agentes (rol declarado de "escalation").
- Compatibilidad con vLLM y SGLang como motores de inferencia CUDA.
- Capacidades multilingües limitadas a chino e inglés.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión o audio.

## Casos de uso
- Enrutamiento de intenciones en pasarelas de IA: el modelo clasifica cada petición entrante en una de varias categorías con una sola pasada (max_tokens=1), sustituyendo llamadas a LLM generales de 500 ms a 2 s por una verificación de baja latencia.
- Moderación de contenido en plataformas bilingües chino/inglés: el modo safety evalúa riesgo con predicados sí/no y un 0,0% de falsos positivos benignos declarado en pruebas de empresa, adecuado para filtros previos a la respuesta.
- Puntuación de dificultad para escalado de consultas: la primitiva score asigna una puntuación ordinal que permite decidir si una petición se resuelve con un modelo pequeño o se escala al modelo insignia.
- Clasificación de sentimiento y tema en analítica de opiniones: los resultados zero-shot en SST-2 (95,5%) y AG News (86,0%) lo hacen utilizable sin fine-tuning para etiquetado de reseñas y noticias.
- Verificación de reglas de negocio en pipelines: los predicados generales permiten comprobar condiciones sí/no (elegibilidad, cumplimiento de políticas) sin entrenar clasificadores específicos.
- Atribución de sesión y detección de intención en asistentes conversacionales: clasifica el turno del usuario para dirigirlo al flujo adecuado dentro de un orquestador multiagente.
- Inferencia en una sola GPU de 48 GB: con 29,9 GiB de VRAM y 12,17 GiB libres para caché KV, puede desplegarse en una RTX 4090 para servir estas comprobaciones en producción.

## Benchmarks y rendimiento
Datos declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Clasificacion de sentimiento zero-shot | SST-2 (subconjunto de 200 muestras, validation) | Accuracy (%) | 95,5 |
| Clasificacion de sentimiento zero-shot | SST-2 (subconjunto de 200 muestras, validation) | ECE | 0,034 |
| Clasificacion de tema zero-shot | AG News (subconjunto de 200 muestras, test) | Accuracy (%) | 86,0 |
| Clasificacion de tema zero-shot | AG News (subconjunto de 200 muestras, test) | ECE | 0,0819 |
| Inferencia de lenguaje natural zero-shot | MNLI (subconjunto de 200 muestras, validation_matched) | Accuracy (%) | 80,5 |
| Inferencia de lenguaje natural zero-shot | MNLI (subconjunto de 200 muestras, validation_matched) | ECE | 0,1399 |
| QA booleano zero-shot | BoolQ (subconjunto de 200 muestras, validation) | Accuracy (%) | 90,5 |
| QA booleano zero-shot | BoolQ (subconjunto de 200 muestras, validation) | ECE | 0,0801 |

Además, el autor declara un 88,12% de accuracy zero-shot (ECE 0,0840) en el agregado "universal4", por encima del checkpoint MLX de precisión mixta de la misma familia. No se han publicado resultados de benchmarks en la información disponible para tareas generativas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada: ~29,9 GiB en FP8, con 12,17 GiB libres para caché KV en una GPU de 48 GB.
- GPU recomendadas: RTX 4090 de 48 GB (objetivo declarado), así como A100 y H100 para mayor throughput y contexto.
- No cabe en GPUs de consumo de 24 GB en FP8; para esos entornos la familia ofrece variantes GGUF (Q8_0/Q4_K_M, 1,2-2,0 GB) y MLX del modelo 1.7B.
- Opciones de despliegue: vLLM y SGLang (CUDA, soportados oficialmente); llama.cpp/Ollama solo para las variantes GGUF de la familia.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible; el autor destaca la eliminación de la sobrecarga autorregresiva al usar max_tokens=1.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Flitai One 30B-A3B (FP8) | 30,5B totales / 3,3B activos | 256K | FP8 safetensors | Apache 2.0 | Motor de decision System-1 de una pasada |
| Flitai One 30B-A3B (MLX) | 30,5B totales / 3,3B activos | 256K | BF16 atencion + MoE 4-bit | Apache 2.0 | Misma familia para Apple Silicon |
| Flitai One 1.7B Turbo (FP8) | 1,7B | 40K | FP8 safetensors | Apache 2.0 | Router primario ultra-rapido / edge |
| Flitai One 1.7B Turbo (GGUF) | 1,7B | 40K | GGUF Q8_0 / Q4_K_M | Apache 2.0 | Router portatil en CPU/Metal/CUDA |

No se dispone en la información proporcionada de comparaciones con modelos de otras familias; los únicos comparables documentados son los demás checkpoints de Flitai One.

## Limitaciones y advertencias
- Idiomas limitados a chino e inglés; no hay soporte declarado para castellano ni otros idiomas.
- Los benchmarks proceden del autor, no están verificados de forma independiente y se calculan sobre subconjuntos de solo 200 muestras, con alta varianza estadística.
- El ECE en MNLI (0,1399) indica una calibración notablemente peor que en el resto de tareas; conviene validar la calibración en el dominio propio antes de usar las probabilidades como umbrales.
- El modelo está diseñado para decisiones de un token; no es adecuado para generación de texto libre, razonamiento multi-paso ni tool calling según la información disponible.
- Riesgo de sesgo y alucinación inherente al modelo base Qwen3; no se documentan evaluaciones de sesgo en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios no evaluados.
- El despliegue en FP8 requiere GPU con soporte de FP8 (RTX 4090 de 48 GB, A100, H100); en hardware inferior hay que recurrir a las variantes MLX o GGUF de la familia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/flitailabs/flitai-one-30b-a3b-fp8
- Variante MLX del mismo tamano: https://huggingface.co/flitailabs/flitai-one-30b-a3b-mlx
- Variante 1.7B Turbo FP8: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-fp8
- Variante 1.7B Turbo MLX: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-mlx
- Variante 1.7B Turbo GGUF: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-gguf
- Demo en vivo (ZeroGPU Space): https://huggingface.co/spaces/flitailabs/flitai-one-demo
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
