# herrickfung/RTNet

## Resumen

RTNet es una red neuronal bayesiana orientada a la clasificación de imágenes que, además de la etiqueta predicha, devuelve tiempo de reacción (RT), confianza y evidencia acumulada. El modelo está desarrollado por Herrick Fung (con trabajos asociados del laboratorio de Dobromir Rahnev) y se publica en el repositorio `herrickfung/RTNet` con 60 instancias preentrenadas en MNIST y otras 60 instancias en Ecoset10, un subconjunto de 10 clases de Ecoset (RGB: house, car, phone, bed, bridge, flower, train, cat, elephant, knife).

Su relevancia no es tanto el rendimiento como clasificador de imágenes, sino su papel como modelo computacional de la toma de decisiones perceptual humana: reproduce firmas de comportamiento como la relación entre precisión y tiempo de reacción, o entre confianza y evidencia. Eso lo convierte en una herramienta para ciencia cognitiva y neurociencia computacional, y en un banco de pruebas para mecanismos de decisión con umbral ("threshold") en sistemas de IA.

Las entradas se procesan a resolución 227x227 y el modelo se carga mediante la librería `rtnet` (instalable desde GitHub) sobre PyTorch, con pesos en formato safetensors. El método `decide(images, threshold=...)` devuelve las cuatro salidas y controla el criterio de parada mediante el umbral de evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal bayesiana para clasificacion de imagenes con mecanismo de decision (salidas: choice, RT, confidence y evidence); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 227x227) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

RTNet es una red neuronal bayesiana que implementa un proceso de acumulacion de evidencia con umbral de parada: en lugar de emitir solo una distribucion sobre clases, el modelo acumula evidencia hasta alcanzar un umbral configurable y devuelve la clase elegida (`choice`), el tiempo de reaccion estimado (`rt`, función del numero de pasos de acumulacion), la `confidence` y la propia `evidence`. El detalle exacto de capas, numero de parametros y tipo de bloque convolucional no esta disponible en la informacion proporcionada.

El entrenamiento se realizo por separado sobre dos conjuntos: MNIST (digitos manuscritos en escala de grises, 10 clases, normalizacion (0.1307, 0.3081)) y Ecoset10 (imagenes RGB de 10 clases de Ecoset, normalizacion ImageNet (0.485, 0.456, 0.406), (0.229, 0.224, 0.225)). En ambos casos se publican 60 instancias independientes del modelo (`load_pretrained("mnist", i)` y `load_pretrained("ecoset10", i)` con `i` entre 0 y 59), lo que permite estudiar diferencias individuales entre redes, en linea con el articulo de 2026 de Fung, Murty y Rahnev sobre como las diferencias individuales en redes artificiales capturan diferencias de comportamiento humano. No se informa del numero de tokens ni del uso de RLHF/DPO (no aplicable); el trabajo relacionado (Rafiei et al., 2024, *Nature Human Behaviour*) documenta que RTNet reproduce firmas del comportamiento perceptivo humano.

## Capacidades

- Clasificacion de imagenes en 10 clases, con dos variantes: MNIST (escala de grises) y Ecoset10 (RGB).
- Salida de tiempo de reaccion (`rt`) derivada de la acumulacion de evidencia hasta el umbral.
- Estimacion de confianza (`confidence`) y evidencia acumulada (`evidence`) como parte de la decision.
- Umbral de decision configurable (`threshold=3` en el ejemplo de MNIST, `threshold=8` en el de Ecoset10), que intercambia precision por tiempo/computo.
- 60 instancias preentrenadas por dataset, pensadas para modelar variabilidad individual.
- No dispone de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision generativa, audio ni modo "thinking".

## Casos de uso

- Modelado de comportamiento perceptual humano: ejecutar las 60 instancias y comparar sus curvas de precision, RT y confianza con datos de sujetos humanos para estudiar diferencias individuales, objetivo central de los articulos asociados.
- Validacion de firmas cognitivas: comprobar en laboratorio si el modelo reproduce relaciones canonicas (por ejemplo, mayor RT a mayor dificultad o mayor confianza a mayor evidencia) antes de usar un paradigma en estudios con humanos.
- Simulacion de tareas de decision con criterio variable: ajustar el `threshold` para generar predicciones con distinto compromiso velocidad-exactitud, util para calibrar modelos cognitivos frente a consignas experimentales.
- Ensenanza e investigacion en neurociencia computacional: el ejemplo de uso con MNIST permite reproducir los experimentos de Rafiei et al. (2024) con unas pocas lineas de Python y datasets publicos.
- Evaluacion de mecanismos de confianza en IA: usar `confidence` y `evidence` como referencia de un modelo bayesiano explicito al disenar sistemas que necesiten deteccion de incertidumbre (por ejemplo, comparar frente a heuristicas de softmax en clasificadores convencionales).
- Clasificacion de imagenes de 10 clases en prototipos academicos: para MNIST o para las 10 categorias de Ecoset10 (house, car, phone, bed, bridge, flower, train, cat, elephant, knife) en pipelines de investigacion, con la ventaja de obtener confianza y coste computacional estimado junto a la etiqueta.
- Analisis de calibracion: emplear la confianza devuelta por el modelo para estudiar curvas de calibracion y contrastarlas con las humanas en tareas de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el tamano del repositorio es de 54,2 GB, lo que se explica por almacenar 120 instancias de modelo (60 de MNIST y 60 de Ecoset10). Cada instancia individual no tiene tamano publicado, por lo que no puede estimarse con fiabilidad.
- GPU recomendadas: no disponible. Por el tipo de tarea (clasificacion de imagenes a 227x227 en 10 clases) es previsible que una sola instancia quepa en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no disponible (sin cifras de parametros no puede determinarse).
- Opciones de despliegue: carga nativa via `pip install git+https://github.com/herrickfung/RTNet.git` y `rtnet.load_pretrained(...)`; los pesos estan en safetensors y el modelo usa PyTorch. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste de inferencia depende del umbral de decision, ya que el modelo acumula evidencia hasta alcanzarlo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RTNet (MNIST / Ecoset10) | Red bayesiana con salida de RT y confianza | no disponible | Imagenes 227x227 | Sin benchmarks publicados en la informacion disponible | MIT | Hugging Face (herrickfung/RTNet) y GitHub |
| Clasificadores CNN convencionales para MNIST/Ecoset10 | Red neuronal determinista | no disponible en esta ficha | Imagenes de entrada variable | no disponible | segun modelo | multiples |
| Modelos bayesianos de decision cognitiva (DDM/evidencia) | Modelos generativos de decision | no aplicable | datos de tareas | no disponible | no disponible | bibliotecas de modelado cognitivo |

No se dispone de datos comparativos verificados en la informacion proporcionada; los modelos alternativos citados se incluyen solo como categorias de referencia, sin cifras confirmadas.

## Limitaciones y advertencias

- Es un modelo de investigacion en ciencia cognitiva, no un clasificador de imagen genérico de proposito general: solo cubre 10 clases de MNIST o 10 clases de Ecoset10, y no sirve para categorias fuera de ese conjunto.
- Sin resultados de benchmarks publicados en la informacion disponible: no hay evidencia de exactitud frente a alternativas en MNIST o Ecoset10.
- No se detallan sesgos conocidos; los sesgos derivaran de los datos de MNIST y Ecoset, no auditados en la model card.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de sobreconfianza, ya que la salida `confidence` es una prediccion del modelo bayesiano y no una garantia de correccion.
- No hay informacion sobre idiomas ni contexto textual porque el modelo no procesa texto.
- Licencia MIT: permite uso comercial con atribucion y conservacion del aviso de copyright; sin embargo, el uso academico requiere citar Fung et al. (2026), Rafiei et al. (2024) y Shekhar et al. (2025) segun la model card.
- Requiere fijar el umbral (`threshold`) segun el dataset; el ejemplo usa 3 para MNIST y 8 para Ecoset10, y un umbral mal elegido altera RT y decision.
- El repositorio ocupa 54,2 GB por las 120 instancias, lo que puede suponer un problema de descarga y almacenamiento en entornos de investigacion.
- El codigo debe instalarse desde GitHub (`pip install git+https://github.com/herrickfung/RTNet.git`), no como paquete publicado en PyPI; no hay garantia de compatibilidad de versiones futuras de PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/herrickfung/RTNet
- GitHub: https://github.com/herrickfung/RTNet
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
- Dataset Ecoset (kietzmannlab): https://huggingface.co/datasets/kietzmannlab/ecoset
- Articulo Ecoset: https://doi.org/10.1073/pnas.2011417118
- Fung, H., Murty, N. A. R., & Rahnev, D. (2026), bioRxiv: https://www.biorxiv.org/content/10.64898/2026.02.10.705061 y https://doi.org/10.64898/2026.02.10.705061
- Rafiei, F., Shekhar, M., & Rahnev, D. (2024), *Nature Human Behaviour*: https://doi.org/10.1038/s41562-024-01914-8
- Shekhar, M., Fung, H., Saxena, K., Rafiei, F., & Rahnev, D. (2025), *PLOS Computational Biology*: https://doi.org/10.1371/journal.pcbi.1013827
- Contacto: herrickfung@gmail.com
