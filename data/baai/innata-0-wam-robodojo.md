# BAAI/Innata-0-WAM-RoboDojo

## Resumen

Innata-0-WAM-RoboDojo es un modelo de acción-mundo (world action model, WAM) de tres torres desarrollado por BAAI (Beijing Academy of Artificial Intelligence) para manipulación robótica en el simulador RoboDojo-Sim. Con aproximadamente 16.180 millones de parámetros distribuidos en siete shards de safetensors, el checkpoint corresponde a los pesos promediados por media móvil exponencial (EMA) del sistema Innata-0, presentado en el informe técnico "Innata-0: A Native Embodied World System with Model-Agent Co-Design".

El modelo resuelve el problema de traducir observaciones visuales y proprioceptivas de un robot en comandos de control de bajo nivel. Concretamente, consume cinco observaciones ordenadas temporalmente procedentes de tres cámaras, cinco estados articulares de 14 dimensiones, una instrucción de tarea y un plan actual, y predice 16 acciones de 14 valores (articulaciones más pinza) a 25 Hz. Esto lo sitúa en la categoría de políticas robóticas tipo vision-language-action aumentadas con un componente de modelado del mundo.

Su relevancia radica en la combinación de un horizonte de predicción corto pero de alta frecuencia con un historial de observaciones multi-cámara, lo que permite control reactivo en tareas de manipulación. El checkpoint se publica bajo licencia Apache 2.0 y viene acompañado de código de inferencia en un repositorio separado, aunque la evaluación en bucle cerrado sobre RoboDojo no se ha completado según la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World action model de tres torres (cosmos3_omni), con VAE Wan2.2 para el componente visual |
| Parametros totales | 16.182.057.152 (16,18 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (historial fijo de 5 observaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones de tarea en lenguaje natural, idioma no especificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, pesos EMA); repo de 32,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un world action model de tres torres, etiquetado en los metadatos como `cosmos3_omni`. El modelo integra un VAE externo (Wan2.2-TI2V-5B, descargado por separado y con sus propios términos de uso) para la codificación visual. La entrada combina tres flujos de cámara con un historial de cinco pasos temporales, junto con los estados articulares de 14 dimensiones correspondientes y la instrucción de tarea más el plan actual. La salida es un bloque de 16 acciones de 14 dimensiones a 25 Hz.

El checkpoint publicado contiene los pesos promediados por EMA, lo que suele indicar un entrenamiento con actualizaciones suavizadas para estabilizar la política final. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones concretas como decodificación especulativa o atención lineal; el elemento diferencial documentado es la separación en tres torres y el contrato de entrada-salida con historial de cinco observaciones.

## Capacidades

- Predicción de acciones robóticas de manipulación: genera 16 acciones de 14 valores (articulaciones y pinza) a 25 Hz.
- Fusión multisensorial: integra tres cámaras con cinco observaciones temporales y cinco estados articulares de 14 dimensiones.
- Condicionamiento por instrucción: acepta una instrucción de tarea en lenguaje natural y un plan actual como contexto.
- Modelado del mundo: la denominación WAM y la presencia de un VAE visual sugieren un componente de predicción del entorno, aunque la model card no detalla su uso en inferencia.
- Control reactivo de alta frecuencia: la tasa de 25 Hz permite bucles de control cerrado en simulación.
- Integración con simulador: diseñado específicamente para RoboDojo-Sim y sus convenciones de acción.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Manipulación robótica en simulación: el modelo se emplea como política en RoboDojo-Sim, recibiendo observaciones de tres cámaras y estados articulares para emitir comandos a 25 Hz, lo que encaja con tareas de pick-and-place y ensamblaje simulado.
- Investigación en world models: sirve como base para estudiar la coherencia entre la predicción del entorno y la generación de acciones, gracias a su arquitectura de tres torres y al componente VAE visual.
- Evaluación comparativa de políticas VLA: al publicarse con código de inferencia y guía de evaluación, permite reproducir el contrato de entrada-salida y comparar con otras políticas sobre el mismo simulador.
- Generación de datos sintéticos de demostración: las trayectorias predichas pueden utilizarse para aumentar datasets de entrenamiento en entornos simulados antes de un despliegue real.
- Prototipado de pipelines de control: el script de smoke test sintético permite validar la integración de hardware y software (CUDA 13, Python 3.13, uv) antes de escalar a experimentos completos.
- Estudio de condicionamiento por lenguaje y plan: la entrada de instrucción más plan actual facilita investigar cómo el lenguaje de alto nivel modula las acciones de bajo nivel en tareas de manipulación.
- Base para ajuste fino en dominios concretos: al ser un checkpoint EMA con licencia Apache 2.0, puede adaptarse a otras tareas de manipulación dentro del mismo marco de simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que una petición de inferencia representativa produjo acciones nativas y normalizadas que coincidieron elemento a elemento con la implementación original en la misma máquina, y que la evaluación completa en bucle cerrado sobre RoboDojo no se ha completado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 16,18 B de parámetros en precisión completa (fp32) se requerirían aproximadamente 65 GB, y en bf16 unos 32 GB, sin contar el VAE Wan2.2 adicional.
- GPU recomendadas: la model card exige una GPU NVIDIA compatible con CUDA 13; por tamaño, se necesitan aceleradores de clase A100 80 GB o H100 para precisión completa, y A100 40 GB o L40S en bf16.
- GPU de consumo: no cabe con holgura en GPUs de consumo de 24 GB en bf16 sin cuantización, y no se documentan formatos GGUF ni cuantizaciones oficiales.
- Opciones de despliegue: el repositorio de inferencia oficial usa Python 3.13, `uv` y el grupo de dependencias `cu130`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la salida está fijada a 25 Hz, pero no se especifica el tiempo de cómputo por paso.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (world action models para manipulación robótica) con parámetros, contexto o rendimiento verificables.

## Limitaciones y advertencias

- Evaluación incompleta: la model card reconoce que la evaluación completa en bucle cerrado sobre RoboDojo no se ha completado, por lo que el rendimiento real en tareas no está validado.
- Dependencia del simulador: la política está diseñada para RoboDojo-Sim y sus convenciones de acción; su transferencia a robots físicos no está documentada.
- Sensibilidad al preprocesado: los resultados dependen de la configuración de preprocesado, muestreo, hardware y distribución de tareas, según el propio autor.
- Dependencia externa: requiere descargar el VAE Wan2.2 por separado, con términos de licencia propios que pueden diferir de Apache 2.0.
- Idiomas no especificados: se desconoce qué lenguas admiten las instrucciones de tarea.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de acción, el riesgo se traduce en acciones incorrectas o inseguras más que en texto inventado.
- Licencia del código: el repositorio de inferencia tiene sus propios términos de licencia y atribución, distintos de los pesos.
- Uso comercial: los pesos son Apache 2.0, pero los términos del dataset, evaluador, tokenizador y VAE pueden aplicar por separado y deben revisarse antes de un despliegue productivo.

## Enlaces

- Hugging Face: https://huggingface.co/BAAI/Innata-0-WAM-RoboDojo
- Página del proyecto: https://baai-eai.github.io/innata-0/
- Informe técnico (arXiv): https://arxiv.org/abs/2611.30254
- Código de inferencia: https://github.com/baai-eai/innata-framework-inference
- Guía de smoke test: https://github.com/baai-eai/innata-framework-inference/blob/main/docs/release-smoke.md
- Guía de evaluación: https://github.com/baai-eai/innata-framework-inference/blob/main/docs/release-evaluation.md
- Guía WorldArena: https://github.com/baai-eai/innata-framework-inference/blob/main/docs/acwm-worldarena.md
- VAE Wan2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
