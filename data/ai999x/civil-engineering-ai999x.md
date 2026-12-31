# AI999X/civil-engineering-ai999x

## Resumen

`civil-engineering-ai999x` es un solver de ingenieria civil empaquetado como artefacto para Hugging Face por el autor AI999X. No es un modelo de lenguaje con pesos neuronales: la model card lo describe como un "motor compilado" que resuelve 88 calculos repartidos en 7 temas (hidraulica de tuberias y canales abiertos, hidrologia, flujo subterraneo, mecanica de suelos y cimentaciones, redes de agua y topografia). El repositorio ocupa 0,1 GB y la libreria declarada es `civil-engineering-ai999x`.

La propuesta central es la trazabilidad: cada calculo devuelve su formula, sus pasos intermedios y sus unidades, y cuando falta un dato o este fuera de rango el motor devuelve una explicacion en lenguaje natural en lugar de un numero. Se distribuye en cuatro formatos (aplicacion de escritorio para Windows y Linux, linea de comandos, version de navegador y paquete de Python para 3.10 o superior) y funciona en local sin conexion.

Es relevante como referencia de un patron creciente en Hugging Face: artefactos de dominio especifico, deterministas y verificables, etiquetados como "question-answering" y model cards con `model-index`, pero que no siguen la ruta clasica de transformers. Su interes practico esta en la reproducibilidad (el autor declara respuestas identicas en Windows y Linux, con Python 3.10-3.14) y no en capacidades generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de calculo compilado (Rust, segun la etiqueta `rust`) con envoltorio en Python; no es una red neuronal transformer |
| Parametros totales | no disponible (el recuento de parametros del repo esta sin verificar y el autor advierte de que no debe inferirse el tamano de pesos a partir de el) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (no hay ventana de contexto conversacional) |
| Tipos de cuantizacion | no aplica (no hay pesos que cuantizar) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible; se distribuye como binarios de escritorio y CLI (ZIP y tar.gz), paquete de Python y version web, no como safetensors ni GGUF |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni proceso de entrenamiento en el sentido habitual. La model card describe "un motor compilado" que implementa 88 calculos con su ecuacion, sus pasos y sus unidades, y que devuelve una explicacion razonada cuando una entrada falta o cae fuera de rango. Las etiquetas del repositorio apuntan a formulas conocidas del dominio: Manning, salto hidraulico, vertederos, Hazen-Williams, Hardy Cross, hidrograma unitario, frecuencias de avenida, Theis, consolidacion, capacidad portante y empuje de tierras. En Windows y Linux x86-64 la instalacion de Python instala el mismo motor compilado; en macOS y ARM instala una version en Python puro con las mismas respuestas.

El apartado de entrenamiento no aplica. El autor declara una evaluacion sobre un conjunto de "respuestas doradas" con 566 preguntas documentadas, ejecutada en Windows y Linux con Python 3.10-3.14, con una precision declarada de 1,0. El campo `verified` de esa metrica figura como `false`, es decir, el resultado es declarado por el autor y no esta verificado de forma independiente. No se documentan tokens de entrenamiento, composicion de datos, RLHF ni DPO porque no hay fase de entrenamiento (la etiqueta `zero-hallucination` alude a la naturaleza determinista del motor, no a un mecanismo de alineamiento).

## Capacidades

- Resolucion de calculos de ingenieria civil en 7 temas y 88 procedimientos, con formula, pasos y unidades.
- Hidraulica de canales abiertos: descarga por Manning en canales rectangulares, salto hidraulico, vertederos.
- Hidraulica de tuberias y redes de agua: Hazen-Williams y reparto de caudales por Hardy Cross.
- Hidrologia: convolucion de hidrograma unitario, frecuencias de avenida y periodo de retorno para un riesgo aceptable en una vida util de diseno.
- Geotecnia: asentamiento por consolidacion primaria de arcilla normalmente consolidada, capacidad portante y empuje activo de Coulomb con trasdos inclinado.
- Flujo subterraneo: descenso (drawdown) mediante la solucion de Theis en torno a un pozo de bombeo.
- Topografia: elementos de una curva circular horizontal simple.
- Diagnostico de entradas: explica la causa cuando un dato falta o esta fuera de rango, en lugar de emitir un valor.
- Ejecucion local sin conexion, con interfaz de escritorio, CLI, navegador y API de Python.
- No dispone de generacion de texto libre, tool calling, razonamiento multi-paso abierto, vision, audio ni soporte multilingue (solo ingles).

## Casos de uso

- Comprobacion de resultados de hojas de calculo: el motor devuelve formula, pasos y unidades de, por ejemplo, la descarga de Manning en un canal rectangular, lo que permite auditar una hoja de calculo frente a una referencia exacta y reproducible.
- Docencia y autoaprendizaje de hidraulica: las 88 rutinas muestran el desarrollo intermedio, no solo el resultado, de modo que el estudiante puede verificar cada sustitucion numerica.
- Dimensionado preliminar de redes de distribucion de agua: el metodo de Hardy Cross con Hazen-Williams permite repartir caudales en redes malladas antes de pasar a un modelo hidraulico completo.
- Estudios de hidrologia de diseno: la convolucion de hidrograma unitario y el calculo de periodo de retorno para un riesgo aceptable en la vida util sirven para dimensionar obras de drenaje con criterios basicos.
- Evaluacion geotecnica de cimentaciones superficiales: consolidacion primaria de arcilla y capacidad portante dan una primera estimacion reproducible con trazabilidad de cada paso.
- Bombeo y ensayos de acuiferos: el descenso de Theis en torno a un pozo permite ajustar caudales de explotacion y estimar la afeccion en pozos cercanos.
- Trazado vial basico: el calculo de elementos de una curva circular horizontal sirve para el replanteo preliminar de alineaciones.
- Integracion en pipelines internos: el paquete de Python y la CLI `civil-engineering` permiten incorporar comprobaciones automatizadas en scripts de validacion, sin dependencia de red.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card:

| Tarea | Conjunto de evaluacion | Metrica | Valor | Nota |
|---|---|---|---|---|
| Question answering de ingenieria civil | Golden answers (566 preguntas documentadas, Windows + Linux, Python 3.10-3.14) | Exactitud (accuracy) | 1,0 | Descripcion: "identical on every platform"; `verified: false` |

No se han publicado otros resultados de benchmarks en la informacion disponible. No hay comparacion con modelos externos en los datos proporcionados.

## Requisitos de hardware

- No requiere GPU: es un motor de calculo determinista, no un modelo de pesos.
- VRAM estimada: no aplica.
- CPU: x86-64 en Windows y Linux para el motor compilado; en macOS y ARM se instala una version en Python puro con las mismas respuestas.
- Tamano del repositorio: 0,1 GB.
- Entorno de ejecucion: Python 3.10 o superior para el paquete `civil-engineering-ai999x`, a traves de `pip`.
- Opciones de despliegue: aplicacion de escritorio (Windows, Linux), CLI `civil-engineering`, version de navegador en la pagina del modelo y biblioteca de Python. No procede vLLM, llama.cpp, Ollama ni TGI al no existir pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables documentados en la informacion proporcionada. Los artefactos con los que se solaparia (bibliotecas de calculo hidraulico y geotecnico, hojas de calculo con formulas, solvers de elementos finitos) no forman parte de los datos recibidos, por lo que no se ofrece tabla comparativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona sobre problemas fuera de su catalogo de 88 calculos y no admite instrucciones abiertas.
- Cobertura cerrada: cualquier problema que no corresponda a uno de los 88 procedimientos de los 7 temas no se resuelve.
- Unico idioma soportado: ingles. Las entradas y explicaciones en castellano no estan garantizadas.
- La metrica de precision 1,0 proviene de un conjunto de 566 preguntas definido por el propio autor y marcado como no verificado (`verified: false`), con lo que no sirve como evidencia independiente de calidad.
- Sin verificacion de codigo de terceros en la informacion disponible; el uso en produccion deberia acompanarse de validacion propia de los resultados frente a normativas locales.
- Las especificaciones de parametros del repositorio estan sin verificar y el autor desaconseja inferir tamano de modelo o requisitos de VRAM a partir de ellas.
- Licencia Apache 2.0: uso comercial y modificacion permitidos con cumplimiento de atribucion y avisos. Conviene revisar el fichero LICENSE del repositorio por si anade terminos.
- La model card declara `inference: false`; la integracion con servidores de inferencia gestionados no esta habilitada.

## Enlaces

- Hugging Face: https://huggingface.co/AI999X/civil-engineering-ai999x
- Pagina del modelo y demo en navegador: https://www.ai999x.com/models/civil-engineering-ai999x/
- Aplicacion de escritorio, Windows: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-civil-engineering-1.6.8-windows-x86_64.zip
- Aplicacion de escritorio, Linux: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-civil-engineering-1.6.8-linux-x86_64.tar.gz
- Linea de comandos, Windows: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-cli-1.6.8-windows-x86_64.zip
- Linea de comandos, Linux: https://github.com/AI999X/ai999x-desktop/releases/download/v1.6.8/ai999x-cli-1.6.8-linux-x86_64.tar.gz
- Video de demostracion: https://www.ai999x.com/?ax_shot=civil-engineering-ai999x/clip.mp4
