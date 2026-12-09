# alildb/DahoLDBModel

## Resumen

DahoLDBModel es un prototipo de investigacion publicado por el usuario alildb en Hugging Face. Se presenta como una arquitectura "student" multimodal que combina un adaptador de lenguaje sobre Qwen2.5, un adaptador UNet sobre SD-Turbo, un modulo de dinamica latente aprendido con integracion RK2, estimacion de estado mediante filtro de Kalman y cabezas personalizadas de prediccion e incertidumbre. El objetivo declarado es la destilacion de conocimiento desde modelos maestros (Qwen2.5-7B-Instruct como profesor de lenguaje y SD-Turbo como base de difusion) hacia un modelo alumno mas pequeno, con un componente de world model que predice transiciones de estado latente.

El modelo se distribuye como adaptadores y pesos personalizados (repo de 0,3 GB, formato safetensors, libreria peft), no como pesos completos. El entrenamiento registrado es de solo 100 actualizaciones de optimizador de un total previsto de 10000, y la mejor validacion proxy reportada es `inf`, lo que indica que el prototipo no ha completado su ciclo de entrenamiento. Las metricas de validacion publicadas (perplejidad proxy de 642,9, AUROC de incertidumbre de 0,488) son coherentes con un modelo en fase muy temprana y no utilizable en produccion.

La relevancia de esta ficha es fundamentalmente documental: sirve como ejemplo de publicacion experimental con metadatos incompletos y como advertencia sobre la diferencia entre un repositorio etiquetado como `text-to-image` y un sistema multimodal compuesto que aun no ha sido validado. No debe confundirse con un modelo listo para uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Compuesta: adaptador de lenguaje sobre Qwen2.5, adaptador UNet sobre SD-Turbo, modulo de dinamica latente RK2, filtro de Kalman, cabezas de prediccion e incertidumbre |
| Parametros totales | No disponible (el repo distribuye adaptadores, no pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `other` (no sustituye las licencias upstream de Qwen2.5, SD-Turbo ni flickr30k) |
| Formato de pesos | safetensors (adaptadores PEFT) |

## Arquitectura y entrenamiento

La arquitectura es un ensamblaje experimental de varios componentes: un adaptador de lenguaje sobre Qwen2.5 (el campo `base_model` de Hugging Face apunta a `Qwen/Qwen2.5-1.5B-Instruct`, mientras que la model card indica `Qwen/Qwen2.5-3B-Instruct` como backbone alumno, lo que constituye una discrepancia no resuelta), un adaptador UNet sobre `stabilityai/sd-turbo`, un modulo de dinamica latente aprendido con integracion Runge-Kutta de segundo orden (RK2), un estimador de estado tipo filtro de Kalman y cabezas personalizadas de prediccion y de incertidumbre. El profesor de lenguaje es `Qwen/Qwen2.5-7B-Instruct` y el dataset de entrenamiento es `nlphuji/flickr30k`.

El entrenamiento registrado es de 100 actualizaciones de optimizador sobre 10000 previstas, es decir, aproximadamente el 1 % del ciclo planificado. No se documentan numero de tokens, composicion del dataset mas alla de flickr30k, ni si hubo RLHF o DPO. La model card indica que la dinamica del world model se entrena sobre una transicion sintetica y que la cabeza de incertidumbre se entrena contra un objetivo proxy, por lo que no debe interpretarse como un simulador fisico validado ni como incertidumbre epistemica calibrada.

## Capacidades

- Generacion de texto condicionada por el adaptador de lenguaje sobre Qwen2.5, en fase experimental.
- Generacion de imagen texto-a-imagen mediante el adaptador UNet sobre SD-Turbo (pipeline declarado `text-to-image`).
- Prediccion de transiciones de estado latente mediante el modulo de dinamica RK2 (world model sintetico).
- Estimacion de estado con filtro de Kalman.
- Cabeza de incertidumbre (sin calibracion establecida; AUROC reportado de 0,488, practicamente aleatorio).
- Destilacion de conocimiento desde profesores Qwen2.5-7B-Instruct y SD-Turbo.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre destilacion multimodal: el repositorio permite estudiar el acoplamiento entre un adaptador de lenguaje y un adaptador UNet bajo un esquema de profesores separados, util para disenar experimentos propios de destilacion.
- Estudio de world models con estado latente: el modulo RK2 y el filtro de Kalman sirven como referencia para comparar tecnicas de estimacion de estado en entornos sinteticos, siempre que se reentrene el sistema.
- Analisis de calibracion de incertidumbre: la cabeza de incertidumbre y sus metricas publicadas permiten reproducir el protocolo de evaluacion (AUROC, MAE, RMSE) sobre objetivos proxy.
- Prototipado de pipelines texto-a-imagen con SD-Turbo: el adaptador UNet puede servir como punto de partida para experimentos de ajuste fino sobre SD-Turbo en tareas de alineacion imagen-texto con flickr30k.
- Docencia y divulgacion: el repositorio ilustra de forma compacta (0,3 GB) como se estructura un sistema multimodal compuesto con PEFT, util en cursos de IA.
- Auditoria de publicaciones de modelos: sirve como caso de estudio sobre metadatos incompletos, discrepancias entre `base_model` y model card, y riesgos de interpretar mal la licencia `other`.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes autonomos ni ninguna aplicacion con requisitos de calidad, ya que el modelo no ha completado su entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas son de validacion interna del prototipo:

| Metrica | Valor |
|---|---|
| language_ce | 6,466 |
| teacher_kl | 3,449 |
| diffusion_teacher_mse | 0,0140 |
| diffusion_true_noise_mse | 0,2198 |
| world_state_mae | 0,8897 |
| world_state_rmse | 1,0679 |
| language_perplexity_proxy | 642,93 |
| uncertainty_error_auroc | 0,4883 |
| validation_examples | 64 |
| Best validation proxy | inf |

Estos valores corresponden a 64 ejemplos de validacion y a 100 pasos de entrenamiento; no son comparables con benchmarks publicos de modelos consolidados.

## Requisitos de hardware

- VRAM estimada: no disponible para el sistema completo, ya que depende de cargar Qwen2.5 (1.5B o 3B segun la fuente), SD-Turbo y los modulos adicionales. Como referencia, Qwen2.5-1.5B-Instruct en fp16 requiere aproximadamente 3 GB y Qwen2.5-3B-Instruct unos 6 GB; SD-Turbo en fp16 anade alrededor de 2-3 GB. El total del ensamblaje supera con facilidad los 8-10 GB en fp16.
- GPU recomendadas: no documentadas por el autor. Por el tamano de los componentes, una RTX 3090 o RTX 4090 (24 GB) seria suficiente para cargar el conjunto en fp16; A100 o H100 solo serian necesarias para entrenamiento o lotes grandes.
- Cabe en GPU de consumo: probablemente si en GPUs de 12-24 GB, aunque no hay confirmacion del autor ni instrucciones de carga del ensamblaje completo.
- Opciones de despliegue: al ser adaptadores PEFT, requiere cargar los modelos base desde sus repositorios originales. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el pipeline `text-to-image` de Hugging Face podria no resolver el ensamblaje completo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos directamente comparables, ya que DahoLDBModel es un ensamblaje experimental sin equivalente publicado. Como referencia de los componentes base:

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| DahoLDBModel | No disponible (adaptadores) | No disponible | other | Prototipo, 100/10000 pasos |
| Qwen2.5-1.5B-Instruct | 1,5B | 32k (segun model card upstream) | Apache 2.0 | Modelo consolidado |
| Qwen2.5-3B-Instruct | 3B | 32k (segun model card upstream) | Qwen Research License | Modelo consolidado |
| SD-Turbo | Aprox. 0,9B (UNet) | No aplica | Stability AI Community License | Modelo consolidado |

No se dispone de comparativas de rendimiento entre DahoLDBModel y alternativas, porque el prototipo no ha publicado benchmarks estandar.

## Limitaciones y advertencias

- Entrenamiento incompleto: solo 100 de 10000 actualizaciones de optimizador y mejor validacion proxy `inf`.
- Metricas pobres: perplejidad proxy de 642,9 y AUROC de incertidumbre de 0,488 (equivalente a azar).
- Discrepancia de metadatos: el campo `base_model` apunta a Qwen2.5-1.5B-Instruct mientras la model card indica Qwen2.5-3B-Instruct como backbone alumno.
- World model no validado: la dinamica se entrena sobre transiciones sinteticas y no debe interpretarse como simulador fisico.
- Incertidumbre no calibrada: la cabeza se entrena contra un objetivo proxy; no es incertidumbre epistemica establecida.
- Licencia `other` que no sustituye las licencias upstream: Qwen2.5 (Apache 2.0 o Qwen Research License segun variante), SD-Turbo (Stability AI Community License, con restricciones comerciales) y flickr30k (consultar terminos y atribucion).
- Uso comercial: condicionado por las licencias upstream; SD-Turbo impone restricciones especificas que deben revisarse antes de cualquier despliegue comercial.
- Riesgo de alucinacion: alto, dado el estado del entrenamiento y la falta de evaluacion.
- Idiomas: no documentados; no se puede asumir soporte multilingue.
- Contexto: no documentado; no se puede asumir la ventana de 32k de Qwen2.5.
- No apto para produccion: el autor lo describe explicitamente como prototipo de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/alildb/DahoLDBModel
- Modelo base declarado en Hugging Face: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base segun model card: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Profesor de lenguaje: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Backbone de difusion: https://huggingface.co/stabilityai/sd-turbo
- Dataset: https://huggingface.co/datasets/nlphuji/flickr30k
