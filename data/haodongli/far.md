# haodongli/FAR

## Resumen

FAR (A Simple World Action Model) es un modelo de accion para robotica (world-action model) desarrollado por Haodong Li y colaboradores, con codigo asociado en el repositorio de Adobe Research. Su propuesta es una regresion directa de caracteristicas visuales preentrenadas a acciones (feature-to-action regression), lo que evita entrenar un modelo generativo de mundo completo y reduce el coste de inferencia. El pipeline declarado en Hugging Face es `robotics`.

El repositorio publica checkpoints por separado para dos entornos de evaluacion, LIBERO y RoboTwin 2.0, y para siete extractores de caracteristicas distintos: DINOv3-7B, DINOv3-H, FLUX2Klein, I-JEPA-H, MiniMaxH3FL2VA, V-JEPA2-H y Wan2.2I2V. El tamano total del repo es de 21,8 GB, repartido entre esos catorce ficheros de pesos. La licencia es Apache 2.0.

Es relevante porque plantea una alternativa sencilla y barata frente a los world models generativos para politicas de robot: en lugar de predecir fotogramas futuros, proyecta caracteristicas visuales preentrenadas directamente sobre el espacio de acciones. La model card no incluye especificaciones de arquitectura, parametros ni contexto, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (regresion de caracteristicas visuales a acciones; no se detalla la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robotica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros `.pt` (PyTorch), un checkpoint por entorno y extractor de caracteristicas |
| Tamano del repositorio | 21,8 GB |
| Entornos incluidos | LIBERO y RoboTwin 2.0 |
| Extractores de caracteristicas | DINOv3-7B, DINOv3-H, FLUX2Klein, I-JEPA-H, MiniMaxH3FL2VA, V-JEPA2-H, Wan2.2I2V |

## Arquitectura y entrenamiento

La model card describe el enfoque como "feature-to-action regression": el modelo toma caracteristicas visuales producidas por un extractor preentrenado y las mapea directamente a acciones del robot. Los checkpoints se organizan por par (entorno, extractor), de modo que cada combinacion tiene su propio fichero de pesos: por ejemplo, `LIBERO/DINOv3-H.pt` o `RoboTwin2.0/Wan2.2I2V.pt`. Los extractores cubren familias muy distintas: auto-supervision visual (DINOv3, I-JEPA, V-JEPA2), modelos de difusion de imagen (FLUX2Klein) y modelos de video (MiniMaxH3FL2VA, Wan2.2I2V).

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni innovaciones concretas de decodificacion. El unico dato tecnico explicito es la etiqueta "Efficient Inference" en los tags, que sugiere que el diseno busca reducir el coste computacional frente a world models generativos, pero sin cifras que lo respalden en la model card.

## Capacidades

- Generacion de acciones para politicas de robot a partir de observaciones visuales (pipeline `robotics`).
- Regresion de caracteristicas visuales preentrenadas a acciones, sin generacion de fotogramas intermedios.
- Compatibilidad con multiples extractores de caracteristicas visuales, tanto de imagen como de video.
- Evaluacion en dos suites de manipulacion robotica: LIBERO y RoboTwin 2.0.
- Inferencia eficiente segun los tags del modelo (sin metricas publicadas en la model card).
- No se documentan capacidades de lenguaje, tool calling, agentes, vision generativa ni modo de razonamiento.

## Casos de uso

- Politicas de manipulacion en LIBERO: usar los checkpoints `LIBERO/*.pt` para evaluar tareas de manipulacion en el benchmark LIBERO, seleccionando el extractor de caracteristicas que mejor se ajuste al presupuesto de computo disponible.
- Politicas bimanuales en RoboTwin 2.0: emplear los checkpoints `RoboTwin2.0/*.pt` para tareas de manipulacion simulada en RoboTwin 2.0, aprovechando la separacion por extractor para comparar familias de caracteristicas.
- Investigacion en world-action models: servir como linea base simple frente a enfoques generativos que predicen video futuro, gracias a que la regresion directa de caracteristicas a acciones reduce el coste de inferencia.
- Seleccion de extractores visuales: comparar DINOv3, I-JEPA, V-JEPA2, FLUX2Klein, MiniMaxH3FL2VA y Wan2.2I2V sobre el mismo entorno para medir que representacion preentrenada transfiere mejor a acciones.
- Prototipado rapido en robotica: integrar el checkpoint `.pt` en un bucle de control simulado para validar una politica antes de invertir en entrenamiento propio.
- Reproduccion de resultados academicos: el repositorio de codigo en GitHub y el paper de arXiv permiten reproducir los experimentos de LIBERO y RoboTwin 2.0 con los pesos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 21,8 GB, pero cada checkpoint individual es una fraccion de ese total; no se indica el tamano por fichero.
- GPU recomendadas: no disponible. Los extractores incluyen DINOv3-7B, lo que sugiere requisitos de memoria considerables para esa variante, pero no hay cifras publicadas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (no hay referencias a vLLM, llama.cpp, Ollama ni TGI; los pesos son `.pt` de PyTorch y el codigo de referencia esta en GitHub).
- Latencia y throughput: no disponible, mas alla de la etiqueta "Efficient Inference".

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de dominio; al ser un modelo de robotica, no aplican las metricas habituales de modelos de lenguaje.
- No se especifican los requisitos de observacion (resolucion, frecuencia, tipo de camara) ni el espacio de acciones esperado por cada checkpoint.
- Los checkpoints estan atados a un entorno concreto (LIBERO o RoboTwin 2.0) y a un extractor concreto; no hay evidencia en la informacion disponible de generalizacion fuera de esas combinaciones.
- El numero de descargas es 0 y el modelo es muy reciente (creado el 30 de noviembre de 2026), por lo que no hay validacion independiente de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el codigo y los pesos dependen de extractores de terceros (DINOv3, FLUX2Klein, Wan2.2I2V, MiniMaxH3FL2VA, entre otros) cuyas licencias propias deben verificarse antes de un despliegue comercial.
- No hay informacion sobre cuantizacion ni sobre despliegue en entornos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/haodongli/FAR
- Pagina del proyecto: https://haodong2000.github.io/FAR/
- Paper (arXiv): https://arxiv.org/abs/2612.07966
- Repositorio GitHub: https://github.com/adobe-research/ASimpleWAM
- Video de demostracion: https://haodong2000.github.io/media/FAR.mp4
