# mobilint/Qwen3-8B-Batch16-aries-rb

## Resumen
Qwen3-8B-Batch16-aries-rb es una compilación cuantizada de Qwen/Qwen3-8B publicada por Mobilint para su acelerador NPU aries-rb. No es un modelo nuevo: es un artefacto de despliegue que empaqueta los pesos del Qwen3-8B original en formatos propietarios (`decoder.mxq`, `model.safetensors`) junto con un manifiesto de runtime y un proxy de Python para cargarlo desde `transformers` y `vLLM` mediante los paquetes `transformers-mblt` y `vllm-mblt`.

El interés es de tipo infraestructural: permite ejecutar un LLM de 8B parámetros en hardware NPU con cuantización mixta por proyección (4 y 8 bits en pesos, 8 y 16 bits en activaciones) y un esquema de inferencia con batch 16 y longitud máxima de secuencia 1024. La ventana de caché configurada es de 4096 tokens, inferior al contexto nativo del modelo base, por lo que el despliegue está pensado para cargas de trabajo acotadas en longitud.

La relevancia actual radica en que muestra un patrón creciente: modelos open weights recompilados para aceleradores específicos, con métricas de retención frente al modelo en coma flotante. En la evaluación publicada para MMLU validation (5-shot), la versión NPU obtiene 0.7204 frente a 0.7355 del modelo float, una retención del 97.96%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) compilado para NPU aries-rb; capas en modos de core mixtos |
| Parametros totales | No disponible en la información (el modelo base Qwen3-8B tiene ~8B; los metadatos del Hub informan 622.329.856 parámetros de pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia máxima; caché máxima de 4096 tokens; longitudes de caché de prefill [1024, 2048, 3072] |
| Tipos de cuantizacion | Pesos: 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value); activaciones: 16 bits (ffn.*, output) y 8 bits (head, key, query, router, value) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-8B, sin derechos adicionales) |
| Formato de pesos | `model.safetensors`, `decoder.mxq`, `HF_RUNTIME_MANIFEST.json`, `proxy_qwen3.py` |

## Arquitectura y entrenamiento
El artefacto no entrena un modelo nuevo: compila el checkpoint `Qwen/Qwen3-8B@b968826d9c46dd6066d109eabc6255188de91218` para el NPU aries-rb. La variante de compilación es `llm-b16-s1024-c4k-cut3-global8`, con esquema de inferencia `global8`, batch de runtime 16, tamaño de chunk de prefill de 256 tokens por modo de core y modo `auto` (las capas se ejecutan en modos de core distintos según config.json).

La cuantización es mixta y por proyección: las proyecciones FFN y de salida usan 4 bits en pesos con activaciones de 16 bits, mientras que router y value usan 8 bits en pesos y activaciones, y head, key y query usan 4 bits en pesos con activaciones de 8 bits. No hay sobrescritura de bits por capa. El proceso de calibración se documenta en el dataset `mobilint/Qwen3-8B_CalibrationDataset` (revisión `b34c35ac9ed858cdd6f23426b802070433211d10`). No se especifican en la información disponible detalles sobre datos de entrenamiento, RLHF o DPO del modelo base, ni innovaciones de decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto conversacional en inglés y otros idiomas del modelo base (los idiomas concretos no están listados en esta ficha).
- Razonamiento y matemáticas heredados de Qwen3-8B.
- Generación de código y tareas de instrucción general, según las capacidades del modelo base.
- Ejecución en NPU aries-rb con batch 16, pensada para servir peticiones concurrentes de longitud acotada.
- Integración con `transformers` (vía `transformers-mblt==0.8.0`) y con `vLLM` (vía `vllm-mblt==0.11.0`).
- Soporte de `trust_remote_code=True` para cargar el proxy `proxy_qwen3.py`.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido específicas de esta compilación.

## Casos de uso
- Servicio de chat en NPU aries-rb: el modelo está compilado para batch 16 y secuencia máxima 1024, por lo que encaja en despliegues de atención al cliente con turnos cortos y concurrencia moderada, aprovechando la caché de 4096 tokens para mantener historial reciente.
- Clasificación y extracción de información en pipelines internos: las tareas de resumen, etiquetado y extracción de entidades caben dentro de los 1024 tokens de entrada y se benefician de la cuantización 4/8 bits para reducir huella de memoria en el acelerador.
- Generación de código en entornos con requisitos de eficiencia energética: al ejecutarse sobre NPU en lugar de GPU, es adecuado para estaciones de trabajo o servidores edge donde el consumo y la disponibilidad de GPU son limitantes.
- Prototipado con vLLM: el paquete `vllm-mblt==0.11.0` permite levantar un servidor compatible con la API de vLLM y reutilizar código existente de despliegue, siempre que el backend sea el NPU aries-rb.
- Evaluación comparativa de cuantización: el repositorio publica métricas de retención (97.96% en MMLU validation) que sirven para validar si la pérdida de precisión es aceptable antes de adoptar el despliegue en producción.
- Investigación sobre compilación de LLM para aceleradores: el manifiesto de runtime, el proxy y la configuración de modos de core documentan el flujo completo de compilación y son útiles como referencia para reproducir despliegues similares en otros modelos.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0.7204 | 0.7355 | 97.96% |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- Hardware objetivo: NPU Mobilint aries-rb; no es un modelo pensado para ejecutarse en GPU convencional.
- Tamaño del repositorio: 22.5 GB, con `decoder.mxq` de ~4.17 GB y `model.safetensors` de ~2.49 GB.
- VRAM estimada: no disponible para GPU; el despliegue está atado al NPU aries-rb y a su memoria.
- GPU recomendadas: no aplica; no se documenta ejecución en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible; el artefacto está compilado para NPU.
- Opciones de despliegue: `transformers` con `transformers-mblt==0.8.0` y `vLLM` con `vllm-mblt==0.11.0`, ambas con `trust_remote_code=True`.
- Latencia y throughput estimados: no disponibles; el batch de runtime es 16 y el chunk de prefill es de 256 tokens por modo de core.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Batch16-aries-rb | ~8B (base); 622.329.856 en metadatos de pesos | 1024 secuencia / 4096 caché | MMLU validation 5-shot: 0.7204 (NPU) | Apache-2.0 | Hugging Face, requiere NPU aries-rb |
| Qwen/Qwen3-8B | ~8B | No disponible en esta ficha | MMLU validation 5-shot: 0.7355 (float) | Apache-2.0 | Hugging Face, GPU/CPU |
| Otras compilaciones de Qwen3-8B para NPU | No disponible | No disponible | No disponible | Apache-2.0 (heredada) | No disponible |

## Limitaciones y advertencias
- Dependencia de hardware: el modelo solo funciona en NPU aries-rb; no es portable a GPU ni CPU sin recompilación.
- Contexto reducido: la secuencia máxima es 1024 tokens y la caché máxima 4096, por debajo del contexto nativo de Qwen3-8B, lo que limita tareas de contexto largo.
- Cuantización agresiva: pesos en 4 bits en la mayoría de proyecciones y activaciones en 8 bits en head, key, query, router y value; puede degradar tareas sensibles a precisión más allá del 2% observado en MMLU.
- Licencia: Apache-2.0 heredada de Qwen/Qwen3-8B; el repositorio no concede derechos adicionales y cualquier uso comercial debe cumplir la licencia upstream.
- Idiomas: no se documentan los idiomas soportados en esta ficha; conviene verificar el modelo base antes de desplegar en producción multilingüe.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad ni de seguridad específicas para esta compilación.
- Sesgos: no se documentan análisis de sesgo para esta compilación.
- Runtime propietario: requiere `transformers-mblt==0.8.0` y `vllm-mblt==0.11.0`, con `trust_remote_code=True`, lo que implica ejecutar código del autor.

## Enlaces
- Hugging Face: https://huggingface.co/mobilint/Qwen3-8B-Batch16-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Checkpoint upstream: https://huggingface.co/Qwen/Qwen3-8B@b968826d9c46dd6066d109eabc6255188de91218
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen3-8B_CalibrationDataset/tree/b34c35ac9ed858cdd6f23426b802070433211d10
- Licencia upstream: https://huggingface.co/Qwen/Qwen3-8B
