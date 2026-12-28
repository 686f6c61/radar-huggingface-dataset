# HorizonRobotics/HWM-0-RoboLab

## Resumen

HWM-0 RoboLab es un checkpoint de política robótica (vision-language-action, VLA) desarrollado por Horizon Robotics, diseñado para ejecutar manipulación con un solo brazo en el entorno de simulación NVIDIA RoboLab. El modelo combina un codificador visión-lenguaje que interpreta la instrucción y las vistas de cámara con un modelo de predicción de vídeo cuyas características alimentan un módulo de acción que genera secuencias de comandos para el robot.

El checkpoint predice siete deltas articulares y una apertura de pinza a partir de vistas de hombro izquierdo y derecho, una vista de muñeca y el estado del robot, con cada delta expresado respecto a las posiciones articulares al inicio de la ventana de predicción. El entrenamiento integra vídeos humanos, demostraciones robóticas e interacciones simuladas, lo que lo sitúa en la línea de modelos de mundo unificados para aprendizaje robótico.

Con 5.034.874.395 parámetros y un repositorio de 27,4 GB, se distribuye bajo licencia Apache 2.0 y se publica junto a un informe técnico en arXiv (2612.24933). Su relevancia radica en ser un ejemplo abierto de política VLA entrenada con modelado de mundo, aunque su despliegue está restringido al ecosistema RoboLab e Isaac Sim.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con codificador visión-lenguaje y modelo de predicción de vídeo como base de características para el módulo de acción; detalles internos no disponibles |
| Parametros totales | 5.034.874.395 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `hwm`, pipeline `robotics`, integración con diffusers) |

## Arquitectura y entrenamiento

HWM-0 sigue un esquema de modelado de mundo unificado: un codificador visión-lenguaje procesa la instrucción en lenguaje natural y las vistas de cámara (hombro izquierdo, hombro derecho y muñeca), mientras que un modelo de predicción de vídeo genera características espacio-temporales que el módulo de acción transforma en una secuencia de comandos motores. La salida son siete deltas articulares relativos a las posiciones al inicio de la ventana de predicción más una señal de apertura de pinza, lo que permite control de manipulación de un brazo en RoboLab.

El entrenamiento combina tres fuentes: vídeos humanos, demostraciones robóticas e interacciones simuladas. El informe técnico se titula "HWM-0 Technical Report: Scaling Robot Learning through Unified World Modeling" y describe el escalado del aprendizaje robótico mediante modelado de mundo unificado. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Predicción de acciones robóticas: genera siete deltas articulares y apertura de pinza para manipulación de un solo brazo.
- Interpretación de instrucciones en lenguaje natural combinada con observaciones visuales multi-cámara (hombro izquierdo, hombro derecho y muñeca).
- Fusión de estado del robot con percepción visual para control condicionado al estado actual.
- Modelado de mundo: predicción de vídeo como representación intermedia que alimenta la política de acción.
- Aprendizaje a partir de vídeos humanos, demostraciones robóticas y simulación, lo que facilita transferencia entre dominios.
- Integración con el pipeline `hwm` y scripts de evaluación de Horizon Robotics para benchmarks en RoboLab.
- Soporte de tool calling, agentes multi-paso, razonamiento textual general o capacidades multilingües: no disponible (el modelo está orientado a robótica, no a chat general).

## Casos de uso

- Evaluación de políticas de manipulación en RoboLab: el checkpoint se carga con los scripts de evaluación oficiales mediante `--model` para medir el éxito en tareas de manipulación de un brazo dentro del simulador NVIDIA RoboLab, aprovechando que el modelo ya está ajustado a ese entorno.
- Investigación en modelado de mundo para robótica: usar las características del modelo de predicción de vídeo como representación intermedia para estudiar cómo el modelado de mundo mejora la generalización de políticas VLA.
- Aprendizaje por imitación desde vídeos humanos: emplear el modelo como punto de partida para experimentos de transferencia de vídeos humanos a control robótico, dado que el entrenamiento incluye esa fuente de datos.
- Control de brazo con múltiples vistas: integrar las tres cámaras (dos de hombro y una de muñeca) en un pipeline de percepción para tareas que requieren conciencia espacial, como alcance y agarre de objetos.
- Benchmarking reproducible: verificar la integridad del checkpoint con `sha256sum --check SHA256SUMS` y comparar resultados frente a otras políticas en el mismo entorno RoboLab.
- Base para ajuste fino en tareas simuladas: partir de los pesos Apache 2.0 para adaptar la política a nuevas tareas de manipulación dentro de RoboLab o entornos compatibles con Isaac Sim.
- Estudio de deltas articulares relativos: utilizar la formulación de deltas respecto al inicio de la ventana para analizar estabilidad y suavidad de trayectorias en control de bajo nivel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.034.874.395 parámetros, en precisión completa (fp32) serían aproximadamente 20 GB solo de pesos, y en fp16/bf16 alrededor de 10 GB, sin contar activaciones ni el modelo de predicción de vídeo.
- GPU recomendadas: no disponible; por tamaño de pesos, una GPU con 24 GB o más (por ejemplo, RTX 4090, A100, H100) sería el punto de partida razonable, pero no hay confirmación en la información proporcionada.
- Cabe en GPU de consumo: no disponible; el repositorio ocupa 27,4 GB, lo que sugiere que el checkpoint completo no cabe en GPUs de consumo de gama media sin cuantización, pero no se documentan opciones de cuantización.
- Opciones de despliegue: pipeline `hwm` con los scripts de evaluación de Horizon Robotics; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, se trata de una política VLA de ~5.000 millones de parámetros orientada a RoboLab, pero no hay cifras que permitan compararla con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HWM-0 RoboLab | 5.034.874.395 | no disponible | Apache 2.0 | Hugging Face (HorizonRobotics/HWM-0-RoboLab) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint está ajustado específicamente a NVIDIA RoboLab para manipulación de un solo brazo; su uso fuera de ese entorno no está documentado.
- Algunos activos de RoboLab tienen términos no comerciales, y la licencia de Isaac Sim se aplica por separado, lo que puede restringir el uso comercial aunque los pesos sean Apache 2.0.
- La redistribución de pesos o derivados exige incluir la licencia, marcar archivos modificados y conservar avisos de copyright y atribución, incluidos los de NOTICE.md.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma; al ser un modelo de robótica, las consideraciones de sesgo textual no aplican de la misma forma, pero tampoco hay evaluación publicada.
- No hay datos de cuantización, latencia ni throughput, lo que dificulta planificar despliegues en producción.
- El modelo tiene pocas descargas (67) y ningún like en el momento de la consulta, lo que indica una adopción aún limitada y poca validación comunitaria.
- La evaluación requiere descargar el directorio completo `HWM0Pipeline` y verificar la integridad con SHA256SUMS; usar el checkpoint original en un directorio separado si se necesita el diseño de evaluación anterior.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-RoboLab
- Informe técnico: https://arxiv.org/abs/2612.24933
- Proyecto: https://horizonrobotics.github.io/HWM/
- Código: https://github.com/HorizonRobotics/HWM
- Scripts de evaluación: https://github.com/HorizonRobotics/HWM/tree/main/examples/benchmarks
- Colección de modelos: https://huggingface.co/collections/HorizonRobotics/hwm
- Checkpoint original (diseño de evaluación anterior): https://huggingface.co/HorizonRobotics/HWM-0-RoboLab/tree/d0e3dd97188ac065a4832c2b5dcd7ecf9dd228e2
- NVIDIA RoboLab: https://github.com/NVlabs/RoboLab
- Avisos de terceros de RoboLab: https://github.com/NVlabs/RoboLab/blob/ad45d4f974725d020f82c2b0d77d78533aeba2b3/THIRD_PARTY_NOTICES.md#bundled-assets
- Licencia de Isaac Sim: https://docs.isaacsim.omniverse.nvidia.com/5.1.0/installation/install_python.html
