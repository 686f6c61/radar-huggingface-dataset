# deerfieldgreen/usagi-decider-0.3

## Resumen

Usagi Decider v0.3 es un modelo de decisión ligero desarrollado por deerfieldgreen, diseñado bajo la filosofía de "system-1": respuestas rápidas, reactivas y de bajo coste computacional. Se trata de un encoder-only transformer que codifica un estado de decisión una sola vez y lo resuelve mediante tres cabezas especializadas y tipadas: una elección binaria (sí/no), una puntuación multi-opción permutacionalmente equivariante y una regresión ordinal mediante enlace acumulativo. No es un modelo generativo, sino un clasificador especializado en la tarea de decidir.

El modelo parte del backbone `answerdotai/ModernBERT-base` y añade un tronco ligero con cross-attention más las tres cabezas mencionadas. Su interés radica en que aborda un problema poco cubierto por los LLM generativos: tomar decisiones discretas y calibradas sobre estados estructurados, con soporte para objetivos suaves (soft targets) y calibración de temperatura post-hoc por cabeza, lo que permite obtener probabilidades bien calibradas en lugar de texto generado.

Con un tamaño de repositorio de 0,8 GB y un conjunto de entrenamiento de solo 1.080 ejemplos reales de decisiones humanas tipadas, es un modelo de nicho, orientado a experimentación e integración en sistemas de decisión automatizada donde la latencia y la calibración importan más que la generación de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-only transformer (backbone ModernBERT-base) con tronco de cross-attention ligero y tres cabezas especializadas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `pytorch_model.bin`, sin GGUF publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` + `config.json` (PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-only construida sobre `answerdotai/ModernBERT-base`. A diferencia de un transformer generativo, codifica el estado de decisión una única vez y lo proyecta mediante un tronco ligero con cross-attention hacia tres cabezas tipadas: una cabeza de elección binaria (sí/no), una cabeza de puntuación multi-opción permutacionalmente equivariante (el orden de las opciones no altera las probabilidades) y una cabeza ordinal de enlace acumulativo (cumulative-link). Esta separación permite resolver tres tipos de decisión con un mismo encoder compartido.

El entrenamiento se realizó sobre el dataset `LocalLLaMA/typed-decisions`, compuesto por decisiones humanas reales tipadas, con una partición de 1.080 ejemplos de entrenamiento, 120 de validación y 400 de test. El modelo soporta objetivos suaves (soft targets) durante el entrenamiento y calibración de temperatura post-hoc por cabeza, lo que busca mejorar la calibración de las probabilidades emitidas. El comando de entrenamiento documentado usa precisión bf16, 3 épocas y batch size 8 sobre GPU CUDA. No se detalla el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Clasificación binaria sí/no mediante cabeza de elección dedicada.
- Puntuación multi-opción permutacionalmente equivariante: el orden de las opciones no altera las probabilidades de elección.
- Regresión ordinal mediante cabeza de enlace acumulativo, adecuada para decisiones con niveles ordenados.
- Soporte de objetivos suaves (soft targets) para entrenamiento con distribuciones de probabilidad en lugar de etiquetas duras.
- Calibración de temperatura post-hoc por cabeza para probabilidades mejor calibradas.
- Codificación única del estado de decisión (una sola pasada del encoder) para las tres tareas.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Enrutamiento de decisiones binarias en pipelines: usar la cabeza sí/no para decidir si un estado cumple una condición (por ejemplo, si un ticket requiere escalado), con una sola pasada del encoder y baja latencia.
- Selección entre opciones en sistemas de recomendación o configuración: la cabeza multi-opción puntúa alternativas de forma equivariante al orden, útil para elegir entre candidatos sin sesgo posicional.
- Puntuación ordinal de severidad o prioridad: la cabeza de enlace acumulativo permite clasificar estados en niveles ordenados (bajo, medio, alto) manteniendo la estructura ordinal.
- Sistemas de decisión con calibración crítica: gracias a la temperatura post-hoc por cabeza, se pueden obtener probabilidades calibradas para umbrales de decisión sensibles.
- Componente "system-1" dentro de un agente mayor: como módulo rápido de decisión que filtra o preselecciona antes de invocar un LLM generativo más costoso.
- Experimentación e investigación en modelos de decisión: el dataset tipado y las tres cabezas lo hacen útil como banco de pruebas para estudiar calibración y equivarianza en decisiones.
- Clasificación de texto corto orientada a decisiones: al ser un encoder de clasificación, puede aplicarse a tareas de etiquetado donde la salida sea una decisión tipada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,8 GB, por lo que la inferencia en fp32 o bf16 cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060 o superior es más que suficiente para un encoder de este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (RTX 20xx en adelante) e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` (librería declarada), con posibilidad de exportación a ONNX no documentada; no hay soporte GGUF ni Ollama publicado.
- Latencia y throughput estimados: no disponibles; al ser encoder-only con una sola pasada, la latencia esperada es baja en comparación con modelos generativos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Usagi Decider v0.3 | Encoder de decisión con 3 cabezas | no disponible | no disponible | MIT | Hugging Face |
| ModernBERT-base (backbone) | Encoder de clasificación | ~149M (aprox., no confirmado en la informacion) | no disponible | no disponible | Hugging Face |
| LLM generativos para decisión | Decoder generativo | miles de millones | largo | variable | amplia |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; no hay soporte multilingüe documentado.
- Conjunto de entrenamiento muy reducido (1.080 ejemplos), lo que limita la generalización y aumenta el riesgo de sobreajuste.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de decisión sesgada derivado de los datos humanos tipados de origen, cuya composición y sesgos no se detallan.
- Calibración dependiente del ajuste de temperatura por cabeza; sin recalibrar en el dominio objetivo, las probabilidades pueden no ser fiables.
- Licencia MIT permite uso comercial, pero no hay garantías de rendimiento en producción ni benchmarks publicados que lo respalden.
- Formato de pesos solo PyTorch (`pytorch_model.bin`); no hay versiones cuantizadas ni GGUF para despliegue ligero.
- Longitud de contexto no documentada; decisiones sobre estados largos pueden no estar soportadas.

## Enlaces

- Hugging Face: https://huggingface.co/deerfieldgreen/usagi-decider-0.3
- Backbone: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset de entrenamiento: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
