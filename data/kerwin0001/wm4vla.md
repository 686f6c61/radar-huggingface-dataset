# Kerwin0001/WM4VLA

## Resumen

WM4VLA es un conjunto de checkpoints oficiales para el método "Real-Time VLAs with World Model Foresight", un enfoque de investigación que combina un modelo de mundo (world model) con una política de visión-lenguaje-acción (VLA) para control robótico en tiempo real. Lo desarrolla el autor identificado como Kerwin0001 (repositorio de código en ky-ji/WM4VLA) y se publica como material reproducible para la evaluación en el benchmark Meta-World MT50.

El sistema integra un modelo de mundo basado en Cosmos-Predict2.5-2B destilado a un paso mediante DMD2, un tokenizador LightVAE específico para Meta-World y una política π0.5 (pi05) adaptada con previsión del modelo de mundo. La propuesta central es que la política utilice la "previsión" del modelo de mundo para mejorar la toma de decisiones, manteniendo latencias compatibles con control en tiempo real (31,3 ms por paso del modelo de mundo en una RTX 4090).

Es relevante ahora porque aborda uno de los cuellos de botella de los VLA en robótica: la latencia de los modelos generativos de vídeo usados como world models. La destilación a un solo paso y la inclusión de checkpoints verificados con SHA-256 facilitan la reproducción de resultados. El repositorio ocupa 38,4 GB e incluye tanto el núcleo Cosmos como una suite de transferencia con DreamDojo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (π0.5) + world model Cosmos-Predict2.5-2B destilado con DMD2; tokenizador LightVAE |
| Parametros totales | Política π0.5: no disponible (pesos de 8,0 GB); world model Cosmos-Predict2.5-2B: 2B; DreamDojo-2B: 2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16, `model_ema_bf16.pt`, y safetensors para LightVAE) |
| Idiomas soportados | no disponible (las instrucciones de tarea se codifican con embeddings T5-XXL precalculados para Meta-World MT50) |
| Licencia | other (`mixed-upstream-licenses`), enlace a https://github.com/ky-ji/WM4VLA/blob/main/LICENSE |
| Formato de pesos | `.pt` (PyTorch) para políticas y world models, `.safetensors` para LightVAE, `.pkl` para embeddings T5 |

## Arquitectura y entrenamiento

El sistema combina dos componentes principales. Por un lado, un modelo de mundo basado en Cosmos-Predict2.5-2B, destilado a un solo paso con DMD2 (Distillation of Diffusion Models, variante 2) y condicionado por embeddings de texto T5-XXL precalculados para las 50 tareas de Meta-World MT50. Este world model usa un tokenizador LightVAE entrenado específicamente para Meta-World (10.000 pasos, con retardos `delay 0..8`). Por otro lado, una política π0.5 (pi05) afinada con SFT sobre Meta-World (30.000 actualizaciones) que actúa como línea base congelada (`WM4VLA`) o adaptada con previsión del world model (`WM4VLA+`).

El entrenamiento incluye una fase de destilación del world model a un paso (DMD2, 1.000 iteraciones para la variante DreamDojo) y una fase de adaptación de la política que incorpora la previsión del modelo de mundo. La suite DreamDojo añade un profesor multi-horizonte de 2B (20.000 actualizaciones, `h=1..6`) destilado a un estudiante de un paso. Los checkpoints están verificados bit a bit con SHA-256 contra los registros de evaluación de las tablas del artículo (Tabla 1, Tabla 2 y tabla de transferencia DreamDojo del apéndice). No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de Meta-World MT50.

## Capacidades

- Control robótico de manipulación en las 50 tareas de Meta-World MT50 mediante política VLA.
- Previsión visual del futuro a corto plazo mediante world model (horizontes `h=1..6`).
- Inferencia en tiempo real: el world model destilado ejecuta un paso en 31,3 ms en una RTX 4090.
- Adaptación de política mediante previsión (`WM4VLA+`), con mejora de la tasa de éxito frente a la política congelada.
- Transferencia de world model: sustitución del world model Cosmos por DreamDojo sin reentrenar la política base.
- Condicionamiento por instrucciones de tarea mediante embeddings de texto T5-XXL precalculados.
- Evaluación reproducible con normalización incluida (`norm_stats.json`) por checkpoint.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Evaluación reproducible en Meta-World MT50: descargar los checkpoints y ejecutar el script de evaluación en RLinf para reproducir las tablas del artículo, gracias a la verificación SHA-256 y a la inclusión de `norm_stats.json`.
- Benchmark de latencia de world models: usar el script `benchmark_accelerated_metaworld_wm.py` para medir el coste de un paso del modelo de mundo Cosmos destilado en distintas GPUs.
- Investigación en destilación de modelos de difusión: comparar el profesor DreamDojo multi-horizonte con el estudiante DMD2 de un paso para estudiar el compromiso entre calidad y latencia.
- Estudio de previsión en políticas VLA: comparar `pi05_base_sft_30k` (congelada) con `pi05_wm4vla_plus_cosmos_30k` (adaptada) para cuantificar la ganancia de incorporar el world model.
- Transferencia entre world models: evaluar `pi05_wm4vla_plus_dreamdojo_15k` con el world model DreamDojo para analizar la generalización del enfoque a distintos modelos de mundo.
- Prototipado de control en tiempo real: integrar el par política + world model en un bucle de control con presupuesto de latencia de decenas de milisegundos por paso.
- Docencia y reproducción de resultados: servir como referencia verificada para cursos o talleres sobre VLA y world models en robótica.

## Benchmarks y rendimiento

Los datos disponibles son las tasas de éxito macro promedio en Meta-World MT50 reportadas en la model card, por horizonte de decisión `d=1..4`.

| Configuracion | d=1 | d=2 | d=3 | d=4 | Media |
|---|---:|---:|---:|---:|---:|
| `WM4VLA` (pi05 base congelada, Cosmos) | 58,93 | 56,61 | 55,27 | 52,82 | 55,91 |
| `WM4VLA+` (pi05 adaptada, Cosmos) | 67,06 | 65,65 | 60,99 | 58,95 | 63,16 |
| `WM4VLA` con world model DreamDojo (congelada) | 62,27 | 56,13 | 57,45 | 57,86 | 58,43 |
| `WM4VLA+` adaptada con DreamDojo | 67,95 | 62,77 | 59,78 | 60,60 | 62,78 |

Latencia del world model: 31,3 ms por paso en 1x RTX 4090 (Cosmos-Predict2.5-2B destilado con DMD2). No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) ni comparaciones con otros VLA.

## Requisitos de hardware

- VRAM estimada: la suite completa requiere descargar unos 36-38 GB en disco; en memoria, la política π0.5 (8,0 GB en bf16) y el world model Cosmos (3,8 GB) pueden convivir en una GPU de 24 GB, aunque no se especifica el pico exacto de VRAM durante la inferencia.
- GPU recomendadas: RTX 4090 (latencia medida de 31,3 ms para el world model); no se documentan mediciones en A100 o H100.
- Cabe en GPU de consumo: sí, al menos la RTX 4090 para el benchmark del world model; la configuración completa política + world model en la misma GPU se usa en los scripts de evaluación (`POLICY_GPU=0`, `WM_GPU=0`).
- Opciones de despliegue: scripts propios del repositorio ky-ji/WM4VLA sobre RLinf y Cosmos-Predict2.5, con dependencia de LightX2V; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 31,3 ms por paso del world model en RTX 4090; no se proporcionan cifras de throughput de la política ni de FPS del bucle completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Meta-World MT50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WM4VLA (este) | π0.5 (no disponible) + 2B world model | no disponible | 55,91-63,16 % macro avg | mixed-upstream-licenses | Hugging Face, 38,4 GB |
| π0.5 base (pi05) | no disponible | no disponible | 55,91 % (congelada, con Cosmos) | no disponible | checkpoint incluido en este repo |
| DreamDojo-2B | 2B | no disponible | 58,43-62,78 % (como world model) | no disponible | checkpoint incluido en este repo |
| Cosmos-Predict2.5-2B | 2B | no disponible | no aplica (world model) | no disponible | incluido, destilado a 1 paso |

No se dispone de comparaciones con otros VLA externos (por ejemplo, OpenVLA u Octo) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento se limita a Meta-World MT50, un entorno simulado, por lo que la generalización al mundo real no está validada en la información disponible.
- Riesgo de alucinación: el world model genera predicciones visuales que pueden divergir de la realidad; la política depende de esas previsiones en la variante `WM4VLA+`.
- Limitaciones de contexto e idioma: las instrucciones se basan en embeddings T5-XXL precalculados para las 50 tareas de Meta-World; no hay soporte multilingüe documentado ni contexto de lenguaje general.
- Restricciones de licencia: licencia `other` con nombre `mixed-upstream-licenses`, que combina licencias de componentes upstream (Cosmos, π0.5, DreamDojo, LightVAE, DMD2); es imprescindible revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- Caveat de producción: los checkpoints están pensados para reproducción de investigación en simulación; no se documentan garantías de robustez, seguridad ni certificaciones para despliegue real.
- Dependencias de reproducción: requiere clonar el repositorio ky-ji/WM4VLA y configurar entornos específicos (RLinf, Cosmos-Predict2.5, LightX2V); los embeddings T5 y el tensor de texto de DreamDojo son obligatorios para la inferencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria aún inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Kerwin0001/WM4VLA
- Página del proyecto: https://wm4vla.github.io/
- Repositorio de código: https://github.com/ky-ji/WM4VLA
- Licencia: https://github.com/ky-ji/WM4VLA/blob/main/LICENSE
- Instrucciones de Meta-World: https://github.com/ky-ji/WM4VLA/blob/main/metaworld/README.md
