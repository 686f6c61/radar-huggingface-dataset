# jibaoyuan/GraRe-Models

## Resumen

GraRe-Models es el repositorio oficial de pesos preentrenados del metodo GraRe (Grasp Candidate Re-Ranking for Frozen 6-DoF Grasp Detectors), un sistema de re-clasificacion de candidatos de agarre para manipulacion robotica. Lo desarrolla el autor jibaoyuan junto con el equipo firmante del articulo (Yuan, Zhao, Lv, Xu, Li, Deng y Chen), asociado al repositorio de GitHub Minakanmi-Yuki/grare. El repositorio se publico el 4 de agosto de 2026 y contiene nueve checkpoints que acompanan a cinco detectores de agarre 6-DoF congelados: GraspNet-Baseline, Scale-Balanced-Grasp, EconomicGrasp, HGGD y RNGNet.

El problema que resuelve es el de la evaluacion de candidatos de agarre: dado un conjunto de propuestas generadas por un detector congelado, GraRe aprende a reordenarlas para seleccionar la mas fiable sin necesidad de reentrenar el detector. Es relevante ahora porque permite mejorar detectores ya establecidos en el benchmark GraspNet-1Billion de forma modular, con un coste de entrenamiento limitado, y publicar resultados reproducibles (historiales de entrenamiento, resumenes y evaluaciones por escena) junto a los pesos.

El repositorio tiene un tamano total de 0,9 GB y contiene pesos en formato PyTorch (.pt), no un modelo de lenguaje. La model card no especifica arquitectura, numero de parametros, contexto, cuantizaciones, idiomas ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | .pt (PyTorch) |
| Dominio de aplicacion | re-clasificacion de candidatos de agarre 6-DoF (robotica) |
| Numero de checkpoints | 9 |
| Tamano del repositorio | 0,9 GB |
| Detectores base soportados | GraspNet-Baseline, Scale-Balanced-Grasp, EconomicGrasp, HGGD, RNGNet |
| Camaras evaluadas | RealSense y Kinect |
| Benchmark de evaluacion | GraspNet-1Billion |
| Pesos de fusion (lambda) | 1.0 (GraspNet-Baseline), 0.8 (Scale-Balanced-Grasp, EconomicGrasp, HGGD), 0.5 (RNGNet) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modulo de re-clasificacion (capas, tipo de red, volumen de datos de entrenamiento, uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal; estos conceptos no aplican a un modelo de robotica). Lo que si se documenta es el diseno experimental: GraRe trabaja sobre cinco detectores 6-DoF congelados y reordena sus candidatos mediante un modulo entrenado para cada combinacion detector-camara.

Cada carpeta de checkpoint (patron `<detector>_<camara>`) incluye tres archivos: `best.pt` con los pesos preentrenados, `history.json` con el historial de entrenamiento y `summary.json` con el resumen. Ademas, el repositorio aporta evaluaciones por escena en `evaluation/<detector>_<camara>/per_scene_raw.json`, un indice de modelos en `metadata/index.json` y un video de demostracion `media/GraRe-Demo.mp4`. Los pesos de fusion lambda varian segun el detector: 1.0 para GraspNet-Baseline, 0.8 para Scale-Balanced-Grasp, EconomicGrasp y HGGD, y 0.5 para RNGNet.

## Capacidades

- Re-clasificacion de candidatos de agarre 6-DoF generados por detectores congelados sobre nubes de puntos de contacto robotico.
- Integracion con cinco detectores concretos: GraspNet-Baseline, Scale-Balanced-Grasp, EconomicGrasp, HGGD y RNGNet.
- Ambas camaras de GraspNet-1Billion: RealSense y Kinect (salvo Scale-Balanced-Grasp, que solo publica variante RealSense).
- Evaluacion reproducible por escena mediante `per_scene_raw.json`.
- Carga de checkpoints mediante la herramienta de linea de comandos `grare-fetch` y ejecucion de la fase de re-ranking con `grare-run --start-from rerank`.
- No se declaran capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, vision general, audio ni multilingue.

## Casos de uso

- Seleccion de agarre en un brazo robotico industrial: el modulo reordena los candidatos propuestos por un detector congelado como GraspNet-Baseline para elegir la propuesta mejor valorada antes de ejecutar el movimiento, sin reentrenar el detector.
- Validacion de detectores ya desplegados: permite comparar los resultados base frente a los resultados tras el re-ranking usando `per_scene_raw.json`, lo que facilita decidir si el modulo aporta en las escenas reales de la aplicacion.
- Pipeline de investigacion sobre GraspNet-1Billion: los checkpoints y el historial de entrenamiento sirven como linea base reproducible para experimentos de re-ranking de agarre.
- Cambio de sensor en produccion: al existir variantes para RealSense y Kinect, se puede trasladar la seleccion de agarre a una camara distinta sin modificar el detector subyacente.
- Ajuste de la fusion: el parametro lambda (1.0, 0.8, 0.5 segun el checkpoint) permite controlar el peso de la re-clasificacion frente al orden original del detector en funcion de la precision observada.
- Formacion y demostracion: el video `media/GraRe-Demo.mp4` y los scripts del repositorio sirven para mostrar el proceso completo de re-ranking en un entorno de laboratorio.

## Benchmarks y rendimiento

La model card no publica tablas numericas de benchmarks (exito de agarre, mAP u otras metricas) en la informacion disponible. Si se referencia la evaluacion completa en GraspNet-1Billion con resultados por escena (`per_scene_raw.json`), pero no se aportan cifras en el texto disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repositorio es de 0,9 GB para nueve checkpoints, lo que sugiere pesos pequenos, pero no se documenta el consumo de memoria en inferencia.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: no vLLM, llama.cpp, Ollama ni TGI (no es un modelo de texto). El despliegue documentado es el repositorio Minakanmi-Yuki/grare con los comandos `grare-fetch` y `grare-run`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GraRe-Models (este) | Re-ranking de agarre 6-DoF | no disponible | no disponible | no disponible | Hugging Face, 0,9 GB, 9 checkpoints |
| GraspNet-Baseline | Detector 6-DoF base | no disponible | no disponible | no disponible en esta informacion | Referenciado como detector congelado |
| Scale-Balanced-Grasp | Detector 6-DoF base | no disponible | no disponible | no disponible en esta informacion | Referenciado como detector congelado |
| EconomicGrasp | Detector 6-DoF base | no disponible | no disponible | no disponible en esta informacion | Referenciado como detector congelado |
| HGGD | Detector 6-DoF base | no disponible | no disponible | no disponible en esta informacion | Referenciado como detector congelado |
| RNGNet | Detector 6-DoF base | no disponible | no disponible | no disponible en esta informacion | Referenciado como detector congelado |

No se dispone de datos cuantitativos para establecer una comparativa de rendimiento entre GraRe y los detectores base.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial de los pesos sin consultar el repositorio original.
- Dominio muy especifico: los checkpoints estan entrenados y evaluados en GraspNet-1Billion con cinco detectores concretos; su transferencia a otros datasets, sensores o configuraciones de brazo no esta documentada.
- Dependencia del detector: GraRe actua como modulo de re-ranking sobre detectores congelados; si el detector genera candidatos malos, el re-ranking no los corrige.
- Sesgos y alucinacion: no se documentan sesgos; en robotica el riesgo analogo es la seleccion de agarres inviables, y no se aportan tasas de fallo.
- Cobertura de camaras desigual: Scale-Balanced-Grasp solo tiene variante RealSense, sin variante Kinect.
- Sin informacion sobre cuantizacion ni despliegue en hardware embebido, lo que limita su uso directo en robots con computo restringido.
- Los datos del repositorio (fecha de creacion 2026-08-04, articulo en AAAI 2027) provienen de la informacion proporcionada y no se han podido verificar de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jibaoyuan/GraRe-Models
- Articulo (arXiv): https://arxiv.org/abs/2608.00946
- Pagina del proyecto: https://minakanmi-yuki.github.io/grare/
- Repositorio GitHub: https://github.com/Minakanmi-Yuki/grare
- Dataset asociado: https://huggingface.co/datasets/jibaoyuan/grare-graspnet
