# BAAI/Innata-0-WAM-RoboCasa365

## Resumen

Innata-0-WAM-RoboCasa365 es un checkpoint de un modelo de mundo-acción (world action model, WAM) orientado a manipulación robótica guiada por instrucciones, desarrollado por el equipo Innata de BAAI (Beijing Academy of Artificial Intelligence). El modelo resuelve el problema de traducir una observación multimodal (tres cámaras y un estado de robot de 16 dimensiones) más una instrucción de tarea en lenguaje natural en una secuencia de acciones motrices ejecutables, concretamente 16 acciones de 12 valores cada una a 20 Hz en el formato del controlador de RoboCasa365.

La arquitectura es un modelo de tres torres (three-tower) con aproximadamente 16.180 millones de parámetros, distribuidos en siete shards de safetensors y con un tamaño de repositorio de 32,4 GB. Utiliza la etiqueta de arquitectura `cosmos3_omni` y depende de un VAE de Wan2.2 (descargado por separado) para la parte generativa visual del world model. El checkpoint publicado contiene pesos promediados por media móvil exponencial (EMA).

Su relevancia actual radica en que combina modelado de mundo (predicción de la evolución visual del entorno) con generación de acciones, un enfoque que busca mejorar la generalización de políticas robóticas frente a los enfoques puramente reactivos. Es un checkpoint de investigación, no un producto listo para producción, y su evaluación en bucle cerrado sobre RoboCasa365 todavía no se ha completado según la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Three-tower world action model (WAM), etiqueta `cosmos3_omni`, con VAE externo de Wan2.2 |
| Parametros totales | 16.182.057.152 (aprox. 16,18B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: 3 cámaras + estado de robot de 16 dims + instrucción de tarea; salida: 16 acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos del checkpoint) |
| Formato de pesos | safetensors (7 shards), repo de 32,4 GB |

## Arquitectura y entrenamiento

El modelo se describe como un "three-tower world action model" para manipulación robótica. La información disponible no detalla la composición interna de cada torre ni el número de capas o dimensiones ocultas. La etiqueta de arquitectura `cosmos3_omni` sugiere una base derivada de la familia Cosmos de modelos de mundo, y el pipeline requiere explícitamente el VAE de Wan2.2-TI2V-5B (`Wan2.2_VAE.pth`), lo que indica que una de las torres opera sobre representaciones latentes visuales generadas por dicho VAE. El checkpoint contiene pesos EMA, práctica habitual para estabilizar la inferencia en modelos entrenados con objetivos generativos.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El nombre del checkpoint indica que está especializado en el entorno RoboCasa365, por lo que el entrenamiento se habría realizado sobre datos de esa distribución de tareas. La model card remite al informe técnico arXiv:2611.30254 para los detalles completos de entrenamiento y a la guía de evaluación del repositorio de inferencia para los ajustes de muestreo dependientes de la tarea.

## Capacidades

- Generación de acciones robóticas: predice 16 acciones de 12 valores en el formato de entrada del controlador de RoboCasa, a una frecuencia de 20 Hz.
- Seguimiento de instrucciones: acepta una instrucción de tarea completa en lenguaje natural junto con la observación.
- Fusión multimodal de observaciones: integra tres cámaras simultáneas y un vector de estado del robot de 16 dimensiones.
- Modelado de mundo: la componente WAM predice la evolución del entorno, lo que permite razonar sobre consecuencias de las acciones.
- Manipulación robótica en simulación: diseñado y validado (parcialmente) para el benchmark RoboCasa365.
- Inferencia determinista verificada: una petición representativa reprodujo las acciones nativas y normalizadas de la implementación original elemento a elemento en la misma máquina.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Investigación en políticas de manipulación: usar el checkpoint como línea base para comparar nuevas políticas en RoboCasa365, aprovechando que reproduce las acciones de la implementación original de forma verificable.
- Evaluación de world models en robótica: emplear la torre de predicción visual junto con el VAE de Wan2.2 para estudiar cómo la modelización del entorno afecta a la calidad de las acciones generadas.
- Generación de datos sintéticos de trayectorias: ejecutar el modelo en el simulador para producir secuencias de acciones etiquetadas que alimenten otros entrenamientos.
- Estudio de seguimiento de instrucciones en entornos domésticos simulados: analizar la fidelidad con la que el modelo traduce instrucciones de tarea a secuencias motrices concretas.
- Reproducción de resultados académicos: el repositorio de inferencia incluye una guía de evaluación y un smoke test sintético que permiten replicar el contrato de entrada/salida del artículo.
- Integración en pipelines de investigación con GPU NVIDIA: el stack (Python 3.13, uv, CUDA 13) está pensado para despliegue en servidores con GPU compatibles, no para robótica real en producción.
- Benchmarking de infraestructura de inferencia: medir latencia y throughput de un modelo de 16B con dependencia de VAE externo en distintas GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la evaluación completa en bucle cerrado sobre RoboCasa365 de esta ruta de release no se ha completado, y que la comparación del artículo utiliza un checkpoint y ajustes de muestreo distintos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 16,18B parámetros en safetensors (32,4 GB en FP16/BF16), la inferencia en precisión nativa requiere del orden de 32 GB solo para pesos, más el VAE de Wan2.2 y los buffers de activación; se recomienda al menos una GPU de 48-80 GB.
- GPU recomendadas: la model card exige una GPU NVIDIA compatible con CUDA 13; por tamaño, encajan A100 80 GB, H100 y GPUs profesionales de gama alta con suficiente memoria.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en precisión nativa; no se documentan cuantizaciones que lo permitan.
- Despliegue: el camino oficial es el repositorio `innata-framework-inference` con Python 3.13, `uv` y el grupo de dependencias `cu130`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La salida se especifica a 20 Hz (16 acciones por paso), pero no se publican cifras de tiempo de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Innata-0-WAM-RoboCasa365 | 16,18B | no disponible | Manipulación robótica en RoboCasa365 | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (world action models para RoboCasa365) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Checkpoint de investigación: la model card lo describe explícitamente como tal; no está pensado para despliegue en robots reales sin validación adicional.
- Evaluación incompleta: la evaluación en bucle cerrado sobre RoboCasa365 de esta ruta de release no se ha completado.
- Dependencia de la tarea y el simulador: los resultados dependen del preprocesamiento, los ajustes de muestreo, el hardware y la distribución de tareas; las políticas deben evaluarse contra su simulador y convenciones de acción correspondientes.
- Dependencia externa: requiere el VAE de Wan2.2, que se descarga por separado y tiene sus propios términos de licencia.
- Licencias adicionales: el código de inferencia, el dataset, el evaluador, el tokenizador y el VAE pueden tener términos distintos de la licencia Apache 2.0 de los pesos.
- Idiomas: no se documenta soporte multilingüe; la instrucción de tarea se procesa en el idioma para el que fue entrenado, sin datos disponibles.
- Sesgos y alucinación: no se documentan sesgos conocidos ni tasas de alucinación; en un modelo de acciones, el riesgo equivalente es la generación de trayectorias inválidas o no seguras fuera de la distribución de entrenamiento.
- Sin datos de cuantización: no se ofrecen versiones GGUF ni cuantizadas, lo que limita su uso en hardware modesto.

## Enlaces

- Hugging Face: https://huggingface.co/BAAI/Innata-0-WAM-RoboCasa365
- Página del proyecto: https://baai-eai.github.io/innata-0/
- Informe técnico (arXiv): https://arxiv.org/abs/2611.30254
- Código de inferencia: https://github.com/baai-eai/innata-framework-inference
- Guía de smoke test: https://github.com/baai-eai/innata-framework-inference/blob/main/docs/release-smoke.md
- Guía de evaluación: https://github.com/baai-eai/innata-framework-inference/blob/main/docs/release-evaluation.md
- Guía de WorldArena: https://github.com/baai-eai/innata-framework-inference/blob/main/docs/acwm-worldarena.md
- Licencia: https://huggingface.co/BAAI/Innata-0-WAM-RoboCasa365/blob/main/LICENSE
- VAE de Wan2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
