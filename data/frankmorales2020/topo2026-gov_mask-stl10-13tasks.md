# frankmorales2020/TOPO2026-gov_mask-STL10-13tasks

## Resumen

TOPO2026-gov_mask-STL10-13tasks es un adaptador pequeno entrenado sobre caracteristicas de imagen congeladas extraidas de `frankmorales2020/gemma-4-e4b-unesco-optimized` (estado oculto de 24 dimensiones, pooling medio enmascarado, prompt "Describe this image."). El adaptador se entrena de forma secuencial sobre 13 tareas binarias derivadas del conjunto STL-10, dentro del marco TOPO-2026 de aprendizaje continuo.

Su propuesta central es eliminar el olvido catastrofico por construccion: cada tarea posee las unidades del adaptador con las que fue entrenada (seleccionadas por utilidad de contribucion CBP y dimensionadas mediante grow-and-verify sobre validacion), y esas unidades se congelan despues. El ID de tarea selecciona el subconjunto correspondiente, de modo que cada tarea se ejecuta exactamente a traves de la red con la que se entreno. El autor reporta un olvido (FGT) de 0,00 % en test en las 5 semillas evaluadas.

Es relevante como referencia reproducible de aprendizaje continuo task-incremental con ancho total de solo 128 unidades, publicado con licencia Apache 2.0 y con un script de inferencia completo que descarga el modelo y el conjunto de test desde el Hub. La limitacion de alcance es explicita: el regimen es task-incremental y requiere conocer el ID de tarea en el momento de la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre caracteristicas congeladas de un modelo de vision-lenguaje (Gemma-4 E4B optimizado); estado oculto de 24, pooling medio enmascarado, ancho total de 128 unidades con mascara por tarea |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El modelo de caracteristicas se usa en 4 bits durante entrenamiento e inferencia; el adaptador no especifica cuantizacion propia |
| Idiomas soportados | no disponible (tarea de clasificacion de imagen; el prompt de texto es en ingles: "Describe this image.") |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en la informacion proporcionada (el script de uso carga safetensors desde el Hub) |

## Arquitectura y entrenamiento

El sistema no es un modelo de lenguaje generativo, sino un clasificador de imagenes en dos etapas. Primero, un modelo de caracteristicas congelado (`gemma-4-e4b-unesco-optimized`, cargado en 4 bits) procesa la imagen junto al prompt "Describe this image." y devuelve un estado oculto de dimension 24 tras pooling medio enmascarado. Segundo, un adaptador de 128 unidades en total recibe esas caracteristicas y produce la prediccion binaria de la tarea.

El entrenamiento es secuencial sobre 13 tareas binarias construidas a partir de STL-10. Para cada tarea, el metodo gov_mask asigna unidades del adaptador segun su utilidad de contribucion (CBP) y estima cuantas hacen falta mediante grow-and-verify sobre el conjunto de validacion; una vez fijadas, esas unidades se congelan. Como el ID de tarea determina que unidades se activan, cada tarea se evalua con la subred exacta con la que se entreno, lo que hace que el olvido sea nulo por construccion y no por regularizacion. El modelo publicado corresponde a la semilla 124, elegida por exactitud de validacion, y fue reentrenado en una NVIDIA L4 con el codigo, semilla, tasas de aprendizaje y ancho registrados en la ejecucion original.

## Capacidades

- Clasificacion binaria de imagenes en 13 tareas definidas sobre las clases de STL-10 (animales, vehiculos y subcategorias).
- Aprendizaje continuo task-incremental con olvido cero por construccion: cada tarea usa su propio subconjunto congelado de unidades.
- Inferencia con seleccion explicita de tarea mediante el ID (A-M); no hay inferencia task-free.
- Extraccion de caracteristicas de imagen a traves del modelo Gemma-4 E4B congelado en cuantizacion de 4 bits.
- Clasificacion de imagenes propias del usuario indicando la ruta y el ID de tarea (el script de ejemplo incluye `IMAGE_PATHS` e `IMAGE_TASK`).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni capacidades multilingues.

## Casos de uso

- Investigacion en aprendizaje continuo: el modelo sirve como linea base reproducible de olvido cero en regimen task-incremental, con tabla de 5 semillas y comparacion frente a packnet, clnp, replay, EWC, SI y backpropagation.
- Validacion de metodos de asignacion de unidades: permite comparar tecnicas de seleccion de subredes (gov_mask frente a gov_utility, packnet o clnp) sobre un banco de 13 tareas binarias con metricas de plasticidad y olvido.
- Prototipo de clasificacion de imagenes por atributos: las tareas cubren atributos como "animal vs vehiculo", "volador vs no volador", "mamifero vs no mamifero" o "carnivoro vs herbivoro", utiles para etiquetado por atributos en catalogos de imagen.
- Docencia y divulgacion: el script de inferencia descarga modelo y datos desde el Hub y reproduce las metricas de la model card en una GPU L4 en 10-20 minutos, lo que facilita replicar el experimento en Colab o Kaggle.
- Evaluacion de infraestructura de inferencia: el ejemplo sirve para medir el coste real de usar un modelo de caracteristicas de 4 bits (~10 GB de VRAM) como extractor en pipelines de vision.
- Prueba de concepto de clasificadores modulares: el esquema de mascara por tarea ilustra como servir multiples clasificadores binarios sobre un unico adaptador sin interferencia entre ellos.

## Benchmarks y rendimiento

Resultados de test del modelo publicado (semilla 124), exactitud balanceada por tarea:

| Tarea | Nombre | Test bal. acc. % |
|---|---|---|
| A | Animal vs Vehicle | 99,83 |
| B | Flying vs Non-Flying | 98,49 |
| C | Mammal vs Non-Mammal | 99,44 |
| D | Land vs Air/Water Vehicle | 98,91 |
| E | Carnivore vs Herbivore | 98,28 |
| F | Hoofed vs Non-Hoofed Mammal | 98,17 |
| G | Primate vs Other Mammal | 97,92 |
| H | Ship vs Other Vehicle | 99,08 |
| I | Cat vs Dog | 95,12 |
| J | Car vs Truck | 97,50 |
| K | Deer vs Horse | 97,75 |
| L | Airplane vs Bird | 99,94 |
| M | Quadruped Mammal vs Bird | 98,67 |

Agregado del modelo publicado: ACC 98,39 % y FGT 0,00 %. El autor indica que la semilla registrada en la tabla de 5 semillas obtuvo ACC 98,33 % y que la mayor diferencia por tarea es de 0,563 puntos, atribuida a no determinismo de punto flotante en GPU.

Comparativa de 5 semillas (123-127), test, exactitud balanceada en %:

| Metodo | Semillas | ACC | PLAST | FGT |
|---|---|---|---|---|
| gov_mask@auto | 5 | 98,36 ± 0,09 | 98,36 | 0,00 |
| packnet | 5 | 98,30 ± 0,14 | 98,30 | 0,00 |
| clnp | 5 | 98,12 ± 0,17 | 98,12 | 0,00 |
| gov_mask@512 | 5 | 98,16 ± 0,15 | 98,16 | 0,00 |
| replay | 5 | 96,59 ± 0,27 | 97,89 | 1,49 |
| gov_utility@512 | 5 | 96,88 ± 0,58 | 97,28 | 0,80 |
| ewc@512 | 5 | 94,12 ± 0,55 | 97,74 | 4,09 |
| si@512 | 5 | 92,37 ± 1,75 | 97,65 | 5,97 |
| bp@512 | 5 | 86,48 ± 1,64 | 97,89 | 12,48 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 10 GB en GPU CUDA para la prueba de inferencia completa, segun el propio script de la model card (modelo de caracteristicas en 4 bits mas el adaptador).
- GPU recomendadas: NVIDIA L4 es la referencia usada por el autor para reentrenamiento e inferencia; cualquier GPU CUDA con unos 10 GB o mas de memoria deberia ser suficiente.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo de 8 GB; el requisito declarado de ~10 GB deja fuera tarjetas de 8 GB y encaja con RTX 3060 de 12 GB, RTX 4070 Ti o superiores.
- Opciones de despliegue: el flujo documentado es Python con `torchvision`, `bitsandbytes`, `unsloth`, `safetensors` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de adaptador.
- Latencia y throughput: no disponibles. El autor estima 10-20 minutos en una L4 para procesar las 8.000 imagenes de test en modo completo.
- Requisito adicional: token de Hugging Face con acceso concedido al modelo de caracteristicas con control de acceso `frankmorales2020/gemma-4-e4b-unesco-optimized`; el token se lee de Colab Secrets, de la variable de entorno `HF_TOKEN` o de la sesion de `huggingface-cli login`.

## Comparativa con modelos similares

| Modelo / metodo | Parametros del adaptador | Contexto / alcance | ACC (5 semillas) | FGT | Licencia |
|---|---|---|---|---|---|
| gov_mask@auto (este modelo) | 128 unidades totales | Task-incremental, 13 tareas STL-10 | 98,36 ± 0,09 | 0,00 | Apache 2.0 |
| packnet | no disponible | Task-incremental | 98,30 ± 0,14 | 0,00 | no disponible |
| clnp | no disponible | Task-incremental | 98,12 ± 0,17 | 0,00 | no disponible |
| gov_mask@512 | 512 unidades | Task-incremental | 98,16 ± 0,15 | 0,00 | no disponible |
| replay | no disponible | Task-incremental con repeticion | 96,59 ± 0,27 | 1,49 | no disponible |

Los metodos comparados proceden de la propia tabla del autor; no se dispone de datos de terceros ni de otros adaptadores publicados con los que contrastar.

## Limitaciones y advertencias

- Alcance estrictamente task-incremental: el ID de tarea debe proporcionarse en inferencia. Sin ese ID el modelo no puede decidir que subred activar, por lo que no sirve para escenarios task-free.
- No es un modelo de lenguaje ni un modelo multimodal generativo: solo clasifica imagenes en las 13 tareas binarias definidas sobre STL-10.
- Dependencia de un modelo de caracteristicas con control de acceso: sin un token autorizado para `frankmorales2020/gemma-4-e4b-unesco-optimized` no se puede ejecutar el flujo de inferencia.
- Fragilidad del pipeline documentada por el autor: con versiones recientes de Unsloth/transformers, el cargador v2 devolvia la llamada al procesador sin tensor de imagen, el modelo veia solo el prompt y todas las tareas puntuaban 50,00 %. El script v3 corrige esto y detiene la ejecucion si las caracteristicas se alejan de las de entrenamiento (desviacion estandar estandarizada lejos de 1).
- Reproducibilidad numerica: se observan diferencias de hasta 0,563 puntos por tarea entre GPUs o versiones de librerias por no determinismo de punto flotante.
- Orden de importacion obligatorio: Unsloth debe importarse antes que transformers, y se recomienda una sesion o kernel nuevos.
- Rendimiento desigual entre tareas: "Cat vs Dog" (95,12 %) y "Car vs Truck" (97,50 %) son las tareas mas dificiles, frente a "Airplane vs Bird" (99,94 %).
- Sesgos conocidos y riesgo de alucinacion: no disponibles. Al ser un clasificador binario cerrado, no hay generacion de texto libre ni riesgo de alucinacion en el sentido habitual, pero si posible sesgo heredado de las caracteristicas congeladas y de las etiquetas de STL-10.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo de caracteristicas subyacente esta sujeto a control de acceso y a sus propios terminos, que no se detallan en la informacion disponible.
- El repositorio figura con 0 descargas, 0 likes y un tamano de 0,0 GB en el momento de la consulta, lo que sugiere un uso muy limitado y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frankmorales2020/TOPO2026-gov_mask-STL10-13tasks
- Modelo de caracteristicas (con control de acceso): https://huggingface.co/frankmorales2020/gemma-4-e4b-unesco-optimized
- Articulo del autor: https://medium.com/ai-simplified-in-plain-english/eliminating-catastrophic-forgetting-across-task-incremental-and-task-free-continual-learning-a74ef9236271
