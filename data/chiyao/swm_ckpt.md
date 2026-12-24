# chiyao/swm_ckpt

## Resumen

SWM (Spatial World Model) es un modelo de mundo con representaciones latentes espacialmente estructuradas, desarrollado por chiyao (huang-chiyao) y asociado al articulo "Spatial World Model: Spatially Structured Latent Dynamics and Planning". Este repositorio de Hugging Face (`chiyao/swm_ckpt`) contiene los checkpoints finales de inferencia para tres variantes del entorno PointMaze: medium, large y giant. Resuelve el problema de planificacion visual en entornos de control continuo, combinando un encoder, un predictor de dinamica latente, un encoder de acciones y proyectores entrenados con tecnicas de reinforcement learning.

El modelo esta orientado a investigacion en robotica y planificacion basada en modelos, no a generacion de texto. Los checkpoints suman 217.033.533 bytes (aproximadamente 0,7 GB de repo) e incluyen componentes serializados como objetos Python (pickle) que dependen de clases `jepa` y `module` del repositorio fuente. Es relevante ahora porque proporciona pesos de referencia abiertos (licencia MIT) para reproducir y evaluar metodos de planificacion en espacio latente en PointMaze, con protocolo de evaluacion CEM y SLP documentado.

No es un modelo de lenguaje: no hay parametros de transformer, contexto conversacional ni cuantizaciones GGUF. Toda la informacion disponible es la de la model card, que advierte explicitamente de que estos son pesos de release suministrados, no pesos verificados de tablas del articulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model con encoder, predictor de dinamica latente, action encoder, proyectores y direcciones espaciales aprendidas (base JEPA) |
| Parametros totales | no disponible (solo se indica tamano de checkpoint: 217.033.533 bytes en total) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto de texto; horizontes de evaluacion de 150/50, 300/100, 450/150 pasos y variantes largas 750/250, 1500/500, 3000/1000) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; checkpoints en precision de entrenamiento) |
| Idiomas soportados | en (ingles, segun metadatos) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch serializados de objetos Python (`swm_object.ckpt`) con `config.yaml`, `checkpoint_manifest.json` (SHA-256) y `requirements_frozen.txt` |

## Arquitectura y entrenamiento

La arquitectura sigue el enfoque de Spatial World Model: un encoder que proyecta observaciones visuales a un espacio latente, un predictor de dinamica que modela transiciones latentes condicionadas por acciones, un action encoder que codifica las acciones en el mismo espacio y proyectores junto con direcciones espaciales aprendidas. El modelo se basa en JEPA y en LeWorldModel, segun la seccion de atribucion. Cada checkpoint tiene 2 direcciones espaciales y corresponde a una epoca de exportacion 20.

Segun los registros de origen, el entrenamiento uso la semilla 3072, dos GPUs, batch size de 256 por GPU y 20 epocas; el manuscrito menciona semilla 42, lo que constituye una discrepancia documentada. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO; el entrenamiento se enmarca en reinforcement learning y planificacion. El entorno de exportacion incluye Python 3.10, PyTorch 2.12.0, torchvision 0.27.0, Transformers 5.9.0 y stable-pretraining 0.1.6. Los datos de entrenamiento estan en un repositorio separado (`chiyao/swm_dataset`).

## Capacidades

- Planificacion visual en espacio latente: evaluacion del modelo como world model para tareas de control en PointMaze (medium, large, giant).
- Prediccion de dinamica latente: el predictor modela transiciones condicionadas por acciones.
- Soporte de dos direcciones espaciales aprendidas por checkpoint.
- Evaluacion con metodos de planificacion CEM (basado en error latente al objetivo) y SLP.
- Integracion con un runtime de world model mediante las clases `jepa` y `module` del repositorio fuente.
- Compatibilidad con downloaders y scripts de evaluacion del repositorio `huang-chiyao/swm`, incluyendo scripts de Slurm.
- No dispone de capacidades de generacion de texto, razonamiento linguistico, tool calling, agentes conversacionales, vision generativa ni audio.

## Casos de uso

- Investigacion en planificacion basada en modelos: usar los checkpoints `pointmaze_medium`, `pointmaze_large` y `pointmaze_giant` para evaluar CEM y SLP en tareas de navegacion visual, ejecutando `scripts/eval_pretrained.sh` con presupuestos y offsets de 150/50, 300/100 y 450/150.
- Reproduccion y verificacion de resultados: comparar los pesos suministrados con las tablas del manuscrito, reportando resultados como nuevas mediciones (el propio repositorio advierte de que no se ha establecido la reproducion numerica).
- Desarrollo de metodos de planificacion en latente: emplear el predictor de dinamica y los proyectores como base para probar nuevos algoritmos de busqueda o costes basados en error latente al objetivo.
- Benchmarking de world models: usar el suite de cinco semillas (42 a 46) y 50 trials por semilla para generar resultados estadisticamente comparables en PointMaze.
- Entrenamiento y ajuste con datos propios: combinar los checkpoints de inferencia con el repositorio de datos `chiyao/swm_dataset` para investigar cambios en las dinamicas latentes.
- Integracion en pipelines de robotica simulada: cargar el modelo en el runtime del repositorio fuente y conectarlo a entornos PointMaze para pruebas de control continuo.
- Educacion y cursos sobre JEPA y world models: ilustrar la separacion entre encoder, predictor y action encoder con pesos abiertos bajo licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se incluyen salidas de evaluacion ni puntuaciones del articulo, y que los pesos no estan verificados frente a las tablas del manuscrito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los checkpoints ocupan aproximadamente 0,7 GB en disco. En la evaluacion se solicita una GPU A100 completa por requisito de renderizado EGL.
- GPU recomendadas por el autor: A100 (script de Slurm con `--gres gpu:a100:1`); en otros clusters se recomienda una GPU con soporte grafico.
- Cabe en GPU de consumo: no disponible; el requisito de renderizado EGL puede impedir el uso en GPUs sin soporte grafico.
- Opciones de despliegue: carga mediante el repositorio `huang-chiyao/swm` y PyTorch 2.12.0; scripts de descarga con `hf download` y downloaders propios; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Entorno recomendado: Python 3.10, torchvision 0.27.0, Transformers 5.9.0, stable-pretraining 0.1.6; segun el autor, la llamada `--partition htc` de ASU Sol esta limitada a cuatro horas y `public` permite reintentos de seis horas.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SWM (`chiyao/swm_ckpt`) | World model para planificacion visual | no disponible (checkpoint ~217 MB total) | Horizontes de evaluacion de 150 a 3000 pasos | MIT | Checkpoints publicos en HF para PointMaze medium, large y giant |
| LeWorldModel | World model (base de SWM) | no disponible | no disponible | no disponible | Referenciado como dependencia en la atribucion |
| PointMaze (OGbench) | Entorno de benchmark | no aplica | no aplica | no disponible | Exportaciones espejo en `assa8945/OGbench` |

No se dispone de datos comparativos de rendimiento ni de especificaciones de modelos alternativos en la informacion disponible.

## Limitaciones y advertencias

- Los pesos son "supplied release weights", no pesos verificados de las tablas del articulo; la reproduccion numerica de los resultados del manuscrito no esta establecida.
- Discrepancia documentada en la semilla de entrenamiento: los registros de origen indican semilla 3072 y el manuscrito indica semilla 42.
- Los checkpoints son objetos Python serializados: solo deben cargarse desde fuentes fiables por riesgo de ejecucion de codigo arbitrario.
- Requieren clonar el repositorio fuente para resolver las clases `jepa` y `module`; no son portables de forma autonoma.
- Orientados exclusivamente a tareas PointMaze (control y planificacion visual), sin capacidades de lenguaje ni de proposito general. El metadato de idioma (`en`) no implica capacidad multilingue.
- El requisito de renderizado EGL exige GPUs con soporte grafico, lo que limita el despliegue en entornos headless sin GPU adecuada.
- No se incluyen datasets, logs de entrenamiento ni salidas de evaluacion en el repositorio de checkpoints; los datos estan separados en `chiyao/swm_dataset`.
- Licencia MIT favorable a uso comercial, aunque las dependencias del repositorio fuente tienen sus propias licencias (ver NOTICE del repositorio).
- Riesgo de sobreajuste a los tres entornos PointMaze suministrados; no hay evidencia de generalizacion a otras tareas en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chiyao/swm_ckpt
- Repositorio fuente (codigo, scripts de evaluacion y documentacion): https://github.com/huang-chiyao/swm
- Dataset de entrenamiento: https://huggingface.co/datasets/chiyao/swm_dataset
- Exportaciones originales en OGbench: https://huggingface.co/datasets/assa8945/OGbench/tree/01289cfa4d52b4a7c248796206af0eb0d1673f30/swm
