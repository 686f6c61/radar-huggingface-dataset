# BurnyCoder/atlas-mountaincar-world-model

## Resumen

atlas-mountaincar-world-model es un modelo del mundo (world model) de pequeno tamano entrenado para predecir el siguiente fotograma en rollouts del entorno MountainCar-v0 de Gymnasium. Lo desarrolla BurnyCoder como parte del proyecto "Atlas of Circuits & Manifolds", un catalogo de artefactos de interpretabilidad mecanicista que replican analisis publicados sobre la estructura interna de redes neuronales. No es un modelo de lenguaje ni un modelo generativo de proposito general: es un artefacto de investigacion disenado para estudiar como se representa el estado del entorno en el espacio latente.

El modelo combina un codificador convolucional que proyecta fotogramas de 64x64 a un latente de 64 dimensiones con LayerNorm, una incrustacion de accion de 16 dimensiones, una GRU de 64 unidades y decodificadores convolucionales que reconstruyen tanto el fotograma actual como el siguiente. Su interes reside en que permite reproducir el analisis de la manifold de posicion descrito por Goodfire en "The World Inside Neural Networks" y por Wurgaft et al. (arXiv:2605.05115, Apendice B), donde la posicion del coche aparece sobre una variedad unidimensional curva en el latente.

Es relevante ahora por su valor pedagogico y de replicacion: el propio autor advierte que la misma curva isometrica de posicion aparece en el codificador sin entrenar, de modo que esa propiedad no constituye evidencia de aprendizaje; es el estado recurrente el que aprende la velocidad. Esta honestidad metodologica lo convierte en una pieza util para cursos y talleres de interpretabilidad mecanica, no para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador convolucional (64x64 -> latente de 64 d con LayerNorm) + incrustacion de accion de 16 d + GRU-64 + decodificadores convolucionales (fotograma siguiente y actual) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo recurrente sobre secuencias de fotogramas; sin ventana declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision sobre pixeles, no procesa texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`mountain_car_world_model.pt`) + `config.json` |

## Arquitectura y entrenamiento

La arquitectura es un world model recurrente de tipo encoder-GRU-decoder. Un codificador convolucional transforma cada fotograma de 64x64 en un vector latente de 64 dimensiones normalizado con LayerNorm. La accion discreta se proyecta a una incrustacion de 16 dimensiones y se combina con el latente en una GRU de 64 unidades que mantiene el estado oculto. Dos cabezas decodificadoras convolucionales reconstruyen el fotograma actual y predicen el siguiente. El modelo se entrena con prediccion del siguiente fotograma sobre rollouts del entorno MountainCar-v0 de Gymnasium.

No se detalla en la informacion disponible el numero de tokens o pasos de entrenamiento, la composicion exacta del dataset (numero de episodios, politica de recogida de datos, semillas) ni si se aplicaron tecnicas de regularizacion o ajuste fino. La innovacion destacable no esta en la arquitectura, sino en el uso previsto: el modelo sirve como sustrato para analisis de interpretabilidad mecanicista, en concreto el estudio de variedades (manifolds) en el espacio latente. El autor senala que la posicion del coche se organiza en una variedad unidimensional curva en el latente, mientras que el estado recurrente captura la velocidad, y advierte que la geometria de posicion del codificador no depende del entrenamiento.

## Capacidades

- Prediccion del siguiente fotograma en secuencias de MountainCar-v0 a partir de fotogramas de 64x64 y acciones discretas.
- Reconstruccion del fotograma actual mediante un decodificador separado.
- Mantenimiento de estado recurrente (GRU de 64 unidades) para modelar dinamica temporal a corto plazo.
- Analisis de interpretabilidad: exposicion de un latente de 64 dimensiones apto para estudiar variedades de posicion y velocidad.
- Reproduccion de resultados de Goodfire y de Wurgaft et al. sobre geometria del latente.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni capacidades multilingues.

## Casos de uso

- Docencia en interpretabilidad mecanicista: usar el modelo como ejemplo minimo para ensenar como se extrae una variedad de posicion del latente de un world model, con la ventaja de que entrena y se ejecuta en CPU en segundos.
- Replicacion de resultados: reproducir el analisis del Apendice B de Wurgaft et al. (arXiv:2605.05115) y contrastarlo con la advertencia del autor sobre el codificador sin entrenar, lo que permite discutir que constituye evidencia de aprendizaje.
- Estudio de representaciones de velocidad: analizar el estado oculto de la GRU para caracterizar como se codifica la velocidad, un atributo que el autor confirma que si se aprende.
- Pruebas de metodologia de interpretabilidad: comparar tecnicas de analisis de variedades (PCA, Isomap, UMAP, analisis de curvatura) sobre un latente de dimension conocida y controlada.
- Generacion de material didactico: crear notebooks y figuras interactivas para la entrada "world-model" del atlas, aprovechando el visor web del proyecto.
- Experimentos de control en investigacion: servir como linea base de juguete para contrastar hipotesis sobre world models antes de escalar a entornos y arquitecturas mayores.
- Validacion de pipelines de entrenamiento: probar infraestructura de recogida de rollouts, entrenamiento y evaluacion de world models sin coste computacional significativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia; el modelo es de juguete (latente de 64 d, GRU-64, fotogramas de 64x64).
- GPU recomendadas: cualquiera; funciona en CPU sin problema. Una RTX 4090, A100 o H100 estan sobredimensionadas para este artefacto.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una GPU integrada moderna, y en CPU.
- Opciones de despliegue: PyTorch nativo cargando el `state_dict` con la clase de `src/atlas/entries/world_model.py`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera del orden de milisegundos por fotograma en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atlas-mountaincar-world-model | no disponible (muy pequeno) | no disponible | Prediccion de siguiente fotograma en MountainCar-v0 | MIT | Hugging Face + GitHub |
| World models de referencia de Dreamer (Hafner et al.) | millones a decenas de millones | no aplica | Control y prediccion en entornos diversos | codigo abierto (ver repositorio) | GitHub |
| World models de Ha y Schmidhuber (2018) | del orden de millones | no aplica | Prediccion y control en CarRacing y VizDoom | codigo abierto | GitHub |

No se dispone de datos de rendimiento comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor lo describe explicitamente como "tiny model trained on synthetic tasks, not for any downstream use".
- Entrenado unicamente en MountainCar-v0; no generaliza a otros entornos ni a imagenes naturales.
- La geometria de posicion observada en el codificador aparece tambien sin entrenar, por lo que no debe interpretarse como evidencia de aprendizaje; solo el estado recurrente aprende velocidad.
- No procesa texto ni lenguaje: no tiene capacidades multilingues ni de generacion de lenguaje.
- Riesgo de alucinacion no aplica en el sentido habitual, pero las predicciones de fotogramas pueden divergir rapidamente en horizontes largos por acumulacion de error.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo no es adecuado para produccion.
- Requiere reconstruir la clase del modelo desde el repositorio de GitHub; no hay pipeline declarado ni integracion con `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/atlas-mountaincar-world-model
- Repositorio de codigo: https://github.com/BurnyCoder/circuits-and-manifolds-from-mechanistic-interpretability-in-llms-and-other-models-atlas
- Entrada interactiva del atlas: https://burnycoder.github.io/circuits-and-manifolds-from-mechanistic-interpretability-in-llms-and-other-models-atlas/#/entry/world-model
- Articulo de Goodfire, "The World Inside Neural Networks": https://www.goodfire.com/research/the-world-inside-neural-networks
- Paper de Wurgaft et al.: https://arxiv.org/abs/2605.05115
