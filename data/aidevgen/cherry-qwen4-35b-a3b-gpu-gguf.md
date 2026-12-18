# aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF

## Resumen

Cherry-Qwen4-35B-A3B-GPU-GGUF es una cuantización GGUF de dos partes (shards de 19,62 GB y 11,52 GB, 31,1 GB en total) derivada del modelo base Qwen/Qwen4-35B-A3B, publicada por aidevgen el 15 de diciembre de 2026. Su particularidad frente a otras variantes del mismo autor (Mango, Durian) es que no recuantiza los tensores densos de lectura permanente: los deja en su cuantización original y baja un nivel k-quant todos los tensores de expertos enrutados de todas las capas MoE respecto al fichero UD-Q4_K_M original de Unsloth.

El modelo está orientado a inferencia en GPU con el perfil "max-speed" del motor de aidevgen, que combina caché de expertos en VRAM, decodificación especulativa MTP y n-gram. La ficha del autor reporta una velocidad de 64,8-68,1 tok/s en una RTX 3060 de 12 GB, con una pérdida de calidad declarada de 1 punto porcentual en una prueba de 300 preguntas (97,0 % frente a 96,0 % del original, sin significación estadística), aunque el KLD medio de 0,0923 frente al fichero original sí incumple el umbral estricto de calidad del propio autor (KL ≤ 0,024).

Es relevante porque muestra una estrategia de compresión agresiva y selectiva sobre un modelo MoE grande (56,38 mil millones de parámetros de pesos completos según metadatos del Hub), pensada para ejecutar modelos que no caben en una GPU de consumo manteniendo los expertos en RAM del sistema y cacheando en VRAM los más usados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (identificador de arquitectura GGUF: `qwen4exp`) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | No disponible de forma explícita; el sufijo A3B del nombre base sugiere ~3B activos |
| Longitud de contexto | No disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantizacion | GGUF k-quant con imatrix; expertos enrutados bajados un nivel k-quant respecto a UD-Q4_K_M; tensores densos en cuantización original |
| Idiomas soportados | Ingles (`en`) |
| Licencia | aidevgen-community-license-1.0 (`license: other`) |
| Formato de pesos | GGUF en 2 shards (19,62 GB + 11,52 GB) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamano del repositorio | 31,1 GB |
| Descargas / likes | 1.879 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-15 / 2026-12-18 |

## Arquitectura y entrenamiento

Cherry no es un modelo entrenado desde cero, sino una cuantización derivada de Qwen4-35B-A3B. El modelo base es un transformer con mezcla de expertos (MoE) que, según los metadatos, tiene 56,38 mil millones de parámetros totales; el nombre del checkpoint base indica 35B de parámetros con ~3B activos por token. La model card identifica la arquitectura GGUF como `qwen4exp`.

La innovación técnica de esta variante es la estrategia de cuantización selectiva: en lugar de tocar los tensores densos que se leen siempre, Cherry mantiene su cuantización original y reduce un nivel k-quant únicamente los tensores de expertos enrutados de todas las capas MoE. La variante previa ("lowbit") solo bajaba los expertos de las capas 28-39; Cherry lo extiende a todas las capas, lo que produce un ahorro adicional de 2,80 GB (4,04 GB menos que la publicación original) a cambio de una mayor degradación de calidad. Se usa una matriz de importancia (imatrix) para guiar la cuantización. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`, pipeline `text-generation`).
- Razonamiento y respuesta a preguntas: el autor reporta una prueba de precisión de 300 preguntas con un 97,0 % de aciertos.
- Inferencia MoE con caché de expertos: los expertos enrutados pueden residir en RAM del sistema y cachearse en VRAM.
- Decodificación especulativa mediante MTP (multi-token prediction) y n-gram, integrada en el perfil "max-speed" del motor de aidevgen.
- Compatibilidad con `llama.cpp` (build b12969 o superior), `ik_llama.cpp` y el motor propio de aidevgen; el ejemplo de la model card usa `llama-server` con plantilla Jinja (`--jinja`).
- Capacidades multilingües limitadas: la model card declara solo inglés.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Inferencia local en GPU de consumo con modelos que no caben en VRAM: con 31 GB de pesos, el modelo puede ejecutarse en una RTX 3060 de 12 GB manteniendo los expertos en RAM del sistema (24 GB o más) y cacheando los más usados en la GPU, según el ejemplo de la model card.
- Servicio de chat de baja latencia en local: el autor reporta 64,8-68,1 tok/s con el perfil "max-speed" completo (caché de expertos + MTP + n-gram) en una RTX 3060 de 12 GB, lo que lo hace apto para asistentes conversacionales interactivos en una sola máquina.
- Prototipado y evaluación de técnicas de cuantización: útil para investigadores que quieran medir el impacto de bajar un nivel k-quant solo en expertos enrutados, con métricas publicadas (KLD 0,0923, same-top 89,45 %, ratio de PPL 0,9957) como referencia reproducible.
- Despliegue en entornos con presupuesto de memoria ajustado: el ahorro de 4,04 GB respecto al fichero original de Unsloth permite ejecutar el modelo en máquinas donde la versión sin recortar no entra.
- Aplicaciones de generación de texto en inglés donde se acepte una desviación de 1-2 puntos de precisión respecto al modelo base, como resumen, redacción o clasificación de texto en pipelines internos.
- Integración con el motor de aidevgen para despliegue automatizado: la aplicación detecta GPUs de 8 GB+ de VRAM y 24 GB+ de RAM y descarga el modelo automáticamente, lo que simplifica la puesta en marcha en estaciones de trabajo Linux y Windows.
- Evaluación comparativa en CPU: el autor reporta 13,65 tok/s en un Ryzen 9 5900X, sin ganancia medible frente a la variante previa, por lo que el caso de uso en CPU existe pero no se beneficia de esta optimización.

## Benchmarks y rendimiento

| Metrica | Cherry (esta variante) | Predecesor "lowbit" (capas 28-39) | Fichero original |
|---|---|---|---|
| KLD medio vs. original | 0,0923 | 0,0178 | referencia |
| Same-top-token | 89,45 % | 94,94 % | referencia |
| Ratio de PPL | 0,9957 | no disponible | referencia |
| Prueba de 300 preguntas | 97,0 % | no disponible | 96,0 % |
| Reduccion de tamano vs. original | 4,04 GB | 1,24 GB | 0 GB |
| Velocidad GPU aislada (RTX 3060 12 GB) | 66,3 tok/s | 63,4 tok/s | no disponible |
| Velocidad GPU perfil completo | 64,8-68,1 tok/s | no disponible | no disponible |
| Velocidad CPU (Ryzen 9 5900X) | 13,65 tok/s | no disponible | no disponible |

Notas del autor: la prueba de 300 preguntas da +1,00 punto con intervalo de confianza del 95 % de [-1,00, +3,00], no significativo. El KLD de 0,0923 incumple el umbral estricto del autor (KL ≤ 0,024, same-top ≥ 93 %) pero pasa el presupuesto laxo de "1-2 puntos de precisión" que el autor aprobó para esta clase de variantes con pérdida. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa ~31 GB y no cabe en una GPU de 12 GB; la configuración recomendada mantiene los expertos enrutados en RAM del sistema y usa la VRAM como caché de expertos. El ejemplo de la model card reserva `--moe-cache-mib 7488` (≈7,3 GB de caché de expertos en GPU) en una tarjeta de 12 GB.
- RAM del sistema: la aplicación de aidevgen exige 24 GB o más de RAM junto con una GPU de 8 GB o más de VRAM para descargar y ejecutar el modelo automáticamente.
- GPU recomendadas: el autor ha medido en una RTX 3060 de 12 GB con backend CUDA; el motor incluye también backend Vulkan para GPUs AMD e Intel (`-dev Vulkan0`). No hay datos publicados para A100, H100 u otras GPUs de centro de datos.
- Cabe en GPU de consumo: sí, en el sentido de ejecutarse con expertos en RAM y caché en VRAM; no cabe entero en ninguna GPU de consumo actual.
- Opciones de despliegue: `llama.cpp` b12969 o superior, `ik_llama.cpp`, `llama-server` con plantilla Jinja, y el motor aidevgen (Windows y Linux, con releases en GitHub).
- Latencia y throughput reportados: 66,3 tok/s en configuración aislada sin drafter en RTX 3060 12 GB; 64,8-68,1 tok/s con el perfil completo de producción; 13,65 tok/s en CPU (Ryzen 9 5900X), sin ganancia medible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cherry-Qwen4-35B-A3B-GPU-GGUF | 56,38B totales (nombre 35B-A3B) | no disponible | KLD 0,0923; 97,0 % en 300 preguntas; 66,3 tok/s en RTX 3060 | aidevgen-community-license-1.0 | Hugging Face, 2 shards GGUF |
| Mango-Qwen4-35B-A3B-GGUF (mismo autor) | mismo base | no disponible | no disponible; recuantiza tensores densos | aidevgen-community-license-1.0 | Hugging Face |
| Durian-Qwen4-35B-A3B-Uncensored-GGUF (mismo autor) | mismo base | no disponible | no disponible; variante sin censura, orientada a CPU | aidevgen-community-license-1.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 56,38B totales | no disponible | 96,0 % en la prueba de 300 preguntas del autor | no disponible en la informacion | Hugging Face (Qwen) |

No se dispone de datos de benchmarks ni de especificaciones de contexto para comparar con modelos de otros autores de la misma categoría.

## Limitaciones y advertencias

- Pérdida de calidad documentada: el KLD medio de 0,0923 y el 89,45 % de same-top-token incumplen el umbral estricto del propio autor; el modelo no es estadísticamente indistinguible del base y el autor recomienda usar el fichero original si se necesita esa equivalencia.
- La ganancia de velocidad del perfil completo (64,8-68,1 tok/s) es estadísticamente plana frente a los 66,3 tok/s medidos sin el stack completo; el autor lo reporta honestamente como no confirmado a escala de pila completa.
- Sin ganancia medible en CPU (13,65 tok/s): la optimización está pensada para GPU.
- Idioma: solo inglés declarado; no hay garantías de calidad en castellano ni en otros idiomas.
- Licencia: aidevgen-community-license-1.0, una licencia comunitaria no estándar; hay que revisar el fichero LICENSE del repositorio antes de cualquier uso comercial.
- Requiere versiones recientes de `llama.cpp` (b12969 o superior) y descargar ambos shards en la misma carpeta; el ejemplo de ejecución depende de flags específicas (`-ot`, `-cmoe`, `--spec-type`, `--lazy-mode off`) del motor de aidevgen.
- Riesgo de alucinación no evaluado en la información disponible; la prueba de 300 preguntas mide precisión, no fidelidad factual.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El modelo base es de diciembre de 2026 y la variante se actualizó tres días después de su creación; el autor indica que está publicando activamente su lineup, por lo que las métricas pueden cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Mango (CPU finalist): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Variante Durian (uncensored, CPU): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Motor aidevgen (repositorio): https://github.com/aiddevgen-dev/aidevgen-engine
- Releases del motor: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Guía de uso: https://github.com/aiddevgen-dev/aidevgen-engine/blob/main/docs/usage.md
- Sitio del autor: https://aidevgen.org
