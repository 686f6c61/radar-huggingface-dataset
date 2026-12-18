# CaiYuanhao/SAX-NeRF

## Resumen

SAX-NeRF es un modelo de reconstruccion 3D de rayos X a partir de vistas dispersas (sparse-view), presentado en CVPR 2024 y desarrollado por Cai Yuanhao. No es un modelo de lenguaje, sino un campo neuronal de radiodensidad (neural radiodensity field) que reconstruye volumenes de tomografia computarizada (CT) a partir de un numero reducido de proyecciones de rayos X, resolviendo el problema de la reconstruccion 3D con datos escasos y sin necesidad de un escaner de rotacion completa.

La arquitectura combina un modulo Lineformer, que modela la estructura lineal de los rayos X a lo largo de las trayectorias de proyeccion, con un campo neuronal de radiodensidad que permite tanto la reconstruccion volumetrica como la sintesis de nuevas vistas (novel view synthesis). El repositorio incluye 15 escenas preentrenadas (torax, pie, cabeza, abdomen, pancreas, pelvis, mandibula, pierna, entre otras) y ocupa 2,6 GB.

Su relevancia actual radica en la reduccion de dosis de radiacion en imagen medica: al requerir menos proyecciones que la CT convencional, permite reconstrucciones 3D utiles con menor exposicion del paciente. El modelo se distribuye bajo licencia Apache 2.0 con pesos en formato PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAX-NeRF: Lineformer + campo neuronal de radiodensidad (neural radiodensity field) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precision completa) |
| Idiomas soportados | no aplica |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoints), tamano del repo 2,6 GB |

## Arquitectura y entrenamiento

SAX-NeRF es un modelo de reconstruccion neuronal de volumen disenado para tomografia computarizada con vistas dispersas. Su componente principal, Lineformer, modela explicitamente la estructura de las lineas de proyeccion de rayos X, lo que permite aprender representaciones de radiodensidad coherentes con la fisica de la atenuacion. Sobre esa representacion se construye un campo neuronal de radiodensidad que puede consultarse en cualquier punto del volumen, habilitando tanto la reconstruccion CT como la sintesis de proyecciones de rayos X desde angulos no observados.

El entrenamiento se realiza por escena (por eso el repositorio incluye 15 escenas preentrenadas independientes) a partir de conjuntos de proyecciones dispersas. No se dispone en la informacion proporcionada de datos sobre el numero de tokens, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, que por otra parte no aplican a este tipo de modelo. La innovacion tecnica destacable es el uso de la estructura lineal de los rayos X como inductivo bias, que mejora la reconstruccion con muy pocas vistas frente a enfoques NeRF genericos.

## Capacidades

- Reconstruccion 3D de volumenes CT a partir de proyecciones de rayos X dispersas.
- Sintesis de nuevas vistas: renderizado de proyecciones de rayos X neuronales desde direcciones de vision arbitrarias.
- Generacion de mallas 3D del volumen reconstruido (demo interactiva con rotacion de malla CT).
- Navegacion por cortes (slices) CT mediante un plano de corte transparente en la demo.
- Modelado de radiodensidad en 3D coherente con la fisica de atenuacion de rayos X.
- 15 escenas preentrenadas listas para usar: torax, pie, cabeza, abdomen, pancreas, pelvis, mandibula, pierna, entre otras.
- No dispone de tool calling, agentes, capacidades multilingues ni modos de razonamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Reconstruccion CT de baja dosis: el modelo reconstruye volumenes 3D a partir de un numero reducido de proyecciones, lo que permite reducir la exposicion del paciente en exploraciones repetidas o en cribado.
- Planificacion quirurgica: a partir de la malla 3D reconstruida se pueden visualizar estructuras anatomicas (mandibula, pelvis, pierna) para planificar intervenciones con menor dosis de radiacion.
- Simulacion de proyecciones de rayos X: la sintesis de nuevas vistas permite generar proyecciones desde angulos no adquiridos, util para entrenar o validar algoritmos de imagen medica.
- Educacion y demostracion anatomica: la demo interactiva de Gradio permite rotar la malla CT y explorar cortes, adecuada para docencia y comunicacion cientifica.
- Investigacion en imagen medica: como linea base reproducible (codigo y pesos publicos, CVPR 2024) para comparar metodos de reconstruccion con vistas dispersas.
- Prototipado de pipelines de reconstruccion: los 15 checkpoints por escena permiten integrar rapidamente la reconstruccion en flujos de investigacion sin reentrenar desde cero.
- Analisis de estructuras oseas: escenas como pie, mandibula o pierna permiten estudiar morfologia osea con reconstrucciones 3D obtenidas con pocas proyecciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio de pesos ocupa 2,6 GB, por lo que el checkpoint en si cabe en GPUs de consumo, pero el coste de renderizado neuronal por escena depende de la resolucion y del numero de muestras por rayo.
- GPU recomendadas: no disponible; por el tipo de modelo (NeRF/CT neuronal) se recomienda GPU con soporte CUDA, aunque no se especifican modelos concretos en la informacion.
- Cabe en consumer GPU: no confirmado en la informacion disponible.
- Opciones de despliegue: inferencia via PyTorch (libreria declarada); demo interactiva en Hugging Face Spaces (Gradio) y ejecucion local segun el repositorio de GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados comparativos frente a otros metodos de reconstruccion CT con vistas dispersas ni frente a otros modelos NeRF.

## Limitaciones y advertencias

- Modelo por escena: los 15 checkpoints estan entrenados para escenas concretas; no se indica capacidad de generalizacion a anatomias o pacientes no vistos.
- No es un modelo de lenguaje: no soporta texto, codigo, tool calling ni agentes.
- Riesgo de artefactos en la reconstruccion con vistas muy dispersas: no se cuantifica en la informacion disponible.
- Uso clinico: no se declara validacion regulatoria ni aptitud para diagnostico medico; debe tratarse como herramienta de investigacion.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el autor no ofrece garantias sobre el rendimiento clinico.
- Idiomas y sesgos: no aplica; al ser un modelo de imagen medica, los sesgos potenciales serian de dominio anatomico y de poblacion de entrenamiento, no documentados en la informacion disponible.
- El repositorio tiene 62 descargas y 2 likes, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/CaiYuanhao/SAX-NeRF
- Hugging Face (dataset): https://huggingface.co/datasets/CaiYuanhao/SAX-NeRF
- Demo Gradio: https://huggingface.co/spaces/CaiYuanhao/SAX-NeRF
- Paper (arXiv): https://arxiv.org/abs/2311.10959
- Pagina del proyecto: https://caiyuanhao1998.github.io/project/SAX-NeRF/
- Codigo (GitHub): https://github.com/caiyuanhao1998/SAX-NeRF
- Video (YouTube): https://www.youtube.com/watch?v=oVVUaBY61eo
- Explicacion en zhihu: https://zhuanlan.zhihu.com/p/702702109
