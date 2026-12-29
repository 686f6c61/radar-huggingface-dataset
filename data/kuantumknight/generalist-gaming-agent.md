# KuantumKnight/generalist-gaming-agent

## Resumen

Generalist Gaming Agent es un repositorio publicado por el usuario KuantumKnight que distribuye una **politica de inferencia** (no un modelo de pesos propios) para un agente que juega a videojuegos de navegador a partir de una captura de pantalla. El agente recibe la imagen del estado actual, la descripcion del objetivo, los controles disponibles y el historial reciente de acciones, y consulta a un modelo Qwen4-35B-A3B FP8 servido con SGLang para decidir una unica accion por paso. Es relevante ahora como ejemplo de control visual de agentes sobre entornos interactivos con un patron de actuacion "una accion cada vez", con evaluacion comparativa publicada sobre ocho juegos nuevos.

El respositorio incluye el codigo de la politica, un fichero `policy.json` con la huella de la politica y los checksums SHA-256 de cada fichero Python, ejemplos de ejecucion y los datos de evaluacion en un dataset de Hugging Face. No entrena ni modifica los pesos del modelo base: el peso de la contribucion esta en el protocolo de inferencia, el conjunto de acciones permitidas y la regla de seleccion de accion.

La evaluacion compara dos variantes de controlador sobre ocho juegos de Open Jam con la misma semilla, el mismo checkpoint y la misma imagen inicial en cada juego, reportando victorias, empates, derrotas y tiempos de latencia mediana por paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de inferencia sobre Qwen4-35B-A3B FP8; arquitectura interna del modelo base no detallada en la informacion disponible |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B; el repositorio no incluye pesos) |
| Parametros activos | 3.000 millones (nomenclatura A3B del modelo base; valor inferido del nombre, no verificado en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 en el checkpoint de referencia servido con SGLang; no se detallan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | El repositorio no distribuye pesos; el modelo base se obtiene del publicador en el formato del checkpoint de Kaggle (Transformers/default version 2) |

## Arquitectura y entrenamiento

El repositorio no define un modelo neuronal propio: es una capa de politica que construye cada llamada a Qwen4-35B-A3B FP8 servido por SGLang, con decodificacion restringida a un conjunto de acciones definido en `compact.py`. El estado que recibe el planificador en cada decision contiene el objetivo textual, la descripcion de controles, el indice de fotograma, la latencia de entrada en milisegundos (`input_delay_ms`) y las acciones aceptadas recientemente. La salida es una lista con exactamente una accion, por ejemplo `[["hold","ArrowRight",400]]` para una pulsacion de 400 ms, y las coordenadas de puntero se expresan en un rango normalizado de 0 a 1000 en cada eje. Una entrada permanece activa hasta que la siguiente accion puede sustituirla de forma segura.

No se describe entrenamiento de los pesos ni ajuste fino: el autor indica explicitamente que no entreno ni modifico los pesos. La innovacion tecnica observable esta en la regla de planificacion (accion unica con duracion explicita y coordenadas normalizadas), en la decodificacion restringida para evitar salidas invalidas, y en la comparacion controlada entre una politica de accion unica y otra de secuencias cortas con seguimiento opcional. La evaluacion fija la regla de seleccion antes de evaluar y mantiene constante checkpoint, semilla e imagen inicial por juego.

## Capacidades

- Control visual de juegos de navegador a partir de una captura de pantalla por paso.
- Interpretacion de una descripcion textual del objetivo y del esquema de controles (teclado y puntero).
- Emision de acciones temporizadas: pulsaciones mantenidas con duracion en milisegundos (`["hold", tecla, 400]`) y movimiento del puntero con coordenadas normalizadas 0-1000.
- Restriccion de la salida a un conjunto cerrado de acciones mediante decodificacion restringida, lo que reduce salidas mal formadas.
- Seguimiento del estado a traves del historial de acciones aceptadas y de la latencia de entrada declarada.
- Politica de accion unica por paso con reemplazo seguro de la entrada anterior, y variante alternativa de secuencias cortas con seguimiento opcional.
- Ejecucion multi-paso con un controlador completo (`agent.py`) que requiere el paquete oficial `gga` y el protocolo de observacion e entrada de la competicion.
- No se documentan capacidades de generacion de texto general, codigo, matematicas, audio ni tool calling fuera del mecanismo de acciones descrito.

## Casos de uso

- **Evaluacion reproducible de agentes visuales en juegos**: el repositorio define un protocolo fijo (checkpoint, semilla, imagen inicial y regla de seleccion) que permite comparar politicas bajo condiciones identicas, util para experimentos academicos con control de variables.
- **Investigacion en control guiado por vision**: con una accion por paso y duraciones explicitas, el bucle de decision es facil de inspeccionar y depurar, lo que lo hace adecuado para estudiar errores de percepcion (texto de menu mal leido, perdida de objetivos moviles) y acciones repetidas ineficaces.
- **Prototipado rapido de agentes de navegador**: el ejemplo ejecutable con una captura `screen.png` y un servidor SGLang local en `127.0.0.1:8001` sirve para validar en minutos un bucle percepcion-decision-accion sobre problemas tipo "recoger fichas" con flechas de teclado.
- **Benchmarking de infraestructura de inferencia multimodal**: la medicion de tiempo de reenvio mediano (132 ms en accion unica, 142 ms en secuencias cortas) permite comparar configuraciones de SGLang, cuantizacion FP8 y paso de imagenes como carga de trabajo realista.
- **Referencia para diseno de espacios de acciones**: `compact.py` documenta un esquema restringido y serializable (teclas, duraciones y coordenadas normalizadas) reutilizable en otros entornos interactivos que necesiten decodificacion restringida.
- **Preparacion para competiciones tipo Kaggle**: el paquete `gga` y el protocolo de observacion de la competicion proporcionan una base para construir controladores participantes y evaluar el rendimiento sobre juegos de Open Jam.
- **Analisis de fallos en agentes de juego**: los resultados publicados identifican modos de fallo concretos (repeticion de acciones ineficaces, perdida de objetivos moviles durante la inferencia, lectura incorrecta de menus) que orientan mejoras del bucle de control.

## Benchmarks y rendimiento

Evaluacion sobre ocho juegos nuevos de Open Jam. Cada ejecucion duro diez minutos; el tiempo de reenvio excluye el despacho de la entrada. Ambas politicas usaron el mismo checkpoint, semilla e imagen inicial dentro de cada juego.

| Controlador | Victorias | Empates | Derrotas | Tiempo de reenvio mediano |
|---|---:|---:|---:|---:|
| Accion unica | 4 | 2 | 2 | 132 ms |
| Secuencias cortas y seguimiento opcional | 2 | 2 | 4 | 142 ms |

Notas de la propia evaluacion: una apertura por juego no permite estimar la varianza entre ejecuciones; ninguno de los ocho juegos activo la restriccion a entrada de raton; las mediciones corresponden a juegos de practica y no estiman una clasificacion de competicion. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio no distribuye pesos; el requisito de VRAM depende del checkpoint Qwen4-35B-A3B FP8 de referencia, cuyos requisitos exactos no se detallan en la informacion proporcionada.
- GPU de datacenter: el checkpoint se sirve con SGLang y FP8, por lo que se orienta a GPU con soporte FP8 (A100, H100 o superiores); no se confirma en la informacion disponible que el autor lo ejecutase en otros modelos.
- GPU de consumo: no disponible. Un modelo de 35.000 millones de parametros en FP8 no tiene estimacion de encaje documentada para RTX 4090 en esta ficha, y no se han publicado datos de cuantizacion alternativa (GGUF, AWQ) en el repositorio.
- Despliegue: servidor SGLang que acepta imagenes y decodificacion restringida en `127.0.0.1:8001` con el modelo servido como `qwen4`. Requiere Python 3.12, NumPy y OpenCV. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 132 ms de reenvio mediano con la politica de accion unica y 142 ms con secuencias cortas, excluyendo el despacho de la entrada. No se publica throughput ni tasa de fotogramas por segundo.
- Configuracion de ejecucion: variables de entorno `GGA_MODEL="qwen4"` y `GGA_COMPACT="1"`, con `input_delay_ms` de 400 en el ejemplo.

## Comparativa con modelos similares

No se han publicado en la informacion proporcionada datos de modelos alternativos de control visual de juegos que permitan una comparativa cuantitativa. La unica comparacion disponible es interna entre las dos variantes del controlador.

| Variante del controlador | Parametros | Contexto | Resultado | Licencia |
|---|---|---|---|---|
| Accion unica | Modelo base 35B-A3B | No disponible | 4 victorias / 2 empates / 2 derrotas; 132 ms | No disponible |
| Secuencias cortas y seguimiento opcional | Modelo base 35B-A3B | No disponible | 2 victorias / 2 empates / 4 derrotas; 142 ms | No disponible |

Alternativas de la misma categoria: no disponible.

## Limitaciones y advertencias

- **No es un modelo entrenado**: no se han entrenado ni modificado pesos; el rendimiento depende del checkpoint Qwen4-35B-A3B FP8 obtenido de su publicador, no del repositorio.
- **Entrenamiento y dataset no especificados**: el dataset `KuantumKnight/generalist-gaming-agent` se distribuye para evaluacion, pero no se detalla su composicion ni procesos de RLHF, DPO o similares.
- **Licencia no disponible**: no se indica la licencia del repositorio ni la del modelo base en la informacion proporcionada, lo que impide confirmar condiciones para uso comercial.
- **Idioma limitado**: solo ingles (`en`) como idioma declarado; la descripcion del objetivo y los controles se envian como texto en ese idioma.
- **Modos de fallo conocidos**: el controlador puede repetir acciones ineficaces, perder un objetivo movil durante la inferencia y leer mal el texto de los menus.
- **Cobertura de entrada**: ninguno de los ocho juegos evaluados activo la restriccion a raton, por lo que el comportamiento en ese subconjunto no esta validado en los resultados publicados.
- **Evaluacion insuficiente para inferencia estadistica**: una apertura por juego no permite estimar la varianza entre ejecuciones, y las mediciones se refieren a juegos de practica, sin relacion con una posicion de competicion.
- **Alcance de distribucion**: el repositorio excluye el banco de pruebas de la competicion, los activos de los juegos y los cuadernos privados; el controlador completo exige el paquete `gga` y el protocolo de observacion e entrada de la competicion.
- **Dependencia de infraestructura**: funciona contra un servidor SGLang concreto en `127.0.0.1:8001` y con el modelo servido bajo el nombre `qwen4`; cambiar esa configuracion requiere adaptar la politica.
- **Huella de la politica**: el valor `884f3724beba4277` en `policy.json` identifica la version evaluada; modificaciones del codigo deberian verificarse contra esos checksums.
- **Riesgo de alucinacion en la percepcion**: como el agente consume texto de menus y descripciones generados o leidos desde imagen, puede actuar sobre informacion erronea sin senal de confianza.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/KuantumKnight/generalist-gaming-agent
- Dataset de evaluacion: https://huggingface.co/datasets/KuantumKnight/generalist-gaming-agent
- Space con el resumen del estudio: https://huggingface.co/spaces/KuantumKnight/generalist-gaming-agent
- Modelo base Qwen4-35B-A3B FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Checkpoint en Kaggle: https://www.kaggle.com/models/huikang/qwen4-35b-a3b-fp8
- Competicion (necesaria para el paquete `gga`): https://www.kaggle.com/competitions/generalist-gaming-agent/data
- Juegos de prueba Open Jam: https://www.kaggle.com/datasets/alexchilton/gga-open-jam-games-test-set
- Paper y fuentes LaTeX: referenciados en la model card como `./paper.pdf` y `./paper.tex`, sin URL externa en la informacion proporcionada
