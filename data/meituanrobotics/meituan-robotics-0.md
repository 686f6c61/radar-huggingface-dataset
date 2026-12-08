# MeituanRobotics/Meituan-Robotics-0

## Resumen

Meituan-Robotics-0 (MR0) es un modelo de visión-lenguaje-acción (VLA) desarrollado por MeituanRobotics, pensado para el control de robots mediante instrucciones en lenguaje natural. Combina un backbone visión-lenguaje Qwen3.5-4B con una cabeza de acción basada en MMDiT (Multi-Modal Diffusion Transformer) que genera acciones continuas de 20 dimensiones con un horizonte de 16 pasos. El modelo se distribuye como un checkpoint de preentrenamiento que debe adaptarse (fine-tuning) a cada encarnación robótica y tarea concreta.

El modelo resuelve el problema de conectar percepción visual y comprensión del lenguaje con la generación de comandos motores continuos, algo necesario en robótica de manipulación y control de brazos. Frente a los VLA que emiten acciones discretizadas, MR0 apuesta por acciones continuas mediante una cabeza difusora, lo que permite trayectorias más suaves y precisas.

Es relevante porque parte de un backbone moderno (Qwen3.5-4B) y se publica con licencia Apache 2.0, código de carga y entrenamiento, informe técnico y estadísticas de normalización, lo que facilita su reproducción y adaptación. El repositorio ocupa 20,5 GB e incluye pesos completos, configuración y tokenizador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA: backbone Qwen3.5-4B (visión-lenguaje) + cabeza de acción MMDiT |
| Parámetros totales | no disponible (backbone de 4B más cabeza de acción) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`checkpoints/model.pt`) |
| Dimensiones de acción | 20 |
| Horizonte de acción | 16 |
| Framework | QwenMMDiT |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamaño del repositorio | 20,5 GB |

## Arquitectura y entrenamiento

MR0 es un modelo de visión-lenguaje-acción que acopla un backbone VLM Qwen3.5-4B con una cabeza de acción MMDiT. El backbone procesa las observaciones visuales y las instrucciones de lenguaje, y la cabeza MMDiT genera acciones continuas de 20 dimensiones con un horizonte de 16 pasos. El modelo se ha preentrenado para acciones continuas y se distribuye como punto de partida para adaptación a encarnaciones concretas; el repositorio incluye `dataset_statistics.json` con estadísticas de normalización por encarnación, que deben seleccionarse según el robot de destino.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona agradecimientos a Qwen, StarVLA y la comunidad RoboTwin, lo que sugiere el uso de infraestructura y entornos de simulación de robótica, pero no se detalla la receta de entrenamiento. El checkpoint `checkpoints/model.pt` contiene el backbone completo y la cabeza de acción, sin necesidad de un archivo de pesos Qwen separado; `base_vlm/Qwen3.5-4B-Action/` solo contiene tokenizador, procesador y configuración de arquitectura.

## Capacidades

- Generación de acciones continuas para control robótico a partir de observaciones visuales e instrucciones en lenguaje natural.
- Comprensión visión-lenguaje heredada del backbone Qwen3.5-4B.
- Salida de trayectorias de 20 dimensiones con horizonte de 16 pasos.
- Adaptable a distintas encarnaciones robóticas mediante las estadísticas de normalización incluidas.
- Preentrenamiento orientado a downstream fine-tuning, no a uso directo sin adaptación.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Manipulación robótica de precisión: el modelo genera acciones continuas de 20 dimensiones con horizonte de 16 pasos, adecuado para tareas de pick-and-place o ensamblaje que requieren trayectorias suaves, tras fine-tuning con datos de la encarnación concreta.
- Control de brazos robóticos en entornos simulados: se puede integrar en entornos como RoboTwin (mencionado en agradecimientos) para entrenar políticas VLA antes de transferirlas a hardware real.
- Investigación en VLA: sirve como punto de partida preentrenado para comparar estrategias de acción continua frente a acción discretizada en laboratorios de robótica.
- Adaptación a nuevas encarnaciones: las estadísticas de normalización por robot permiten reutilizar el preentrenamiento en distintos hardware con un fine-tuning relativamente ligero.
- Automatización de tareas domésticas: con instrucciones en lenguaje natural y observación visual, el modelo puede aprender políticas para tareas como ordenar objetos o servir, tras adaptación.
- Prototipado de asistentes robóticos: el backbone Qwen3.5-4B aporta comprensión del lenguaje que facilita interfaces conversacionales para operadores humanos.
- Docencia y reproducción: al publicarse pesos, código de carga y checksums SHA-256, es adecuado para cursos y replicaciones de investigación en robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 20,5 GB y el backbone es de 4B parámetros, por lo que se requiere una GPU con al menos ~16-24 GB de VRAM en precisión completa, aunque no se confirma.
- GPU recomendadas: no disponible; por tamaño del backbone, una A100, H100 o RTX 4090 serían opciones razonables, pero no hay confirmación del autor.
- ¿Cabe en GPU de consumo? Probablemente en RTX 4090 (24 GB) o superiores, pero no confirmado.
- Opciones de despliegue: el código oficial de MR0 (`baseframework.from_pretrained`) sobre PyTorch y CUDA; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Acción | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meituan-Robotics-0 | 4B (backbone) + cabeza MMDiT | no disponible | Continua, 20 dim, horizonte 16 | Apache 2.0 | Hugging Face + GitHub |
| Alternativas VLA de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas concretas (por ejemplo, otros VLA open source) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo es un checkpoint de preentrenamiento: no está pensado para uso directo sin fine-tuning a una encarnación y tarea concretas.
- No se han publicado benchmarks ni evaluaciones de rendimiento, por lo que no se puede validar su calidad frente a alternativas.
- No se dispone de información sobre sesgos, riesgo de alucinación o limitaciones idiomáticas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener sus propias condiciones que conviene revisar.
- El repositorio es grande (20,5 GB) y requiere verificar los checksums SHA-256 antes de usar los pesos.
- La adaptación requiere seleccionar la clave de normalización correcta en `dataset_statistics.json` según el robot; un error aquí degrada el control.
- No hay información sobre latencia, throughput ni requisitos de hardware oficiales, lo que complica la planificación en producción.
- El número de descargas (42) y likes (1) es muy bajo, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MeituanRobotics/Meituan-Robotics-0
- Informe técnico (arXiv): https://arxiv.org/abs/2611.08577
- Código: https://github.com/meituan/Meituan-Robotics-0
- Guía de inicio: https://github.com/meituan/Meituan-Robotics-0/blob/main/GETTING_STARTED.md
- Commit de referencia: https://github.com/meituan/Meituan-Robotics-0/commit/88c667933dfc941a71c9b142eb84b716ac4f0707
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Qwen (GitHub): https://github.com/QwenLM
- StarVLA: https://github.com/starVLA/starVLA
- RoboTwin: https://github.com/RoboTwin-Platform/RoboTwin
