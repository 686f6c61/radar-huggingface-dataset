# fffstrong/weights

## Resumen

Web-VLA es una política de vision-language-action (VLA) orientada a manipulación robótica bimanual, publicada por el usuario de Hugging Face fffstrong en el repositorio `fffstrong/weights`. El modelo combina un backbone vision-language PaliGemma-2-3B con una política de acciones basada en difusión `DiT-B` de 50 pasos, y está entrenado específicamente sobre el benchmark RoboTwin 2.0 (50 tareas, pista Standard, 2.500 trayectorias `demo_clean` con RGB puro sin profundidad).

Los checkpoints publicados incluyen una inicialización pre-SFT (`sft_before/`) y el modelo tras SFT (`sft_after/`, paso 90.000), junto con `config.yaml` y `dataset_statistics.json` (medias/desviaciones de 14 grados de libertad y máscara del gripper). Según la model card, alcanza un 85,10% de éxito en `demo_clean` y un 76,22% en `demo_randomized` (media del 80,66% sobre 10.000 ensayos).

Su relevancia radica en que publica pesos y protocolo reproducible sobre un benchmark estándar de manipulación bimanual, lo que permite evaluar y reproducir políticas VLA con arquitectura PaliGemma + difusión de acciones sin depender de infraestructura propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA): backbone PaliGemma-2-3B + política de acciones DiT-B con difusión de 50 pasos |
| Parametros totales | No disponible de forma desglosada; el backbone es PaliGemma-2-3B (~3.000 millones) y se añade un DiT-B (tamaño exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en `pytorch_model.pt` en precisión de entrenamiento; la evaluación usa `bfloat16`) |
| Idiomas soportados | No disponible (instrucciones de evaluación de tipo `unseen` en RoboTwin 2.0; idiomas no declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), configuración en `config.yaml`, estadísticas en `dataset_statistics.json` |

## Arquitectura y entrenamiento

Web-VLA (`WebVLAPaliGemma`) acopla un modelo vision-language PaliGemma-2-3B como codificador perceptivo y de instrucciones con una política de acciones `DiT-B` que genera acciones mediante difusión en 50 pasos. En inferencia se emplea un sampler DDIM de 20 pasos con `cfg_scale = 1.0` y precisión `bfloat16`. La entrada sensorial son tres vistas RGB (`head`, `left_wrist`, `right_wrist`) y el espacio de acción corresponde a un robot `aloha_agilex` de doble brazo con 14 grados de libertad en posiciones articulares absolutas, normalizadas con media/desviación (`dataset_statistics.json`) y un umbral binario de gripper de 0,49.

El entrenamiento se realiza sobre RoboTwin 2.0 en la pista Standard: 50 tareas × 50 trayectorias `demo_clean` = 2.500 trayectorias, con RGB puro sin profundidad. El repositorio incluye un checkpoint pre-SFT (`sft_before/`) y uno post-SFT (`sft_after/`, paso 90.000), lo que permite reproducir el SFT Clean. El horizonte de acción es de 50 con 16 pasos de ejecución. No se especifica en la información disponible el número total de tokens, la composición del dataset ni el uso de RLHF o DPO; el procedimiento de evaluación sigue el protocolo estándar de XPolicyLab RoboTwin 2.0 con instrucciones `unseen`.

## Capacidades

- Predicción de acciones robóticas bimanuales de 14 grados de libertad a partir de tres vistas RGB y una instrucción de tarea.
- Manipulación bimanual en 50 tareas del benchmark RoboTwin 2.0 (pista Standard).
- Generalización a escenas aleatorizadas (`demo_randomized`) con instrucciones `unseen`.
- Control con horizonte de acción de 50 y ejecución en ventanas de 16 pasos.
- Condicionamiento por lenguaje natural para seleccionar la tarea a ejecutar.
- Generación de acciones mediante difusión (DiT-B, 50 pasos en entrenamiento; 20 pasos DDIM en inferencia).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso generales, visión más allá de la observación robótica, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación reproducible en RoboTwin 2.0: cargar `sft_after/` y ejecutar el protocolo de XPolicyLab con seed de escena 0 (100 ensayos × 50 tareas por split) para comparar con líneas base publicadas.
- Investigación en políticas VLA con backbone PaliGemma-2-3B: usar `sft_before/` y `sft_after/` para estudiar cuánto aporta el SFT sobre enseñanza limpia en 2.500 trayectorias.
- Manipulación robótica bimanual en laboratorio con robot `aloha_agilex`: generar posiciones articulares absolutas de 14 grados de libertad a partir de tres cámaras RGB y una instrucción de tarea.
- Integración en entornos de simulación personalizados: reutilizar `config.yaml` y `dataset_statistics.json` (media/desviación y máscara del gripper) para mantener la coherencia de normalización entre entrenamiento e inferencia.
- Análisis de robustez a randomization: comparar los resultados de `demo_clean` (85,10%) y `demo_randomized` (76,22%) para cuantificar la degradación ante cambios de escena.
- Base para fine-tuning con nuevos demos: partir de `sft_before/` o `sft_after/` para adaptar la política a tareas propias manteniendo la arquitectura PaliGemma + DiT-B.

## Benchmarks y rendimiento

Resultados oficiales en RoboTwin 2.0 (pista Standard, instrucciones `unseen`, seed de escena 0):

| Split | Seed escena / modelo | Éxitos / ensayos | Tasa de éxito |
|---|---|---|---|
| Clean (`demo_clean`) | S0 / M45 | 4.255 / 5.000 | 85,10% |
| Randomized (`demo_randomized`) | S0 / M44 | 3.811 / 5.000 | 76,22% |
| Promedio | — | 8.066 / 10.000 | 80,66% |

Protocolo de evaluación asociado: robot `aloha_agilex` dual-arm de 14 grados de libertad, tres vistas RGB (`head`, `left_wrist`, `right_wrist`), horizonte de acción 50 con 16 pasos de ejecución, sampler DDIM de 20 pasos, `cfg_scale = 1.0`, `bfloat16`. No se han publicado en la información disponible resultados de benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K) ni comparativas numéricas con modelos VLA alternativos.

## Requisitos de hardware

- Tamaño del repositorio: 15,1 GB, con los checkpoints `sft_before/pytorch_model.pt` y `sft_after/checkpoints/pytorch_model.pt`; el espacio en disco para descargar y evaluar debe contemplar ambos.
- Backbone de unos 3.000 millones de parámetros más el DiT-B: la inferencia en `bfloat16` requiere, como referencia para el backbone, alrededor de 6 GB solo en pesos, más la política de difusión, las activaciones de tres vistas RGB y el estado de muestreo DDIM; la VRAM exacta no está disponible en la información proporcionada.
- GPU recomendadas: no especificadas por el autor. Por tamaño y precisión `bfloat16`, GPU con 24 GB o más (por ejemplo RTX 4090, A100, H100) son las candidatas habituales; no hay datos oficiales de latencia ni throughput.
- ¿Cabe en GPU de consumo? Previsiblemente en modelos con 24 GB o más de VRAM; no confirmado en la información disponible, y no se ha documentado una variante cuantizada (GGUF o similar) para GPUs más modestas.
- Opciones de despliegue: la model card y el repositorio apuntan a un pipeline propio de evaluación con XPolicyLab RoboTwin y un script `scripts/download_weights.py`; no se mencionan soportes oficiales de vLLM, llama.cpp, Ollama o TGI para esta política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de resultados de modelos VLA alternativos en la información proporcionada, por lo que no es posible construir una comparativa numérica rigurosa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Web-VLA (`fffstrong/weights`, `WebVLAPaliGemma`) | Backbone PaliGemma-2-3B + DiT-B (total exacto no disponible) | No disponible | 85,10% clean / 76,22% randomized en RoboTwin 2.0 (80,66% medio) | Apache 2.0 | Pesos en Hugging Face (15,1 GB), código en GitHub |
| Alternativas VLA comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Especialización estrecha: es una política de manipulación para RoboTwin 2.0 (`aloha_agilex`, 14 grados de libertad) con tres vistas RGB; no se ha documentado su uso fuera de ese entorno ni en otras morfologías de robot.
- Sin datos de sesgos, idiomas ni robustez lingüística: la model card no declara idiomas soportados ni evaluación de seguridad o sesgo.
- Riesgo de degradación fuera de distribución: el salto de 85,10% en `demo_clean` a 76,22% en `demo_randomized` indica una caída de casi 9 puntos ante cambios de escena; no hay resultados con instrucciones o tareas distintas a las del benchmark.
- Entrenamiento limitado: 2.500 trayectorias de `demo_clean` en 50 tareas, sin profundidad; la generalización a entornos reales no está validada en la documentación disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso; conviene revisar las licencias de los componentes subyacentes (backbone PaliGemma-2-3B) antes de un despliegue productivo.
- Repositorio con 0 descargas y 0 likes y creado el 14 de diciembre de 2026: no hay validación independiente de los resultados reportados más allá de los documentos del propio autor.
- No se ofrecen variantes cuantizadas ni guías de despliegue en servidores de inferencia estándar (vLLM, TGI, Ollama), lo que complica la puesta en producción.
- El aviso sobre el contenido de la model card recuerda que la información se ha tomado como referencia del autor; los datos técnicos no verificados deben tratarse como afirmaciones del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fffstrong/weights
- Repositorio de código y evaluación: https://github.com/fffstrong/webvla-robotwin
- Informe técnico (PDF): https://github.com/fffstrong/webvla-robotwin/blob/main/technical_report/Web_VLA_Technical_Report.pdf
- Informe técnico (Markdown): https://github.com/fffstrong/webvla-robotwin/blob/main/technical_report/TECHNICAL_REPORT.md
