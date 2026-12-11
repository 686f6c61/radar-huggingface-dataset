# AbhishekLang/LoRA-the-Explorer

## Resumen

LoRA the Explorer es un adaptador LoRA de bajo rango (rank 16, alpha 32) construido sobre el modelo instructivo Qwen2.5-1.5B-Instruct. Su funcion no es conversacional: convierte una instruccion en lenguaje natural en un plan de acciones estructurado en JSON con la forma `{"steps": [...]}`, compuesto por entre 1 y 3 pasos extraidos de un conjunto fijo de 15 acciones de escritorio (open_app, close_app, search_web, open_url, click, type_text, press_key, hotkey, scroll, create_file, create_folder, rename_file, take_screenshot, get_time, get_date).

El adaptador esta desarrollado por el usuario AbhishekLang y publicado bajo licencia MIT. Resuelve un problema concreto y acotado: la traduccion fiable de ordenes de usuario a un esquema de acciones cerrado, tipico de agentes de escritorio y automatizacion de tareas. Al fijar el esquema de salida, reduce drasticamente la variabilidad de formato respecto al modelo base.

La relevancia practica esta en su rendimiento medido: sobre 324 ejemplos de test con familias de fraseo no vistas en entrenamiento, el adaptador pasa de un 44,1 % de validez de esquema en el modelo base a un 99,4 %, y de un 17,0 % de coincidencia exacta a un 93,2 %. Es un modelo pequeno (1.500 millones de parametros) pensado para ejecucion local y despliegue ligero, no para razonamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (rank 16, alpha 32) |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); el adaptador LoRA anade un subconjunto reducido de pesos |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos del adaptador en safetensors; cuantizacion aplicable al modelo base) |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo base Qwen2.5-1.5B-Instruct bajo Apache 2.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El entrenamiento LoRA usa rank 16, alpha 32, tres epocas y una tasa de aprendizaje de 2e-4. El dataset consta de 2.139 ejemplos de entrenamiento generados a partir de plantillas con fraseo variado (peticiones cortesas, comandos directos, fragmentos informales y preguntas), con semilla fija y script de generacion publicado en el repositorio de GitHub, de modo que los datos se regeneran de forma exacta.

Una particularidad declarada por el autor es que la ejecucion uso perdida sobre la secuencia completa, incluyendo los tokens de instruccion, porque la version fijada de TRL no aceptaba la opcion de entrenar solo sobre la respuesta. El adaptador fue entrenado y evaluado con un unico system prompt fijo, y el autor advierte que usar otro prompt cambia el comportamiento respecto a lo medido. La evaluacion se realizo con decodificacion greedy y un limite de 256 tokens nuevos.

## Capacidades

- Generacion de planes de accion estructurados en JSON con la forma `{"steps": [...]}`.
- Produccion de entre 1 y 3 pasos por plan, restringidos a 15 acciones predefinidas.
- Interpretacion de fraseo variado: ordenes directas, peticiones corteses, fragmentos informales y preguntas.
- Salida determinista orientada a formato: no mantiene conversacion ni anade explicaciones.
- Generalizacion a familias de fraseo no vistas en entrenamiento (validado en el conjunto de test).
- No ejecuta las acciones que planifica: solo genera el plan.
- No soporta tool calling generico, ni agentes multi-paso mas alla del plan de 1 a 3 pasos, ni vision, audio o modo de razonamiento extendido.

## Casos de uso

- Automatizacion de escritorio: el adaptador traduce una orden como "abre firefox y busca el tiempo en delhi" en un plan JSON que un ejecutor local interpreta para lanzar la aplicacion y realizar la busqueda. Es adecuado porque el esquema cerrado elimina ambiguedad en la salida.
- Agentes de escritorio ligeros: integrado como capa de planificacion en un agente que ejecuta acciones del sistema operativo, con 1 a 3 pasos por orden para mantener el control y la trazabilidad.
- Pruebas automatizadas de UI: generar secuencias de acciones (click, type_text, press_key, hotkey) a partir de descripciones en lenguaje natural para guiones de test reproducibles.
- Asistentes de productividad local: convertir peticiones como "crea una carpeta llamada informes y renombra el archivo" en planes ejecutables sin depender de la nube, al caber en hardware de consumo.
- Prototipado rapido de pipelines de automatizacion: el formato JSON estricto facilita la validacion con un esquema antes de ejecutar, reduciendo fallos en produccion.
- Educacion y demostraciones de fine-tuning: caso reproducible de adaptacion LoRA con dataset regenerable y evaluacion publicada, util para ensenar tecnicas de structured output.
- Filtrado y enrutado de comandos: clasificar una instruccion en un plan de acciones acotado antes de derivarla a un ejecutor especializado.

## Benchmarks y rendimiento

Evaluacion sobre 324 ejemplos reservados, con familias de fraseo ausentes en entrenamiento (greedy, 256 tokens maximos):

| Modelo | JSON valido | Esquema valido | Coincidencia exacta |
|---|---|---|---|
| Base (Qwen2.5-1.5B-Instruct) | 96,3 % (312/324) | 44,1 % (143/324) | 17,0 % (55/324) |
| Tras LoRA | 99,7 % (323/324) | 99,4 % (322/324) | 93,2 % (302/324) |

De los 22 fallos restantes, 20 parsean y cumplen el esquema pero eligen un argumento o un paso incorrecto; uno no produce JSON valido y otro rompe el esquema.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1.500 millones de parametros en fp16, el modelo base ocupa aproximadamente 3 GB; con cuantizacion a 8 bits baja a unos 1,5-2 GB y a 4 bits a alrededor de 1 GB, mas el overhead del adaptador y del contexto.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan con holgura. En entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers con PEFT (metodo documentado por el autor), llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, y vLLM o TGI si se fusionan los pesos y se sirve como modelo completo.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoRA the Explorer (este) | 1.500 M (base) + adaptador LoRA | no disponible | Structured output para 15 acciones de escritorio | MIT (base Apache 2.0) | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct (base) | 1.500 M | no disponible | Instrucciones generales, conversacion | Apache 2.0 | Ampliamente disponible |
| Adaptadores LoRA de structured output genericos | variable | variable | JSON/schema output | variable | variable |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada; la unica comparacion cuantitativa publicada es frente al modelo base.

## Limitaciones y advertencias

- El adaptador solo genera planes dentro del esquema de 15 acciones; cualquier peticion fuera de ese esquema queda fuera de alcance.
- No ejecuta las acciones que planifica: requiere un ejecutor externo.
- Fue entrenado y evaluado con un unico system prompt fijo; usar otro prompt invalida las metricas reportadas.
- El entrenamiento uso perdida sobre la secuencia completa (incluidos tokens de instruccion) por limitaciones de la version de TRL, lo que puede afectar ligeramente al comportamiento.
- Riesgo de alucinacion en argumentos: de los 22 fallos del test, 20 eligen un argumento o paso incorrecto pese a cumplir el esquema.
- No se documentan sesgos conocidos ni evaluaciones de sesgo; el modelo base puede arrastrar sesgos de sus datos de entrenamiento.
- Idiomas soportados no especificados; el dataset se genera a partir de plantillas, lo que limita la cobertura linguistica real.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validacion practicamente nulo, sin garantias de mantenimiento.
- Licencia MIT para el adaptador; el modelo base Qwen2.5-1.5B-Instruct es Apache 2.0 y pertenece a sus autores, por lo que su uso comercial queda sujeto a esa licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbhishekLang/LoRA-the-Explorer
- Codigo, generacion de dataset y evaluacion: https://github.com/Abhisheklang/LoRA-the-Explorer
- Modelo base: Qwen/Qwen2.5-1.5B-Instruct (Apache 2.0)
