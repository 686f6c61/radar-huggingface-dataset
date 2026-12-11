# esatapedico/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-NVFP4-MTP-GGUF

## Resumen

Este repositorio publica una familia de siete ficheros GGUF del modelo DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored, un ajuste fino del Qwen3.8-27B de Alibaba. El modelo base es un transformer denso de 27B parámetros con arquitectura híbrida: capas Gated DeltaNet combinadas con Gated Attention cada cuarta capa, e incluye una cabeza MTP (Multi-Token Prediction) embebida para decodificación especulativa. El autor del repositorio, esatapedico, no ha entrenado el modelo: su aportación es exclusivamente numérica, convirtiendo un checkpoint NVFP4 a GGUF y construyendo una escalera de precisión sobre las cabezas de salida.

La propuesta diferencial del repositorio es que los siete ficheros comparten un backbone NVFP4 idéntico byte a byte de 448 tensores (verificado con SHA-256 por tensor), y solo difieren en la precisión del `lm_head`, el token embedding y la cabeza MTP. Esto permite elegir el equilibrio entre VRAM y calidad de salida sin cambiar el núcleo del modelo. Todos los ficheros incorporan la cabeza MTP, de modo que la decodificación especulativa funciona sin un drafter separado mediante `--spec-type draft-mtp`.

El modelo está pensado para GPUs Blackwell (sm_120) con soporte de NVFP4 en llama.cpp, y se distribuye bajo licencia Apache 2.0. Es relevante para quienes quieran ejecutar un modelo de 27B con decodificación especulativa integrada y control fino sobre el coste de memoria de las capas de salida. Conviene señalar que el dato de parámetros totales del repositorio en safetensors (460,7 millones) no es coherente con un modelo de 27B, por lo que se trata de un artefacto de los metadatos y no del tamaño real del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: Gated DeltaNet + Gated Attention cada cuarta capa, con cabeza MTP embebida |
| Parametros totales | 27B (segun nombre del modelo base); el campo safetensors del repo indica 460.730.096, dato no coherente con el modelo |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Backbone NVFP4; cabezas en Q2_K, Q3_K, Q4_K, Q5_0, IQ4_XS, Q6_K, Q8_0 y BF16 segun tier |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (siete tiers) y proyector de vision GGUF BF16 |
| Tamano del repo | 350,2 GB |
| Tensores por tier | 1.314 (1.122 originales + 192 companeros `.scale`) |
| Backbone compartido | 448 tensores NVFP4 identicos byte a byte entre tiers |
| Vectores `ssm_alpha` | 48, en F32 |
| GPU objetivo | NVIDIA Blackwell (sm_120) |
| Decodificacion especulativa | MTP embebido (`--spec-type draft-mtp`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27B parámetros con una arquitectura híbrida que alterna capas Gated DeltaNet (un mecanismo de estado recurrente lineal) con capas Gated Attention cada cuarta capa. Esta combinación busca reducir el coste de atención en secuencias largas manteniendo la calidad de un transformer convencional. El modelo incorpora además una cabeza MTP (Multi-Token Prediction) que predice varios tokens por paso y actúa como drafter interno para decodificación especulativa, lo que acelera la generación sin necesidad de un modelo borrador externo.

El ajuste fino Ultimate-Heretic Turbo-Brilliance-50x-AGI-NEO es obra de DavidAU y no se documentan en la información disponible los detalles de su dataset, número de tokens, composición ni si hubo RLHF o DPO. La model card del repositorio de esatapedico se limita a describir el proceso de conversión y cuantización: un checkpoint NVFP4 de 256 tensores convertido a GGUF, más 192 tensores normalizados a NVFP4 al construir los tiers, con verificación SHA-256 por tensor del backbone compartido. La innovación técnica destacable de este repositorio es la escalera de precisión sobre las cabezas de salida, que permite ajustar el coste de memoria de las capas que más afectan a la calidad y a la velocidad de decodificación.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat embebida.
- Razonamiento y matemáticas, heredados del modelo base Qwen3.8-27B (sin datos de benchmark en la información disponible).
- Generación de código, presumiblemente por herencia del modelo base (no verificado en la información disponible).
- Capacidades de visión mediante el proyector `mmproj-BF16.gguf`, que se empareja con cualquier tier usando `--mmproj`.
- Decodificación especulativa con cabeza MTP integrada en todos los ficheros (`--spec-type draft-mtp`), sin drafter externo.
- Soporte multilingüe según los tags del repositorio (inglés y multilingüe).
- Ajuste "uncensored" y "heretic" del modelo base, orientado a reducir rechazos en la generación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en GPU Blackwell: los tiers de 14,86 GB a 19,69 GB permiten ejecutar un modelo de 27B en una sola GPU consumer de gama alta con memoria suficiente, eligiendo el tier según la VRAM libre.
- Generación de texto interactiva de baja latencia: la cabeza MTP embebida activa decodificación especulativa sin drafter separado, lo que reduce el tiempo por token en comparación con decodificación autoregresiva estándar.
- Procesamiento de imágenes y documentos: el proyector `mmproj-BF16.gguf` añade visión al modelo, útil para descripción de imágenes, extracción de información de capturas o análisis de diagramas.
- Prototipado de asistentes conversacionales sin filtros restrictivos: el ajuste "uncensored" del modelo base lo hace adecuado para entornos de investigación donde se necesita estudiar el comportamiento del modelo sin rechazos sistemáticos.
- Evaluación comparativa de cuantizaciones: al compartir backbone idéntico byte a byte, los siete tiers permiten medir el impacto aislado de la precisión de `lm_head` y embeddings sobre la calidad de salida, útil para investigación en cuantización.
- Inferencia en entornos con memoria limitada: el tier VERY-LOW (14,86 GB) permite ejecutar el modelo en GPUs con 16 GB de VRAM sacrificando precisión en las cabezas.
- Integración en llama.cpp: los ficheros GGUF son compatibles con el ecosistema llama.cpp, lo que facilita su uso en aplicaciones de escritorio y servidores ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni perplejidad para ninguno de los siete tiers, y tampoco se documentan mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 14,86 GB (tier VERY-LOW) y 19,69 GB (tier VERY-HIGH) solo para los pesos; hay que añadir la memoria para el contexto KV y el proyector de visión (0,93 GB) si se usa.
- GPU recomendadas: NVIDIA Blackwell (sm_120) por el soporte nativo de NVFP4; el repositorio está construido explícitamente para esta arquitectura.
- GPU consumer: los tiers bajos y medios caben en GPUs de 16-24 GB de VRAM; los tiers HIGH y VERY-HIGH requieren al menos 20-24 GB para los pesos.
- Opciones de despliegue: llama.cpp con soporte NVFP4 y `--spec-type draft-mtp`; no se documentan otras opciones (vLLM, TGI) en la información disponible.
- Proyector de visión: `mmproj-BF16.gguf` (0,93 GB) se carga con `--mmproj` junto a cualquier tier.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repositorio (Qwen3.8-27B Ultimate-Heretic) | 27B denso | No disponible | Apache 2.0 | GGUF NVFP4 | MTP embebido, siete tiers, vision opcional |
| DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored | 27B denso | No disponible | No disponible | Safetensors | Modelo base del que deriva este repositorio |
| Qwen3.8-27B (Alibaba) | 27B denso | No disponible | No disponible | No disponible | Modelo original sin ajuste fino |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- El dato de parámetros totales del repositorio en safetensors (460,7 millones) no es coherente con un modelo de 27B; no debe usarse como referencia de tamaño.
- El ajuste "uncensored" y "heretic" puede producir contenido que los modelos alineados rechazarían; requiere supervisión en producción y revisión de políticas de uso.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad en la información disponible.
- Longitud de contexto no documentada; no se puede garantizar el rendimiento en secuencias largas.
- El repositorio está construido para NVFP4 en GPUs Blackwell (sm_120); en hardware anterior el soporte puede ser limitado o inexistente.
- Los tiers con cabezas en Q2_K y Q3_K (VERY-LOW, COMPACT-LOW) pueden degradar la calidad de salida de forma apreciable.
- El modelo base y su dataset de ajuste fino no están documentados en la información disponible; se desconoce la composición de los datos de entrenamiento.
- La licencia Apache 2.0 se aplica al repositorio de conversión, pero conviene verificar la licencia del modelo base y del ajuste de DavidAU antes de uso comercial.
- No se documentan resultados de benchmarks ni pruebas de perplejidad para ninguno de los tiers publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esatapedico/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-NVFP4-MTP-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored
- Checkpoint NVFP4 de 256 tensores: https://huggingface.co/esatapedico/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-NVFP4
- Checkpoint W4A16 de 400 tensores: https://huggingface.co/esatapedico/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-NVFP4-W4A16-T400
- Sitio del autor: https://www.esatapedico.com
