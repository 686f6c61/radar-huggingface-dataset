# caowens189/Swift-1.5-Qwen3.8-Flash-Next-GPTQ-U4W6NL-BF16PLE-Radiance-AMD-R9700

## Resumen

Swift-1.5-Qwen3.8-Flash-Next en su variante GPTQ U4W6NL es una cuantización del modelo base `ukisai/Swift1.5-Qwen3.8-Flash-Next`, publicada por el usuario caowens189. Se trata de un transformer de arquitectura MoE (mixture of experts) con atención lineal de tipo GDN, cabezal de embeddings por capa (PLE) y decodificación especulativa mediante MTP, empaquetado en el formato propietario `.rad` del motor radiance. El objetivo de esta versión es reducir el peso del modelo de 335,3 GiB en BF16 a 170,48 GiB manteniendo en BF16 los componentes que peor toleran la cuantización: la tabla PLE n-gram y las compuertas del router.

La relevancia de esta ficha es acotada: no es un modelo nuevo, sino un contenedor cuantizado pensado para un hardware muy concreto (dos Radeon AI PRO R9700, arquitectura RDNA4 gfx1201, ROCm 7.1). El autor documenta métricas de servicio medidas sobre el propio fichero, pero advierte explícitamente de que la puerta de calidad (divergencia KL, perplejidad, paridad top-1) no se ha ejecutado. Cualquier evaluación de calidad debe hacerse con cautela.

El repositorio ocupa 183,1 GB y no registra descargas ni interacciones en el momento de la consulta. La licencia es `swift-open-license-1.0`, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal GDN, PLE (per-layer embeddings), MTP (multi-token prediction) y torre de visión |
| Parametros totales | no disponible (el modelo base no declara el recuento en la información proporcionada) |
| Parametros activos | no disponible (MoE; el número de expertos activos por token no se especifica) |
| Longitud de contexto | 524.288 tokens desplegados según la model card; prompt frío de 132.752 tokens probado |
| Tipos de cuantizacion | GPTQ trellis u4 (gate/up de expertos), affine u6 W6NL (down de expertos), i8, fp8_e4m3, bf16 (PLE, router, normas, visión) |
| Idiomas soportados | en |
| Licencia | swift-open-license-1.0 |
| Formato de pesos | `.rad` (contenedor propietario del motor radiance; no GGUF, no safetensors) |

## Arquitectura y entrenamiento

La arquitectura combina capas de atención lineal (denominadas GDN en la documentación del autor) con un bloque MoE de expertos enrutados. Los expertos enrutados se organizan en proyecciones gate/up de forma `1280×2560` y down de forma `2560×640`, con 24.556 planos por grupo más 512 planos "protegidos" que reciben un tratamiento de cuantización distinto. El modelo incorpora además una tabla de embeddings por capa (PLE) de dimensiones `320.001.536×160`, que se mantiene íntegra en BF16 y representa por sí sola 95,37 GiB del total. Hay también bloques de hiperconexión (HC), un cabezal MTP para decodificación especulativa y una torre de visión de 327 tensores en BF16.

No se dispone de información sobre el corpus de entrenamiento del modelo base, el número de tokens procesados, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Lo único verificable es la procedencia del corpus de calibración de la cuantización: 136 documentos que coinciden literalmente con el dataset publicado `frank8465/swift15-gptq-w4-calib-corpus` (1.000.000 de tokens). La innovación técnica destacable de esta variante es la asignación asimétrica de precisión: 4 bits en las proyecciones gate/up de los expertos, 6 bits en las down, y BF16 intacto en la tabla PLE y las compuertas del router, que son los elementos que más degradan bajo cuantización agresiva.

## Capacidades

- Generación de texto en inglés, con soporte de razonamiento multi-paso.
- Procesamiento de visión: la torre visual se conserva en BF16 sin cuantizar (327 tensores, ~1,3 GiB).
- Decodificación especulativa mediante cabezal MTP, con estadísticas de aceptación registradas por el autor.
- Ventana de contexto desplegada de 524.288 tokens, con gestión de caché de prefijo.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente, aunque el uso declarado como modelo principal de programación del autor sugiere viabilidad en ese escenario.
- Multilingüe: limitado a inglés según el campo `language: en`.

## Casos de uso

- Asistencia a programación en local: el autor lo emplea como modelo principal de codificación desde el 26 de noviembre de 2026 sobre dos R9700, lo que indica que el perfil de uso previsto es la generación y revisión de código en un entorno de escritorio con hardware de gama profesional.
- Análisis de repositorios completos: con 524.288 tokens de ventana y caché de prefijo, permite cargar árboles de código extensos y hacer preguntas sobre ellos sin truncar el contexto.
- Procesamiento de documentos con imágenes: la torre de visión en BF16 permite extraer información de capturas, diagramas o páginas escaneadas combinándola con el contexto de texto largo.
- Despliegue en estaciones de trabajo AMD: es una de las pocas opciones documentadas para RDNA4 (gfx1201) con ROCm, útil en entornos donde no hay GPUs NVIDIA disponibles.
- Inferencia con decodificación especulativa: el cabezal MTP permite acelerar la generación en flujos interactivos, con métricas de aceptación medibles por el operador.
- Investigación sobre cuantización MoE: la asignación asimétrica de bits (u4 en gate/up, u6 en down, BF16 en PLE) sirve como caso de estudio reproducible para quienes investigan el impacto de la precisión por grupo de tensores.
- Servicio de un solo flujo con contexto masivo: los 124,8 t/s de decodificación medidos sobre un prompt frío de 132.752 tokens lo hacen apto para tareas por lotes de documentos largos donde la latencia de arranque (81,4 s de TTFT) es aceptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El autor declara explícitamente que la puerta de calidad (divergencia KL, perplejidad, paridad top-1) no se ha ejecutado sobre este fichero.

Las únicas métricas publicadas son de servicio, medidas sobre el propio contenedor:

| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput de decodificacion | 124,8 t/s | Single stream, TP=2, `--tp-wire wht6` |
| TTFT en prompt frio | 81,4 s | Prompt de 132.752 tokens |
| Ventana desplegada | 524.288 tokens | Configuracion de referencia del autor |
| Tamano del fichero | 183.054.176.256 bytes (170,48 GiB) | 1,97× respecto al BF16 de 335,3 GiB |
| Hardware de prueba | 2× Radeon AI PRO R9700 (32 GiB, gfx1201) | Ryzen 9 9950X3D, 122 GiB RAM, NVMe, ROCm 7.1 |

## Requisitos de hardware

- VRAM: el fichero pesa 170,48 GiB, por lo que no cabe en una sola GPU de consumo. La configuración probada usa dos R9700 de 32 GiB en tensor parallel (TP=2).
- GPU recomendadas: Radeon AI PRO R9700 (gfx1201, RDNA4) es el hardware validado. No hay evidencia de funcionamiento en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU de consumo individual; se requiere al menos un arreglo multi-GPU con 96 GiB o más de VRAM agregada.
- RAM del sistema: 122 GiB en la máquina de prueba, necesarios para el park/restore en RAM fría.
- Opciones de despliegue: exclusivamente el motor radiance (versión 2.3.0, pin `stilldeadcode/radiance@sha256:7d18847e...`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, dado que el formato `.rad` es propietario.
- Latencia y throughput: 124,8 t/s de decodificación y 81,4 s de TTFT sobre 132.752 tokens en la configuración de referencia. El tiempo de restauración desde RAM fría no se ha medido sobre este fichero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware validado |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-Flash-Next GPTQ U4W6NL (este) | no disponible | 524.288 | `.rad` | swift-open-license-1.0 | 2× R9700, ROCm 7.1 |
| ukisai/Swift1.5-Qwen3.8-Flash-Next (BF16) | no disponible | no disponible | safetensors (presumible) | swift-open-license-1.0 | no disponible |
| frank8465/swift15-gptq-w4-calib-corpus | n/a (dataset) | n/a | JSONL | no disponible | n/a |

No se dispone de información sobre otros modelos comparables de la misma categoría (mismo tamaño o misma tarea) en la documentación proporcionada.

## Limitaciones y advertencias

- La puerta de calidad no se ha ejecutado: no hay mediciones de divergencia KL, perplejidad ni paridad top-1 frente al BF16 de origen. No se deben citar los números de la puerta W4A8 como si describieran esta cuantización.
- El formato `.rad` solo carga en el motor radiance; no hay conversión a GGUF ni a safetensors documentada, lo que genera dependencia de un único runtime.
- El modelo solo declara inglés (`language: en`); no hay soporte multilingüe confirmado.
- La licencia `swift-open-license-1.0` es "other" y no se detallan en la información proporcionada las restricciones para uso comercial; debe consultarse el enlace de licencia del modelo base.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluación específica publicada para este contenedor.
- Sesgos conocidos: no documentados en la información proporcionada.
- El hardware de referencia es muy específico (RDNA4, ROCm 7.1); el rendimiento en otras plataformas no está verificado y podría no funcionar.
- El repositorio no registra descargas ni interacciones, por lo que no hay señal de validación por parte de la comunidad.
- El tiempo de restauración desde RAM fría no se ha medido sobre este fichero; la cifra que cita el autor corresponde a un registro de configuración del equipo, no a una medición de este contenedor.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/caowens189/Swift-1.5-Qwen3.8-Flash-Next-GPTQ-U4W6NL-BF16PLE-Radiance-AMD-R9700
- Modelo base: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next/blob/main/LICENSE
- Corpus de calibración: https://huggingface.co/datasets/frank8465/swift15-gptq-w4-calib-corpus
- Motor radiance: `stilldeadcode/radiance` (pin `sha256:7d18847e2ea028de3d9e6306191e05e113c7c5258e3f12026aa14fba91ff2cd7`, versión 2.3.0)
- Artefactos de servicio: `artifacts/serving-bench-20261126.md` (referenciado en la model card)
- Censo de codificaciones: `artifacts/rad-info-u4-w6nl.txt` y `artifacts/rad-info-u4-w6nl-verbose.txt` (referenciados en la model card)
