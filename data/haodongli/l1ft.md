# haodongli/L1FT

## Resumen
L1FT (L₁ Fine-Tuning) es una técnica de ajuste fino y un conjunto de checkpoints para modelos de accion-mundo (World Action Models, WAM) orientados a aprendizaje de politicas roboticas. Lo desarrolla un equipo de investigacion (Haodong Li, Shaoteng Liu, Wei Huang, Tianyu Wang y colaboradores, con codigo asociado en el repositorio `adobe-research/ASimpleWAM`). El problema que aborda es el coste de inferencia de los modelos generativos basados en difusion para prediccion de acciones: en lugar de ejecutar multiples pasos de denoising, L1FT permite predecir la accion en un unico paso ("You Only Denoise Once").

El repositorio contiene variantes entrenadas para dos suites de benchmark de robotica manipulativa, LIBERO y RoboTwin 2.0, y en cada una tres configuraciones: FastWAM, FasterWAM e ImageWAM. Cada variante incluye un checkpoint `model.pt` y un `fixed_noise.pt`. El tamano total del repositorio es de 176,5 GB. La licencia es Apache 2.0, lo que permite uso comercial con atribucion.

Por su naturaleza es un artefacto de investigacion con pipeline `robotics`: no es un modelo de lenguaje generalista, sino una policy para control robotico que consume observaciones visuales (y presumiblemente estado del robot) y produce acciones. Sus idiomas y capacidades de texto no constan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de accion-mundo (World Action Model) basado en difusion con ajuste fino L1 para denoising en un paso; arquitectura detallada no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de lenguaje con ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (checkpoints en `model.pt` de PyTorch) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`), mas fichero auxiliar `fixed_noise.pt` por variante |

Variantes publicadas: FastWAM, FasterWAM e ImageWAM, cada una con checkpoints para LIBERO y para RoboTwin 2.0.

## Arquitectura y entrenamiento
Se trata de un modelo de accion-mundo (WAM) generativo: la prediccion de acciones se formula como un proceso de difusion (denoising) condicionado por observaciones. La innovacion principal de L1FT es sustituir el objetivo de entrenamiento habitual por un ajuste fino con perdida L1 que colapsa el proceso en un unico paso de denoising, reduciendo el coste computacional de inferencia de N pasos a 1 sin cambiar la arquitectura base del WAM. El fichero `fixed_noise.pt` sugiere que la generacion en un paso se apoya en un ruido inicial fijo en lugar de muestreo aleatorio por inferencia.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de los datasets (mas alla de LIBERO y RoboTwin 2.0 como suites de evaluacion/entrenamiento), ni si hubo etapas de RLHF o DPO, algo esperable dado que no es un modelo de lenguaje. Las variantes FastWAM, FasterWAM e ImageWAM parecen corresponder a distintos compromisos entre velocidad de inferencia y uso de representaciones de imagen, pero su definicion precisa no esta documentada en el material consultado.

## Capacidades
- Prediccion de acciones roboticas en un solo paso de denoising ("one-step action prediction") a partir de observaciones.
- Aprendizaje de politicas robotico (robot policy learning) sobre tareas de manipulacion.
- Evaluacion en las suites LIBERO y RoboTwin 2.0, que cubren tareas manipulativas simuladas.
- Inferencia eficiente: el ajuste L1 reduce drasticamente el numero de evaluaciones de red por accion respecto a un WAM de difusion estandar.
- Modo condicionado por imagen en la variante ImageWAM.
- No se documentan capacidades de generacion de texto, tool calling, agentes, dialogo multilingue, razonamiento simbolico, vision general ni audio.

## Casos de uso
- Control de manipulacion en simulacion (LIBERO): usar los checkpoints `LIBERO/FastWAM` o `FasterWAM` como policy entrenada para ejecutar tareas de manipulacion en el entorno LIBERO, aprovechando la prediccion en un paso para cerrar el bucle de control a mayor frecuencia.
- Control de manipulacion bimanual/cooperativo en RoboTwin 2.0: emplear `RoboTwin2.0/FastWAM` o `ImageWAM` como policy base para tareas del benchmark RoboTwin 2.0 y comparar el compromiso velocidad/precision entre variantes.
- Despliegue embebido con presupuesto de computo ajustado: la prediccion en un unico paso reduce la latencia en comparacion con WAM de difusion con 10-100 pasos, lo que la hace candidata para brazos roboticos con hardware limitado (pendiente de medir latencia real, no publicada).
- Investigacion en aprendizaje por imitacion: servir como linea base reproducible (licencia Apache 2.0) frente a la cual medir metodos de destilacion de difusion o aceleracion de policies generativas.
- Ajuste fino sobre nuevos dominios: reentrenar o fine-tuning de `model.pt` sobre datasets propios de robot manteniendo el esquema L1 para conservar la inferencia en un paso.
- Evaluacion comparativa de tecnicas de acceleration: comparar FastWAM, FasterWAM e ImageWAM bajo la misma tarea para cuantificar la perdida de exito al reducir el coste de inferencia.
- Integracion en pipelines de robotica con ROS/ROS 2 (no documentada explicitamente): exportar el checkpoint como modulo de inferencia PyTorch y llamarlo desde el nodo de control; requiere trabajo de integracion propio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo enlaza al paper arXiv:2612.27170 y a una pagina de proyecto con un video de demostracion, sin tablas de tasas de exito (success rate) en LIBERO ni RoboTwin 2.0.

## Requisitos de hardware
- VRAM estimada: no disponible. El repositorio pesa 176,5 GB en total, repartidos en 6 checkpoints `model.pt` (dos suites x tres variantes) mas sus `fixed_noise.pt`; cada checkpoint individual podria rondar decenas de GB, pero el tamano exacto por variante no consta.
- GPU recomendadas: no disponibles. Dado el tipo de modelo (WAM basado en difusion para robotica) es probable que el entrenamiento requiera GPUs con 40-80 GB (A100/H100), pero no hay dato confirmado.
- GPU de consumo: no se puede confirmar que quepa en RTX 4090 (24 GB) sin cuantizacion o sin conocer el tamano real del checkpoint.
- Opciones de despliegue: los pesos estan en PyTorch (`model.pt`), por lo que el despliegue seria con PyTorch/TorchScript/ONNX tras conversion; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM y aqui no aplican).
- Latencia y throughput: no disponibles. La propuesta L1FT reduce el denoising a 1 paso, lo que en principio disminuye la latencia frente a WAM multi-paso, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L1FT (este) | WAM de difusion con fine-tuning L1, one-step | no disponible | no disponible | Apache 2.0 | Hugging Face + repo ASimpleWAM |
| WAM de difusion multi-paso estandar (base de la tecnica) | WAM de difusion | no disponible | no disponible | no disponible | no disponible |
| Policies de manipulacion para LIBERO/RoboTwin (p. ej. basadas en imitation learning) | Policy neuronal | no disponible | no disponible | no disponible | parcialmente publicas |

No se dispone de datos verificados de parametros ni rendimiento de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias
- Al ser un artefacto de investigacion, el pipeline no esta documentado en detalle (no hay scripts de inferencia en la model card), lo que anade coste de integracion.
- Las tareas cubiertas se limitan a las suites LIBERO y RoboTwin 2.0; la transferencia a robots reales o dominios fuera de estos benchmarks no esta demostrada.
- El colapso a un solo paso de difusion puede degradar la diversidad y la calidad de las acciones frente a un WAM multi-paso; el compromiso exacto no esta publicado en la informacion disponible.
- Los ficheros `fixed_noise.pt` implican un ruido inicial fijo por variante; cambios en la distribucion del init podrian afectar el comportamiento.
- No se documentan sesgos ni idiomas (no aplica como modelo de lenguaje, pero si existe sesgo dependiente de los datos de robotica de entrenamiento, tipicamente simulados, con brecha sim-to-real).
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene revisar los terminos de datasets y simuladores subyacentes (LIBERO, RoboTwin 2.0) antes de produccion.
- Riesgo de alucinacion no aplica a texto, pero si existe riesgo de acciones alucinadas/inseguras sin evaluacion en entorno real.

## Enlaces
- Hugging Face: https://huggingface.co/haodongli/L1FT
- Paper (arXiv): https://arxiv.org/abs/2612.27170
- Pagina de proyecto: https://haodong2000.github.io/L1FT/
- Video demo: https://haodong2000.github.io/media/L1FT.mp4
- Repositorio GitHub: https://github.com/adobe-research/ASimpleWAM
