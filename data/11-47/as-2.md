# 11-47/AS.2

## Resumen

Agent-1M-Adaptive (publicado en Hugging Face como `11-47/AS.2`) es un modelo de lenguaje de escala muy reducida, aproximadamente 950.208 parametros, entrenado desde cero por el usuario 11-47. No es un modelo de proposito general: esta disenado especificamente para ejecutar tareas de agente con llamadas a herramientas (tool calling) siguiendo un formato fijo de instruccion, razonamiento, llamada a funcion, resultado de herramienta y respuesta final.

El modelo emplea un tokenizador derivado de CodeGemma podado a 343 tokens, con un fichero `vocab_map.json` que mapea los identificadores locales a los identificadores originales de CodeGemma. Dispone de un conjunto cerrado de doce herramientas aritmeticas y de manipulacion de cadenas (add, sub, mul, max, min, sum, sort, reverse, upper, length, remember, recall).

La relevancia de este modelo no reside en su capacidad bruta, sino en su metodologia: incorpora un bucle de aprendizaje adaptativo autonomo que genera trayectorias propias, las verifica y solo aplica actualizaciones si no degradan la puntuacion en un conjunto held-out. El repositorio tiene 0 GB y no se ha publicado informacion sobre licencia, idiomas ni pipeline, lo que limita su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer entrenado desde cero, segun la model card) |
| Parametros totales | ~950.208 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0.0 GB; tags: pytorch) |

## Arquitectura y entrenamiento

La model card indica que el modelo se entrena desde cero con aproximadamente 950.208 parametros y un tokenizador CodeGemma podado a 343 tokens. No se especifica el tipo exacto de arquitectura (transformer denso, atencion lineal, etc.), el numero de capas, la dimension oculta ni el numero de cabezas de atencion. Tampoco se detalla el volumen de tokens de entrenamiento ni la composicion del dataset.

El elemento diferencial es el entrenamiento en dos fases. La fase A alcanza una puntuacion de 0,537 en el conjunto held-out. Posteriormente se aplica un aprendizaje adaptativo autonomo que eleva la puntuacion a 0,553, con un desglose muy asimetrico: 0,993 en frases ya vistas y 0,113 en frases no vistas. El proceso queda registrado en `adapt_log.jsonl` (una entrada por ronda) y `experience.jsonl` (trayectorias autogeneradas y verificadas). Las tareas held-out nunca se usan para entrenar y cualquier actualizacion que reduzca la puntuacion held-out se revierte, lo que constituye un mecanismo de control de regresion.

El formato de interaccion es estricto: instruccion, etiquetas think, llamada a funcion, resultado de herramienta ejecutada por el harness, y asi sucesivamente hasta la respuesta final. Las herramientas disponibles son add, sub, mul, max, min, sum, sort, reverse, upper, length, remember y recall.

## Capacidades

- Generacion de llamadas a funciones dentro de un conjunto cerrado de doce herramientas aritmeticas y de cadenas.
- Razonamiento de varios pasos encadenando llamadas a herramientas con sus resultados intermedios.
- Uso de memoria simple mediante las herramientas remember y recall.
- Capacidad de aprendizaje adaptativo autonomo con verificacion y rollback de actualizaciones.
- No se ha documentado soporte multilingue, vision, audio ni generacion de texto libre fuera del flujo de agente.
- No se ha documentado soporte de tool calling fuera del conjunto fijo de herramientas.

## Casos de uso

- Demostracion educativa de agentes con tool calling: el modelo sirve para ilustrar el ciclo completo instruccion, razonamiento, llamada a funcion y respuesta en un entorno controlado con doce herramientas, sin coste de inferencia apreciable.
- Investigacion sobre aprendizaje adaptativo: el par `adapt_log.jsonl` y `experience.jsonl` permite estudiar como evoluciona la puntuacion held-out ronda a ronda y como funciona el mecanismo de rollback.
- Pruebas de harness de agentes: util para validar el comportamiento de un orquestador que ejecuta herramientas y realimenta resultados al modelo.
- Benchmark de sobreajuste a fraseo: la diferencia entre 0,993 en frases vistas y 0,113 en no vistas lo convierte en un caso de estudio sobre generalizacion en modelos diminutos.
- Prototipado de pipelines aritmeticos: tareas de suma, resta, multiplicacion, maximo, minimo, ordenacion e inversion de cadenas pueden delegarse a las herramientas del modelo.
- Educacion en tokenizacion: el fichero `vocab_map.json` y la poda a 343 tokens permiten explicar el mapeo de vocabulario y sus efectos en modelos pequenos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fase A, held-out | 0,537 |
| Tras aprendizaje adaptativo, held-out | 0,553 |
| Fraseo visto | 0,993 |
| Fraseo no visto | 0,113 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de ~950.208 parametros.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o integradas modernas; tambien en CPU.
- GPU recomendadas: no aplica, el modelo es demasiado pequeno para requerir aceleracion dedicada.
- Opciones de despliegue: no se han documentado; al no publicarse formato de pesos, no puede confirmarse compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de ~950.000 parametros con tool calling y aprendizaje adaptativo autonomo en la informacion proporcionada.

## Limitaciones y advertencias

- Generalizacion muy limitada: 0,113 de puntuacion en fraseo no visto frente a 0,993 en fraseo visto indica un sobreajuste severo a las formulaciones de entrenamiento.
- Repositorio vacio o sin pesos publicados (0.0 GB), lo que impide su uso practico tal como esta.
- Licencia no especificada: no puede asumirse uso comercial.
- Idiomas no documentados; el tokenizador CodeGemma podado a 343 tokens sugiere un vocabulario muy restringido.
- Conjunto de herramientas cerrado y no extensible sin reentrenamiento.
- Riesgo de alucinacion en la seleccion de herramienta o en la sintesis de la respuesta final, aunque el harness mitiga parte del riesgo al ejecutar las funciones.
- Sin informacion sobre sesgos, contexto maximo ni formato de pesos; no apto para produccion sin auditoria previa.

## Enlaces

- Hugging Face: https://huggingface.co/11-47/AS.2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
