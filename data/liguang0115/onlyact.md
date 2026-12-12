# liguang0115/onlyact

## Resumen

OnlyAct es un conjunto de pesos publicado por Runjia Li y colaboradores (Universidad de Oxford, entre otras afiliaciones) que acompaña al articulo "OnlyAct: Extracting Action Representations from Foundation Models for World Models", presentado en NeurIPS 2026. El modelo no es un modelo de lenguaje, sino un extractor de representaciones de accion construido sobre el encoder de video V-JEPA 2 ViT-L de Meta. Su objetivo es obtener representaciones de accion latentes a partir de pares de fotogramas, sin necesidad de anotaciones de acciones, para alimentar modelos del mundo (world models) que predicen la evolucion de un video.

El repositorio contiene adaptadores LoRA (formato PEFT) para V-JEPA 2 ViT-L de unos 34 MB, una proyeccion fija aleatoria de 1024 a 640 dimensiones, y una serie de pesos auxiliares: latent action models reentrenados (AdaWorld y DreamDojo), pesos de cuatro modelos del mundo AdaWorld con distintas condiciones de accion, clasificadores de dinamica inversa para las metricas Follow en DMLab, Minecraft y Habitat, y un readout de movimiento forward para nuScenes. El peso total del repositorio es de 5,7 GB.

La relevancia del trabajo reside en que propone extraer la representacion de accion directamente de un modelo fundacional de video preentrenado, en lugar de entrenar un modelo de accion desde cero, lo que simplifica la cadena de entrenamiento de world models y mejora la transferibilidad de la senal de accion entre dominios. La licencia de los pesos es Apache 2.0, aunque los pesos del world model son adaptadores sobre AdaWorld, que a su vez deriva de Stable Video Diffusion, por lo que se aplican tambien las condiciones de Stability AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre V-JEPA 2 ViT-L (transformer de vision para video) con proyeccion fija 1024 -> 640 |
| Parametros totales | no disponible (adaptadores LoRA de 34 MB; el backbone V-JEPA 2 ViT-L se descarga aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa clips de video de 64 fotogramas a 256 px segun el backbone V-JEPA 2 ViT-L fpc64-256) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de video, no de texto) |
| Licencia | Apache 2.0 (pesos); condiciones adicionales de Stability AI por derivacion de Stable Video Diffusion; datasets de entrenamiento con licencias propias, algunos solo no comerciales |
| Formato de pesos | safetensors (adaptadores PEFT, latent action models, world models y clasificadores) |

## Arquitectura y entrenamiento

OnlyAct se construye sobre V-JEPA 2 ViT-L, un encoder de video basado en transformer que produce representaciones espacio-temporales de clips de 64 fotogramas a 256 px. Sobre este backbone se entrenan adaptadores LoRA que transforman las representaciones del encoder en representaciones de accion latentes, es decir, vectores que codifican el cambio entre dos fotogramas consecutivos. Una proyeccion fija aleatoria de 1024 a 640 dimensiones reduce la dimensionalidad de la salida antes de alimentar el world model. El entrenamiento se realiza a partir de pares de fotogramas, sin etiquetas explicitas de accion, lo que constituye la innovacion principal del metodo: la senal de accion se extrae del propio modelo fundacional de video.

El repositorio incluye tambien latent action models reentrenados (AdaWorld y DreamDojo) sobre los mismos pares de fotogramas, lo que permite comparar la calidad de las representaciones de accion de OnlyAct frente a metodos previos. Los world models incluidos son adaptadores sobre AdaWorld, un modelo del mundo basado en difusion (derivado de Stable Video Diffusion) que predice el siguiente fotograma condicionado por la accion latente. La evaluacion se realiza con clasificadores de dinamica inversa (metrica Follow) en DMLab, Minecraft y Habitat, y con un readout de movimiento forward en nuScenes. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre la composicion detallada del dataset en la informacion proporcionada.

## Capacidades

- Extraccion de representaciones de accion latentes a partir de pares de fotogramas de video, sin necesidad de anotaciones de accion.
- Generacion de condiciones de accion para modelos del mundo basados en difusion (AdaWorld), permitiendo predecir la evolucion de un video.
- Evaluacion de la calidad de las representaciones de accion mediante clasificadores de dinamica inversa en entornos de navegacion (DMLab, Minecraft, Habitat).
- Readout de movimiento forward en escenas de conduccion (nuScenes).
- Comparacion con latent action models alternativos (AdaWorld LAM, DreamDojo LAM) reentrenados sobre los mismos datos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo de vision y video, no un modelo de lenguaje.
- No dispone de capacidades multilingues ni de modo thinking.

## Casos de uso

- Investigacion en world models: OnlyAct proporciona representaciones de accion que pueden usarse como condicionamiento en modelos del mundo basados en difusion, permitiendo entrenar predictores de video sin etiquetas de accion. Es adecuado porque elimina la dependencia de anotaciones manuales de acciones.
- Evaluacion comparativa de latent action models: los pesos de AdaWorld LAM y DreamDojo LAM reentrenados permiten reproducir las tablas del paper y comparar metodos de extraccion de accion sobre los mismos pares de fotogramas.
- Robotica y aprendizaje por imitacion: las representaciones de accion extraidas de video pueden servir como senal de supervision para politicas de control, ya que capturan el cambio entre estados visuales sin requerir acciones ground truth.
- Navegacion en entornos simulados: los clasificadores de dinamica inversa para DMLab, Minecraft y Habitat permiten evaluar si las representaciones de accion capturan la direccion del movimiento en entornos 3D, util para agentes de navegacion.
- Analisis de escenas de conduccion: el readout de movimiento forward en nuScenes permite evaluar si las representaciones de accion codifican el avance del vehiculo, aplicable a sistemas de percepcion y prediccion de trayectorias.
- Reproducibilidad de resultados academicos: el repositorio incluye todos los pesos necesarios para reproducir las tablas del paper (adaptadores, LAMs, world models, clasificadores y estadisticas de estandarizacion), lo que facilita la verificacion independiente de los resultados.
- Prototipado de modelos del mundo en investigacion: los cuatro world models AdaWorld con distintas condiciones de accion (sin accion, AdaWorld LAM, DreamDojo LAM y OnlyAct) permiten experimentar con distintas senales de condicionamiento sin entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper referencia tablas (Tablas 1 a 4) con evaluaciones en DMLab, Minecraft, Habitat y nuScenes, pero los valores numericos no se incluyen en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los adaptadores LoRA de OnlyAct ocupan 34 MB y la proyeccion 2,6 MB, pero requieren cargar el backbone V-JEPA 2 ViT-L (descargado aparte desde `facebook/vjepa2-vitl-fpc64-256`), cuyo consumo de VRAM depende del tamano del modelo y de la resolucion de los clips (64 fotogramas a 256 px).
- Los world models AdaWorld (223-246 MB cada uno) se apoyan en Stable Video Diffusion, que requiere una GPU con VRAM considerable para inferencia de difusion.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del backbone y del modelo de difusion, se preve necesario al menos una GPU de gama alta (A100, H100 o RTX 4090), aunque no se confirma en la documentacion.
- Si cabe en consumer GPU: no disponible.
- Opciones de despliegue: el repositorio esta pensado para su uso desde el codigo de GitHub (`runjiali-rl/onlyact`), con descarga via `hf download` y verificacion de checksums SHA256. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OnlyAct | Adaptadores LoRA sobre V-JEPA 2 ViT-L para extraccion de acciones | Adaptadores de 34 MB + backbone ViT-L | Clips de 64 fotogramas a 256 px | Apache 2.0 (con condiciones de Stability AI) | Hugging Face + GitHub |
| AdaWorld LAM (reentrenado) | Latent action model | 1,9 GB | no disponible | Apache 2.0 (AdaWorld) | Incluido en el mismo repositorio |
| DreamDojo LAM (reentrenado) | Latent action model | 2,8 GB | no disponible | no disponible | Incluido en el mismo repositorio |
| V-JEPA 2 ViT-L | Encoder de video fundacional | no disponible | Clips de 64 fotogramas a 256 px | MIT | `facebook/vjepa2-vitl-fpc64-256` |

La comparacion se limita a los metodos incluidos en el propio repositorio, ya que no se dispone de datos de rendimiento de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de NLP.
- No se han publicado resultados numericos de benchmarks en la informacion disponible, por lo que no es posible verificar el rendimiento real frente a alternativas.
- La licencia Apache 2.0 de los pesos convive con las condiciones de Stability AI por la derivacion de Stable Video Diffusion en los world models, lo que puede restringir el uso comercial de esos pesos concretos.
- Varios datasets de entrenamiento y evaluacion tienen licencias solo para uso no comercial (segun el apendice del paper y el repositorio de GitHub), lo que afecta a la reproducibilidad comercial de los resultados.
- El backbone V-JEPA 2 ViT-L, el world model AdaWorld y el encoder OpenCLIP ViT-H-14 no se incluyen en el repositorio y deben descargarse de sus autores, con sus propias licencias.
- El repositorio cambio de nombre (de `justact` a `onlyact`) y los ficheros se renombraron el 2026-11-11; aunque los checksums son identicos, scripts antiguos que referencien los nombres anteriores pueden fallar.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero las predicciones del world model pueden divergir de la realidad en escenarios fuera de la distribucion de entrenamiento.
- No se dispone de informacion sobre sesgos, limitaciones de contexto o cobertura de dominios mas alla de los evaluados (DMLab, Minecraft, Habitat, nuScenes).

## Enlaces

- Hugging Face: https://huggingface.co/liguang0115/onlyact
- Codigo y evaluacion: https://github.com/runjiali-rl/onlyact
- Paper: https://arxiv.org/abs/2611.14420
- Pagina del proyecto: https://runjiali-rl.github.io/onlyact/
- Backbone V-JEPA 2 ViT-L: https://huggingface.co/facebook/vjepa2-vitl-fpc64-256
- World model AdaWorld: https://huggingface.co/Little-Podi/AdaWorld
