# alexvbrdn/kleene1-9m-b16-t128

## Resumen

Kleene 1 es un modelo grafo-a-secuencia (graph-to-sequence) de 9,16 millones de parametros desarrollado por Alexandre van Beurden que convierte un automata finito determinista (DFA) en una expresion regular simple. No es un modelo de lenguaje generalista: su unica tarea es generar regex legibles a partir de la representacion grafica de un automata, un problema clasico cuya solucion estandar (eliminacion de estados, algoritmo de Kleene) garantiza correccion pero produce expresiones que crecen de forma exponencial con el numero de estados.

El modelo combina un encoder de tipo graph transformer sobre el DFA con un decoder autorregresivo transformer sobre los tokens del regex. Con 4 capas de paso de mensajes y 2 de atencion global en el encoder, 4 capas en el decoder y una dimension de modelo de 256, esta disenado para automatas de hasta 16 bases y regex de hasta 126 tokens. Se ejecuta en Rust mediante la libreria candle, integrado en el motor open source RegexSolver, que verifica cada regex propuesta contra el automata antes de usarla.

Su relevancia practica esta en esa verificacion: el modelo no necesita ser siempre correcto, porque RegexSolver comprueba equivalencia y conserva la version mas simple entre la del modelo y la de la eliminacion de estados. Con decodificacion greedy acierta en el 45 % de los DFAs del benchmark sintetico del autor y, en el 77 % de esos aciertos, produce una expresion mas simple que la del metodo clasico, a menudo por ordenes de magnitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph-to-sequence transformer: encoder graph transformer (4 capas de message passing + 2 de atencion global) y decoder autorregresivo transformer (4 capas), dimension 256 |
| Parametros totales | 9.162.026 (float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 posiciones de decoder (126 tokens de regex + token de inicio y de fin); entrada limitada a DFAs de hasta 16 bases |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors float32) |
| Idiomas soportados | no disponible (modelo no linguistico; opera sobre automatas y tokens de regex) |
| Licencia | MIT |
| Formato de pesos | safetensors (carga via candle) |

## Arquitectura y entrenamiento

El encoder trata el DFA como un grafo con un nodo por estado y una arista por transicion y base. Las transiciones se etiquetan con bases, es decir, rangos de caracteres disjuntos donde cada transicion cubre una o varias bases; los caracteres que ninguna transicion usa se cuentan como una base adicional. El encoder aplica 4 capas de paso de mensajes seguidas de 2 capas de atencion global, con dimension de modelo 256. El decoder es un transformer autorregresivo de 4 capas que emite el regex en tokens en orden prefijo, donde cada clase de caracteres se representa como un conjunto de bases. El limite de 126 tokens de salida y 16 bases de entrada queda fijado en el nombre del modelo (`b16`, `t128`).

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor publica un benchmark sintetico propio, `dfa2regex-synth-bench`, sobre el que se evalua el modelo, y la model card referencia tres articulos (arXiv 1711.05101, 2202.01344 y 2402.03300) sin especificar en el texto disponible que papel juega cada uno en el diseno o el entrenamiento. La innovacion principal no es arquitectonica sino de integracion: el modelo se usa dentro de un bucle verificado, de modo que la correccion la aporta la comprobacion de equivalencia y el modelo aporta simplicidad y legibilidad.

## Capacidades

- Generacion de expresiones regulares a partir de un DFA minimo en forma canonica, con salida en tokens de orden prefijo.
- Razonamiento sobre estructura de grafo: el encoder procesa estados y transiciones etiquetadas por bases, no texto plano.
- Produccion de regex mas simples que la eliminacion de estados en la mayoria de los aciertos (77 % segun el autor).
- Decodificacion configurable: greedy, muestreo de multiples candidatos o beam search de anchura 4, con seleccion del regex correcto mas simple.
- Integracion con verificacion formal: cada propuesta se contrasta por equivalencia con el automata antes de aceptarse.
- Ejecucion en CPU o GPU mediante candle, con API en Rust a traves de RegexSolver.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues; su alcance es exclusivamente automata-a-regex.

## Casos de uso

- Simplificacion de resultados de operaciones de conjuntos: tras una interseccion o diferencia de regex en RegexSolver, el modelo genera una expresion legible que representa el automata resultante, en lugar de la salida exponencial de la eliminacion de estados.
- Herramientas de depuracion de expresiones regulares: un desarrollador parte de un automata derivado de una regex compleja y obtiene una version equivalente mas corta para revisar o documentar.
- Generacion de regex en pipelines de validacion: el motor verifica la propuesta contra el automata y solo la acepta si es equivalente, lo que permite automatizar la sintesis sin riesgo de expresiones incorrectas.
- Educacion y divulgacion: mostrar la relacion entre automatas y expresiones regulares con ejemplos donde la salida del modelo es sustancialmente mas corta que la del algoritmo clasico.
- Compilacion de especificaciones formales: convertir automatas generados por herramientas de verificacion o model checking en patrones regex que puedan reutilizarse en filtros y validadores.
- Procesamiento de automatas grandes por troceado: RegexSolver divide los DFAs que exceden los limites del modelo en subautomatas, sintetiza cada parte y recompone el resultado, lo que permite aplicar el modelo a entradas de mayor tamano.
- Investigacion en sintesis neurosimbolica: servir como caso de estudio de un modelo pequeno acoplado a un verificador formal, donde la garantia de correccion recae en el comprobador y no en la red.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre `dfa2regex-synth-bench` (split dev, revision bench-v1), decodificacion greedy, no verificados de forma independiente:

| Metrica | Valor |
|---|---|
| Score (greedy decoding) | 16,3 |
| Correct (greedy decoding) | 45,0 % |

El autor indica ademas que, en el 77 % de los DFAs resueltos correctamente, el regex generado es mas simple que el de la eliminacion de estados. No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks equivalentes, que por otra parte no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada: aproximadamente 40 MB para los pesos en float32 (9,16 M de parametros); el consumo real lo domina el grafo del automata y las estructuras de decodificacion, no el modelo.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU sin dificultad.
- GPU recomendadas: cualquiera con soporte de candle; para este tamano la CPU suele ser suficiente y evita overhead de transferencia.
- Opciones de despliegue: candle a traves de RegexSolver (`neural-synthesis` y `neural-synthesis-hub`), con `Device::Cpu` o `Device::best_available()`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del numero de candidatos o de la anchura del beam y del coste de la verificacion de equivalencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limite | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kleene1-9m-b16-t128 | 9,16 M | 16 bases de entrada, 126 tokens de salida | DFA a regex | MIT | Hugging Face, via RegexSolver |
| Eliminacion de estados (algoritmo clasico) | no aplica | sin limite teorico | DFA a regex | no aplica | Implementado en RegexSolver y en librerias de automatas |
| Modelos de lenguaje generalistas | miles de millones | decenas de miles de tokens | texto general, incluida generacion de regex por descripcion | variable | Amplia |

No se dispone de otros modelos neuronales comparables especificamente entrenados para la conversion DFA a regex en la informacion proporcionada. La alternativa realista es el algoritmo clasico, que garantiza correccion pero no simplicidad, y los LLM generalistas, que no ofrecen garantia de equivalencia con el automata.

## Limitaciones y advertencias

- El modelo puede generar regex incorrectos: solo la verificacion de equivalencia de RegexSolver garantiza correccion. Usar sus salidas sin comprobar queda explicitamente fuera de alcance.
- No debe ejecutarse directamente sobre DFAs que excedan 16 bases o que requieran mas de 126 tokens de regex; RegexSolver trocea esos automatas en partes.
- No sirve para otras tareas de regex, como escribir una expresion a partir de una descripcion en lenguaje natural o de ejemplos de cadenas.
- El benchmark es sintetico y propio del autor; los resultados no estan verificados de forma independiente y pueden no reflejar el rendimiento en automatas reales.
- La model card no documenta sesgos, composicion del dataset de entrenamiento ni evaluaciones de robustez; no hay datos sobre comportamiento fuera de la distribucion de entrenamiento.
- La licencia MIT permite uso comercial, pero no se ofrece ninguna garantia sobre la correccion de las salidas; la responsabilidad de la verificacion recae en quien integra el modelo.
- Dependencia de un ecosistema concreto: la via de uso documentada es Rust con candle y RegexSolver 1.1.0 o superior; no hay soporte oficial para otros runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexvbrdn/kleene1-9m-b16-t128
- Dataset de evaluacion: https://huggingface.co/datasets/alexvbrdn/dfa2regex-synth-bench
- RegexSolver (repositorio): https://github.com/RegexSolver/regexsolver
- Candle (runtime): https://github.com/huggingface/candle
- Articulo del autor sobre la representacion por bases: https://alexvbrdn.me/post/optimizing-transition-conditions-automaton-representation
- Eliminacion de estados (algoritmo de Kleene): https://en.wikipedia.org/wiki/Kleene%27s_algorithm
- Stephen Kleene: https://en.wikipedia.org/wiki/Stephen_Cole_Kleene
- arXiv 1711.05101: https://arxiv.org/abs/1711.05101
- arXiv 2202.01344: https://arxiv.org/abs/2202.01344
- arXiv 2402.03300: https://arxiv.org/abs/2402.03300
