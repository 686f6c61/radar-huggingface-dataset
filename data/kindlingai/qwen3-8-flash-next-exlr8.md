# kindlingai/Qwen3.8-Flash-Next-exlr8

## Resumen

Qwen3.8-Flash-Next exlr8 es una cuantizacion del modelo multimodal Qwen3.8-Flash-Next, publicada por kindlingai en el formato propietario exlr8 v2. El modelo base, desarrollado por el equipo Qwen (Alibaba), es un MoE hibrido multimodal con 48 capas de texto que combina 36 capas de atencion lineal Gated DeltaNet con 12 capas de atencion completa GQA-12, e incorpora una torre de vision de 27 capas. Esta version cuantizada comprime los expertos enrutados y compartidos a tres anchos de trellis (K2, K3 y K4) seleccionables en tiempo de carga.

La relevancia de esta publicacion radica en que esta disenada especificamente para dispositivos de memoria unificada de clase NVIDIA GB10 (DGX Spark, ASUS GX10), permitiendo servir un modelo de gran escala en hardware de escritorio o de un solo nodo. El perfil mas agresivo (`bit200`) ocupa 46,4 GB residentes, mientras que el mas conservador (`bit400`) llega a 76,6 GB, con divergencia KL frente a BF16 tan baja como 0,0046 en media para el perfil K4.

El modelo incorpora ademas un drafter especulativo DFlash en Q4_0 (523,8 MB) y un MTP speculative drafter de una capa, que aceleran la decodificacion en un 38% para codigo y un 61-66% en tareas estructuradas, manteniendo paridad byte a byte con decodificacion greedy. La licencia es qwen-community-1.0, lo que impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido multimodal: 36 capas Gated DeltaNet (atencion lineal) + 12 capas GQA-12 con indice disperso QSA block-4; torre de vision de 27 capas |
| Parametros totales | no disponible (repo de 257,2 GB; el modelo base no publica el conteo en la informacion disponible) |
| Parametros activos | 512 expertos enrutados con top-10 routing + 1 experto compartido con compuerta por capa; conteo exacto de parametros activos no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exlr8 v2 con trellis K2, K3 y K4 en codebook `pmcgx` (requiere redondeo E4M3); drafter DFlash en Q4_0; pesos densos, vocabulario, MTP, vision y PLE en BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (licencia "other" en Hugging Face) |
| Formato de pesos | exlr8 v2 (trellis empaquetado); drafter en pack Q4_0; densos en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next (`Qwen4ExpForConditionalGeneration`) es un transformer hibrido con 48 capas de texto. La mayoria (36) son capas de atencion lineal Gated DeltaNet, mientras que 12 son capas de atencion completa GQA-12 con un indice disperso QSA de bloque 4 aplicado en las capas 3, 7, ..., 47. Incorpora hyper-conexiones de bajo rango de 4 flujos (4 x 2560, rango 320) y una tabla de embeddings por capa (PLE) de 2/3-gramos en la capa 1 de dimensiones 320.001.536 x 160 en BF16. Los embeddings y la cabeza LM estan desligados y tienen 248.320 tokens de vocabulario.

La capa MoE contiene 512 expertos enrutados con top-10 routing mas un experto compartido con compuerta por capa. El modelo incluye un MTP speculative drafter de una capa de atencion completa (`mtp.layers.0`) y una torre de vision de 27 capas. Esta version cuantizada mantiene los densos, vocabulario, MTP, vision y PLE en BF16, y solo comprime los expertos. La innovacion tecnica clave del formato exlr8 es que el encoder busco unicamente sobre valores redondeados a E4M3, por lo que el redondeo es parte integral del formato: un decoder que no aplique redondeo E4M3 (round to nearest even, saturating) leera pesos medibles peores. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto largo (longitud exacta no disponible).
- Procesamiento multimodal image-text-to-text mediante torre de vision de 27 capas en BF16 con MRoPE 3D intercalado.
- Generacion de codigo con soporte de decodificacion especulativa DFlash (mejora del 38% en velocidad para codigo).
- Tareas estructuradas y de conteo con aceleracion del 61-66% mediante DFlash en single-stream.
- Decodificacion especulativa MTP para concurrencia multi-stream (`--mtp 0..3`).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en DGX Spark o ASUS GX10: el modelo esta disenado para dispositivos GB10 de memoria unificada; con el perfil `bit200` (46,4 GB residentes) cabe en un solo equipo y permite servir un MoE multimodal de gran escala sin infraestructura de centro de datos.
- Asistente multimodal con imagenes: gracias a la torre de vision BF16 y al pipeline image-text-to-text, se puede usar para responder preguntas sobre imagenes, extraer informacion de documentos escaneados o describir contenido visual en conversaciones multi-turno.
- Generacion de codigo en produccion: el drafter DFlash Q4_0 acelera la decodificacion un 38% en codigo con paridad byte a byte, lo que lo hace adecuado para autocompletado o generacion en IDE sin degradar la calidad respecto a greedy.
- Tareas de conteo y estructuradas: la aceleracion del 61-66% en single-stream con DFlash lo hace util para extraccion de datos estructurados, conteo de elementos o generacion de JSON/tablas donde la latencia importa.
- Servicio multi-usuario con concurrencia: el MTP drafter (`--mtp 0..3`) permite decodificacion especulativa en multi-stream, adecuado para atender varias sesiones simultaneas en un unico nodo.
- Cache de sesiones en SSD: con `KV_STORE=ssd:...` y `O_DIRECT`, se pueden mantener sesiones largas persistidas en NVMe, util para asistentes con historial extenso o agentes que reanudan conversaciones.
- Escalado horizontal TP=1 a TP=4: el motor gr8 permite distribuir el modelo en hasta cuatro equipos, lo que habilita servir el perfil `bit400` (76,6 GB) repartiendo expertos entre varias cajas.

## Benchmarks y rendimiento

Los datos disponibles son de divergencia KL y perplejidad frente a BF16, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se presentan a continuacion:

| Perfil | bpw enrutados | Tamano residente | KL media (model-written) | KL mediana (model-written) | Top-1 (model-written) | PPL WikiText (ref 3,729) |
|---|---:|---:|---:|---:|---:|---:|
| `bit200` (K2) | 2,00 | 46,4 GB | 0,0537 | 0,00743 | 92,60% | 3,845 (+3,11%) |
| `bit300` (K3) | 3,00 | 61,5 GB | 0,0124 | 0,00157 | 96,34% | 3,737 (+0,23%) |
| `bit400` (K4) | 4,00 | 76,6 GB | 0,0046 | 0,00054 | 97,70% | 3,723 (-0,17%) |

La KL se mide en `float64` sobre vocabulario completo (248.320 tokens) en 65.536 posiciones de WikiText-2 y 16.057 posiciones generadas por el modelo. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 46,4 GB (`bit200`), 61,5 GB (`bit300`) o 76,6 GB (`bit400`) residentes, mas 102,4 GB de la tabla PLE que se transmite desde NVMe local (no residente).
- Hardware objetivo: dispositivos NVIDIA GB10 de memoria unificada (DGX Spark, ASUS GX10), de uno a cuatro equipos.
- GPU consumer: el modelo esta pensado para GB10; no se confirma compatibilidad con RTX 4090 u otras GPU consumer en la informacion disponible.
- Despliegue: motor kindlingai/gr8 (`./gr8 qw38`), con TP=1 a TP=4, escalado en vivo con `GR8_PTAB=2` y `bin/g6layout`.
- Vision: se activa con `GR8_QW38_VISION=1`.
- Cache KV: soporte de `KV_STORE=ssd:...` con `O_DIRECT` sobre SSD.
- Latencia/throughput: DFlash aporta +38% en codigo y +61-66% en tareas estructuradas/conteo en single-stream; no se publican cifras absolutas de tokens por segundo.
- Sin MTP: se puede ahorrar memoria con `GR8_QW38_NO_MTP=1` (9,90 GB de densos en lugar de 15,11 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next exlr8 (este) | MoE 512 expertos top-10 | no disponible | qwen-community-1.0 | exlr8 v2 (K2/K3/K4) | Cuantizacion para GB10; 46,4-76,6 GB residentes |
| kindlingai/glm-5.3-exlr8-k2-k3-k4 | no disponible | no disponible | no disponible | exlr8 v2 | Mismo formato exlr8, otro modelo base |
| kindlingai/glm-5.3-flash-exlr8-k2-k3-k4 | no disponible | no disponible | no disponible | exlr8 v2 | Mismo formato exlr8, variante flash |
| Qwen3.8-Flash-Next (BF16 original) | no disponible | no disponible | qwen-community-1.0 | safetensors BF16 | Referencia sin cuantizar; requiere mucha mas memoria |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere redondeo E4M3 obligatorio: un decoder EXL3 estandar o cualquier decoder que omita el redondeo leera pesos medibles peores. No es compatible con cargadores genericos.
- Formato propietario exlr8 v2: solo soportado por el motor kindlingai/gr8; no funciona con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- La tabla PLE (102,4 GB) debe transmitirse desde NVMe local, lo que exige almacenamiento rapido y anade complejidad de despliegue.
- Licencia qwen-community-1.0: restricciones de uso comercial que deben revisarse antes de produccion; no es una licencia permisiva tipo Apache o MIT.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo LLM, es susceptible a generar contenido incorrecto.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso con ventanas largas.
- Solo 1 like y 35.354 descargas: comunidad pequena, lo que reduce el soporte y la validacion independiente.
- Perfil `bit200` con top-1 del 92,60%: degradacion notable frente a BF16 en tareas que requieren precision; para produccion conviene `bit300` o `bit400`.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/Qwen3.8-Flash-Next-exlr8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor gr8: https://github.com/kindlingai/gr8
- Documentacion gr8 para Qwen3.8: https://github.com/kindlingai/gr8/blob/main/docs/QWEN38.md
- Formato exlr8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Receta DGX Spark 1x: https://github.com/kindlingai/recipes/tree/main/qwen3.8-flash-next/dgx-spark/1x/exlr8-gr8
- Modelo relacionado glm-5.3: https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4
- Modelo relacionado glm-5.3-flash: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-k2-k3-k4
