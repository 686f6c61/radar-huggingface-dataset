# Dexverse-CSI/test_DexVerse_single_Joint_smolvla_full_30k

## Resumen
`test_DexVerse_single_Joint_smolvla_full_30k` es un checkpoint de política robótica entrenado por Dexverse-CSI sobre la arquitectura SmolVLA, orientado a manipulación diestra (*dexterous manipulation*) y control *cross-embodiment*. El modelo se publica como prueba de convergencia: su único propósito declarado es medir en cuántas iteraciones converge el entrenamiento, no servir de resultado principal de comparación. Para ello se entrenó con 30.000 iteraciones, frente a las 20.000 que fija la convención de la tabla principal del proyecto.

La política cubre las 60 celdas de un solo brazo del benchmark DexVerse (10 tareas x 6 manos derechas) y se entrenó desde cero con los mismos hiperparámetros que la política de referencia, salvo el número de iteraciones y el decaimiento de *learning rate* asociado. Con 450.067.785 parámetros y un repositorio de 0,9 GB en formato safetensors, es un modelo ligero pensable para despliegue en hardware de investigación, aunque su naturaleza de test lo desaconseja para uso en producción.

Su relevancia es acotada pero útil para la comunidad: documenta de forma explícita la curva de convergencia (73,4% a 20k iteraciones frente a 74,9% a 30k) y permite a otros grupos calibrar presupuestos de entrenamiento en SmolVLA para manipulación diestra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (política visión-lenguaje-acción, *vision-language-action*); detalles internos no disponibles |
| Parametros totales | 450.067.785 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento
El modelo se basa en SmolVLA, un modelo de política *vision-language-action* que, en la práctica, consume observaciones visuales y estado del robot y emite acciones de control. Los metadatos del Hub confirman 450.067.785 parámetros y un pipeline de `robotics`, pero la model card no detalla la composición interna (codificador visual, backbone de lenguaje, cabeza de acciones), el número de capas ni la resolución de imagen de entrada.

El entrenamiento se realizó desde cero, con semilla 42, sobre las 60 celdas de un solo brazo de DexVerse (10 tareas x 6 manos derechas), a 50 episodios por celda en una única ronda de evaluación. La única diferencia respecto de la política de la tabla principal es el número de iteraciones (30.000 frente a 20.000) y el decaimiento de *learning rate* correspondiente. No se menciona el volumen de tokens, la composición del dataset ni el uso de RLHF o DPO, que en general no aplican a este tipo de políticas.

## Capacidades
- Control robótico de manipulación diestra en tareas de un solo brazo, con seis configuraciones de mano derecha distintas.
- Generalización *cross-embodiment* declarada por las etiquetas del repositorio, es decir, transferencia entre morfologías de mano.
- Política condicionada por instrucción y observación visual, en el marco SmolVLA.
- Compatible con el ecosistema LeRobot para carga del checkpoint e integración en pipelines de evaluación.
- No se documentan capacidades de tool calling, razonamiento multi-paso, generación de código ni procesamiento de audio.
- No se documenta un modo de razonamiento explícito ni etiquetas think.

## Casos de uso
- Calibración del presupuesto de entrenamiento en SmolVLA: el modelo sirve como referencia empírica para decidir si merece la pena extender el entrenamiento de 20.000 a 30.000 iteraciones, dado el incremento medido de 1,5 puntos porcentuales en tasa de éxito.
- Reproducción de experimentos de manipulación diestra: un laboratorio puede reutilizar el checkpoint y la configuración (`settings.json`, `CONVENTION.md`) para validar su propio *pipeline* de evaluación en las 60 celdas de DexVerse.
- Estudio de convergencia y sobreajuste: al existir la pareja de checkpoints a 20k y 30k, se pueden comparar curvas y analizar ganancias marginales en un escenario controlado con una sola semilla.
- Evaluación de transferencia *cross-embodiment* en manos: el entrenamiento conjunto sobre seis manos derechas permite estudiar cómo responde la política a cambios de morfología del efector final.
- Punto de partida para *fine-tuning* de políticas en tareas específicas de un brazo, aprovechando que el repositorio ocupa solo 0,9 GB y los pesos son safetensors directamente cargables en LeRobot.
- Benchmark interno de infraestructura robótica: útil para medir tiempos de carga, latencia de inferencia y estabilidad del entorno de simulación antes de afrontar entrenamientos completos.

## Benchmarks y rendimiento

| Iteraciones | Tasa de exito | Aciertos / total |
|---|---|---|
| 20.000 (tabla principal, política de referencia) | 73,4% | 2202 / 3000 |
| 30.000 (este test) | 74,9% | 2247 / 3000 |

Las cifras corresponden a 50 episodios por celda, una única ronda de evaluación y una sola semilla de entrenamiento (42). No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje en la información disponible, lo cual es esperable en una política robótica.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentación. Con 450 millones de parámetros, una estimación razonable en fp16 ronda los 0,9-1,0 GB solo de pesos, más el estado de observaciones y el búfer de acciones; no obstante, es una aproximación de ingeniería, no un dato del autor.
- GPU recomendadas: no disponibles. El tamaño deja margen holgado para GPU de consumo tipo RTX 3090 o RTX 4090, así como para A100/H100 si se va a entrenar o a evaluar en paralelo.
- Cabe en GPU de consumo: sí, por tamaño de pesos; el cuello de botella probable es la carga del simulador o del entorno de evaluación, no la política.
- Opciones de despliegue: LeRobot como vía principal de carga del checkpoint `pretrained_model`. No se documentan soporte para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. No se han publicado mediciones de frecuencia de control ni de épocas por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| test_DexVerse_single_Joint_smolvla_full_30k (este) | 450.067.785 | no disponible | 74,9% de éxito en 60 celdas DexVerse (30k iteraciones) | no disponible | Hub, 0 descargas, 0 likes |
| DexVerse_single_Joint_smolvla_full | no disponible | no disponible | 73,4% (20k iteraciones) | no disponible | Hub, política de tabla principal |
| Otros modelos SmolVLA de manipulación | no disponible | no disponible | no disponible | no disponible | no disponible en la información facilitada |

La comparación directa más informativa es con la política de la tabla principal del mismo proyecto, con la que comparte arquitectura y datos y solo difiere en iteraciones y decaimiento de *learning rate*. No se dispone de datos de terceros para una comparativa externa fiable.

## Limitaciones y advertencias
- El autor etiqueta explícitamente el modelo como "TEST ONLY: convergence check, not a main-table result": no debe usarse como resultado principal ni como versión recomendada para producción.
- La evaluación se hizo con una sola semilla de entrenamiento (42) y una sola ronda: no hay error estadístico reportado, de modo que la diferencia de 1,5 puntos porcentuales no permite afirmar significancia estadística.
- La licencia no está publicada, por lo que el uso comercial queda jurídicamente indeterminado; ante la ausencia de términos explícitos, conviene tratar el uso comercial como no autorizado hasta aclararlo con el autor.
- El modelo está restringido a las tareas y morfologías de las 60 celdas DexVerse de un solo brazo; fuera de ese dominio no hay garantías de comportamiento.
- No hay información sobre sesgos, alucinación de instrucciones o robustez ante distribución visual fuera de la del entrenamiento.
- No se documentan idiomas soportados ni capacidades de lenguaje nativas más allá del condicionamiento por instrucción propio de SmolVLA.
- Al ser un test de convergencia sin cuantizaciones publicadas, no hay formatos optimizados (GGUF, AWQ, etc.) para despliegue reducido.

## Enlaces
- [Hugging Face: Dexverse-CSI/test_DexVerse_single_Joint_smolvla_full_30k](https://huggingface.co/Dexverse-CSI/test_DexVerse_single_Joint_smolvla_full_30k)
- [Política de referencia (tabla principal): DexVerse_single_Joint_smolvla_full](https://huggingface.co/Dexverse-CSI/DexVerse_single_Joint_smolvla_full)
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios de código o demos.
