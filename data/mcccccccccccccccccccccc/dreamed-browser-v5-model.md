# mcccccccccccccccccccccc/dreamed-browser-v5-model

## Resumen

Dreamed Browser V5 es un modelo de mundo (world model) de tipo difusión con formulación de flujo rectificado (rectified flow), desarrollado por el usuario mcccccccccccccccccccccc y publicado en Hugging Face bajo licencia MIT. Se trata de un modelo de 102 millones de parámetros entrenado para generar fotogramas de una interfaz de navegador a resolución 240x160, es decir, aprende a predecir visualmente cómo evoluciona una pantalla de navegador dada una secuencia de estados previos.

El modelo se distribuye como un artefacto de entrenamiento auto-guardado: el repositorio contiene `worldmodel.pt` con los mejores pesos EMA en precisión fp16, un checkpoint completo reanudable en `checkpoints/last.pt`, además de un registro de entrenamiento (`training_log.json`) y una previsualización (`preview_latest.png`). Con 1,6 GB de repositorio y 0 descargas en el momento de la consulta, se trata de un experimento de investigación más que de un modelo listo para producción.

Su relevancia es acotada pero específica: encaja en la línea de investigación de modelos de mundo para agentes que operan navegadores (simuladores visuales de entorno web), donde el modelo aprende la dinámica de la interfaz sin necesidad de interactuar con un navegador real. No hay información publicada sobre el dataset, el número de tokens o pasos de entrenamiento ni evaluaciones de calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión con flujo rectificado (rectified flow), orientado a world model de vídeo/imagen |
| Parámetros totales | 102 M (según model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos distribuidos en fp16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`worldmodel.pt`, `checkpoints/last.pt`); no se distribuye en safetensors ni GGUF |
| Resolución de salida | 240x160 píxeles |
| Tamaño del repositorio | 1,6 GB |

## Arquitectura y entrenamiento

La model card describe el modelo como un world model basado en difusión con rectified flow, una formulación que aprende una trayectoria recta entre ruido y datos, lo que en la práctica reduce el número de pasos de muestreo necesarios frente a la difusión estándar. El modelo opera sobre fotogramas de una interfaz de navegador a 240x160 píxeles y su objetivo es modelar la dinámica del entorno, esto es, generar el siguiente estado visual del navegador.

No se especifica en la información disponible la arquitectura interna exacta (tipo de backbone, número de capas, mecanismo de atención, condicionamiento por acciones), ni el volumen o composición del dataset de entrenamiento, ni si se aplicaron técnicas de alineación como RLHF o DPO. El repositorio incluye un `training_log.json` y una imagen de previsualización que, según el autor, documentan el progreso del entrenamiento, pero su contenido no está disponible en la información proporcionada. Tampoco se indica el número de pasos de difusión ni la estrategia de muestreo empleada.

## Capacidades

- Generación de fotogramas de interfaz de navegador a 240x160 píxeles mediante muestreo por difusión con flujo rectificado.
- Modelado de dinámica de entorno (world model): predice la evolución visual de una pantalla de navegador a partir de estados previos.
- Generación condicionada por el estado del entorno, orientada a simulación de interacciones web para agentes.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso en el sentido de un LLM; su rol es el de simulador visual, no de planificador.
- Capacidades multilingües: no disponibles (el modelo no procesa texto de forma documentada).
- No se documenta modo thinking, visión de propósito general, audio ni otras modalidades.

## Casos de uso

- Simulación de entornos web para agentes: el modelo puede generar el siguiente estado visual de una pantalla de navegador, permitiendo entrenar agentes que aprendan a navegar sin interactuar con un navegador real y sin coste de latencia de red.
- Investigación en world models: sirve como banco de pruebas a pequeña escala (102 M de parámetros) para estudiar formulaciones de rectified flow aplicadas a dinámica de interfaces, con un coste computacional bajo.
- Generación de datos sintéticos de interfaz: produce fotogramas plausibles de pantallas de navegador que pueden usarse para aumentar datasets de visión por computador orientados a comprensión de UI.
- Prototipado de entornos de RL: al modelar la transición visual del entorno, puede integrarse como componente de simulación en bucles de aprendizaje por refuerzo para tareas de navegación web.
- Evaluación de robustez de agentes: permite generar variaciones visuales de un mismo estado para comprobar si un agente toma decisiones consistentes ante cambios de renderizado.
- Docencia y demostraciones: su tamaño reducido y su licencia MIT facilitan su uso en cursos y talleres sobre modelos generativos y modelos de mundo sin requisitos de hardware elevados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 102 M de parámetros en fp16, los pesos ocupan aproximadamente 0,2 GB; sumando activaciones y buffers de muestreo, se estima un uso inferior a 2 GB de VRAM, aunque no se dispone de mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente en la práctica; una RTX 3060, RTX 4060 o superior cubre el caso con holgura.
- Cabe en GPU de consumo: sí, en modelos como GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: al distribuirse como checkpoint PyTorch (`worldmodel.pt`), requiere cargarlo con PyTorch y el código del autor; no hay conversiones publicadas a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dreamed Browser V5 | 102 M | 240x160 | MIT | Hugging Face (repo del autor) |
| Alternativas de world model para navegador | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (world models de interfaz de navegador) en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo experimental auto-guardado durante el entrenamiento: no hay evidencia de que el entrenamiento haya concluido ni de que la calidad sea la final.
- Ausencia total de benchmarks, evaluaciones o métricas de calidad publicadas; no se puede afirmar su fidelidad visual ni su utilidad real.
- Resolución muy baja (240x160), insuficiente para la mayoría de aplicaciones de producción que requieran legibilidad de texto en pantalla.
- Sin documentación sobre el dataset de entrenamiento, lo que impide evaluar sesgos, cobertura de dominios o riesgo de memorización.
- Riesgo de alucinación visual: como modelo generativo, puede producir estados de interfaz plausibles pero incorrectos, lo que es especialmente peligroso si se usa como simulador para entrenar agentes.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- No se documentan idiomas, por lo que no se puede asumir soporte multilingüe en la interfaz generada.
- El repositorio incluye un checkpoint completo de reanudación (`checkpoints/last.pt`), lo que infla el tamaño a 1,6 GB; conviene verificar qué fichero se carga en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcccccccccccccccccccccc/dreamed-browser-v5-model
