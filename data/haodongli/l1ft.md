# haodongli/L1FT

## Resumen

L1FT (L₁ Fine-Tuning) es un metodo de ajuste fino para modelos de accion-mundo (World-Action Models, WAM) orientado a la prediccion de acciones roboticas en un solo paso. Lo desarrolla el autor haodongli en el marco del proyecto ASimpleWAM de Adobe Research, y se publica bajo licencia Apache 2.0 con el identificador `haodongli/L1FT`. El problema que resuelve es la lentitud de los metodos de difusion aplicados a politica robotica: en lugar de ejecutar un proceso iterativo de denoising de varios pasos en tiempo de inferencia, L1FT aplica un ajuste fino con perdida L₁ que permite predecir la accion en un unico paso de denoising, reduciendo la latencia de control.

El repositorio contiene checkpoints entrenados para dos suites de manipulacion robotica: LIBERO y RoboTwin 2.0. Para cada suite se publican tres variantes de arquitectura denominadas FastWAM, FasterWAM e ImageWAM, cada una con un fichero `model.pt` y un `fixed_noise.pt` (ruido fijo utilizado por el esquema de denoising de un paso). El pipeline declarado en Hugging Face es `robotics`, no generacion de texto: no se trata de un modelo de lenguaje, sino de un modelo de politica visuomotora.

El repositorio ocupa 176,5 GB, lo que indica pesos de gran tamano o multiples checkpoints empaquetados. La relevancia actual del trabajo radica en que los modelos de accion basados en difusion son precisos pero demasiado lentos para bucles de control a alta frecuencia; L1FT ataca directamente ese cuello de botella manteniendo el paradigma de denoising en entrenamiento pero colapsandolo a un paso en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-Action Model (WAM) basado en difusion con ajuste fino L₁ para denoising de un paso; variantes FastWAM, FasterWAM e ImageWAM |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la entrada son observaciones visuales y estado robotico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin interfaz de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), con ficheros `model.pt` y `fixed_noise.pt` por variante |
| Pipeline | robotics |
| Tamano del repositorio | 176,5 GB |
| Suites de entrenamiento | LIBERO y RoboTwin 2.0 |
| Variantes publicadas | FastWAM, FasterWAM, ImageWAM (x2 suites) |

## Arquitectura y entrenamiento

L1FT se construye sobre modelos de accion-mundo que combinan un modelo de mundo (prediccion de la dinamica visual) con un cabezal de politica que genera acciones mediante difusion. La innovacion central es el ajuste fino con una perdida L₁ sobre el objetivo de denoising: en lugar de muestrear multiples pasos de difusion en inferencia, el modelo aprende a mapear directamente el ruido fijo (`fixed_noise.pt`) a la accion objetivo en un solo paso. Esto convierte un proceso iterativo de N pasos en una unica evaluacion de red, con la consiguiente reduccion de latencia.

Se publican tres variantes de arquitectura: FastWAM, FasterWAM e ImageWAM, que presumiblemente difieren en el compromiso entre velocidad de inferencia y fidelidad de la representacion visual (ImageWAM sugiere un sesgo hacia entradas de imagen). El entrenamiento se realiza sobre dos benchmarks de manipulacion robotica: LIBERO (tareas de manipulacion en simulacion) y RoboTwin 2.0 (tareas bimanuales). No se dispone en la informacion proporcionada del numero de tokens, composicion del dataset, ni de si se empleo RLHF o DPO; en modelos de robotica estos conceptos no aplican del mismo modo que en LLM. Tampoco se detalla el esquema de entrenamiento (offline/online, imitation learning, numero de demostraciones).

## Capacidades

- Prediccion de acciones roboticas en un solo paso de denoising (one-step action prediction).
- Politica visuomotora para manipulacion: recibe observaciones visuales y estado del robot, y produce acciones de control.
- Modelado de mundo: prediccion de la dinamica visual del entorno (World-Action Model).
- Inferencia eficiente: eliminacion del bucle iterativo de difusion en tiempo de ejecucion.
- Evaluacion en dos suites: LIBERO y RoboTwin 2.0.
- Tres variantes de arquitectura para balancear velocidad y calidad (FastWAM, FasterWAM, ImageWAM).
- No dispone de capacidades de generacion de texto, codigo, matematicas, tool calling, agentes conversacionales ni multilingue, al no ser un modelo de lenguaje.
- No se documenta soporte de vision-lenguaje ni modo de razonamiento explicito.

## Casos de uso

- Control de manipulacion en simulacion con LIBERO: usar los checkpoints de la carpeta `LIBERO/` para evaluar politicas de manipulacion en las tareas estandar del benchmark, aprovechando la prediccion de un solo paso para reducir la latencia del bucle de control.
- Manipulacion bimanual en RoboTwin 2.0: emplear los checkpoints de `RoboTwin2.0/` para tareas cooperativas de dos brazos, donde la latencia baja es critica para la coordinacion entre efectores.
- Despliegue en robot real con requisitos de tiempo real: la prediccion en un paso de denoising permite frecuencias de control superiores a las de metodos de difusion iterativos, adecuada para bucles de control a decenas de hercios.
- Investigacion en eficiencia de modelos de accion: servir como linea base para comparar el coste de inferencia de difusion multi-paso frente a denoising de un paso bajo la misma arquitectura.
- Integracion en pipelines de imitation learning: usar los checkpoints como inicializacion para ajuste fino en nuevas tareas de manipulacion, aprovechando el esquema L₁ para mantener la inferencia rapida.
- Evaluacion comparativa de variantes: seleccionar entre FastWAM, FasterWAM e ImageWAM segun el presupuesto de computo disponible en el robot o en el servidor de inferencia.
- Prototipado de politicas en entornos simulados antes de transferencia a hardware, usando los ficheros `fixed_noise.pt` para reproducir exactamente el esquema de muestreo de un paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de tasas de exito en LIBERO ni en RoboTwin 2.0, ni comparativas numericas de latencia o throughput frente a metodos de difusion multi-paso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 176,5 GB, pero ese tamano incluye seis checkpoints (tres variantes en dos suites) mas ficheros de ruido fijo; el tamano por checkpoint individual no se especifica.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tipo de carga (modelos de accion visuomotores con backbone visual), se requeriria al menos una GPU con memoria suficiente para el checkpoint individual, pero no se aportan cifras.
- Cabe en GPU de consumo: no disponible; no se puede confirmar sin conocer el tamano por checkpoint.
- Opciones de despliegue: los pesos son PyTorch (`.pt`), por lo que el despliegue se haria con PyTorch directamente o mediante el repositorio de codigo asociado (ASimpleWAM). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible. El objetivo declarado del metodo es reducir la latencia frente a difusion multi-paso, pero no se aportan numeros.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (parametros, contexto, rendimiento o licencia) para construir una comparativa rigurosa. La unica referencia contextual es el propio marco ASimpleWAM de Adobe Research, del que L1FT es una variante de ajuste fino. Cualquier comparacion con otros modelos de politica robotica (por ejemplo, metodos de difusion de accion multi-paso) requeriria datos que no estan disponibles en esta ficha.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales; su unica salida son acciones roboticas.
- La model card es minima: no incluye detalles de arquitectura, numero de parametros, datos de entrenamiento ni resultados de evaluacion, lo que dificulta la reproducibilidad.
- El colapso a un solo paso de denoising puede reducir la calidad de la accion frente a difusion multi-paso; no se aportan datos que cuantifiquen esa perdida.
- Dependencia de `fixed_noise.pt`: el esquema de inferencia de un paso asume un ruido fijo concreto; usar otro ruido o modificar el muestreo puede degradar el rendimiento.
- Evaluacion limitada a dos suites simuladas (LIBERO y RoboTwin 2.0); no se documenta transferencia a robot real ni robustez ante condiciones fuera de distribucion.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene revisar las licencias de los datasets y backbones subyacentes, que no se detallan.
- El repositorio de 176,5 GB implica costes de almacenamiento y descarga considerables; no se indica que checkpoints son necesarios para cada caso de uso.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma, que no aplican en el sentido habitual de los LLM, pero tampoco se documentan sesgos de politica (por ejemplo, sesgo hacia las tareas de entrenamiento).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haodongli/L1FT
- Pagina del proyecto: https://haodong2000.github.io/L1FT/
- Video de demostracion: https://haodong2000.github.io/media/L1FT.mp4
- Paper en arXiv: https://arxiv.org/abs/2612.27170
- Repositorio de codigo (ASimpleWAM, Adobe Research): https://github.com/adobe-research/ASimpleWAM
