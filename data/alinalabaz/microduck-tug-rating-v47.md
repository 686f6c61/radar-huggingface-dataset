# alinalabaz/microduck-tug-rating-v47

## Resumen

`alinalabaz/microduck-tug-rating-v47` es una política de control para robótica de simulación publicada en Hugging Face el 27 de diciembre de 2026. Se trata de un único fichero ONNX que acepta 61 observaciones y produce 14 acciones, diseñado exclusivamente como entrada para el concurso Tug of War de la Microduck Arena de Pollen Robotics. No es un controlador para un robot físico: la propia model card lo advierte de forma explícita.

Su funcionamiento combina dos mecanismos. Para las cinco rondas de calificación, la política reconoce la pose inicial a partir de los ángulos articulares y reproduce cintas de acciones en bucle abierto, indexadas por la acción emitida en el paso anterior. Para cualquier otra ronda (en particular, todas las de la copa, que parten de una semilla aleatoria secreta), actúa la red neuronal ajustada por refuerzo desde el primer paso. El resultado declarado es una puntuación de calificación de 169,007357 cm, ligeramente superior a la de `tug-rating-v46` (169,007329 cm) y a la del líder previo, `tug-r142 search remix` de jrubiosainz (169,007330 cm).

La relevancia de esta publicación es acotada pero ilustrativa: muestra el ecosistema de remezclas encadenadas y búsqueda local sobre políticas de tamaño reducido que se ha formado alrededor de la Microduck Arena, con contribuciones sucesivas de varios autores (DenRakEiw, rumezhak, jrubiosainz y el propio alinalabaz) sobre una misma red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de cuatro capas exportada a ONNX (no se detalla el tipo de capa ni las funciones de activacion) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: politica de control con 61 observaciones de entrada y 14 acciones de salida por paso |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de control robotic, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX |
| Libreria | `microduck` |
| Pipeline | `robotics` |
| Tamano del repositorio | 0,0 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-27T03:52:44Z |
| Fecha de actualizacion | 2026-12-27T03:52:47Z |

## Arquitectura y entrenamiento

La red tiene cuatro capas y procede de una cadena de ajustes sucesivos. El punto de partida del componente de copa es `rumezhak/microduck-tug-cup7-tug14-search-own` en la revision `916771bd`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` en `b4d99d68`: de este ultimo tomó las capas ocultas y la escala de observaciones, mientras que rumezhak reajusto la ultima capa y la media del normalizador. Sobre ese punto de partida, alinalabaz ejecuto siete rondas de ajuste fino por aprendizaje por refuerzo contra el campo de la copa, una detras de otra. El cambio maximo sobre cualquier peso fue de 0,088 y el cambio tipico de 0,01; el normalizador de observaciones queda intacto.

El entrenamiento del componente de calificacion no es de red, sino de busqueda local sobre cintas de acciones grabadas. Cada una de las cinco cintas proviene de una publicacion de jrubiosainz (revisiones `8ae7ee9a`, `c2ac8758`, `7791fff0`, `5b13eda1` y `9dbd36d5`), y alinalabaz aplico busqueda local encima con ganancias de entre 0,00000 y 0,00014 cm. La red interna es identica, respuesta por respuesta, a la de `tug-rating-v46`, por lo que el comportamiento en una ronda de copa coincide con el de esa version. El modelo declara 34 modelos base en la metainformacion, todos ellos de la familia microduck-tug y microduck-git-pull-force, con relacion de fusión (`merge`).

## Capacidades

- Generacion de acciones de control: mapea 61 observaciones a 14 acciones discretas o continuas por paso (la model card no especifica el rango).
- Reconocimiento de la ronda de calificacion: identifica la pose inicial por los angulos articulares y reproduce la cinta correspondiente, sincronizada por la accion anterior.
- Politica general de tiron (tug): en cualquier otra ronda, actua la red ajustada desde el primer paso.
- Ejecucion en simulacion: encapsula tanto la logica de repeticion de cintas como la politica neuronal en un unico fichero ONNX.
- No dispone de capacidades de lenguaje, vision, audio, razonamiento simbolico, tool calling ni uso de agentes.

## Casos de uso

- Competicion en Microduck Arena: el caso de uso previsto es servir como participante del concurso Tug of War, tanto en las rondas de calificacion como en las de copa.
- Evaluacion comparativa de politicas de control: al exponer una puntuacion numerica de calificacion (169,007357 cm), permite medir la ganancia de cada ajuste sobre los modelos base.
- Investigacion en busqueda local sobre cintas de acciones: el componente de calificacion documenta una tecnica de optimizacion en bucle abierto con ganancias marginales medibles (hasta 0,00014 cm), util como referencia metodologica.
- Estudio de fusiones encadenadas de redes pequenas: la cadena de 34 modelos base y siete rondas de RL sobre cuatro capas sirve para analizar la deriva de pesos en ajustes incrementales (maximo 0,088).
- Benchmark de despliegue ONNX en entornos de simulacion: al ser un unico fichero ONNX, es adecuado para probar tuberias de inferencia ligera en el bucle de simulacion.
- Docencia sobre politicas de refuerzo en robótica simulada: el modelo y su model card detallada permiten ilustrar el ciclo publicar-remexclar-optimizar de la comunidad microduck.

## Benchmarks y rendimiento

Los únicos datos numericos publicados son las puntuaciones de las cinco rondas de calificacion y el resultado agregado. No hay benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque no es un modelo de lenguaje.

| Metrica | Valor en este modelo | Valor en `tug-rating-v46` | Valor en `tug-r142 search remix` (jrubiosainz) |
|---|---|---|---|
| Puntuacion de calificacion | 169,007357 cm | 169,007329 cm | 169,007330 cm |
| Ronda seed 1 | 169,05892 cm | no disponible | no disponible |
| Ronda seed 2 | 169,12681 cm | no disponible | no disponible |
| Ronda seed 3 | 168,82381 cm | no disponible | no disponible |
| Ronda seed 4 | 169,46926 cm | no disponible | no disponible |
| Ronda seed 5 | 168,55799 cm | no disponible | no disponible |

La model card indica ademas que la entrada "Tug Norris" de GinDuck del 2026-12-13 puntua las mismas cinco rondas de calificacion que `rocm-2c9884b2` de jrubiosainz, aunque no se aportan las cifras concretas.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repositorio se reporta como 0,0 GB y no se publica el numero de parametros; una red de cuatro capas con 61 entradas y 14 salidas ocuparia previsiblemente muy pocos megabytes en ONNX.
- GPU recomendadas: no disponibles. Por el formato ONNX, la inferencia puede ejecutarse en CPU o en cualquier GPU con runtime ONNX sin requisitos especiales.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo e incluso en CPU, segun el tamano implicito del modelo.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) como unica via documentada; la libreria declarada es `microduck`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card no publica tiempos por paso ni frecuencia de control.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada-salida | Puntuacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v47` | Red de 4 capas en ONNX + cintas de calificacion | 61 observaciones / 14 acciones | 169,007357 cm | no disponible | Publico en HF, 0 descargas |
| `alinalabaz/microduck-tug-rating-v46` | Misma red (identica) | 61 / 14 | 169,007329 cm | no disponible | Publico en HF |
| `jrubiosainz/microduck-tug-r142-bcd94569` | Politica microduck (base de la cinta seed 4) | 61 / 14 | 169,007330 cm (segun la card de v47) | no disponible | Publico en HF |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Punto de partida de la red de copa | 61 / 14 | no disponible | no disponible | Publico en HF, revision `916771bd` |
| `DenRakEiw/microduck-songkran-duck-tug14` | Origen de capas ocultas y escala | 61 / 14 | no disponible | no disponible | Publico en HF, revision `b4d99d68` |

Todas las alternativas comparables pertenecen a la misma familia microduck-tug y comparten interfaz y proposito. No se dispone de informacion sobre licencias de ninguno de los modelos citados.

## Limitaciones y advertencias

- Uso exclusivamente en simulacion: la model card afirma literalmente que no es un controlador para un robot real. No debe desplegarse en hardware fisico.
- Dependencia de las cintas: las cinco rondas de calificacion son grabaciones en bucle abierto que solo se disparan si la pose inicial coincide; en rondas con semilla aleatoria (todas las de copa) nunca se activan.
- Rendimiento en copa identico a la version anterior: segun el autor, la red subyacente es la de `tug-rating-v46` respuesta por respuesta, por lo que la mejora declarada se limita a las cintas de calificacion (ganancia maxima de 0,00014 cm).
- Sin licencia declarada: el campo de licencia figura como no disponible, lo que impide determinar si el uso comercial esta permitido.
- Sin informacion de sesgos ni evaluacion externa: al no ser un modelo de lenguaje, no aplican sesgos de lenguaje, pero tampoco hay estudio de robustez frente a perturbaciones del entorno.
- Riesgo de sobreajuste al campo de la copa: las siete rondas de RL se ejecutaron contra el campo de la copa concreto del concurso, por lo que la generalizacion a otros entornos no esta avalada.
- Repositorio vacio o minimo: 0,0 GB y 0 descargas en el momento de la consulta; conviene verificar que el fichero ONNX este efectivamente disponible antes de integrarlo.
- Metainformacion muy ruidosa: 34 modelos base y etiquetas duplicadas, lo que dificulta trazar la procedencia exacta de los pesos sin consultar las fichas de cada antecesor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v47
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Origen de capas y escala: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente de la cinta seed 1: https://huggingface.co/jrubiosainz/microduck-tug-r121-e6a4763f
- Fuente de la cinta seed 2: https://huggingface.co/jrubiosainz/microduck-tug-r106-119bd6f7
- Fuente de la cinta seed 3: https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d
- Fuente de la cinta seed 4: https://huggingface.co/jrubiosainz/microduck-tug-r142-bcd94569
- Fuente de la cinta seed 5: https://huggingface.co/jrubiosainz/microduck-tug-r79-c0ff0158
- Referencia de puntuacion en el campo de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Version anterior citada: https://huggingface.co/alinalabaz/microduck-tug-rating-v46
