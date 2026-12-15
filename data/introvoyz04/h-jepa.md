# introvoyz04/h-jepa

## Resumen

H-JEPA es una familia de checkpoints entrenados para el articulo "H-JEPA: End-to-End Learning of Hierarchical World Models for Visual Planning", desarrollado por Wancong Zhang, Basile Terver, Mike Rabbat, Yann LeCun y Randall Balestriero. No es un modelo de lenguaje, sino un conjunto de modelos de mundo (world models) jerarquicos basados en la arquitectura JEPA (Joint Embedding Predictive Architecture) orientados a planificacion visual y robotica. El repositorio reune 93 checkpoints entrenados sobre cinco entornos: cuatro simulados (Visual AntMaze, FourRoom Distractors, OGBench Cube y Push-T) y DROID a 5 fps.

El modelo resuelve el problema de aprender representaciones predictivas del entorno en espacio latente, evitando reconstruir pixeles, y jerarquizar esas representaciones en varios niveles (2, 3 o 4 niveles) para planificar a distintas escalas temporales. Es relevante porque propone un enfoque end-to-end para modelos de mundo jerarquicos con resultados de planificacion reproducibles, y porque los checkpoints se publican con licencia MIT junto con el codigo de entrenamiento y evaluacion.

El repositorio ocupa 12,4 GB y contiene checkpoints en formato PyTorch (`.ckpt` serializados con pickle) mas ficheros `normalizer.pt` de normalizacion de acciones y propiocepcion. No se proporcionan parametros totales, longitud de contexto ni idiomas, ya que el modelo no es de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA jerarquico (H-JEPA) y variantes HWM y LeWM; modelos de mundo predictivos en espacio latente |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; los checkpoints se distribuyen en precision nativa PyTorch |
| Idiomas soportados | no disponible (modelo de vision/robotica, sin interfaz de lenguaje) |
| Licencia | MIT (checkpoints y codigo); los checkpoints DROID derivan de DROID, CC BY 4.0 |
| Formato de pesos | `.ckpt` (modulos `HJEPA` serializados con pickle) y `normalizer.pt` |

## Arquitectura y entrenamiento

H-JEPA es un modelo de mundo jerarquico que aprende representaciones predictivas en espacio latente siguiendo el paradigma JEPA. En lugar de predecir pixeles, el modelo predice embeddings de estados futuros, lo que reduce el coste computacional y evita modelar detalles irrelevantes del entorno. La version H-JEPA organiza la prediccion en varios niveles jerarquicos (2, 3 o 4 niveles), de modo que cada nivel opera a una escala temporal distinta y permite planificar con horizontes mas largos sin explotar el coste de busqueda.

El repositorio incluye tres familias de modelos: LeWM (linea base), HWM con 2, 3 y 4 niveles, y H-JEPA con 2, 3 y 4 niveles. Se entrenaron con tres semillas (42, 43, 44) en los cuatro entornos simulados y con tres semillas (1, 1000, 10000) en DROID, con checkpoints en la epoca 100 para DROID. El conjunto de datos de entrenamiento y evaluacion se publica en `jepa-world-models/h-jepa`. No se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO, que en cualquier caso no aplican a este tipo de modelo.

## Capacidades

- Prediccion de estados futuros en espacio latente para planificacion visual.
- Planificacion jerarquica multi-nivel (2, 3 y 4 niveles) con horizontes temporales distintos.
- Control y planificacion en entornos roboticos simulados: Visual AntMaze, FourRoom Distractors, OGBench Cube y Push-T.
- Aplicacion sobre datos reales de robot con DROID a 5 fps.
- Normalizacion integrada de acciones y propiocepcion mediante `normalizer.pt`.
- Evaluacion reproducible mediante `eval.py` y los scripts del repositorio de codigo.
- No dispone de generacion de texto, tool calling, agentes conversacionales ni capacidades multilingues.

## Casos de uso

- Planificacion en robotica simulada: usar los checkpoints de `ant/`, `fourroom/`, `cube/` o `pusht/` como politica (`policy=`) en `eval.py` para reproducir los resultados de planificacion del articulo en cada entorno.
- Investigacion en modelos de mundo: comparar LeWM, HWM y H-JEPA con distinto numero de niveles bajo las mismas semillas para estudiar el efecto de la jerarquia en el rendimiento de planificacion.
- Planificacion sobre datos reales de robot: emplear los checkpoints de `droid/` (epoca 100, 5 fps) para evaluar politicas entrenadas con datos de DROID en tareas de manipulacion.
- Desarrollo de nuevas variantes: reutilizar los checkpoints y el codigo de entrenamiento como punto de partida para experimentar con arquitecturas JEPA jerarquicas en otros entornos.
- Evaluacion de representaciones latentes: analizar los embeddings predictivos del modelo para estudiar que informacion del entorno captura cada nivel jerarquico.
- Reproducibilidad de resultados: descargar subconjuntos concretos con `hf download --include "cube/*"` o `--include "*/seed42/*"` para replicar experimentos con un coste de almacenamiento reducido.
- Benchmarking de planificacion visual: usar los entornos y datasets publicados en `jepa-world-models/h-jepa` como referencia para comparar nuevos modelos de mundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El articulo (arXiv:2610.06805) y el repositorio de codigo contienen los resultados de planificacion, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 12,4 GB, pero el tamano por checkpoint individual no se detalla; los entornos simulados ocupan entre 1,7 y 2,7 GB para 21 checkpoints cada uno, y DROID 2,7 GB para 9 checkpoints.
- GPU recomendadas: no disponible. Al ser modelos de vision para robotica, se espera que quepan en GPU consumer, pero no se especifica.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: carga directa con `torch.load(..., weights_only=False)` desde el directorio `h_jepa/` del repositorio de codigo; evaluacion con `eval.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Niveles jerarquicos | Entornos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H-JEPA | Modelo de mundo JEPA jerarquico | 2, 3, 4 | AntMaze, FourRoom, Cube, Push-T, DROID | MIT | Checkpoints publicos en Hugging Face |
| HWM | Modelo de mundo jerarquico (linea base del articulo) | 2, 3, 4 | Mismos cinco entornos | MIT | Incluido en el mismo repositorio |
| LeWM | Modelo de mundo JEPA sin jerarquia (linea base) | 1 | Mismos cinco entornos | MIT | Incluido en el mismo repositorio |

Las tres familias se distribuyen en el mismo repositorio y comparten entornos, semillas y protocolo de evaluacion, lo que permite compararlas directamente. No se dispone de comparacion con modelos externos al articulo.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni tiene capacidades multilingues.
- Los checkpoints son modulos `HJEPA` serializados con pickle y requieren `weights_only=False` y el codigo del repositorio en el `PYTHONPATH`; no son cargables con librerias genericas.
- Los checkpoints DROID se entrenaron con DROID (CC BY 4.0): es obligatorio citar DROID al usarlos, aunque los checkpoints se publiquen bajo MIT.
- El repositorio no incluye parametros totales, contexto ni datos de cuantizacion, lo que dificulta estimar requisitos de despliegue.
- El rendimiento solo esta validado en los cinco entornos del articulo; la generalizacion a otros dominios no esta documentada.
- No se han publicado cifras de benchmarks en la informacion disponible, por lo que no se puede evaluar el rendimiento frente a alternativas sin consultar el articulo.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/introvoyz04/h-jepa
- Dataset: https://huggingface.co/datasets/jepa-world-models/h-jepa
- Articulo: https://arxiv.org/abs/2610.06805
- Web del proyecto: https://h-jepa.com/
- Codigo: https://github.com/kevinghst/H-JEPA
- DROID: https://droid-dataset.github.io/
- Licencia CC BY 4.0 de DROID: https://creativecommons.org/licenses/by/4.0/
