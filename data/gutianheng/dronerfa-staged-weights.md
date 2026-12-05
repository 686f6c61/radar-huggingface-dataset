# gutianheng/dronerfa-staged-weights

## Resumen

DroneRFa staged checkpoints es un conjunto de pesos intermedios publicados por el investigador gutianheng para reproducir un experimento de reconocimiento open-set (open-set recognition) sobre senales de radiofrecuencia de drones. No se trata de un modelo de lenguaje, sino de una coleccion de checkpoints de PyTorch correspondientes a cuatro etapas de un pipeline de entrenamiento por fases: un encoder contrastivo Open-RFNet, ramas semanticas jerarquicas, un checkpoint JEPA de tipo upstream sobre I/Q crudo y una proyeccion de compatibilidad gaussiana con geometria ARPL.

El repositorio esta pensado como material de reproducibilidad de un articulo o experimento concreto. El autor identifica el experimento mediante una semilla fija (seed 0) y un hash SHA-256 del manifiesto, y excluye de forma deliberada el checkpoint de la etapa 5 (joint fine-tuning). Los datos del dataset DroneRFa no se distribuyen con los pesos.

Su relevancia es acotada: es un artefacto de investigacion para quienes trabajan en clasificacion open-set de senales RF de drones y quieran reproducir o comparar el pipeline. No es un modelo listo para produccion ni para uso general, y no dispone de model card con especificaciones de rendimiento, benchmarks ni capacidades de inferencia descritas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multi-etapa: encoder contrastivo Open-RFNet, ramas semanticas coarse/fine, JEPA sobre I/Q crudo con EMA Teacher, proyeccion gaussiana + ARPL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica / no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo sobre senales RF, no texto) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`.pt` con `state_dict` y metadatos) |

## Arquitectura y entrenamiento

El repositorio contiene cuatro checkpoints correspondientes a etapas de un entrenamiento por fases. La etapa 1A corresponde a un encoder contrastivo Open-RFNet Native; la etapa 1B anade ramas semanticas coarse/fine sobre el backbone Native congelado; las etapas 2-3 consisten en un checkpoint JEPA upstream sobre I/Q crudo con un Teacher EMA; y la etapa 4 implementa una proyeccion de compatibilidad gaussiana junto con geometria ARPL (Adversarial Reciprocal Points Learning). El checkpoint de la etapa 5 (joint fine-tuning) se excluye intencionadamente.

Cada fichero es un checkpoint de PyTorch que incluye un `state_dict`, el identificador de etapa, una descripcion, la fuente y metadatos SHA-256 del origen. Se carga con `torch.load(..., map_location="cpu", weights_only=False)` y el `state_dict` se pasa al modulo correspondiente del proyecto. El experimento esta fijado con semilla 0 y un manifiesto con hash SHA-256 `2aa63309193fc639db11a5343ddc1e3adcb201418d7ef8eecae1ee6929175bb6`. No se proporcionan datos sobre numero de tokens, composicion del dataset de entrenamiento, ni detalles de RLHF/DPO, ya que no aplican a este tipo de modelo.

## Capacidades

- Extraccion de representaciones sobre senales de radiofrecuencia (I/Q) de drones mediante encoder contrastivo.
- Clasificacion con ramas semanticas jerarquicas (coarse/fine) para categorias de senales.
- Aprendizaje autosupervisado de tipo JEPA sobre I/Q crudo (etapas 2-3).
- Reconocimiento open-set: la geometria ARPL y la proyeccion gaussiana estan disenadas para distinguir clases conocidas de desconocidas.
- No dispone de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.
- No se documentan modos especiales (thinking, vision, audio) en la informacion disponible.

## Casos de uso

- Reproduccion de experimentos academicos: cargar los checkpoints por etapa y reproducir el pipeline con semilla 0 para validar resultados de un articulo sobre reconocimiento open-set de drones.
- Investigacion en deteccion de drones por RF: usar el encoder contrastivo de la etapa 1A como extractor de caracteristicas para senales I/Q en estudios de clasificacion.
- Evaluacion de tecnicas open-set: emplear la etapa 4 (gaussiana + ARPL) para comparar estrategias de rechazo de clases desconocidas frente a otros metodos.
- Transferencia a nuevos dominios RF: partir del backbone Native congelado (etapa 1B) y adaptar las ramas semanticas a un nuevo conjunto de senales.
- Estudio de aprendizaje autosupervisado: analizar el checkpoint JEPA con Teacher EMA (etapas 2-3) como referencia para preentrenamiento sobre I/Q crudo.
- Docencia y formacion: usar el pipeline por etapas como ejemplo didactico de entrenamiento por fases en reconocimiento de senales, dado que cada checkpoint esta etiquetado y documentado con metadatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamano de los checkpoints no se especifica en la informacion proporcionada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamano del modelo; los checkpoints se cargan en CPU con `map_location="cpu"`, lo que sugiere que la inferencia puede hacerse sin GPU, aunque el rendimiento no esta documentado.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (reconocimiento open-set sobre senales RF de drones) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de proposito general; no debe evaluarse con criterios de LLM.
- El checkpoint de la etapa 5 (joint fine-tuning) esta excluido deliberadamente, por lo que el pipeline no esta completo para inferencia final.
- Los datos del dataset DroneRFa no se incluyen; su uso esta sujeto a los terminos del proveedor del dataset.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto porque no aplican al tipo de modelo.
- No se especifican parametros, tamano en disco ni requisitos de computo, lo que dificulta planificar el despliegue.
- Licencia MIT permite uso comercial, pero el autor exige citar el dataset DroneRFa, Open-RFNet, el diseno JEPA relacionado con WirelessJEPA y el trabajo ARPL al reutilizar los checkpoints.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gutianheng/dronerfa-staged-weights
- Codigo del proyecto: https://github.com/gutianheng/dronerfa-open-set-recognition
- Dataset DroneRFa: no disponible en la informacion proporcionada (referenciado por el autor, sujeto a los terminos del proveedor)
- Papers de referencia (Open-RFNet, JEPA/WirelessJEPA, ARPL): no disponibles como enlaces en la informacion proporcionada
