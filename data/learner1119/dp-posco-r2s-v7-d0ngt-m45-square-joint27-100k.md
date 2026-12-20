# learner1119/dp-posco-r2s-v7-d0ngt-m45-square-joint27-100k

## Resumen

`learner1119/dp-posco-r2s-v7-d0ngt-m45-square-joint27-100k` es un modelo de Diffusion Policy entrenado con LeRobot 0.4.4 para una unica tarea de manipulacion robotica: colocar un saggar cuadrado (400 g) sobre la bandeja derecha usando el brazo y la mano derechos. No es un modelo de lenguaje, sino una politica visuomotora que mapea observaciones (camara de cabeza y camara de muneca derecha) y estado articular a objetivos articulares absolutos de 27 grados de libertad (7 del brazo + 20 de la mano).

El modelo se entrena sobre el conjunto de datos `posco_r2s_v7_d0ngt_m45_square_joint27`, construido con el simulador MuJoCo (modelo real2sim con la pantalla derecha como muro de colision) y 45 layouts reales que se mantuvieron en los siete conjuntos de la escalera de datos POSCO v7. El checkpoint publicado corresponde a 100.000 pasos de entrenamiento en una NVIDIA B200.

Su relevancia es acotada: es un artefacto de investigacion muy especifico, sin model card de licencia ni idiomas, orientado a reproducir una politica de imitacion en un entorno concreto de simulacion. Resulta util como referencia para quien trabaje en Diffusion Policy con LeRobot, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de prediccion 32) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch, checkpoint-<step>/model.pt con pesos y estadisticas) |

## Arquitectura y entrenamiento

El modelo sigue la formulacion de Diffusion Policy, que aprende una distribucion de acciones condicionada a observaciones mediante un proceso de difusion denoising. Segun la model card, la configuracion es: 2 observaciones, horizonte 32, estado y accion escalados a [-1, 1], optimizador AdamW con tasa de aprendizaje 1e-4 y schedule coseno, batch de 32 e imagenes de 192 x 336 pixeles. La accion es un vector `joint27` (7 articulaciones del brazo derecho + 20 de la mano derecha) en objetivos articulares absolutos.

El entrenamiento se realizo con semilla 42 durante 100.000 pasos, guardando un checkpoint cada 50.000, en una NVIDIA B200. Los datos provienen de 45 layouts reales filtrados de la escalera POSCO v7 y de un modelo real2sim de MuJoCo con el saggar de 400 g y la pantalla derecha modelada como muro de colision. No se mencionan datos de RLHF, DPO ni innovaciones tecnicas adicionales mas alla del pipeline estandar de LeRobot.

## Capacidades

- Generacion de acciones articulares continuas para un brazo y una mano de robot (27 DoF) a partir de observaciones visuales y de estado.
- Manipulacion visuomotora de un objeto concreto (saggar cuadrado de 400 g) hacia una bandeja.
- Prediccion de trayectorias con horizonte de 32 pasos mediante difusion.
- Uso de dos camaras: cabeza y muneca derecha, renderizadas en MuJoCo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No tiene modo de pensamiento, vision generalista, audio ni generacion de texto.

## Casos de uso

- Imitacion de tarea de colocacion en simulacion: replicar la politica en el entorno MuJoCo real2sim para validar la transferencia de los 45 layouts de entrenamiento antes de pasar a hardware.
- Investigacion en Diffusion Policy: servir como baseline reproducible con hiperparametros documentados (horizonte 32, batch 32, LR 1e-4 coseno) para comparar variantes de arquitectura o de datos.
- Evaluacion de escaleras de datos: el modelo esta asociado a la escalera POSCO v7; puede usarse para medir el efecto de entrenar con 45 layouts frente a subconjuntos menores.
- Integracion en pipelines LeRobot: el checkpoint `model.pt` con pesos y estadisticas se carga directamente en LeRobot 0.4.4 para inferencia o reentrenamiento.
- Estudio de robustez a layout: al variar las posiciones del saggar y la bandeja dentro de los 45 layouts, se puede analizar la degradacion de la politica.
- Referencia para configuracion de camaras y observaciones: el uso de camara de cabeza mas muneca derecha a 192 x 336 sirve como plantilla para tareas de manipulacion con mano articulada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 1,1 GB, lo que da una cota superior del orden de 1-2 GB de pesos; el consumo real depende del numero de pasos de difusion y del tamano del UNet, no especificado.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una NVIDIA B200; no se documenta el hardware minimo de inferencia.
- Compatibilidad con GPU de consumo: no confirmada. Por el tamano del repositorio (1,1 GB) es plausible que quepa en GPUs de consumo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `model.pt`), entorno MuJoCo para la simulacion real2sim. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-r2s-v7-d0ngt-m45-square-joint27-100k | Diffusion Policy (LeRobot) | no disponible | horizonte 32 | no disponible | Hugging Face, 0 descargas |
| Diffusion Policy original (Chi et al.) | Diffusion Policy | no disponible | no disponible | no disponible | Referencia academica |
| Otros checkpoints LeRobot | Politicas de imitacion | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre este modelo y alternativas; la comparativa se limita a categoria y disponibilidad.

## Limitaciones y advertencias

- Modelo de tarea unica: solo coloca un saggar cuadrado de 400 g en la bandeja derecha; no generaliza a otras tareas ni objetos.
- Entrenado en simulacion (MuJoCo real2sim); el rendimiento en hardware real no esta documentado.
- Sin licencia declarada: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- Sin idiomas ni pipeline declarados; no es un modelo de lenguaje y no debe evaluarse como tal.
- Riesgo de sobreajuste a los 45 layouts de entrenamiento; el comportamiento fuera de esa distribucion no esta verificado.
- Depende de la configuracion exacta de camaras (cabeza y muneca derecha) y de la resolucion 192 x 336; cambios en la percepcion pueden invalidar la politica.
- Riesgo de alucinacion no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de acciones erroneas o inestables en estados fuera de distribucion.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0ngt-m45-square-joint27-100k
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
