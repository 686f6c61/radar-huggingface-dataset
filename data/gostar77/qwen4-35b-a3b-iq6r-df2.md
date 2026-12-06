# gostar77/qwen4-35b-a3b-iq6r-df2

## Resumen

Qwen4-35B-A3B IQ6R + DFlash2 es una distribución cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario gostar77. No se trata de un modelo entrenado desde cero, sino de un contenedor de pesos optimizado para el motor de inferencia radiance (versión 2.6.0), orientado a GPUs AMD RDNA4 con ROCm. El paquete combina los expertos enrutados del MoE original a ~6 bits mediante códigos trellis y GPTQ, el drafter RadixArk DFlash2 fusionado para decodificación especulativa, y la tabla PLE n-gram conservada íntegramente en BF16.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con arquitectura híbrida que incluye atención, capas GatedDeltaNet y hyper-connections, además de una torre de visión que lo habilita para tareas image-text-to-text. El contexto declarado es de 262.144 tokens, con entrenamiento hasta 1M. La relevancia de esta ficha reside en que documenta una de las pocas cuantizaciones publicadas para el stack AMD/ROCm de este modelo, con métricas de divergencia KL frente a BF16 sobre 651.762 posiciones evaluadas.

El artefacto se distribuye como un único fichero `.rad` de 67,19 GiB, del cual 38,15 GiB corresponden a la tabla PLE en BF16 que se lee desde RAM del host, dejando 29,0 GiB en las GPUs. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención + GatedDeltaNet + hyper-connections) con torre de visión |
| Parametros totales | 35B (según denominación del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, según denominación) |
| Longitud de contexto | 262.144+ tokens (entrenado hasta 1M) |
| Tipos de cuantizacion | Expertos enrutados a 6 bits (TCQ-16, codebook `mad`, FWHT-128, escalas f32 por fila, GPTQ); tronco en int8 rotado con activaciones int8; 38 expertos outlier en BF16; router, normas, GDN, embeddings, tabla PLE y torre de visión en BF16; drafter en int8 RTN |
| Idiomas soportados | no disponible (la model card no los enumera; el corpus de evaluación incluye Wikipedia en 15 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedor propietario del motor radiance) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con capas de atención estándar combinadas con GatedDeltaNet y mecanismos de hyper-connection en el residual. Esta distribución no reentrena el modelo: aplica cuantización post-entrenamiento sobre los pesos originales. Los expertos enrutados se comprimen a 6 bits mediante códigos trellis (TCQ-16 con codebook `mad`, transformada FWHT-128, escalas f32 por fila) y GPTQ calibrado contra Hessianas por experto, con un `tcq_gain` de 1,24; 38 expertos considerados outlier se mantienen en BF16. El tronco (atención, GatedDeltaNet, experto compartido y lm_head) se almacena como int8 rotado con GPTQ donde existe Hessiana y RTN con búsqueda de escala en el resto.

La innovación principal del paquete es la integración del drafter RadixArk DFlash2 con `block_size=8` (7 tokens por pasada) en int8 RTN, que habilita decodificación especulativa. La tabla PLE n-gram se conserva en BF16 completo y reside en RAM del host, lo que reduce la huella en VRAM a 29,0 GiB frente a los 35,1 GiB de la variante IQ8R. No se especifica en la información disponible el número de tokens de entrenamiento del modelo base ni la composición de su dataset.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de contexto de hasta 262.144 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de visión conservada en BF16.
- Razonamiento sobre código y matemáticas, evidenciado por las fuentes de evaluación incluidas (magicoder, opencodereasoning, openr1-math, openthoughts).
- Soporte de tool calling y function calling, con fuente de evaluación específica (`tool-calls`).
- Capacidades de agente multi-paso, con evaluación sobre `swe-agent`.
- Generación en modo JSON estructurado, con fuente de evaluación `json-mode`.
- Decodificación especulativa mediante el drafter DFlash2 fusionado.
- Capacidades multilingües parciales, con evaluación sobre Wikipedia en 15 idiomas.

## Casos de uso

- Asistencia de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión y generación de parches, apoyándose en su rendimiento sobre `magicoder` (top-1 del 96,5 % en la cuantización IQ6R) y en el soporte de tool calling.
- Agentes autónomos de resolución de incidencias: la fuente `swe-agent` con 91.871 posiciones evaluadas indica uso previsto en tareas de agente sobre repositorios; el contexto de 262.144 tokens permite cargar ficheros y trazas extensas.
- Generación estructurada de JSON: la fuente `json-mode` confirma el uso para salidas parseables en integraciones de API, aunque es la fuente con mayor divergencia KL relativa (0,1365 de media), por lo que conviene validar el esquema en producción.
- Razonamiento matemático y científico: el bajo KL sobre `openr1-math` (0,0171 de media, top-1 del 97,4 %) lo hace adecuado para asistentes de resolución de problemas paso a paso.
- Procesamiento de documentos con imagen: la torre de visión en BF16 y el pipeline image-text-to-text permiten extracción y descripción de contenido visual en flujos de digitalización.
- Atención al cliente multilingüe: con contexto largo y evaluación sobre Wikipedia en 15 idiomas, puede gestionar conversaciones multi-turno con historial extenso, aunque la divergencia en esa fuente es de las más altas (0,2299 de media).
- Despliegue en hardware AMD: es una de las pocas opciones documentadas para RDNA4/ROCm con métricas de calidad publicadas, útil en entornos con GPUs AMD y sin acceso a CUDA.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K). Publica en su lugar métricas de divergencia KL frente al modelo BF16 sobre 223 documentos retenidos y 651.762 posiciones:

| Ejecución | Tamaño | KL media | KL mediana | p99 | Top-1 | KL posiciones estables | PPL vs BF16 |
|---|---|---|---|---|---|---|---|
| IQ6R (este repo) | 67,2 GiB | 0,1566 | 0,00403 | 3,23 | 91,15 % | 0,01386 | 1,000× |
| IQ5R | 63,3 GiB | 0,1648 | 0,00470 | 3,38 | 90,75 % | 0,01495 | 1,002× |
| IQ8R | 54,2 GiB | 0,1689 | 0,00448 | 3,52 | 90,77 % | 0,01443 | 0,986× |
| Control BF16 + KV int8 | — | 0,1366 | 0,00309 | 2,89 | 91,95 % | 0,00146 | — |
| Control BF16, prefill 4096 | — | 0,0023 | 0,00000 | 0,05 | 99,63 % | 0,00031 | — |

El autor advierte que la KL media está dominada por la cascada de errores: el propio control con KV en int8 alcanza 0,1366, por lo que la columna de posiciones estables (61 % de las posiciones) es la comparación más limpia entre cuantizaciones.

## Requisitos de hardware

- VRAM en GPU: 29,0 GiB para los pesos en GPU más la caché KV; la tabla PLE (38,15 GiB) reside en RAM del host.
- RAM del host: al menos 38,15 GiB adicionales para la tabla PLE en BF16.
- GPU objetivo: AMD RDNA4 con ROCm; el motor radiance 2.6.0 es el único soportado por el formato `.rad`. No hay soporte declarado para CUDA ni para GPUs NVIDIA.
- Opciones de despliegue: exclusivamente el motor radiance (codeberg.org/StillDeadcode/radiance). No compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Rendimiento relativo: el autor indica que la variante IQ5R es 3,9 GiB más pequeña y algo más rápida a 8 streams; no se publican cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KL media) | Licencia | Formato / motor |
|---|---|---|---|---|---|
| IQ6R (este repo) | 35B MoE (3B activos) | 262.144+ | 0,1566 | Apache 2.0 | `.rad` / radiance (AMD) |
| IQ5R (gostar77) | 35B MoE (3B activos) | 262.144+ | 0,1648 | Apache 2.0 | `.rad` / radiance (AMD) |
| IQ8R (StillDeadcode) | 35B MoE (3B activos) | 262.144+ | 0,1689 | Apache 2.0 | `.rad` / radiance (AMD) |
| Qwen4-35B-A3B BF16 (base) | 35B MoE (3B activos) | 262.144+ (hasta 1M) | referencia | Apache 2.0 | safetensors / Transformers |

No se dispone de comparación con cuantizaciones para otros motores (GGUF, GPTQ estándar) en la información proporcionada.

## Limitaciones y advertencias

- El formato `.rad` solo es compatible con el motor radiance sobre AMD RDNA4/ROCm; no se puede usar en NVIDIA, Apple Silicon ni CPU.
- El modelo es extremadamente sensible a cambios numéricos: el control BF16 con KV en int8 ya produce KL media de 0,1366, por lo que pequeñas variaciones en la cuantización alteran respuestas largas de forma acumulativa.
- La fuente `swe-agent` presenta la mayor divergencia (KL media 0,6031, top-1 del 82,1 %), por lo que el uso en agentes de código debe validarse con pruebas propias.
- La fuente `json-mode` y `tool-calls` muestran divergencias medias altas (0,1365 y 0,2385), lo que puede afectar a la fiabilidad de salidas estructuradas en producción.
- La PPL de IQ8R aparece por debajo de BF16 porque el corpus de respuestas fue generado por el propio IQ8R; el autor recomienda comparar por KL y no por PPL.
- No se enumeran idiomas soportados oficialmente; la cobertura multilingüe solo se infiere del corpus de evaluación (Wikipedia en 15 idiomas).
- No hay datos publicados de sesgos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las limitaciones del modelo base Qwen4-35B-A3B, no detalladas en esta ficha.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/gostar77/qwen4-35b-a3b-iq6r-df2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante IQ5R: https://huggingface.co/gostar77/qwen4-35b-a3b-iq5r-df2
- Variante IQ8R: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iq8r-rtn
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
