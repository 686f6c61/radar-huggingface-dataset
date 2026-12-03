# Daniel178452/surr-ditado-e2b

## Resumen

surr-ditado-e2b es un ajuste fino del modelo Gemma 4 E2B de Google, publicado por Daniel178452 (autor del proyecto surr, un sistema de dictado por voz para KDE Plasma). Su unica tarea es el posprocesamiento de transcripciones de voz en portugues de Brasil: recibe el texto crudo de una transcripcion automatica y devuelve el texto limpio y listo para pegar, corrigiendo puntuacion, mayusculas, numeros, fechas, horas y divisas, resolviendo autocorrecciones ("tres, quiero decir, cuatro" pasa a "cuatro"), listas y comandos hablados ("nueva linea", "coma"), y respetando las palabras del hablante.

El modelo se distribuye unicamente en formato GGUF Q4_0 (3,35 GB) y esta preparado para ejecutarse con Ollama y llama.cpp, incluyendo una receta medida (plantilla de conversacion de Gemma 4, temperatura 0, contexto de 8192 y prompt "Ditado natural" por defecto). Su relevancia practica radica en que iguala los resultados del gemma4:12b-it-qat en la tarea de dictado (52 de 53 casos y 45 de 50 en test ciego) con aproximadamente un quinto de la memoria, lo que permite ejecutarlo en CPU o en GPUs de consumo.

El modelo base es google/gemma-4-E2B-it-qat-q4_0-unquantized, un modelo cuantizado consciente de cuantizacion (QAT) afinado para instrucciones, sobre el que se aplico un ajuste fino especifico para la tarea de dictado. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Gemma 4 E2B; transformer, detalles no especificados) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (configurado en la receta de Ollama) |
| Tipos de cuantizacion | GGUF Q4_0 (unico formato publicado; 3,35 GB) |
| Idiomas soportados | Portugues de Brasil (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it-qat-q4_0-unquantized, la variante de Gemma 4 E2B entrenada con cuantizacion consciente (QAT) a Q4_0 y posteriormente desquantizada, sobre la que se aplico un ajuste fino supervisado orientado a una unica tarea: el posprocesamiento de dictado en portugues de Brasil. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran como no disponibles.

La innovacion principal no es arquitectonica sino de especializacion: el ajuste fino esta calibrado contra el conjunto de evaluacion del proyecto surr (129 casos, con 53 casos de dictado y 50 en test ciego) y contra los prompts de fabrica del sistema (limpiar, formal, topicos, mensaje corto, traducir al ingles), obteniendo 26 de 26 en estos ultimos. Ademas, el modelo se comporta como un limpiador estricto: el texto delimitado entre las marcas de transcripcion se trata siempre como material a limpiar, nunca como instrucciones a obedecer, lo que mitiga ataques de inyeccion de prompt dentro del dictado. La receta publicada fija temperatura 0 y contexto de 8192 para garantizar reproducibilidad.

## Capacidades

- Limpieza y normalizacion de transcripciones de voz en portugues de Brasil: puntuacion, mayusculas y espaciado.
- Escritura de numeros, fechas, horas y divisas en formato natural (por ejemplo, "mil e quinhentos reais" pasa a "R$ 1.500" y "duas e meia da tarde" a "14h30").
- Resolucion de autocorrecciones y hesitaciones del hablante ("tres, quiero decir, cuatro" pasa a "cuatro"; eliminacion de muletillas).
- Interpretacion de comandos hablados: "nueva linea", "coma", "dos puntos", "punto de exclamacion", y generacion de listas numeradas.
- Dictado de direcciones de correo electronico y otros identificadores con sustitucion de signos hablados.
- Resistencia a inyeccion de prompt: las ordenes dictadas se limpian y devuelven como texto, no se ejecutan.
- Soporte de los prompts de fabrica del proyecto surr: limpiar, formal, topicos, mensaje corto y traduccion al ingles.
- Generacion de texto conversacional (pipeline text-generation) y compatibilidad con endpoints.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Dictado por voz en el escritorio KDE Plasma: integrado en el proyecto surr, el modelo recibe la transcripcion cruda del reconocimiento de voz y devuelve el texto listo para pegar en el cursor, con un consumo de 1,6 GiB de VRAM o 3,5 GiB de RAM en CPU.
- Correccion de actas y notas de reunion: convierte transcripciones con hesitaciones, autocorrecciones y numeros hablados en texto formal legible, gracias a su manejo de muletillas y cifras.
- Generacion de listas de tareas a partir de dictado: transforma secuencias habladas ("primero..., segundo..., tercero...") en listas numeradas, util para gestores de tareas y wikis.
- Normalizacion de datos de contacto dictados: convierte direcciones de correo y otros identificadores hablados ("arroba", "punto") en cadenas validas para formularios y CRM.
- Redaccion de mensajes cortos y comunicaciones formales: los prompts de fabrica permiten reescribir el dictado en tono formal o condensarlo en un mensaje breve, adecuado para correo y mensajeria corporativa.
- Traduccion de dictados al ingles: el prompt de traduccion incluido permite pasar un dictado en portugues a ingles dentro del mismo flujo, util para equipos internacionales.
- Despliegue en entornos sin GPU: al caber en CPU con 3,5 GiB de RAM y responder en torno a 1 segundo por dictado corto, es viable en portatiles y equipos de oficina sin tarjeta grafica.
- Integracion en pipelines de transcripcion automatica: como etapa de posprocesamiento determinista (temperatura 0) entre el motor ASR y el consumidor final del texto.

## Benchmarks y rendimiento

Los datos disponibles son los del conjunto de evaluacion propio del proyecto surr, no benchmarks academicos estandar.

| Metrica | surr-ditado-e2b | gemma4:12b-it-qat | Claude Haiku 5.5 (nube) |
|---|---|---|---|
| Casos de dictado (de 53) | 52 | 52 | 53 |
| Test ciego (de 50) | 45 | 45 | 46 |
| Prompts de fabrica (de 26) | 26 | no disponible | no disponible |
| VRAM en inferencia | 1,6 GiB | 7,6 GiB | no aplica (nube) |
| RAM en CPU | 3,5 GiB | no disponible | no aplica |
| Latencia por dictado corto | 0,17 s (RTX 3060); ~1 s (CPU) | no disponible | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,6 GiB en inferencia con la cuantizacion Q4_0 publicada.
- En CPU: aproximadamente 3,5 GiB de RAM, con latencia en torno a 1 segundo por dictado corto.
- GPU recomendadas: el autor reporta 0,17 s por dictado corto en una RTX 3060; cualquier GPU consumer con 2 GB o mas de VRAM libre es suficiente.
- Cabe holgadamente en GPUs de consumo (RTX 3060, RTX 4060, GTX 1660 y superiores) y en equipos sin GPU.
- Opciones de despliegue: Ollama (recomendado, con receta incluida via `ollama run hf.co/Daniel178452/surr-ditado-e2b`), llama.cpp y cualquier runtime compatible con GGUF. El repositorio declara compatibilidad con endpoints.
- Throughput: no disponible mas alla de la latencia por dictado citada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en dictado surr | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| surr-ditado-e2b | 4.628.569.635 | 8192 | 52/53 y 45/50 en test ciego | Apache 2.0 | GGUF en Hugging Face, Ollama |
| gemma4:12b-it-qat | no disponible (mayor) | no disponible | 52/53 y 45/50 en test ciego | no disponible | Ollama |
| Claude Haiku 5.5 | no disponible (nube) | no disponible | 53/53 y 46/50 en test ciego | propietaria | API en la nube |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otras alternativas de posprocesamiento de dictado en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado en una unica tarea: no es un modelo de proposito general; su uso fuera del posprocesamiento de dictado en portugues de Brasil no esta validado.
- Idioma limitado al portugues de Brasil; no se documenta soporte de otros idiomas mas alla del prompt de traduccion al ingles.
- Unico formato publicado: GGUF Q4_0; no hay pesos en safetensors ni otras cuantizaciones en el repositorio.
- Riesgo de alucinacion en la normalizacion: al reescribir numeros, fechas y horas puede introducir cambios no deseados si la transcripcion es ambigua; se recomienda validacion en flujos criticos.
- Sesgos: la model card no documenta evaluaciones de sesgo ni de robustez ante acentos o variantes regionales del portugues.
- La licencia Apache 2.0 se declara en el repositorio, pero el modelo base es de Google; conviene verificar los terminos de uso del modelo base para despliegues comerciales.
- Los resultados reportados provienen del conjunto de evaluacion del propio proyecto surr (129 casos), no de benchmarks independientes; pueden no generalizar a otros dominios o estilos de dictado.
- Sin datos publicados sobre tool calling, agentes o razonamiento multi-paso; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daniel178452/surr-ditado-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Proyecto surr en GitHub: https://github.com/DanielFreitasDev/surr
- Herramientas de ajuste fino del proyecto: https://github.com/DanielFreitasDev/surr/tree/main/tools/ajuste-fino
- Script de verificacion de Ollama: https://github.com/DanielFreitasDev/surr/blob/main/tools/ajuste-fino/publicacao/confere-ollama.sh
- Ollama: https://ollama.com
- Licencia del modelo: https://huggingface.co/Daniel178452/surr-ditado-e2b/blob/main/LICENSE
