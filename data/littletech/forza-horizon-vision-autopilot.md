# LittleTech/forza-horizon-vision-autopilot

## Resumen

Forza Horizon Vision Autopilot es una coleccion de pesos de PyTorch publicada por el usuario LittleTech para un sistema de conduccion autonoma end-to-end basado unicamente en vision, orientado al videojuego Forza Horizon. El repositorio contiene el checkpoint principal `model_30.pt`, que transforma una imagen monocular en cantidades geometricas intermedias, junto con pesos base de deteccion de objetos (YOLOv8n), estadisticas de deteccion de valores atipicos a nivel de pixel (`pixood_stats.npz`) y multiples directorios de checkpoints de distintas fases de entrenamiento (`run_v2`, `run_v4`, `run_v4_full`, `run_v4_p1`, `run_fh6`, `run_depth`, `run_drivable`).

El modelo no es un modelo de lenguaje ni un transformer generativo: es una red neuronal convolucional de vision aplicada a un bucle cerrado de conduccion, entrenada sobre capturas del juego. Su relevancia es la de un artefacto de investigacion reproducible: publica pesos, codigo en GitHub y un dataset asociado en Hugging Face, lo que permite reproducir y extender el pipeline. No se dispone de informacion sobre arquitectura exacta, numero de parametros ni contexto, ya que la model card no los detalla y el codigo reside en un repositorio externo.

El repositorio pesa 14,1 GB, lo que sugiere la presencia de numerosos checkpoints de distintas fases y epocas mas que un unico modelo de gran tamano. La licencia es MIT y la libreria declarada es PyTorch. No hay pipeline declarado en Hugging Face ni idiomas especificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red de vision para conduccion end-to-end; estructura en repositorio GitHub) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (entrada de imagen monocular, no texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch, `torch.load`), `.npz` (estadisticas), `.pt` de YOLOv8n |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del checkpoint principal. Lo que si se documenta es su funcion: `model_30.pt` mapea una imagen monocular a "cantidades geometricas intermedias", es decir, una representacion intermedia de la escena (probablemente profundidad, superficie transitable o similar, a juzgar por los directorios `run_depth` y `run_drivable`) que alimenta un controlador de conduccion en bucle cerrado. El pipeline incorpora YOLOv8n como detector de objetos base y un modulo de deteccion de valores atipicos a nivel de pixel (`pixood_stats.npz`) para senalar entradas fuera de distribucion.

El entrenamiento se organizo en multiples fases y ejecuciones (`run_v2`, `run_v4`, `run_v4_full`, `run_v4_p1`, `run_fh6`, `run_depth`, `run_drivable`), cada una con varios checkpoints por epoca. No se detalla el numero de imagenes, la composicion del dataset ni si se empleo aprendizaje por refuerzo, imitacion o una combinacion. El dataset asociado esta publicado en Hugging Face, pero sus caracteristicas no se describen en la informacion disponible.

## Capacidades

- Percepcion visual monocular: convierte una imagen de la camara del juego en cantidades geometricas intermedias para la conduccion.
- Deteccion de objetos: integra YOLOv8n como base para localizar elementos de la escena.
- Deteccion de valores atipicos (OOD): usa estadisticas de pixel para identificar entradas anomales.
- Conduccion end-to-end en bucle cerrado: el sistema completo (pesos mas codigo) controla el vehiculo a partir de la vision.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No se documentan modos especiales como thinking, vision multimodal con lenguaje, audio o function calling.

## Casos de uso

- Investigacion en conduccion end-to-end: servir como punto de partida reproducible para estudiar politicas de conduccion puramente visuales en entornos simulados.
- Reproduccion de experimentos: los multiples checkpoints por fase permiten analizar la evolucion del entrenamiento y comparar variantes (`run_v2` frente a `run_v4`, por ejemplo).
- Benchmark de deteccion OOD en vision para conduccion: el archivo `pixood_stats.npz` permite evaluar la robustez del sistema ante entradas anomalas.
- Desarrollo de modulos de percepcion geometrica: reutilizar la salida de cantidades intermedias como senal auxiliar en otros pipelines de vision.
- Educacion y prototipado en robotica/simulacion: el bajo requisito de licencia (MIT) facilita su uso en cursos y proyectos academicos.
- Base para transferencia a otros simuladores: adaptar el pipeline a otros juegos o entornos 3D con capturas sinteticas, dado que la arquitectura esta pensada para imagenes monoculares.
- Evaluacion de tecnicas de deteccion de anomalias por pixel: usar las estadisticas OOD como referencia comparativa frente a otros metodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamano real de `model_30.pt`, que no se especifica (el repositorio completo pesa 14,1 GB, pero incluye muchos checkpoints).
- GPU recomendadas: no disponible; por el uso de YOLOv8n y una red de vision para imagenes monoculares, es plausible que quepa en GPUs de consumo, pero no hay confirmacion en la informacion.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: carga directa con `torch.load("model_30.pt", map_location="cpu")`; el resto del pipeline requiere el codigo del repositorio GitHub. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forza Horizon Vision Autopilot | Vision end-to-end para conduccion en simulador | No disponible | No aplica | MIT | Pesos en HF + codigo en GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Entrenado especificamente para Forza Horizon; no se garantiza su transferencia a conduccion real ni a otros simuladores.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento multi-step.
- La model card esta mayoritariamente en chino; no hay documentacion en castellano ni en ingles detallada.
- No se especifican sesgos, tasas de alucinacion ni metricas de seguridad, al tratarse de un modelo de vision para simulacion.
- Riesgo de sobreajuste al dominio del juego: las estadisticas OOD sugieren que el autor anticipa degradacion fuera de distribucion.
- Uso comercial permitido por la licencia MIT, pero el uso en conduccion real no esta validado ni respaldado por el autor.
- El repositorio incluye multiples checkpoints intermedios sin documentar cual es el recomendado para produccion mas alla de `model_30.pt`.

## Enlaces

- Hugging Face: https://huggingface.co/LittleTech/forza-horizon-vision-autopilot
- Dataset: https://huggingface.co/datasets/LittleTech/forza-horizon-vision-autopilot-dataset
- GitHub: https://github.com/mindnext-ai/forza-horizon-vision-autopilot
