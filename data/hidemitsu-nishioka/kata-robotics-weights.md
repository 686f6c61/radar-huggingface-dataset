# Hidemitsu-Nishioka/KATA-robotics-weights

## Resumen

KATA-robotics-weights es un repositorio de pesos entrenados para el sistema KATA (Knowledge-guided Assembly for Task Acquisition), un pipeline de robótica manipulativa orientado a tareas de ensamblaje y preparación de utensilios (té, café). No se trata de un modelo de lenguaje, sino de un conjunto de artefactos de inferencia para control robótico: un codificador UMI compartido para imágenes de muñeca izquierda y derecha, modelos de trayectoria de palma para agarre de tazas y teteras, máscaras de imagen de muñeca, un detector de tazas y manos, y un corrector UMI para reproducción de anclas.

El repositorio lo publica el usuario Hidemitsu-Nishioka y contiene 12 archivos de pesos y 6 de configuración, con un total de 4.269.402.432 bytes (aproximadamente 4,3 GB). Los pesos están en formato PyTorch (`.pt`) y se acompañan de sumas SHA-256 para verificación de integridad. La licencia no está declarada en la información disponible.

La relevancia del repositorio radica en que documenta un stack completo de imitación y difusión de políticas para manipulación bimanual, con dependencia explícita de un modelo de lenguaje y visión (Qwen, vía Ollama) para la comprensión de tareas. Es un ejemplo de integración entre políticas de difusión para control motor y modelos multimodales para planificación semántica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de difusión (diffusion policy) para control robótico, codificador UMI, modelos de trayectoria de palma, detector visual y corrector UMI; no es un transformer de lenguaje |
| Parametros totales | No disponible (el repo pesa 4,3 GB en 12 archivos de pesos; no se desglosa el número de parámetros por modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica a los pesos robóticos; el modelo Qwen auxiliar usa `qwen4:35b-a3b-q4_K_M`) |
| Tipos de cuantizacion | No disponible para los pesos robóticos; el LLM auxiliar se distribuye en Q4_K_M (GGUF) |
| Idiomas soportados | No disponible (los pesos robóticos no procesan lenguaje; el LLM auxiliar Qwen soporta multilingüe, pero no se detalla) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt`), con sumas SHA-256 en `SHA256SUMS`; el LLM auxiliar en GGUF |

## Arquitectura y entrenamiento

El repositorio agrupa varios componentes con funciones distintas. El codificador UMI (`encoder/policy.pt`) procesa conjuntamente las imágenes de las muñecas izquierda y derecha, lo que sugiere una representación unificada del estado visual bimanual. Los modelos `sadocomplete/*-path.pt` predicen trayectorias de palma para tareas concretas: agarre de taza con mano derecha e izquierda, agarre de tetera con la izquierda y de paño con la derecha. Las máscaras (`kettle-mask.pt`, `chakin-mask.pt`) segmentan las imágenes de muñeca para esas tareas. El detector `reference/visual_servo_dp/cup_hand/weights/best.pt` localiza tazas y manos, y el corrector `reference/umi_palm_only_20261202/umi.pt` ajusta la reproducción de anclas.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La etiqueta `imitation-learning` y `diffusion-policy` indica que el entrenamiento se basa en demostraciones (posiblemente teleoperadas) y que la generación de acciones emplea modelos de difusión. El sistema completo depende de un LLM multimodal (Qwen `35b-a3b-q4_K_M` vía Ollama 0.40.21) para la comprensión de la tarea, con un proyector de imagen de 902.822.112 bytes y un cuerpo GGUF de 36.078.191.648 bytes. El commit de código asociado es `06fd8ada19a979173121d34bf0cbcec706ba7151`.

## Capacidades

- Control robótico bimanual para tareas de preparación de té y café: agarre de taza, tetera y paño.
- Predicción de trayectorias de palma condicionadas a la tarea y a la mano (izquierda/derecha).
- Codificación conjunta de imágenes de muñeca izquierda y derecha mediante un UMI encoder compartido.
- Detección visual de tazas y manos para servo visual.
- Segmentación por máscaras de tetera y paño en imágenes de muñeca.
- Corrección de reproducción de anclas mediante un modelo UMI específico.
- Comprensión de tareas asistida por un LLM multimodal externo (Qwen) con proyector de imagen.
- No se documentan capacidades de tool calling, agentes multi-paso, generación de texto ni matemáticas en los pesos robóticos.

## Casos de uso

- Preparación automatizada de té o café: el sistema usa los modelos de trayectoria `kettle-path.pt` y `chakin-path.pt` para que el robot agarre la tetera con la mano izquierda y el paño con la derecha, con máscaras de muñeca que guían la percepción.
- Manipulación bimanual de vajilla: los modelos `right-cup-path.pt` y `left-cup-path.pt` permiten agarrar una taza con cualquiera de las dos manos, lo que resulta útil en entornos con restricciones de accesibilidad o de espacio.
- Servo visual en tiempo de ejecución: el detector `cup_hand/weights/best.pt` localiza tazas y manos para corregir la trayectoria en bucle cerrado durante la ejecución.
- Investigación en imitación y políticas de difusión: los pesos sirven como referencia reproducible (con SHA-256) para comparar variantes de políticas de difusión en tareas de ensamblaje.
- Reproducción de demostraciones con corrección de anclas: el modelo `umi_palm_only_20261202/umi.pt` ajusta la reproducción de secuencias de anclas, útil para reutilizar demostraciones en configuraciones ligeramente distintas.
- Evaluación comparativa de modelos de trayectoria frente a modelos de articulaciones: los pesos `cup-pick/left/policy.pt` y `cup-pick/right/policy.pt` permiten contrastar el modelo de trayectoria de palma con un modelo de trayectoria articular previo.
- Integración en pipelines con planificación semántica: el LLM Qwen auxiliar interpreta la instrucción de tarea y el sistema KATA traduce esa comprensión en la selección de trayectorias y máscaras adecuadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los pesos robóticos; el LLM auxiliar Qwen `35b-a3b-q4_K_M` en GGUF requiere aproximadamente 20-24 GB de VRAM en Q4_K_M, aunque el dato exacto no se especifica en la información.
- GPU recomendadas: no disponible para los pesos robóticos; para el LLM auxiliar se sugiere una GPU con al menos 24 GB (RTX 4090, A100 40 GB, H100) si se ejecuta en local.
- Cabe en GPU de consumo: no confirmado; el cuerpo GGUF de 36 GB y el proyector de 902 MB exceden la VRAM de muchas GPU de consumo, por lo que se requiere cuantización o descarga a CPU.
- Opciones de despliegue: Ollama 0.40.21 para el LLM auxiliar (comando `ollama pull qwen4:35b-a3b-q4_K_M`); Docker para el entorno KATA; el repositorio menciona un manifiesto local en Jetson para caché de planificación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KATA-robotics-weights | Pesos robóticos (diffusion policy, UMI, detector) | No disponible (4,3 GB en 12 archivos) | No aplica | No disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas de políticas robóticas open source | Diffusion policy / imitation learning | No disponible | No aplica | Variable | No disponible en la información |
| Qwen `35b-a3b-q4_K_M` (auxiliar) | LLM multimodal MoE | 35B totales, 3B activos (según nombre) | No disponible | No disponible | Ollama registry |

No se dispone de datos comparativos de rendimiento entre KATA y otras políticas robóticas en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que no se puede confirmar el uso comercial ni la redistribución.
- Los pesos están especializados en tareas muy concretas (taza, tetera, paño) y no generalizan a otras tareas sin reentrenamiento.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria.
- No se documentan sesgos, pero al ser un sistema de imitación depende de la distribución de las demostraciones y puede fallar ante objetos o configuraciones fuera de distribución.
- El sistema completo requiere un LLM externo (Qwen) y un entorno Docker, lo que añade dependencias y complejidad de despliegue.
- No se especifican requisitos de hardware ni latencias, lo que dificulta la planificación en producción.
- La fecha de creación (2026-12-06) y la referencia a `qwen4` sugieren un contexto temporal que no se puede verificar con la información disponible.
- Riesgo de alucinación: no aplica a los pesos robóticos, pero el LLM auxiliar puede generar planes incorrectos que el sistema ejecute sin validación adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hidemitsu-Nishioka/KATA-robotics-weights
- Manifiesto de Ollama para Qwen: https://registry.ollama.ai/v2/library/qwen4/manifests/35b-a3b-q4_K_M
- Cuerpo GGUF de Qwen: https://registry.ollama.ai/v2/library/qwen4/blobs/sha256:daea797ee6a0390bb39e5326cc8655400d2adaff038a9ef663991723546af1f5
- Proyector de imagen de Qwen: https://registry.ollama.ai/v2/library/qwen4/blobs/sha256:fa3362663e3f003bf4b5af85b263beab3f9ca2deb1375b4237445cba3e159b2e
