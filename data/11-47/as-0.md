# 11-47/AS.0

## Resumen

Agent-1M-Adaptive es un modelo de lenguaje de muy pequeno tamano (aproximadamente 950.208 parametros) entrenado desde cero por el autor independiente 11-47. Su proposito declarado es ejecutar tareas de agente: interpretar una instruccion, razonar, emitir llamadas a funciones de una herramienta del conjunto disponible, procesar el resultado devuelto por el harness y producir una respuesta final. El modelo no es un LLM de proposito general, sino un experimento de investigacion sobre aprendizaje adaptativo autonomo con un presupuesto computacional minimo.

La relevancia del modelo es metodologica mas que practica: incorpora un bucle de aprendizaje adaptativo en el que el modelo genera sus propias trayectorias, las verifica y las incorpora como experiencia, con retroceso automatico de las actualizaciones que empeoran la puntuacion en el conjunto reservado. El tokenizador es CodeGemma podado a 343 tokens, con un fichero de mapeo de identificadores locales a los originales. No se dispone de informacion sobre arquitectura interna, licencia ni idiomas soportados.

El repositorio tiene un tamano de 0.0 GB y no registra descargas ni likes en el momento de la consulta, lo que sugiere un artefacto de investigacion reciente y sin adopcion publica. La model card reporta una puntuacion de 0.537 en el conjunto reservado de la fase A, que sube a 0.553 tras el aprendizaje adaptativo autonomo, con una fuerte asimetria entre formulaciones vistas (0.993) y no vistas (0.113).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer entrenado desde cero, segun la model card) |
| Parametros totales | ~950.208 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio con tags de pytorch) |

## Arquitectura y entrenamiento

La model card indica que el modelo fue entrenado desde cero, sin partir de un modelo base preentrenado, y que emplea el tokenizador de CodeGemma podado a un vocabulario de 343 tokens. El fichero `vocab_map.json` mapea los identificadores locales a los identificadores originales de CodeGemma. No se especifica el numero de capas, dimensiones ocultas, mecanismo de atencion ni volumen de tokens de entrenamiento.

El entrenamiento se organiza en fases. La fase A produce una puntuacion de 0.537 en el conjunto reservado. Sobre esa base se aplica un proceso de aprendizaje adaptativo autonomo: el modelo genera trayectorias, las verifica y las almacena en `experience.jsonl`, y cada ronda queda registrada en `adapt_log.jsonl`. Las tareas reservadas nunca se usan para entrenar y cualquier actualizacion que degrade la puntuacion en ese conjunto se revierte. El resultado tras la adaptacion es 0.553, con 0.993 en formulaciones vistas y 0.113 en formulaciones no vistas.

El formato de interaccion es un protocolo estructurado de agente: instruccion, etiquetas think para el razonamiento, llamada a funcion, resultado de la herramienta ejecutada por el harness, y asi sucesivamente hasta la respuesta final. Las herramientas disponibles son add, sub, mul, max, min, sum, sort, reverse, upper, length, remember y recall.

## Capacidades

- Ejecucion de tareas de agente con bucle multi-paso: instruccion, razonamiento, llamada a herramienta, procesamiento del resultado y respuesta.
- Llamada a funciones (function calling) sobre un conjunto cerrado de doce herramientas aritmeticas, de manipulacion de cadenas y de listas, y de memoria (remember y recall).
- Razonamiento intermedio mediante etiquetas think antes de emitir la llamada a herramienta.
- Aprendizaje adaptativo autonomo con verificacion de trayectorias y retroceso ante degradacion en el conjunto reservado.
- Memoria explicita dentro de la sesion mediante las herramientas remember y recall.
- Generacion de texto libre: no disponible como capacidad declarada; el modelo esta orientado al protocolo de agente.
- Capacidades multilingues: no disponible.
- Vision, audio, modo thinking extendido: no disponibles.

## Casos de uso

- Investigacion sobre aprendizaje adaptativo: el modelo sirve como banco de pruebas a escala minima para estudiar bucles de autoentrenamiento con verificacion y retroceso, gracias a los registros `adapt_log.jsonl` y `experience.jsonl`.
- Evaluacion de protocolos de agente: permite experimentar con el formato instruccion, etiquetas think, llamada a funcion y resultado de herramienta sin coste computacional apreciable.
- Educacion y docencia: por su tamano inferior al millon de parametros, es util para ilustrar como se estructura una trayectoria de agente y como se valida contra un conjunto reservado.
- Pruebas de harness y tooling: al disponer de un conjunto cerrado y bien definido de doce herramientas, sirve para validar el ejecutor de herramientas y el parseo del protocolo antes de escalar a modelos mayores.
- Analisis de generalizacion a formulaciones: la brecha entre 0.993 en formulaciones vistas y 0.113 en no vistas lo convierte en un caso de estudio sobre sobreajuste a la forma de la instruccion.
- Prototipado de memoria conversacional: las herramientas remember y recall permiten experimentar con estado explicito dentro de la sesion en un entorno de bajo coste.

## Benchmarks y rendimiento

| Metrica | Fase A (held-out) | Tras aprendizaje adaptativo |
|---|---|---|
| Puntuacion global en conjunto reservado | 0.537 | 0.553 |
| Formulaciones vistas | no disponible | 0.993 |
| Formulaciones no vistas | no disponible | 0.113 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de aproximadamente 950.208 parametros; en la practica cabe en CPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer moderna es sobredimensionada para este modelo.
- Cabe en GPU consumer: si, en cualquier GPU consumer, e incluso en entornos sin GPU.
- Opciones de despliegue: no disponibles de forma especifica; el repositorio esta etiquetado con pytorch, por lo que la via natural es cargar los pesos con PyTorch. No hay confirmacion de soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. Por el numero de parametros, la latencia deberia ser del orden de microsegundos a milisegundos por paso en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de agente entrenados desde cero con menos de un millon de parametros y un protocolo de herramientas cerrado. Las alternativas habituales de la categoria de agentes (modelos de 7B a 70B con function calling) no son comparables en escala ni en enfoque.

## Limitaciones y advertencias

- Sobreajuste severo a la formulacion: 0.993 en formulaciones vistas frente a 0.113 en no vistas indica una generalizacion muy limitada fuera de las plantillas de instruccion del entrenamiento.
- Puntuacion global modesta: 0.553 en el conjunto reservado, con una mejora de solo 0.016 tras el aprendizaje adaptativo, lo que sugiere un margen de mejora estrecho con el procedimiento actual.
- Ambito funcional restringido: las herramientas se limitan a operaciones aritmeticas, de cadenas, de listas y de memoria; no hay soporte declarado de codigo, matematicas complejas ni conocimiento general.
- Capacidad linguistica muy limitada por el vocabulario podado a 343 tokens; no se declaran idiomas soportados.
- Licencia no disponible: no puede asumirse permiso para uso comercial sin consultar al autor.
- Ausencia de datos de arquitectura y de contexto: imposibilita estimar el comportamiento con entradas largas.
- Riesgo de alucinacion en la seleccion de herramienta y en los argumentos: no se documentan tasas de error por herramienta.
- Sin adopcion ni validacion externa: cero descargas y cero likes, sin evaluaciones independientes publicadas.
- El proceso de aprendizaje adaptativo se valida contra un unico conjunto reservado; no hay evidencia de robustez frente a distribuciones distintas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/11-47/AS.0
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
