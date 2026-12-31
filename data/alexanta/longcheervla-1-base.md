# alexanta/longcheervla-1-base

## Resumen

LongcheerVLA-1 Base es un modelo visión-lenguaje-acción (VLA) de 4,70 mil millones de parámetros orientado a la manipulación robótica, publicado por el usuario alexanta en Hugging Face. Combina un backbone visión-lenguaje Qwen3.5-4B con un experto de acciones basado en flow matching: recibe imágenes de cámara, una instrucción en lenguaje natural y el estado actual del robot, y predice una secuencia de acciones continuas que el controlador ejecuta antes de replanificar.

El checkpoint publicado es la versión base de preentrenamiento, pensada para hacer post-entrenamiento (fine-tuning) con demostraciones propias. El corpus de preentrenamiento abarca 11 fuentes, aproximadamente 7,5 millones de clips, 13.284 horas y 1.445 millones de fotogramas, con un 85 % de ejemplos procedentes de robots reales y un 15 % de demostraciones humanas. Un diseño de 60 dimensiones compartido permite aprender de robots con articulaciones, pinzas y manos distintas.

La relevancia del modelo está en sus resultados tras post-entrenamiento específico por benchmark: 98,30 % de éxito en LIBERO (frente al 96,85 % de π₀.₅) y 68,2 % en RoboCasa (frente al 62,1 % de π₀.₅). La liberación de pesos en JAX/Flax NNX con formato Orbax OCDBT (17,42 GB, 833 arrays FP32) bajo licencia Apache 2.0 lo hace atractivo para equipos de robótica que trabajan en el ecosistema JAX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone visión-lenguaje Qwen3.5-4B (8 capas de atención completa) + experto de acciones Diffusion Transformer (DiT) con flow matching |
| Parametros totales | 4,70 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | JAX/Flax NNX en Orbax OCDBT (833 arrays FP32, 17,42 GB); tokenizer aparte |

## Arquitectura y entrenamiento

El modelo empareja un backbone visión-lenguaje Qwen3.5-4B con un experto de acciones de flow matching. Cada una de las ocho capas de atención completa del backbone pasa claves y valores de los tokens de observación a un bloque DiT correspondiente. En inferencia, el experto de acciones transforma ruido gaussiano en una secuencia de acciones; el controlador ejecuta los pasos planificados, observa de nuevo la escena y replanifica. El modelo emplea una disposición compartida de 60 dimensiones para acciones (joint, pinza y mano diestra), con una máscara que excluye los canales no usados de la pérdida.

El preentrenamiento usa cuatro objetivos: flow matching continuo (cuyos gradientes se detienen en la interfaz clave/valor y solo actualizan al experto de acciones); predicción de subtareas cuando hay anotaciones; predicción de acciones discretas tokenizadas como señal auxiliar para el backbone; y alineación de mirada guiada por prompt, que usa un predictor offline para estimar las zonas relevantes de la escena y alinea con una pérdida KL la atención texto-imagen del backbone. En despliegue no se necesitan mapas de calor de mirada, etiquetas de subtarea ni tokens de acción de referencia. El corpus cubre 11 fuentes: 10 conjuntos de datos de robots reales (~3.284 horas, peso de muestreo del 85 %, con señales de A2D, GR2, QingLong, AgiBot G1, G2 y G2A) y Open-HumanWAM (~10.000 horas, 15 %, poses de ambas manos procedentes de 600 vídeos en primera persona).

## Capacidades

- Generación de secuencias de acciones continuas para manipulación robótica a partir de imágenes de cámara, instrucción en lenguaje y estado del robot.
- Control cerrado con replanificación: ejecuta los pasos planificados y vuelve a observar la escena.
- Comprensión de instrucciones en lenguaje natural (el backbone es un modelo visión-lenguaje).
- Soporte de múltiples morfologías de robot mediante la disposición compartida de 60 dimensiones (articulaciones, pinzas, manos diestras), con máscara de canales no usados.
- Aprendizaje de subtareas y predicción auxiliar de acciones discretas durante el entrenamiento.
- Alineación de atención texto-imagen con regiones relevantes de la escena (gaze alignment) entrenada con un predictor offline.
- No es un modelo de propósito general: no se documentan capacidades de tool calling, agentes conversacionales, visión genérica ni audio en la información disponible.

## Casos de uso

- Post-entrenamiento de políticas de manipulación con demostraciones propias: el checkpoint base está diseñado para fine-tuning con datos del usuario; se aportan las demostraciones y se calculan las estadísticas de normalización durante el post-entrenamiento.
- Investigación en robótica de manipulación en simulación: permite reproducir protocolos LIBERO (cuatro suites, 10 tareas cada una, 50 ensayos por tarea) y comparar con políticas publicadas como π₀.₅ u OpenVLA-OFT.
- Tareas de cocina en RoboCasa: el modelo reporta 68,2 % de éxito en 24 tareas de cocina de un brazo Panda con tres vistas de cámara de 256 × 256, útil como punto de partida para políticas de manipulación doméstica.
- Aprendizaje de morfologías heterogéneas: la disposición compartida de 60 dimensiones permite entrenar una misma política para robots con articulaciones, pinzas y manos distintas, con la máscara de canales que ignora los no usados.
- Integración en pipelines de JAX/Flax: los pesos en Orbax OCDBT encajan en flujos de entrenamiento e inferencia del ecosistema JAX, útiles para grupos que ya trabajan con NNX.
- Control visual con múltiples vistas: el modelo consume dos vistas de 224 × 224 en LIBERO y tres de 256 × 256 en RoboCasa, adecuado para entornos con varias cámaras.
- Replanificación en entornos cambiantes: el bucle ejecutar-observar-replanificar permite adaptarse a cambios de escena durante la tarea.

## Benchmarks y rendimiento

LIBERO (cuatro suites, 10 tareas por suite, 50 ensayos por tarea, 2.000 ensayos; dos vistas de 224 × 224):

| Método | Spatial | Object | Goal | LIBERO-10 | AVG |
|---|---:|---:|---:|---:|---:|
| Diffusion Policy [18] | 78,3 | 92,5 | 68,3 | 50,5 | 72,40 |
| OpenVLA [18] | 84,7 | 88,4 | 79,2 | 53,7 | 76,50 |
| π₀ [18] | 96,8 | 98,8 | 95,8 | 85,2 | 94,20 |
| OpenVLA-OFT [18] | 97,6 | 98,4 | 97,9 | 94,5 | 97,10 |
| Qwen-VLA-Instruct [19] | — | — | — | — | 97,90 |
| π₀.₅ [17] | 98,8 | 98,2 | 98,0 | 92,4 | 96,85 |
| LongcheerVLA-1 | **99,4** | **99,8** | **98,2** | **95,8** | **98,30** |
| Ganancia sobre π₀.₅ | +0,6 | +1,6 | +0,2 | +3,4 | +1,45 |

RoboCasa v0.2, brazo único Panda (24 tareas de cocina, 100 ensayos cada una, 2.400 ensayos en cinco escenas; tres vistas de 256 × 256):

| Método | Éxito (%) |
|---|---:|
| UVA [22] | 50,0 |
| UWM [23] | 60,8 |
| π₀.₅ [17] | 62,1 |
| LongcheerVLA-1 | 68,2 |

La información disponible de RoboCasa se corta tras UWM; la cifra de π₀.₅ (62,1 %) procede del resumen de la model card, que cita una ganancia de +6,1 puntos sobre π₀.₅. Cada política de LongcheerVLA-1 se entrenó 100.000 actualizaciones con tamaño de lote 256; el paper reporta la mejor media entre checkpoints evaluados en todas las tareas para el conjunto completo de ensayos.

## Requisitos de hardware

- Peso del repo: 17,42 GB en FP32 (833 arrays), lo que da una estimación de VRAM en inferencia de al menos ~17,5 GB solo para pesos en FP32.
- Cuantizaciones: no disponibles; no se publican pesos en GGUF ni int8/int4, por lo que no hay estimaciones publicadas de VRAM reducida.
- GPU: no se especifican GPU recomendadas en la información disponible. Con ~17,5 GB de pesos en FP32, cabría en GPUs de 24 GB o más (por ejemplo RTX 4090, A100 40/80 GB, H100), pero esto es una estimación por tamaño de pesos, no un dato del autor.
- Cabida en GPU de consumo: probablemente cabe en RTX 4090 (24 GB) en FP32 según el tamaño del repositorio, no confirmado por el autor.
- Opciones de despliegue: los pesos están en JAX/Flax NNX Orbax OCDBT; no se documentan vLLM, llama.cpp, Ollama ni TGI. El repositorio GitHub del proyecto incluye una guía de post-entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LIBERO AVG (%) | RoboCasa (%) | Licencia |
|---|---|---|---|---|---|
| LongcheerVLA-1 | 4,70B | No disponible | 98,30 | 68,2 | Apache 2.0 |
| π₀.₅ [17] | No disponible | No disponible | 96,85 | 62,1 | No disponible |
| π₀ [18] | No disponible | No disponible | 94,20 | No disponible | No disponible |
| OpenVLA-OFT [18] | No disponible | No disponible | 97,10 | No disponible | No disponible |
| OpenVLA [18] | No disponible | No disponible | 76,50 | No disponible | No disponible |
| Diffusion Policy [18] | No disponible | No disponible | 72,40 | No disponible | No disponible |

Los parámetros de los modelos comparados no figuran en la información proporcionada; solo se dispone de sus tasas de éxito publicadas.

## Limitaciones y advertencias

- Este checkpoint es base: no incluye políticas específicas de tarea ni datasets; requiere post-entrenamiento con demostraciones propias y cálculo de estadísticas de normalización.
- El tokenizer debe descargarse por separado y hay que mantener intacta la estructura de directorios de los pesos.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se evalúa en la información disponible; al ser un modelo de acción, el riesgo se traslada a errores de planificación motora.
- Limitaciones de contexto e idioma: no disponibles (la model card no documenta longitudes de contexto ni idiomas soportados).
- Licencia Apache 2.0: permite uso comercial con atribución y avisos; no se documentan restricciones adicionales.
- Los resultados de LIBERO y RoboCasa corresponden a políticas post-entrenadas por separado en cada benchmark con 100.000 actualizaciones y lote 256; no deben extrapolarse sin reentrenamiento.
- Los gradientes del objetivo de flow matching se detienen en la interfaz clave/valor, de modo que esa pérdida solo actualiza al experto de acciones; conviene tenerlo en cuenta al diseñar fine-tunings.
- El formato Orbax OCDBT exige herramientas del ecosistema JAX/Flax; no hay conversiones publicadas a otros formatos.

## Enlaces

- Hugging Face: https://huggingface.co/alexanta/longcheervla-1-base
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- GitHub del proyecto: https://github.com/2111Lab-AI/longcheervla
- Guía de post-entrenamiento: https://github.com/2111Lab-AI/longcheervla/blob/main/docs/posttrain.md
- Mapa de 60 dimensiones (slots): https://github.com/2111Lab-AI/longcheervla/blob/main/docs/slots60.md
- Sección de benchmarks: https://github.com/2111Lab-AI/longcheervla-1#3-benchmark
- Resultados de π₀.₅ en LIBERO (OpenPI): https://github.com/Physical-Intelligence/openpi/blob/main/examples/libero/README.md
- Paper: arXiv:2607.15330 (https://arxiv.org/abs/2607.15330)
