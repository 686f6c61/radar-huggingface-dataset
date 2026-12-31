# aidevgen/Yuzu-Qwen4-35B-A3B-GGUF

## Resumen

Yuzu-Qwen4-35B-A3B-GGUF es una cuantización GGUF en dos shards derivada de Qwen/Qwen4-35B-A3B, publicada por el usuario aidevgen el 15 de diciembre de 2026 y actualizada el 29 de diciembre de 2026. Se distribuye bajo la licencia aidevgen-community-license-1.0 y está etiquetada explícitamente como "research variant" que no superó el control de calidad interno del autor ("failed-quality-gate"). El repositorio ocupa 34,1 GB en total (22,53 GB + 11,52 GB por shard) y acumula 5.067 descargas.

El modelo base es un MoE de Qwen con arquitectura interna `qwen4exp`, que según la model card incluye proyecciones DeltaNet (`dn_in`), salida SSM (`ssm_out`), mezcladores de hiper-conexión (`hc`), atención (`attn`), experto compartido (`shexp`) y cabeza de salida (`head`), además de expertos enrutados. Yuzu cuantiza de forma uniforme los seis grupos de tensores densos siempre leídos a Q4_K —más agresivo que la variante Mango del mismo autor, que mantiene el grupo `hc` en Q5_K— y deja los expertos enrutados sin cambios respecto a la publicación original de Unsloth.

Su relevancia es fundamentalmente de investigación: el autor documenta un resultado negativo bien medido, en el que la ganancia de velocidad en CPU (+6,9 % frente a Mango, 20,85 frente a 19,51 tok/s) no compensa el cruce de la línea de calidad (KLD medio 0,1060 frente a un presupuesto de ~0,10 y límite inferior del IC al 95 % de -2,67 frente al umbral de -2). No se recomienda para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con arquitectura interna `qwen4exp` (grupos densos DeltaNet/SSM, hiper-conexión, atención, experto compartido y cabeza de salida; expertos enrutados) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (según la nomenclatura A3B del nombre del modelo; no hay desglose detallado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K en los seis grupos de tensores densos siempre leídos; expertos enrutados sin cambios respecto a la publicación original de Unsloth; cuantización de la memoria de chat de 4 bits por defecto en el motor aidevgen (configurable a 16 bits con `--chat-bits 16` o `-ctk f16 -ctv f16`) |
| Idiomas soportados | en (inglés) |
| Licencia | aidevgen-community-license-1.0 (etiqueta `license: other`) |
| Formato de pesos | GGUF en dos shards (22,53 GB + 11,52 GB), repo de 34,1 GB |

## Arquitectura y entrenamiento

La información disponible corresponde únicamente a la cuantización, no al entrenamiento del modelo base. Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de Qwen con arquitectura `qwen4exp`. La model card menciona seis grupos de tensores densos que se leen siempre —`dn_in` (proyección de entrada de DeltaNet), `ssm_out` (salida del bloque SSM), `hc` (mezcladores de hiper-conexión), `attn` (atención), `shexp` (experto compartido) y `head` (cabeza de salida)—, lo que indica una arquitectura híbrida que combina mecanismos tipo SSM/DeltaNet con atención y un experto compartido adicional a los expertos enrutados.

Yuzu es una cuantización del modelo base, no un entrenamiento propio: no hay datos disponibles sobre tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO. La innovación técnica del repositorio se limita al esquema de cuantización: aplicar Q4_K de forma uniforme a los seis grupos densos, más agresiva que la variante Mango (que protege `hc` en Q5_K) y sin tocar los expertos enrutados de la publicación original de Unsloth. El autor también documenta que las mediciones se realizaron con decodificación especulativa MTP ("MTP 1 ahead") en ik_llama.cpp.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat y pipeline `text-generation`.
- Razonamiento y generación de código: no hay información específica publicada en la model card sobre resultados en estas tareas.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés (`language: en` en los metadatos).
- Modo de pensamiento ("etiquetas think"): no mencionado en la información disponible.
- Decodificación especulativa MTP compatible con ik_llama.cpp y argumentos de control de precisión (`-ctk`, `-ctv`, `--chat-bits`) en el motor aidevgen.
- Capacidad especial: es una variante experimental orientada a la transparencia de investigación, con mediciones de KLD y velocidad publicadas.

## Casos de uso

- Investigación de cuantización y evaluación de trade-offs: el caso de uso más realista es reproducir y auditar las mediciones del autor (KLD 0,1060, same-top-token 87,45 %, PPL ratio 1,0065) para estudiar el coste de cuantizar uniformemente los grupos densos en Q4_K frente a proteger un grupo en Q5_K.
- Ingeniería de rendimiento en CPU para usuarios de ik_llama.cpp: validar el efecto de la pila `AIDEV_*` y de la decodificación especulativa MTP sobre un Ryzen 9 5900X como referencia de prueba (20,85 tok/s medidos).
- Comparación A/B frente a Mango y Cherry en un entorno de laboratorio: usar Yuzu como brazo "más agresivo" frente a Mango (CPU, Q5_K en `hc`) para aislar el impacto de cuantizar `hc` a Q4_K en la pérdida de calidad.
- Evaluación de la cuantización de la memoria de chat a 4 bits en el motor aidevgen: comparar la variación de redacción de las respuestas entre `--chat-bits 16` y el valor por defecto, un factor adicional al propio GGUF.
- Pruebas de integración y pipelines de control de calidad: el patrón de "integración pre-registrada" (IC al 95 % del delta de precisión ≥ -2 y KLD ≤ ~0,10) es reutilizable como plantilla de gate de calidad para futuras cuantizaciones del propio equipo.
- Experimentación con un modelo MoE híbrido de 56,4 mil millones de parámetros en máquinas sin GPU, aprovechando los 3B de parámetros activos y el formato de dos shards de 34,1 GB para pruebas de arranque, carga y latencia en entornos domésticos.

## Benchmarks y rendimiento

| Metrica | Yuzu | Mango (referencia) | Gate / presupuesto |
|---|---|---|---|
| Velocidad en CPU (ik_llama.cpp + MTP 1 ahead, Ryzen 9 5900X) | 20,85 tok/s | 19,51-19,97 tok/s | Objetivo original ~20 tok/s |
| Ventaja de velocidad frente a Mango | +6,9 % | — | Considerada insuficiente |
| KLD medio en held-out frente al fichero original | 0,1060 | 0,099 | Presupuesto ~0,10 |
| Same-top-token | 87,45 % | no disponible | — |
| Ratio de perplejidad | 1,0065 | no disponible | — |
| Límite inferior del IC al 95 % del delta de precisión | -2,67 | — | Umbral ≥ -2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño de pesos a descargar: 34,1 GB en dos shards (22,53 GB + 11,52 GB); ambos deben descargarse en la misma carpeta.
- VRAM estimada: no disponible en la model card. Como referencia, el modelo está orientado a ejecución en CPU (variante CPU del autor) y la variante GPU del mismo autor es Cherry.
- GPU recomendadas: no especificadas. La model card menciona soporte de NVIDIA y Vulkan en el motor aidevgen, y aceleración para NVIDIA desde la versión 1.2.3 del motor, pero no da requisitos de memoria.
- Encaje en GPU de consumo: no disponible; la pertenencia a la familia de variantes de 34 GB en GGUF Q4_K sugiere que no cabe en GPU de consumo de serie.
- Opciones de despliegue: llama.cpp (b12969 o superior), ik_llama.cpp, motor aidevgen v1.2.4 o superior con perfil `exact_fast`, y `llama-server`.
- Latencia y throughput: 20,85 tok/s en CPU con Ryzen 9 5900X, ik_llama.cpp y MTP 1 ahead (medición del autor, anterior a v1.2.5).
- Nota de despliegue: desde v1.2.5, la memoria de chat es de 4 bits por defecto en todos los perfiles salvo `exact` (en CPU y NVIDIA), lo que puede alterar la redacción de las respuestas; `--chat-bits 16` o `-ctk f16 -ctv f16` restauran 16 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yuzu-Qwen4-35B-A3B-GGUF (esta ficha) | 56,4B totales (nombre: 35B-A3B) | no disponible | 20,85 tok/s CPU; KLD 0,1060; gate fallido (IC -2,67) | aidevgen-community-license-1.0 | Público; no recomendado por el autor |
| Mango-Qwen4-35B-A3B-GGUF | 56,4B totales | no disponible | 19,51-19,97 tok/s CPU; KLD 0,099 | no disponible en esta búsqueda | Público; recomendado por el autor para CPU |
| Cherry-Qwen4-35B-A3B-GPU-GGUF | 56,4B totales | no disponible | no disponible | no disponible en esta búsqueda | Público; variante GPU |
| Kiwi-Qwen4-35B-A3B-1bit-GGUF | 56,4B totales | no disponible | no disponible | no disponible en esta búsqueda | Público; variante de 1 bit |
| Ternberry-Qwen4-35B-A3B-Ternary-GGUF | 56,4B totales | no disponible | no disponible | no disponible en esta búsqueda | Público; variante ternaria |
| Durian-Qwen4-35B-A3B-Uncensored-GGUF | 56,4B totales | no disponible | no disponible | no disponible en esta búsqueda | Público; variante sin censura |

## Limitaciones y advertencias

- La variante no supera el gate de integración del propio autor: el límite inferior del IC al 95 % del delta de precisión es -2,67 frente a un umbral de ≥ -2, y el KLD medio (0,1060) excede el presupuesto de trabajo de ~0,10. No se recomienda para producción.
- El modelo base tiene sesgos desconocidos; la model card no documenta ningún análisis de sesgo. Al ser una cuantización Q4_K adicional del modelo base, los sesgos del original se conservan y los errores de cuantización se añaden.
- Riesgo de alucinación: no cuantificado, pero el KLD de 0,1060 y el 87,45 % de conservación de top-token implican que una parte no trivial de las distribuciones de salida difiere del fichero original.
- Solo soporta inglés, según los metadatos del repositorio.
- Longitud de contexto no documentada, por lo que no puede planificarse su uso para tareas de contexto largo sin medirla.
- Restricciones de licencia: la etiqueta `license: other` remite a `aidevgen-community-license-1.0`; no es possible verificar en la información disponible si permite uso comercial, por lo que debe revisarse el archivo LICENSE del repositorio antes de cualquier uso en producción.
- Etiquetada como `research` y `failed-quality-gate`; el lanzador aidevgen no la selecciona automáticamente y requiere invocación manual con perfiles avanzados.
- Depende de versiones concretas del stack: llama.cpp b12969 o superior, o motor aidevgen v1.2.4 o superior (v1.2.7 es la recomendada). El perfil `exact_fast` degrada la memoria de chat a 4 bits y puede cambiar la redacción de las respuestas.
- Repo completo de 34,1 GB, lo que impone requisitos significativos de almacenamiento y de descarga; los dos shards deben estar en la misma carpeta.
- La model card mezcla cifras de distintos perfiles y motores; no hay mediciones publicadas en GPU para esta variante concreta.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Yuzu-Qwen4-35B-A3B-GGUF
- Modelo base: Qwen/Qwen4-35B-A3B (referenciado en los metadatos como `base_model`)
- Variante CPU de referencia (Mango): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Variante GPU (Cherry): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Variante sin censura (Durian): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Variante de 1 bit (Kiwi): https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Variante ternaria (Ternberry): https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Motor aidevgen (última release): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Sitio del autor: https://aidevgen.org
