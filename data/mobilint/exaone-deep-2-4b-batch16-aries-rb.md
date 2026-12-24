# mobilint/EXAONE-Deep-2.4B-Batch16-aries-rb

## Resumen
EXAONE-Deep-2.4B-Batch16-aries-rb es una compilación del modelo LGAI-EXAONE/EXAONE-Deep-2.4B, desarrollado por LG AI Research y empaquetado por mobilint para su acelerador NPU aries-rb. Se trata de un transformador denso de 2,4 mil millones de parámetros, orientado a generación de texto en modo conversacional y distribuido con los artefactos que carga el runtime propietario de mobilint (incluido `decoder.mxq`).

Su relevancia es eminentemente práctica: permite ejecutar en hardware NPU específico un modelo cuantizado de forma agresiva (pesos de 4 y 8 bits según la proyección) manteniendo una retención cercana al 99 % en MMLU respecto al modelo en coma flotante en el mismo protocolo. Es, por tanto, una variante de despliegue para entornos de inferencia embebida con batch 16 y ventana de 1024 tokens, no un modelo nuevo.

El repositorio conserva la licencia original EXAONE AI Model License Agreement 1.1 - NC, de uso no comercial, sin conceder derechos adicionales. La ficha describe tanto el modelo base conceptual como las particularidades de esta compilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador denso (base EXAONE-Deep-2.4B), compilado para NPU aries-rb |
| Parametros totales | 2.621.440.000 (2,4 B, según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 4096 (cache); prefill con longitudes 1024, 2048 y 3072 |
| Tipos de cuantizacion | Pesos: 4 bits (ffn.down/gate/up, head, key, output, query) y 8 bits (router, value); activaciones: 16 bits (ffn.*, output) y 8 bits (head, key, query, router, value) |
| Idiomas soportados | No disponible |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (uso no comercial) |
| Formato de pesos | safetensors (`model.safetensors`) y artefacto propietario `decoder.mxq` |
| Tamano del repositorio | 10,9 GB |
| Batch de ejecucion | 16 |
| Variante de compilacion | llm-b16-s1024-c4k-cut3-global8 |
| Modos de core | mixed (`core_mode: auto`); tamaño de chunk de prefill 256 |

## Arquitectura y entrenamiento
El modelo subyacente es EXAONE-Deep-2.4B de LG AI Research, una arquitectura de transformador denso con 2.621.440.000 parámetros. Esta versión no introduce cambios arquitectónicos en el modelo base: es un proceso de compilación y cuantización posterior para el NPU aries-rb de mobilint, con calibración sobre el dataset `mobilint/EXAONE-Deep-2.4B_CalibrationDataset` y checkpoint fijado a `LGAI-EXAONE/EXAONE-Deep-2.4B@69d80cdf4784e2c182854d83e9b2d02494626a3e`. No se especifican detalles de la composición del dataset de entrenamiento original, ni el uso de RLHF o DPO, en la información disponible.

La innovación relevante de esta publicación está en la cuantización heterogénea por proyección: el router y la proyección de valor operan en 8 bits, mientras que el resto de proyecciones lo hacen en 4 bits, con activaciones de 16 bits en las capas FFN y output y de 8 bits en head, key, query, router y value. La variante añade cache de 4096 tokens (`c4k`) y un esquema de inferencia `global8`. El runtime está emparejado a versiones concretas de librerías: `transformers-mblt==0.8.0` y `vllm-mblt==0.11.0`, con `trust_remote_code=True` obligatorio para cargar el modelo.

## Capacidades
- Generación de texto en modo conversacional (`conversational` en los tags del repositorio).
- Razonamiento de varios pasos según modelo base EXAONE-Deep (incluida la variante Deep, orientada a pensamiento).
- Capacidad de ejecución en NPU aries-rb mediante runtime propietario de mobilint.
- Soporte de batch de hasta 16 peticiones concurrentes con cache de 4096 tokens.
- Utilización con vLLM a través de `vllm-mblt` y con `transformers` a través de `transformers-mblt`.
- No se declaran capacidades de tool calling, function calling, visión, audio o multilingüismo específico en la información disponible.
- El modelo base utiliza etiquetas think para el modo de razonamiento, según la práctica de la familia EXAONE-Deep (no documentada en este README).

## Casos de uso
- Atención al cliente en dispositivos o servidores con NPU aries-rb: conversaciones multipartida con hasta 1024 tokens de longitud de secuencia y cache de 4096, dependiendo del flujo de turnos.
- Clasificación y extracción de información estructurada en producción: batch de 16 reduce el coste por petición en cargas medianas.
- Asistente local en entornos industriales o de borde con NPU dedicada, donde no se quiere depender de GPUs CUDA.
- Generación asistida de documentación y borradores en herramientas internas no comerciales (la licencia NC restringe este uso a proyectos sin ánimo de lucro).
- Experimentación en investigación sobre cuantización heterogénea y retención de precisión en NPU, usando las métricas de retención incluidas.
- Integración en pipelines de evaluación interna con `vllm-mblt`, replicando el protocolo mmlu_validation 5-shot para medir impactos de cambios de compilación.
- Despliegue en sistemas multi-cliente con límite de memoria estricto: 16 peticiones simultáneas y pesos de 4 bits para las proyecciones de mayor tamaño.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu_validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Accuracy | 0.4396 | 0.4448 | 98,83 % |

Solo se ha publicado el benchmark MMLU del modelo base comparado con la versión en coma flotante evaluada en el mismo protocolo y selección de muestras. La retención del 98,83 % indica que la cuantización a 4/8 bits por proyección prácticamente no degrada la precisión observada en ese conjunto. No hay otros benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Acelerador objetivo: NPU Mobilint aries-rb; la compilación está específicamente producida para esa plataforma (`Target device: aries-rb`).
- VRAM equivalentes: no se especifica uso de RAM total ni de memoria del acelerador más allá de la cache de 4096 tokens y el batch 16. El repo ocupa 10,9 GB, con `decoder.mxq` de 1,62 GB y `model.safetensors` de 1,05 GB.
- No está pensado para ejecución en GPU NVIDIA; las librerías requeridas (`transformers-mblt`, `vllm-mblt`) están vinculadas al ecosistema de mobilint.
- Opciones de despliegue: `vllm-mblt==0.11.0` (utilizado en la evaluación) y `transformers-mblt==0.8.0` con `trust_remote_code=True`.
- Latencia y throughput: no disponibles explícitamente. El batch de runtime es 16 y las longitudes de prefill permitidas son 1024, 2048 y 3072, con chunk de 256 por modo de core.
- Configuración por capa: `core_mode: auto` y sin sobrescritura de bits por capa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXAONE-Deep-2.4B-Batch16-aries-rb (este) | 2,4 B | secuencia 1024, cache 4096 | Pesos 4/8 bits por proyeccion, activaciones 8/16 bits | EXAONE 1.1 - NC | Hugging Face, runtime mobilint |
| LGAI-EXAONE/EXAONE-Deep-2.4B | 2,4 B | según upstream (no disponible en esta ficha) | Coma flotante | EXAONE 1.1 - NC | Hugging Face (upstream) |

No se han identificado otros modelos comparables compilados para aries-rb en la información disponible. Las alternativas de 2-3 B de otros fabricantes no se detallan porque no se dispone de datos verificados en esta búsqueda; no se ofrecen cifras que no procedan de la fuente.

## Limitaciones y advertencias
- Licencia EXAONE AI Model License Agreement 1.1 - NC: restricción de uso comercial. Este repositorio mantiene la licencia original y no concede derechos adicionales.
- La variante está acoplada al hardware aries-rb y a versiones concretas de runtime (`transformers-mblt==0.8.0`, `vllm-mblt==0.11.0`); no es portable a otras plataformas sin volver a compilar.
- La longitud de secuencia efectiva está limitada a 1024 tokens por petición, con cache de hasta 4096; contextos superiores pueden comprimir la calidad respecto al modelo base.
- El batch fijo de 16 puede penalizar aplicaciones de baja concurrencia o de baja latencia.
- La cuantización a 4 bits en proyecciones de atención y FFN podría degradar tareas no medidas (razonamiento matemático, código) fuera del benchmark MMLU disponible.
- Riesgo de alucinación propio del modelo base: no se publican tasas ni evaluaciones de alineación en esta ficha.
- Idiomas soportados no disponibles en la información del repositorio; conviene validar el rendimiento en castellano antes de producción.
- `model.safetensors` y `decoder.mxq` coexisten; la ruta de inferencia real depende del runtime mobilint, por lo que no debe asumirse que el safetensors se ejecute correctamente con un stack estándar de PyTorch.
- No se ofrecen datos de sesgos ni de robustez frente a contenido sensible.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/mobilint/EXAONE-Deep-2.4B-Batch16-aries-rb
- Modelo base (upstream): https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B
- Checkpoint fijado: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B/tree/69d80cdf4784e2c182854d83e9b2d02494626a3e
- Licencia: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B/blob/69d80cdf4784e2c182854d83e9b2d02494626a3e/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/mobilint/EXAONE-Deep-2.4B_CalibrationDataset/tree/aedfd2798c86d08681303f0da48312cbb986e23b
- Configuración: https://huggingface.co/mobilint/EXAONE-Deep-2.4B-Batch16-aries-rb/blob/main/config.json
- Manifiesto de runtime: https://huggingface.co/mobilint/EXAONE-Deep-2.4B-Batch16-aries-rb/blob/main/HF_RUNTIME_MANIFEST.json
