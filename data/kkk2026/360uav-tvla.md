# kkk2026/360UAV-TVLA

## Resumen

360UAV-TVLA es un modelo de vision-language-action (VLA) orientado a robótica aérea, desarrollado por Bingyu Li, Wu Du, Zhiyuan Zhao, Junyu Gao y Xuelong Li, y publicado en el repositorio `kkk2026/360UAV-TVLA` como release de reproducibilidad del trabajo "Towards 360° Embodied UAV Tracking Without Turning" (arXiv:2611.33934). Su objetivo es controlar un UAV (dron) para seguimiento de objetivos en 360 grados sin necesidad de girar el vehículo, prediciendo velocidades translacionales a partir de observaciones visuales panorámicas (ERP), historial de observaciones y comandos en lenguaje natural.

El modelo se construye sobre dos backbones de la familia OpenPI (π₀ y π₀․₅), ajustados con datos del dataset `kkk2026/360UAV-ETrack`, y se distribuye junto con checkpoints de líneas base (π₀ fine-tuned, π₀․₅ fine-tuned, Temporal BC, D-VAT-BC y Fast-WAM fine-tuned). La salida son diez velocidades translacionales XYZ en m/s expresadas en el marco de orientación inicial del dron.

Es relevante porque aborda un problema poco cubierto en la literatura VLA: el seguimiento embebido con cámaras de campo de visión completo en UAVs, donde la política debe razonar sobre imágenes panorámicas y lenguaje sin depender de rotaciones físicas del vehículo. El release incluye checkpoints seleccionados por validación, definiciones de modelo congeladas, normalización, checksums y puntos de entrada de inferencia portables, sin necesidad de reentrenamiento ni de descargar pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action sobre backbones OpenPI (π₀ y π₀․₅), con módulos PVR + CTM + GTS en las variantes TVLA |
| Parametros totales | no disponible (checkpoints de 11,195 GiB y 11,592 GiB para π₀ y π₀․₅ respectivamente) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: dos observaciones pasadas más la imagen ERP actual, máscaras y offsets de historial, velocidad medida del UAV y lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés y chino (`en`, `zh`) |
| Licencia | `other` / `mixed-upstream-licenses` (ver LICENSES.md) |
| Formato de pesos | JAX/Orbax (checkpoints OpenPI); no son checkpoints `from_pretrained` de Transformers |

## Arquitectura y entrenamiento

El modelo es un VLA multimodal que combina un backbone de política OpenPI (π₀ o π₀․₅) con módulos específicos denominados PVR, CTM y GTS en las dos variantes TVLA. La entrada consiste en dos observaciones pasadas más la imagen ERP actual, junto con una referencia fija de primer fotograma, la velocidad medida del UAV, máscaras y offsets de historial, y una instrucción en lenguaje natural. La salida son diez velocidades translacionales XYZ en m/s en el marco de orientación inicial (+x hacia delante, +y hacia la derecha, +z hacia arriba), y solo se ejecuta el primer comando antes de replanificar.

El entrenamiento se realizó sobre el dataset auditado `kkk2026/360UAV-ETrack`, con splits inmutables documentados en `docs/DATA.md`. El release incluye checkpoints seleccionados por validación en los pasos 19000 (π₀) y 20000 (π₀․₅), con MAE de validación de 0,05247660 m/s y 0,05033682 m/s respectivamente. No se especifica en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. Los checkpoints JAX/Orbax deben cargarse con las definiciones OpenPI proporcionadas; el release también incluye variantes en PyTorch para las líneas base.

## Capacidades

- Predicción de comandos de velocidad translacional XYZ (diez valores en m/s) para control de UAV en tareas de seguimiento.
- Procesamiento de observaciones visuales panorámicas en proyección ERP (equirectangular).
- Integración de historial temporal mediante dos observaciones pasadas, máscaras y offsets.
- Comprensión de instrucciones en lenguaje natural en inglés y chino.
- Razonamiento multimodal visión-lenguaje-acción en un único paso de inferencia.
- Soporte de inferencia portable mediante scripts (`infer.py`, `infer_baseline.py`) y verificación de pesos (`verify_weights.py`).
- Compatibilidad con backbones π₀ y π₀․₅ de OpenPI, así como con líneas base Temporal BC, D-VAT-BC y Fast-WAM fine-tuned.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modos de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Seguimiento de objetivos con drones de campo de visión completo: el modelo predice velocidades translacionales a partir de imágenes ERP y lenguaje, permitiendo seguir un objetivo sin girar físicamente el UAV, lo que reduce el desgaste mecánico y las maniobras bruscas.
- Investigación en VLA para robótica aérea: el release de reproducibilidad con checkpoints seleccionados por validación, checksums y datos auditados sirve como base para comparar nuevas políticas de control sobre el mismo protocolo de evaluación.
- Evaluación comparativa de políticas: el repositorio incluye líneas base (π₀ fine-tuned, π₀․₅ fine-tuned, Temporal BC, D-VAT-BC, Fast-WAM) con MAE de validación, lo que permite reproducir comparativas controladas en el mismo entorno.
- Control en bucle cerrado con replanificación: al ejecutarse solo el primer comando antes de replanificar, el modelo encaja en arquitecturas de control donde un controlador externo aplica el límite de velocidad de evaluación.
- Integración en pipelines de simulación y validación offline: el script `infer.py` con entrada `.npz` y salida JSON permite ejecutar inferencia sobre observaciones reales de validación sin necesidad de reentrenar.
- Desarrollo de asistentes de navegación con instrucciones en lenguaje natural para operadores de UAV en inglés o chino, traduciendo comandos textuales en consignas de velocidad ejecutables.
- Reproducibilidad científica: el paquete incluye definiciones de modelo congeladas, normalización, procedencia y una observación real de validación sin etiquetas de acción, útil para auditorías y verificación de resultados publicados.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los MAE de validación de los checkpoints incluidos en el release:

| Modelo | Directorio | Paso | Checkpoint (GiB) | Val MAE (m/s) |
|---|---|---:|---:|---:|
| 360UAV-TVLA (π₀) | `pi0` | 19000 | 11,195 | 0,05247660 |
| 360UAV-TVLA (π₀․₅) | `pi05` | 20000 | 11,592 | 0,05033682 |
| π₀ fine-tuned | `baselines/pi0_ft` | 20000 | 11,189 | 0,05264194 |
| π₀․₅ fine-tuned | `baselines/pi05_ft` | 18000 | 11,586 | 0,05404269 |
| Temporal BC | `baselines/temporal_bc` | 15000 | 0,004 | 0,08915947 |
| D-VAT-BC | `baselines/dvat_bc` | 7000 | 0,049 | 0,10212998 |
| Fast-WAM fine-tuned | `baselines/fastwam` | 19000 | 23,109 | 0,07558573 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los checkpoints TVLA ocupan 11,195 GiB (π₀) y 11,592 GiB (π₀․₅), y Fast-WAM fine-tuned 23,109 GiB, lo que da una cota inferior del orden de decenas de GB en función de la precisión y del runtime.
- GPU recomendadas: el release fue probado en NVIDIA H100 80GB; no se establece compatibilidad con GPUs más pequeñas.
- Cabe en GPU de consumo: no establecido por este release.
- Opciones de despliegue: scripts propios del repositorio (`infer.py`, `infer_baseline.py`, `download_weights.py`, `verify_weights.py`) sobre Linux, Python 3.11 y CUDA; los checkpoints JAX/Orbax requieren las definiciones OpenPI proporcionadas. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota de ejecución: las variantes deben ejecutarse en procesos separados porque los árboles de proveedor comparten el espacio de nombres `openpi`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Val MAE, m/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 360UAV-TVLA (π₀) | no disponible (checkpoint 11,195 GiB) | no disponible | 0,05247660 | mixed-upstream-licenses | Hugging Face `kkk2026/360UAV-TVLA` |
| 360UAV-TVLA (π₀․₅) | no disponible (checkpoint 11,592 GiB) | no disponible | 0,05033682 | mixed-upstream-licenses | Hugging Face `kkk2026/360UAV-TVLA` |
| π₀ fine-tuned (línea base) | no disponible (checkpoint 11,189 GiB) | no disponible | 0,05264194 | mixed-upstream-licenses | Hugging Face `kkk2026/360UAV-TVLA` |
| π₀․₅ fine-tuned (línea base) | no disponible (checkpoint 11,586 GiB) | no disponible | 0,05404269 | mixed-upstream-licenses | Hugging Face `kkk2026/360UAV-TVLA` |
| Temporal BC | no disponible (checkpoint 0,004 GiB) | no disponible | 0,08915947 | mixed-upstream-licenses | Hugging Face `kkk2026/360UAV-TVLA` |
| D-VAT-BC | no disponible (checkpoint 0,049 GiB) | no disponible | 0,10212998 | mixed-upstream-licenses | Hugging Face `kkk2026/360UAV-TVLA` |
| Fast-WAM fine-tuned | no disponible (checkpoint 23,109 GiB) | no disponible | 0,07558573 | mixed-upstream-licenses | Hugging Face `kkk2026/360UAV-TVLA` |

No se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información del release.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo genera comandos de velocidad, no texto libre, pero puede producir predicciones erróneas ante observaciones fuera de distribución.
- Limitaciones de contexto e idioma: solo se declaran inglés y chino; no se especifica longitud de contexto ni número máximo de observaciones de historial más allá de las dos observaciones pasadas indicadas.
- Restricciones de licencia: la licencia es `other` con nombre `mixed-upstream-licenses`; es imprescindible revisar `LICENSES.md` antes de cualquier uso comercial, ya que los componentes upstream pueden tener condiciones distintas.
- Formato de pesos no estándar: los checkpoints JAX/Orbax no son compatibles con `from_pretrained` de Transformers y requieren las definiciones OpenPI del release.
- Requisitos de ejecución: probado únicamente en H100 80GB; el ajuste en GPUs más pequeñas no está establecido.
- Aislamiento de procesos: las variantes comparten el espacio de nombres `openpi` y deben ejecutarse en procesos separados.
- Protocolo de ejecución: solo debe ejecutarse el primer comando antes de replanificar; el límite de velocidad de evaluación lo aplica el controlador, no el archivo de predicción.
- Alcance de la evaluación: los resultados publicados corresponden a MAE de validación en el protocolo del paper; no se han publicado benchmarks estándar de lenguaje o razonamiento.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/kkk2026/360UAV-TVLA
- Dataset auditado: https://huggingface.co/datasets/kkk2026/360UAV-ETrack
- Paper (arXiv): https://arxiv.org/abs/2611.33934
- Repositorio del proyecto: https://github.com/LiBingyu01/360UAV-ETrack_360UAV-TVLA
- Licencias y atribución: https://huggingface.co/kkk2026/360UAV-TVLA/blob/main/LICENSES.md
- Guía de reproducción en chino: docs/REPRODUCE_zh.md (en el repositorio del modelo)
- Documentación de datos: docs/DATA.md
- Pesos upstream originales: docs/UPSTREAM_WEIGHTS.md
- Protocolo online: docs/ONLINE_PROTOCOL.md
- Resultados de verificación: verification/README.md
