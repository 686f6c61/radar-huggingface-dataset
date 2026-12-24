# ncorticos/forma-clima-conversa

## Resumen

`forma-clima-conversa` es un modelo de generacion de texto en portugues derivado de Qwen2.5-0.5B-Instruct, publicado por el usuario `ncorticos` en Hugging Face. Su proposito no es conversacional en sentido amplio: se trata de un clasificador de intenciones afinado con LoRA y exportado a ONNX de 8 bits para funcionar con transformers.js en el navegador. Dada una peticion escrita en portugues, devuelve una cadena con el formato `función|argumento`, que identifica que funcion debe invocar la aplicacion web "Forma e Clima" y con que parametro.

El modelo responde a una necesidad muy concreta: enrutado local de peticiones hacia funciones de una aplicacion de clima sin depender de un servidor ni de una API externa. Su tamano reducido (0,5 mil millones de parametros del progenitor, repo de 0,5 GB) y su cuantizacion a 8 bits lo hacen viable en inferencia en cliente via WebAssembly/WebGPU.

Es relevante porque muestra un patron creciente de modelos ultra-pequenos especializados en una unica tarea de enrutado, distribuidos en formatos ONNX listos para entornos sin GPU dedicada. La model card declara una tasa de acierto del 90 % (246 de 274 frases de prueba), aunque el propio autor advierte que tanto el entrenamiento como la evaluacion se hicieron con frases generadas por un modelo de lenguaje, lo que limita la generalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), afinado con LoRA y exportado a ONNX |
| Parametros totales | 0,5B (heredados de Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | ONNX 8 bits (INT8) |
| Idiomas soportados | portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo en transformers.js) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal y mecanismo de RoPE, al que se aplico un ajuste fino supervisado con LoRA para una tarea muy acotada: mapear una frase en portugues a la cadena `función|argumento`. El resultado se exporto a ONNX y se cuantizo a 8 bits, con el objetivo de poder ejecutarse con transformers.js en un entorno web.

El conjunto de entrenamiento se genero de forma sintetica con un modelo de frases. La evaluacion declarada por el autor es de 246 aciertos sobre 274 frases de prueba (aproximadamente un 90 %), pero esas frases de prueba proceden del mismo asistente que genero el entrenamiento, por lo que la cifra debe interpretarse como una medida de ajuste a la distribucion sintetica y no como un rendimiento en lenguaje real. No se detalla el numero de pasos de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros de LoRA. El autor advierte que el modelo falla en algunas erratas y en peticiones que contienen dos acciones simultaneas.

## Capacidades

- Generacion de texto corta en formato estricto `función|argumento`.
- Enrutado de intenciones hacia funciones de una aplicacion de clima en portugues.
- Inferencia en cliente via transformers.js y ONNX (8 bits).
- Capacidad multilingue: limitada a portugues segun la model card.
- No dispone de tool calling generico, agentes, razonamiento multi-paso ni modo denken.
- No realiza calculos ni mantiene conversaciones: el autor lo indica explicitamente en la model card.

## Casos de uso

- Enrutado de peticiones en una aplicacion web de clima: el modelo recibe, por ejemplo, "que tiempo hara manana en Lisboa" y devuelve `previsao|Lisboa`, permitiendo que el front-end llame a la funcion correspondiente con el argumento extraido.
- Clasificacion de intenciones offline en el navegador: al ejecutarse via transformers.js con ONNX de 8 bits, no requiere backend y puede desplegarse como un modelo estatico dentro del propio sitio.
- Asistente de voz o chat acotado: el parser `función|argumento` sirve como capa de entrada antes de un bot que responde a partir de datos ya precalculados.
- Demostraciones educativas de ajuste fino con LoRA: el modelo es un ejemplo de como adaptar un base model de 0,5B a una tarea de enrutado y exportarlo a ONNX para la web.
- Filtrado de comandos en herramientas internas: usado como clasificador ligero para decidir que funcion invocar en microservicios con un catalogo pequeno de acciones.
- Prototipado de pipelines de intenciones en portugues: base para construir un conjunto de datos propio y aplicar el mismo procedimiento de LoRA + exportacion ONNX a otras tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento que aparece en la model card es la tasa de acierto interna sobre frases sinteticas: 246/274 (aproximadamente 90 %). No hay resultados de MMLU, HumanEval, GSM8K ni de comparativas publicas.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-1 GB con pesos ONNX de 8 bits; menos en ejecucion en CPU/WebGPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU en el navegador via WebAssembly o WebGPU.
- Cabe en GPU consumer: si, incluso en integradas, dado el tamano de 0,5B cuantizado a INT8.
- Opciones de despliegue: transformers.js (formato declarado), ONNX Runtime; el repositorio no documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ncorticos/forma-clima-conversa | 0,5B (base Qwen2.5-0.5B-Instruct) | no disponible | 90 % interno en frases sinteticas | Apache 2.0 | transformers.js / ONNX |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | no disponible en la informacion proporcionada | benchmarks publicados por Qwen (no consultados aqui) | Apache 2.0 | Hugging Face, transformers |
| Otros parsers de intencion especializados | no disponible | no disponible | no disponible | variable | no disponible |

La comparacion relevante es con el modelo base Qwen2.5-0.5B-Instruct, del que deriva y del que hereda arquitectura, tamano y licencia. La diferencia es que `forma-clima-conversa` ha sido afinado para una unica tarea y exportado a ONNX 8 bits, lo que reduce el tamano y permite ejecucion en navegador. No se dispone de comparativas con otros modelos parsers de intencion en portugues.

## Limitaciones y advertencias

- El modelo responde solo con `función|argumento`; no conversa ni calcula, por diseno. Usarlo fuera de ese formato produce salidas no validas.
- El conjunto de entrenamiento y el de evaluacion son sinteticos y generados por un mismo asistente, lo que introduce un sesgo de evaluacion y limita la generalizacion a lenguaje real.
- El autor reconoce fallos en erratas y en peticiones con dos acciones simultaneas.
- Soporte de idiomas limitado a portugues; no se garantiza comportamiento en castellano u otras lenguas.
- La cuantizacion a 8 bits y el ajuste fino con LoRA pueden degradar la fluidez o la precision frente al modelo base.
- Riesgo de alucinacion en argumentos: al no verificar entidades, puede devolver nombres de ciudad o parametros inventados.
- Riesgo de sobreajuste al catalogo de funciones de "Forma e Clima": las funciones y argumentos fuera de ese catalogo no estan cubiertos.
- Licencia Apache 2.0 permite uso comercial siempre que se mantengan los avisos de licencia; al derivar de Qwen2.5-0.5B-Instruct, se deben respetar tambien las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ncorticos/forma-clima-conversa
- Aplicacion "Forma e Clima": https://ncorticos.github.io/forma-clima/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
