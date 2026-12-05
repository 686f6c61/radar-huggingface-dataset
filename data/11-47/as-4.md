# 11-47/AS.4

## Resumen

Agent-1M-Adaptive (publicado en Hugging Face como `11-47/AS.4` por el usuario 11-47) es un modelo de lenguaje de tamano muy reducido, aproximadamente 950.208 parametros, entrenado desde cero. Su proposito no es la generacion de texto generalista, sino la ejecucion de tareas de tipo agente: sigue un formato estructurado de instruccion, razonamiento (etiquetas think), llamada a funcion, resultado de herramienta y respuesta final. El modelo usa un tokenizer derivado de CodeGemma podado a 343 tokens, con un fichero `vocab_map.json` que mapea los ids locales a los ids originales de CodeGemma.

La relevancia de este modelo es experimental y metodologica mas que practica: documenta un ciclo de aprendizaje adaptativo autonomo en el que el modelo genera sus propias trayectorias, las verifica y actualiza sus pesos, con rollback cuando la puntuacion en el conjunto de validacion empeora. El autor reporta una puntuacion inicial en held-out de 0,537 que sube a 0,553 tras el aprendizaje adaptativo, aunque con una diferencia muy marcada entre frases vistas (0,993) y no vistas (0,113), lo que sugiere un ajuste muy superficial.

El repositorio tiene un tamano de 0,0 GB y no incluye informacion sobre licencia, idiomas ni pipeline. Se trata, por tanto, de un artefacto de investigacion de nicho, sin senales de adopcion (0 descargas, 0 likes) y sin garantias de produccion.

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
| Formato de pesos | no disponible (el repo figura con 0,0 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card indica que el modelo se entreno desde cero con aproximadamente 950.208 parametros. No se detalla el tipo de bloque (transformer denso, atencion completa o variantes), el numero de capas, la dimension oculta ni la longitud de contexto. El tokenizer es una version podada de CodeGemma limitada a 343 tokens, lo que reduce drasticamente el vocabulario y explica en parte el tamano tan bajo del modelo; el mapeo entre ids locales y originales se guarda en `vocab_map.json`.

El entrenamiento se organiza en dos fases. La fase A produce un modelo base cuya puntuacion en held-out es 0,537. Sobre esa base se aplica un ciclo de aprendizaje adaptativo autonomo: el modelo genera trayectorias, las verifica y actualiza sus pesos, registrando cada ronda en `adapt_log.jsonl` y las trayectorias autogeneradas verificadas en `experience.jsonl`. La regla de control es que las tareas de held-out nunca se usan para entrenar y cualquier actualizacion que empeore la puntuacion de held-out se revierte. No se mencionan RLHF, DPO ni datos de preentrenamiento en tokens.

## Capacidades

- Generacion de llamadas a funciones dentro de un formato fijo: instruccion, etiquetas think, llamada a funcion, resultado de herramienta y respuesta.
- Uso de un conjunto cerrado de herramientas: add, sub, mul, max, min, sum, sort, reverse, upper, length, remember y recall.
- Razonamiento multi-paso encadenado mediante la alternancia de llamadas a herramientas y resultados ejecutados por el harness externo.
- Memoria simple a traves de las herramientas remember y recall.
- Aprendizaje adaptativo autonomo con verificacion de trayectorias y rollback ante degradacion en held-out.
- Capacidades multilingues: no disponibles.
- Vision, audio o modo thinking libre: no disponibles; el formato de etiquetas think es estructural, no un modo de razonamiento extendido.

## Casos de uso

- Investigacion sobre aprendizaje autonomo: el modelo sirve como banco de pruebas de bajo coste para estudiar ciclos de autogeneracion, verificacion y rollback, ya que entrena y evalua en segundos con menos de un millon de parametros.
- Evaluacion de sobreajuste a plantillas: la brecha entre frases vistas (0,993) y no vistas (0,113) lo convierte en un caso de estudio util para medir generalizacion linguistica en agentes pequenos.
- Prototipado de harness de herramientas: permite validar el bucle instruccion, llamada, resultado y respuesta sin coste de GPU, usando las doce herramientas definidas.
- Docencia y demostraciones: ilustra de forma tangible el formato de function calling y la diferencia entre razonamiento estructurado y comprension real del lenguaje.
- Pruebas de tokenizers podados: el mapeo de 343 tokens a CodeGemma permite experimentar con vocabularios reducidos y su impacto en tareas de agente.
- Generacion de datos sinteticos de trayectorias: el fichero `experience.jsonl` puede reutilizarse como semilla para entrenar modelos mayores en tareas aritmeticas y de manipulacion de listas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Puntuacion held-out, fase A | 0,537 |
| Puntuacion held-out tras aprendizaje adaptativo | 0,553 |
| Precisión con frases vistas | 0,993 |
| Precision con frases no vistas | 0,113 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en precision completa, dado el tamano de ~950.208 parametros; cabe en CPU sin problema.
- GPU recomendadas: ninguna en particular; cualquier CPU moderna es suficiente y una GPU consumer solo aportaria ventajas marginales.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU.
- Opciones de despliegue: no se documentan; al no especificarse el formato de pesos, no puede confirmarse compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Agent-1M-Adaptive | ~950.208 | no disponible | Agente con herramientas y aprendizaje adaptativo | no disponible |
| SmolLM2-135M | 135 M | 8.192 tokens | LM generalista | Apache 2.0 |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | LM generalista con tool calling | Apache 2.0 |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | LM generalista | Apache 2.0 |

La comparacion es asimetrica: los tres alternativos son modelos de lenguaje generalistas con licencia permisiva y contexto documentado, mientras que Agent-1M-Adaptive es un experimento de agente especializado sin licencia ni formato de pesos publicados.

## Limitaciones y advertencias

- Generalizacion muy limitada: la precision cae de 0,993 a 0,113 al cambiar la formulacion de la instruccion, lo que indica dependencia fuerte de plantillas.
- Sesgos conocidos: no disponibles; no se documenta composicion del dataset ni evaluacion de sesgos.
- Riesgo de alucinacion: alto en cualquier entrada fuera del formato entrenado, dado el tamano y la especializacion del modelo.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede asumirse uso comercial.
- Contexto e idiomas: no documentados; no debe asumirse soporte multilingue ni ventanas largas.
- Repositorio de 0,0 GB: no se confirma que los pesos esten publicados ni en que formato.
- Sin adopcion ni validacion externa: 0 descargas y 0 likes en el momento de la consulta.
- No apto para produccion: su uso razonable es la investigacion y la docencia, no el despliegue real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/11-47/AS.4
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
