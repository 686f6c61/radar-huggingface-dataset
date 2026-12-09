# gradient-spaces/MOCA

## Resumen

MOCA (Multi-Object Clustering and Assembly with Rectified Point Flow) es un modelo de aprendizaje profundo para el ensamblaje automatico de objetos tridimensionales a partir de fragmentos mezclados. Dado un monton de piezas procedentes de un numero desconocido de objetos rotos, MOCA agrupa los fragmentos por objeto de pertenencia y reconstruye cada uno de ellos. El modelo lo desarrolla el grupo GradientSpaces, con autores como Nicolas Dickenmann, Tao Sun, Martin JJ. Bucher, Jing Zhang e Iro Armeni, y se publica junto al paper arXiv 2612.13582.

La relevancia del modelo radica en que aborda simultaneamente dos tareas que habitualmente se tratan por separado: el clustering (agrupacion) de fragmentos sin conocer el numero de objetos de origen y el ensamblaje geometrico de cada grupo. Emplea una formulacion de rectified flow sobre nubes de puntos, lo que permite generar transformaciones continuas que alinean las piezas hasta formar el objeto completo.

El checkpoint publicado ocupa 345 MB y corresponde a la epoca 275, la version evaluada en el paper. El modelo no incluye su propio codificador de fragmentos: depende del VAE de formas de Hunyuan3D-2, que se distribuye por separado y esta sujeto a una licencia distinta de la de los pesos de MOCA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo basado en rectified flow sobre nubes de puntos (point cloud); codificador de fragmentos externo (VAE de formas de Hunyuan3D-2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo 3D, no procesa texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de geometria 3D, sin capacidades linguisticas) |
| Licencia | Apache 2.0 para los pesos; el VAE de Hunyuan3D-2 se rige por la Tencent Hunyuan 3D 2.0 Community License |
| Formato de pesos | checkpoint `.ckpt` (MOCA_base.ckpt, 345 MB) |

## Arquitectura y entrenamiento

MOCA se formula como un modelo de rectified flow que opera sobre representaciones de nubes de puntos. El modelo recibe fragmentos codificados por el VAE de formas de Hunyuan3D-2 (congelado y obtenido por separado) y aprende un campo de flujo que transforma las piezas dispersas en objetos ensamblados. La innovacion principal es el tratamiento conjunto del clustering de fragmentos (asignacion a objetos sin conocer su numero) y del ensamblaje geometrico dentro de un mismo marco generativo.

El checkpoint liberado corresponde a la epoca 275 del entrenamiento y es el que se evalua en el paper. Los detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset y el uso de tecnicas como RLHF o DPO no estan disponibles en la informacion proporcionada; el dataset de entrenamiento se publica por separado en el Hub (gradient-spaces/MOCA) y conserva las licencias de sus fuentes originales.

## Capacidades

- Agrupacion (clustering) de un conjunto de fragmentos 3D mezclados en objetos distintos, sin requerir el numero de objetos como entrada.
- Ensamblaje geometrico de cada grupo de fragmentos para reconstruir el objeto original.
- Procesamiento de nubes de puntos (point clouds) como representacion de entrada y salida.
- Manejo de escenarios de fractura y rotura de objetos (fracture assembly).
- Operacion sobre fragmentos codificados mediante un VAE de formas externo (Hunyuan3D-2).
- No dispone de capacidades de texto, vision 2D, audio, tool calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.

## Casos de uso

- Reconstruccion arqueologica: a partir de un conjunto de fragmentos ceramicos o liticos mezclados, MOCA agrupa las piezas por vasija u objeto y propone un ensamblaje, lo que acelera el trabajo de catalogacion en museos y yacimientos.
- Restauracion de patrimonio: dado un lote de fragmentos de una escultura o pieza danada, el modelo permite separar las piezas por objeto de origen y orientar la reconstruccion fisica antes de la intervencion manual.
- Reciclaje y gestion de residuos: en lineas de triaje donde llegan piezas rotas mezcladas, MOCA puede agrupar fragmentos por producto original para su reensamblaje o clasificacion.
- Fabricacion y control de calidad: ante piezas rotas durante el transporte, el modelo ayuda a identificar que fragmentos pertenecen al mismo componente y como encajan, facilitando la evaluacion de danos.
- Robotica de manipulacion: integrado en un pipeline de percepcion, MOCA puede alimentar a un brazo robotico con la agrupacion y las poses de ensamblaje de fragmentos dispersos sobre una mesa.
- Investigacion en vision 3D: sirve como base reproducible (checkpoint y dataset publicos) para experimentar con rectified flow aplicado a ensamblaje y clustering de nubes de puntos.
- Analisis forense: reconstruccion de objetos fragmentados en escenarios de investigacion donde es necesario recomponer piezas mezcladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper (arXiv 2612.13582) es la referencia para consultar las metricas de evaluacion del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 345 MB, por lo que el modelo en si es ligero, pero requiere ademas ejecutar el VAE de formas de Hunyuan3D-2, cuyo consumo adicional no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible. Por el tamano del checkpoint, es plausible que quepa en GPU de consumo, pero no se confirma en la documentacion.
- Cabe en GPU de consumo: no confirmado; depende del VAE externo y de la implementacion.
- Opciones de despliegue: el codigo oficial del repositorio de GitHub (GradientSpaces/MOCA) gestiona la descarga y ejecucion del checkpoint; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables aqui).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (ensamblaje y clustering de fragmentos 3D con rectified flow) ni sus especificaciones.

## Limitaciones y advertencias

- El codificador de fragmentos no esta incluido: es necesario obtener por separado el VAE de formas de Hunyuan3D-2 de Tencent, lo que anade una dependencia externa.
- La licencia del VAE de Hunyuan3D-2 (Tencent Hunyuan 3D 2.0 Community License) excluye expresamente la Union Europea, el Reino Unido y Corea del Sur, lo que limita el uso del pipeline completo en esas regiones aunque los pesos de MOCA sean Apache 2.0.
- El dataset de entrenamiento conserva las licencias de sus fuentes originales; es preciso revisar la dataset card antes de un uso comercial.
- Al ser un modelo de geometria 3D, no ofrece capacidades linguisticas ni de texto; no aplica el riesgo de alucinacion textual, pero si el de ensamblajes geometricamente incorrectos o agrupaciones erroneas.
- No se han publicado en la informacion disponible datos sobre sesgos, robustez ante ruido en las nubes de puntos ni limites de escalabilidad con muchos fragmentos.
- El checkpoint corresponde a una unica epoca (275); no se documentan variantes ni versiones alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/gradient-spaces/MOCA
- Paper: https://arxiv.org/abs/2612.13582
- Pagina del proyecto: https://moca-assembly.github.io/
- Codigo: https://github.com/GradientSpaces/MOCA
- Dataset: https://huggingface.co/datasets/gradient-spaces/MOCA
- VAE de formas de Hunyuan3D-2: https://github.com/Tencent-Hunyuan/Hunyuan3D-2
