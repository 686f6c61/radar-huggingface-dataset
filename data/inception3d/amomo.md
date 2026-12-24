# Inception3D/AMoMo

## Resumen
AMoMo ("The Future as a Query for World Motion Models") es un modelo de mundos para robótica desarrollado por Inception3D que se apoya en el backbone de generación vídeo-a-vídeo Wan2.2-TI2V-5B-Diffusers de Wan-AI para predecir movimiento futuro de objetos y escenas a partir de observaciones. El repositorio en Hugging Face ocupa 0,2 GB, lo que indica que se distribuye principalmente como checkpoint de adaptadores o pesos incrementales sobre el backbone base, cuya descarga se orquesta desde el repositorio de código del proyecto.

El modelo resuelve el problema de modelar la evolución temporal de objetos rígidos o articulados en entornos tridimensionales, ofreciendo una salida reproducible en un visor 3D interactivo. Es relevante porque aborda una tarea emergente en robótica y simulación (world models condicionados por el futuro como consulta), y su asociación con Wan2.2-TI2V-5B lo sitúa en la categoría de modelos generativos de vídeo/imagen con capacidad de adaptación a dominios específicos.

La información publicada es muy escasa: no hay detalle sobre número de parámetros propios, longitud de contexto, cuantizaciones ni idiomas soportados. Los datos que sí están disponibles (licencia CC-BY-4.0, base Wan2.2-TI2V-5B, pipeline robotics, arXiv 2612.29449) permiten caracterizar el modelo, pero las filas restantes deben tratarse como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión sobre backbone Wan2.2-TI2V-5B-Diffusers (world model para movimiento) |
| Parametros totales | No disponible (backbone base Wan2.2-TI2V-5B de 5B; el repo AMoMo ocupa 0,2 GB) |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible (checkpoint PyTorch; el repo pesa 0,2 GB) |

## Arquitectura y entrenamiento
AMoMo se construye sobre el backbone Wan2.2-TI2V-5B-Diffusers, un modelo de difusión texto-imagen-a-vídeo de 5.000 millones de parámetros. La innovación propuesta es formular el futuro como consulta ("The Future as a Query") para predecir el movimiento de objetos y articulaciones en el mundo, según el título del artículo arXiv 2612.29449. La salida se visualiza en un visor 3D interactivo con ejemplos como `mug-green`, `drawer` y `laptop`, lo que sugiere predicción de trayectorias y movimiento de piezas articuladas.

No hay información pública sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni detalles de la estrategia de condicionamiento (por ejemplo, si se emplea cross-attention sobre tokens de movimiento o una cabeza específica). Tampoco se especifican innovaciones técnicas como decodificación especulativa o atención lineal. Cualquier afirmación sobre estos detalles sería especulativa.

## Capacidades
- Predicción de movimiento futuro de objetos y elementos de escena a partir de observaciones, orientada a robótica.
- Modelado de objetos articulados (ejemplos: cajón, tapa de una taza, portátil).
- Generación de representaciones tridimensionales visualizables en un visor 3D interactivo.
- Integración con el backbone de difusión vídeo-a-vídeo Wan2.2-TI2V-5B, lo que hereda su pipeline de difusión.
- Uso mediante API Python y demo local servida por HTTP en el puerto 8080.
- No se documentan capacidades de tool calling, agentes, multi-step reasoning, visión general, audio ni multilingüismo en la información disponible.

## Casos de uso
- Simulación de manipulación robótica: predecir la trayectoria de un objeto (taza, cajón) antes de que el brazo robótico interactúe con él, usando el modelo como world model para planificación.
- Aprendizaje por refuerzo basado en modelo: generar rollouts de movimiento en un simulador 3D para entrenar políticas sin necesidad de interacción física real.
- Planificación de apertura de cajones y articulaciones: el ejemplo `drawer` de la demo indica capacidad para predecir el estado futuro de piezas articuladas, útil en tareas de manipulación doméstica.
- Validación de escenas en robótica de interiores: generar predicciones de movimiento para comprobar si una trayectoria propuesta colisiona con objetos del entorno.
- Investigación en world models: servir como baseline reproducible con backbone Wan2.2 y checkpoint publicado para comparar métodos de "futuro como consulta".
- Prototipado rápido de tareas de percepción-movimiento: la demo interactiva permite inspeccionar predicciones en 3D sin infraestructura adicional, útil para iterar sobre nuevas clases de objetos.
- Generación de datos sintéticos de movimiento para entrenamiento de detectores de trayectoria o modelos de dinámica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible explícitamente. El backbone Wan2.2-TI2V-5B es un modelo de difusión de 5B con salida vídeo, por lo que probablemente requiera GPU con al menos 16-24 GB en fp16 para inferencia; sin embargo, no hay confirmación oficial en la ficha.
- GPU recomendadas: no disponible. Por tamaño del backbone, se esperaría A100/H100 para producción y RTX 4090 para inferencia en fp16; el autor no lo confirma.
- ¿Cabe en consumer GPU? No disponible. El repo AMoMo es pequeño (0,2 GB), pero el requisito real depende del backbone Wan2.2-TI2V-5B que hay que descargar aparte.
- Opciones de despliegue: la model card documenta un flujo específico con `conda`, `torch==2.7.1` con CUDA 12.8, `scripts/download_weights.py` y `amomo/demo.py --host 127.0.0.1 --port 8080`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM y no aplican a este pipeline de difusión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone / enfoque | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AMoMo | Wan2.2-TI2V-5B-Diffusers (difusión vídeo) | 0,2 GB de repositorio + backbone 5B | No disponible | CC-BY-4.0 | Hugging Face + GitHub |
| Wan2.2-TI2V-5B-Diffusers | Difusión texto-imagen-vídeo | 5B | No disponible | No disponible en esta ficha | Hugging Face (Wan-AI) |
| Alternativas de world models para robótica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas numéricas fiables con otros world models para robótica en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible. Al ser un modelo de difusión adaptado a movimiento, puede tener sesgos heredados del backbone Wan2.2 y del dataset de entrenamiento, no documentados aquí.
- Riesgo de alucinación: no disponible; en modelos de difusión el fallo típico es generar movimientos físicamente inconsistentes, pero el autor no lo documenta.
- Limitaciones de contexto o idioma: no disponibles. El modelo no declara idiomas soportados.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el backbone Wan2.2-TI2V-5B-Diffusers tiene su propia licencia que debe revisarse de forma independiente antes de producción.
- Caveat importante: el repositorio solo ocupa 0,2 GB y requiere descargar el backbone Wan2.2-TI2V-5B desde un script adicional; el requisito real de cómputo (VRAM, latencia) depende sobre todo de ese backbone, no del propio checkpoint AMoMo.
- El modelo está orientado a robótica y objetos concretos de la demo (`mug-green`, `drawer`, `laptop`); el rendimiento en clases de objetos no representadas en el entrenamiento no está documentado.
- El README no documenta métricas cuantitativas, por lo que no se puede verificar la calidad frente a alternativas.
- El artículo asociado (arXiv 2612.29449) es la referencia principal para entender el método; sin él, la ficha se limita a lo publicado en el README.
- No se han encontrado idiomas, cuantizaciones ni formatos de pesos compatibles con herramientas estándar como GGUF; integrar AMoMo en pipelines de LLM no es posible, es un pipeline de visión/difusión.

## Enlaces
- Hugging Face: https://huggingface.co/Inception3D/AMoMo
- Repositorio de código: https://github.com/Inception3D/AMoMo
- Guía de inferencia: https://github.com/Inception3D/AMoMo/blob/main/docs/inference.md
- Artículo arXiv: https://arxiv.org/abs/2612.29449
- Backbone base: Wan-AI/Wan2.2-TI2V-5B-Diffusers (Hugging Face)
