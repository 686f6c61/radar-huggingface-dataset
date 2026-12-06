# fmorgens/NextBoard

## Resumen

NextBoard es un modelo de ajedrez desarrollado por el usuario fmorgens que aborda el problema de la generacion de jugadas desde una perspectiva poco habitual: en lugar de puntuar movimientos o predecir el siguiente token de una lista de jugadas, genera directamente el siguiente tablero completo. Se trata de un transformer bidireccional entrenado como modelo de difusion enmascarada (masked-diffusion), de modo que, dada la secuencia de los ultimos tableros de una partida, rellena las 64 casillas del tablero siguiente. No emplea lista de movimientos, ni puntuacion de jugadas, ni motor de ajedrez; las reglas del juego se usan unicamente para verificar si el tablero generado corresponde a una jugada legal.

El modelo se distribuye como un conjunto de checkpoints (listados en `models.json`), cada uno con pesos en `model.safetensors`, configuracion en `config.json`, tokenizador en `tokenizer.json` y una exportacion ONNX (`model.onnx`) pensada para onnxruntime en web. La red ONNX recibe `input_ids` (int32, la ventana de tokens) y `t` (float32, el tiempo de difusion), y devuelve `logp`, las log-probabilidades de las 64 casillas del tablero siguiente. Los pesos ONNX se almacenan en media precision y se convierten a float32 al cargar el archivo.

La relevancia de NextBoard reside en su enfoque generativo alternativo para el ajedrez: modela la transicion entre estados del tablero como una tarea de denoising, lo que permite un despliegue ligero en navegador mediante ONNX. El repositorio ocupa 0,5 GB y no declara licencia, idiomas ni pipeline en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional entrenado como modelo de difusion enmascarada (masked-diffusion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de tokens de tableros previos, tamano no especificado) |
| Tipos de cuantizacion | no disponible (pesos ONNX almacenados en media precision y convertidos a float32 al cargar) |
| Idiomas soportados | no disponible (dominio especifico: ajedrez) |
| Licencia | no disponible |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

NextBoard es un transformer bidireccional formulado como modelo de difusion enmascarada. Dada una ventana de los ultimos tableros de una partida codificados como tokens, el modelo rellena las 64 casillas del tablero siguiente mediante un proceso de denoising condicionado por el tiempo de difusion `t`. La salida son log-probabilidades por casilla (`logp`), a partir de las cuales se reconstruye el tablero generado. El modelo no produce una lista de movimientos ni puntuaciones de jugadas: la legalidad se comprueba a posteriori aplicando las reglas del ajedrez al tablero generado.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La exportacion ONNX comparte la misma red que los pesos safetensors, con entradas `input_ids` (int32) y `t` (float32) y salida `logp`, lo que facilita la inferencia en onnxruntime para entornos web. Los pesos ONNX se guardan en media precision y se convierten a float32 al cargar el archivo.

## Capacidades

- Generacion del siguiente tablero de ajedrez completo (64 casillas) a partir de los tableros previos de la partida.
- Modelado generativo por difusion enmascarada, con condicionamiento por tiempo de difusion.
- Verificacion de legalidad de la jugada generada mediante las reglas del ajedrez (no integra motor de busqueda ni evaluacion).
- Exportacion ONNX compatible con onnxruntime para inferencia en web.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de capacidades multilingues, vision, audio ni modo de razonamiento extendido.
- No genera listas de movimientos ni puntuaciones de jugadas.

## Casos de uso

- Analisis de partidas en navegador: la exportacion ONNX permite ejecutar el modelo en onnxruntime web sin backend, generando tableros sucesivos para explorar lineas alternativas a partir de un estado dado.
- Generacion de variantes de ajedrez: al modelar transiciones de tablero en lugar de movimientos, puede emplearse para producir estados siguientes y filtrar los legales, util en estudios de aperturas o composicion de problemas.
- Prototipado de interfaces de ajedrez: integracion en aplicaciones web que necesiten proponer el siguiente tablero visualmente, sin depender de un motor externo.
- Investigacion en modelado generativo de estados: sirve como banco de pruebas para estudiar difusion enmascarada aplicada a dominios discretos estructurados como el tablero.
- Educacion y demostraciones: permite ilustrar como un modelo generativo aproxima la dinamica del ajedrez sin lista de movimientos explicita.
- Filtrado y validacion de jugadas: combinado con un verificador de reglas, puede usarse para generar candidatos de tablero y descartar los ilegales en pipelines de analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio completo ocupa 0,5 GB, por lo que la huella de pesos es reducida.
- GPU recomendadas: no disponible; al tratarse de una red exportada a ONNX, puede ejecutarse en CPU y en GPU consumer.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio (0,5 GB), aunque no se especifican requisitos oficiales.
- Opciones de despliegue: onnxruntime (incluido onnxruntime web); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NextBoard | no disponible | no disponible | Difusion enmascarada sobre tableros | no disponible | Hugging Face (safetensors + ONNX) |
| Alternativas de ajedrez basadas en motores (p. ej. Stockfish) | no disponible | no aplica | Busqueda con evaluacion | GPL (segun proyecto) | Distribucion independiente |
| Modelos de lenguaje para ajedrez (prediccion de movimientos) | no disponible | no disponible | Prediccion autorregresiva de jugadas | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial queda sin autorizacion explicita y debe consultarse con el autor.
- No se documentan sesgos, pero al entrenarse sobre partidas de ajedrez puede reproducir sesgos de estilo o de nivel de juego del dataset.
- Riesgo de generar tableros ilegales: la legalidad se verifica a posteriori con las reglas, no esta garantizada por el modelo.
- No produce lista de movimientos ni evaluacion; no sustituye a un motor de ajedrez para analisis de fuerza.
- Longitud de contexto y ventana de tableros previos no especificadas.
- Idiomas y alcance linguistico no aplicables; el modelo esta restringido al dominio del ajedrez.
- Sin benchmarks publicados, no es posible avalar su calidad frente a alternativas.
- La conversion de pesos ONNX de media precision a float32 al cargar puede introducir diferencias numericas respecto a los pesos safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/fmorgens/NextBoard
