# cmcdonough/halo-gemma-ft-release

## Resumen

Halo-gemma-ft-release es un adaptador LoRA de rango 64 publicado por el desarrollador cmcdonough para el modelo base google/gemma-4-26B-A4B-it, un transformer multimodal de tipo Mixture of Experts con 26.000 millones de parametros totales y 4.000 millones activos por token. El adaptador se ha entrenado especificamente para la tarea de GUI grounding o screen grounding: dada una captura de pantalla de escritorio y una instruccion en lenguaje natural, el modelo devuelve el punto que hay que pulsar como un objeto JSON con coordenadas normalizadas en una escala de 0 a 1000. Fue desarrollado para la competicion White Circle Halo Competition, en la pista ft-gemma, usando el framework Halo 1.3.0.

El interes del adaptador reside en que mejora de forma medible la precision del modelo base en localizacion de controles sobre capturas reales de escritorio: en el conjunto OSWorld-G de 510 elementos pasa de 269 aciertos del modelo original a 315 con el adaptador a media intensidad, un incremento de 46 elementos, mientras mantiene practicamente intactas las capacidades de generacion de codigo (HumanEval 160 frente a 159) y cede algo de rendimiento en razonamiento corto (140 frente a 147 de 172) y en MBPP (401 frente a 414 de 500).

La publicacion incluye dos variantes del adaptador: la version a plena intensidad tal como se entreno y una version a media intensidad en la que cada matriz lora_B se ha multiplicado por 0,5 sin reentrenamiento, que es la que se entrego a la competicion. El adaptador no modifica la torre de vision del modelo base y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64, alpha 128, dropout 0.05) sobre transformer multimodal MoE (modelo base Gemma 4 26B-A4B) |
| Parametros totales | 26.000 millones (modelo base); adaptador: 350 tensores, 7,7 GB |
| Parametros activos | 4.000 millones (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere fusion con el modelo base para su uso en transformers |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atencion del modelo base y, mediante la variante de LoRA para expertos que ofrece Halo, tambien sobre las proyecciones feed-forward de los expertos del MoE. La torre de vision no se adapta, de modo que el modelo conserva el codificador visual original de Gemma 4 y solo se ajusta la parte que traduce la representacion visual y la instruccion en coordenadas de clic. El adaptador contiene 350 tensores y ocupa 7,7 GB en disco; el repositorio completo pesa 15,4 GB porque incluye las dos variantes (plena y media intensidad).

El entrenamiento uso el fichero mix4.jsonl del dataset cmcdonough/halo-gemma-ft-data, con 30.256 filas: 18.000 filas de capturas de pantalla que piden un punto de clic (10.000 sobre capturas reales de escritorio procedentes de la parte de layout de xlangai/Jedi, tras eliminar las que se parecian a capturas de OSWorld-G, y 8.000 sobre ventanas generadas por el propio autor, de las cuales 7.779 fueron dibujadas por generadores y 221 grabadas de una maquina de pruebas) y 12.256 filas de texto construidas mayoritariamente a partir de respuestas del propio modelo base, conservadas solo cuando pasaban una comprobacion ejecutable, con el objetivo de preservar las puntuaciones de codigo. La receta fue una epoca, learning rate 1e-4 con schedule coseno, tamano de batch efectivo 16 sobre cuatro GPU H200, secuencias de hasta 8.192 tokens y semilla 42; el entrenamiento completo duro aproximadamente 75 minutos. No se incluyo ningun elemento de test en el fichero de entrenamiento segun las comprobaciones de solapamiento descritas en el writeup.

## Capacidades

- GUI grounding: localiza controles en capturas de pantalla de escritorio y devuelve el punto de clic como JSON con coordenadas en escala 0-1000, con x de izquierda a derecha e y de arriba abajo.
- Generacion de codigo: mantiene el rendimiento del modelo base en HumanEval (160 de 164) y cede poco en MBPP (401 de 500).
- Generacion de programas ejecutables: mejora la tasa de peticiones de programa respondidas con codigo que se ejecuta (218 de 333 frente a 190 del modelo base).
- Razonamiento de respuesta corta: conserva gran parte de la capacidad del modelo base, aunque con una perdida medible (140 de 172 frente a 147).
- Procesamiento multimodal imagen-texto: acepta capturas de pantalla como entrada junto con una instruccion textual, con la imagen representada por 1.120 soft tokens.
- Respuesta estructurada: produce salidas JSON con el formato exacto solicitado cuando se le pide el punto de clic.
- Capacidad multilingue: limitada al ingles segun la model card.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Automatizacion de pruebas de interfaz de usuario: el adaptador puede recibir una captura de la aplicacion bajo prueba y una instruccion del tipo "pulsa el boton de guardar", devolviendo las coordenadas para que un driver de automatizacion ejecute el clic; su ventaja sobre el modelo base en OSWorld-G (315 frente a 269 de 510) lo hace adecuado para suites de regresion visual donde el modelo base falla en controles pequenos o poco convencionales.
- Agentes de escritorio y asistentes de accesibilidad: un agente que opera un escritorio remoto puede usar el adaptador para decidir donde pulsar en cada paso de una tarea multi-paso, con la salida JSON normalizada en 0-1000 que simplifica la conversion a coordenadas reales de pantalla independientemente de la resolucion.
- Generacion de macros y scripts de automatizacion: combinado con la capacidad de codigo conservada del modelo base (HumanEval 160 de 164), el adaptador puede generar el script que reproduce una secuencia de clics observada en una captura, util para crear macros a partir de demostraciones.
- Soporte remoto asistido: en una herramienta de soporte tecnico, el modelo puede senalar al usuario donde debe hacer clic sobre una captura de su pantalla compartida, con la ventaja de que la salida es directamente interpretable por la interfaz para dibujar un indicador.
- Documentacion y tutoriales interactivos: generar anotaciones de puntos de clic sobre capturas de producto para guias paso a paso, aprovechando que el adaptador mantiene las capacidades de generacion de texto del modelo base para redactar la instruccion asociada.
- Extraccion de elementos de interfaz para catalogos de componentes: usar las coordenadas devueltas para recortar y clasificar controles en capturas de aplicaciones, como paso previo a la construccion de datasets de UI o a la evaluacion de consistencia de disenos.
- Evaluacion comparativa de modelos de grounding: el adaptador sirve como referencia reproducible para medir la mejora que aporta el ajuste fino LoRA sobre un modelo base multimodal en tareas de localizacion, con el codigo de evaluacion publicado (competition/eval_model.py).

## Benchmarks y rendimiento

Resultados en elementos correctos, con decodificacion greedy en bfloat16 y 1.120 tokens por imagen. Las filas sin marca se midieron en la misma maquina a traves de vLLM; la marca (a) indica numeros de ejecuciones en la nube con transformers.

| Test | Modelo base | Adaptador a media intensidad | Adaptador a plena intensidad |
|---|---|---|---|
| OSWorld-G screen grounding (510), scorer de un comando | 269 | 315 | no ejecutado |
| OSWorld-G screen grounding (510), via vLLM | 253 | 302 | 297 |
| HumanEval (164) | 159 | 160 | 159 (a) |
| MBPP test split (500) | 414 | 401 | 407 (a) |
| Test corto de razonamiento (172) | 147 | 140 | 130 |
| Peticiones de programa con programa ejecutable (333) | 190 (a) | 218 | 231 (a) |

El autor advierte que el mismo modelo puede variar hasta veinte elementos en OSWorld-G segun la ruta de evaluacion (scorer, vLLM o transformers), por lo que las comparaciones deben hacerse dentro de una misma fila; la ganancia del adaptador se situa entre 44 y 50 elementos en todas las rutas. El conjunto OSWorld-G empleado es el fichero liberado de 510 elementos, no las 564 muestras del paper del benchmark. No se ejecutaron GSM8K ni otros tests menores sobre este adaptador.

## Requisitos de hardware

- El adaptador solo no es inferible: requiere fusionarlo con el modelo base Gemma 4 26B-A4B, por lo que los requisitos de VRAM son los del modelo base completo.
- El entrenamiento se realizo sobre cuatro GPU H200 con secuencias de hasta 8.192 tokens, batch efectivo 16 y una duracion de unos 75 minutos.
- Para inferencia en bfloat16 de un modelo de 26.000 millones de parametros se necesita aproximadamente 52 GB solo para pesos, mas el coste del codificador visual y de la cache KV; se recomienda al menos una GPU de 80 GB (A100, H100, H200) o varias GPU con tensor parallelism.
- En cuantizacion de 8 bits el modelo base cabria en torno a 26 GB y en 4 bits en torno a 13 GB, lo que permitiria ejecutarlo en GPU de consumo como la RTX 4090 de 24 GB, aunque la model card no documenta cuantizaciones probadas para este adaptador.
- Opciones de despliegue verificadas por el autor: transformers tras la fusion con el script merge_peft_adapters.py de Halo, y vLLM para la evaluacion (con resultados distintos segun la ruta). No se ha probado la carga del adaptador con PEFT de forma aislada.
- El prompt de inferencia debe fijar max_soft_tokens a 1.120 para la imagen y limitar la generacion a 48 tokens nuevos para reproducir las condiciones de evaluacion.
- No se publican datos de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OSWorld-G (510) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| google/gemma-4-26B-A4B-it (base) | 26B totales, 4B activos | no disponible | 269 (scorer) / 253 (vLLM) | Apache-2.0 | Hugging Face |
| cmcdonough/halo-gemma-ft-release (este adaptador, media intensidad) | 26B + LoRA rank 64 | no disponible | 315 (scorer) / 302 (vLLM) | Apache-2.0 | Hugging Face |
| cmcdonough/halo-gemma-ft-release (plena intensidad) | 26B + LoRA rank 64 | no disponible | no ejecutado (297 via vLLM) | Apache-2.0 | Hugging Face |

No se dispone de datos de otros adaptadores de grounding comparables en la informacion proporcionada.

## Limitaciones y advertencias

- A media intensidad el adaptador sigue por debajo del modelo base en el test corto de razonamiento (140 frente a 147 de 172) y en MBPP (401 frente a 414 de 500).
- Conserva solo parte de la ganancia del adaptador a plena intensidad en peticiones de programa (218 frente a 231 de 333).
- Cuando se le pide responder solo con el entero, el modelo ajustado deja de mostrar el razonamiento y algunas de esas respuestas directas son erroneas donde las respuestas desarrolladas del modelo base eran correctas.
- Cada mezcla de datos se entreno una sola vez; no se ejecutaron GSM8K ni otros tests menores sobre este adaptador.
- El adaptador solo soporta ingles segun la model card.
- La licencia declarada es Apache-2.0, pero la propia model card incluye una nota interna ("TO DECIDE") sobre la licencia, por lo que conviene verificar las condiciones antes de un uso comercial.
- El adaptador no ha sido probado cargandolo con PEFT de forma aislada; el autor solo verifico su funcionamiento tras la fusion con los scripts de Halo o con su propio tools/merge_adapter.py.
- El rendimiento en OSWorld-G varia hasta veinte elementos segun la ruta de evaluacion (scorer propio, vLLM o transformers), lo que dificulta comparaciones entre hardware distinto.
- Riesgo de alucinacion en coordenadas: el modelo puede devolver un punto de clic plausible pero incorrecto cuando el control no esta presente o la instruccion es ambigua; en produccion conviene validar la accion antes de ejecutarla.
- El conjunto de entrenamiento incluye capturas generadas sinteticamente (7.779 de las 8.000 ventanas propias), lo que puede introducir un sesgo hacia estilos visuales de los generadores y reducir la generalizacion a interfaces reales muy distintas.
- No se documentan sesgos demograficos ni de otro tipo en la informacion disponible.
- No se han publicado resultados de benchmarks de sesgo, toxicidad o robustez en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cmcdonough/halo-gemma-ft-release
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/cmcdonough/halo-gemma-ft-data
- Working paper (writeup): https://huggingface.co/spaces/cmcdonough/halo-gemma-ft-writeup
- Repositorio de Halo: https://github.com/whitecircle/halo
- Dataset xlangai/Jedi: https://huggingface.co/datasets/xlangai/Jedi
- Paper de referencia (arXiv 2505.13227): https://arxiv.org/abs/2505.13227
- Paper de referencia (arXiv 2108.07732): https://arxiv.org/abs/2108.07732
