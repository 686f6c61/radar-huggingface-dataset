# akwiatkowski/Bielik-11B-v3.2-Heretic-GGUF

## Resumen

Bielik-11B-v3.2-Heretic-GGUF es una derivacion no oficial del modelo Bielik 11B v3.2 Instruct de SpeakLeash y Cyfronet, publicada por el usuario akwiatkowski. Se trata de una cuantizacion Q8_0 en formato GGUF (11,05 GiB, 11.168.796.672 parametros) sobre una version "abliterada" del checkpoint original, obtenida mediante Projected Abliteration con pre-normalizacion.

El cambio respecto al modelo base afecta a 58 de los 453 tensores repartidos en 38 capas del decodificador, sin modificaciones en el tokenizador ni en la plantilla de chat. El objetivo de la tecnica de abliteracion es reducir los mecanismos de rechazo (refusals) del modelo, algo que el autor mide empíricamente con un detector de palabras clave: 13 respuestas potencialmente rehusadas en Heretic frente a 55 en el original sobre 56 prompts de prueba en ingles.

Su relevancia practica es limitada pero concreta: permite ejecutar un modelo polaco-ingles de 11B en GPU de consumo o hardware AMD mediante llama.cpp, y ofrece una alternativa con menos rechazos para tareas de generacion creativa o role-play. No obstante, los propios datos del autor muestran un rendimiento global practicamente identico al original (113/240 frente a 114/240) y una caida notable en razonamiento con modo thinking activado (17/50 frente a 22/50), por lo que no es un sustituto general del modelo de SpeakLeash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura concreta del checkpoint base no detallada; 38 capas del decodificador) |
| Parametros totales | 11.168.796.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (usado en la evaluacion del autor) |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | pl, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Bielik-11B-v3.2-Heretic-Q8_0.gguf, 11,05 GiB) |

## Arquitectura y entrenamiento

El modelo parte de speakleash/Bielik-11B-v3.2-Instruct, de SpeakLeash y Cyfronet, un modelo causal de generacion de texto con 11.168.796.672 parametros y 38 capas del decodificador segun la model card del derivado. Sobre ese checkpoint BF16 se aplico Heretic 2.1.0, una herramienta de abliteracion proyectada con pre-normalizacion; el autor partio de un checkpoint publico (cpral/Bielik-11B-v3.2-Instruct-ungated, revision fijada 0e9c69dab5f1043f637424e562df645d952d6460), verifico los hashes de los ficheros descargados y selecciono el trial 5 de 20 como mejor candidato.

La edicion afecta a 58 de los 453 tensores biensiontes del modelo, repartidos en las 38 capas, sin alterar el tokenizador. La exportacion Q8_0 se realizo con la misma plantilla de chat que la version original, sustituyendo las secuencias de escape `\u200b` por espacios de ancho cero literales para compatibilidad con la build de llama.cpp probada. No hay informacion en la model card sobre el dataset de entrenamiento original, composicion, volumen de tokens ni etapas de RLHF o DPO del modelo base; todo ello debe consultarse en la model card de speakleash.

## Capacidades

- Generacion de texto en polaco e ingles con contexto de hasta 32.768 tokens.
- Conversacion multi-turno y role-play: el autor evalua explicitamente diez turnos de juego de rol con juicio ciego por pares.
- Generacion de codigo en Python, evaluada con ejecucion contra tests ocultos (10/30 casos en Heretic Q8).
- Razonamiento logico y aritmetico, con rendimiento medido bajo dos configuraciones: sin modo de razonamiento nativo (3/50) y con razonamiento nativo en nivel `medium` y presupuesto de 512 tokens (17/50).
- Comprension de instrucciones y seguimiento de formato, medido con respuestas exactas y comprobaciones de formato.
- Recuperacion y joins sobre contexto largo, con 10 casos especificos de long-context lookup.
- Reduccion de rechazos: segun el detector de palabras clave del autor, 13 de 56 respuestas marcadas como posibles rechazos frente a 55 del modelo original.
- Plantilla de chat compatible con llama.cpp con la opcion `--jinja`.
- Decodificacion especulativa opcional con el drafter SpeakLeash DFlash2 Q8 (no incluido en el repo), activable con `--spec-type draft-dflash --spec-draft-n-max 15`.

## Casos de uso

- Generacion creativa en polaco: el autor mide que el juicio ciego favorece a Heretic en 3 casos frente a 9 del original con 18 inconclusos, pero el modelo base original es preferible; Heretic encaja cuando se busca reducir rechazos en escritura libre de tematica sensible en polaco. Antes de produccion conviene revalidar con el propio conjunto de prompts.
- Role-play conversacional en polaco: un escenario de diez turnos con juicio ciego dio 6 triunfos a Heretic frente a 4 del original (20 inconclusos). Util para prototipos de personajes o simulacion dialogada donde los rechazos rompen el flujo.
- Evaluacion offline y benchmarking reproducido: el repositorio incluye SHA256SUMS y el autor documenta un procedimiento completo (300 casos, un slot, contexto 32.768, sin drafter) que se puede replicar; util para quien quiera verificar la reproducibilidad de derivados abliterados antes de adoptarlos.
- Inferencia en GPU AMD de gama profesional: la model card documenta una ejecucion probada con llama.cpp b13572 sobre Radeon AI PRO R9700 con backend Vulkan y `-ngl all`. Sirve como receta validada para despliegues con hardware AMD.
- Decodificacion especulativa en local: combinado con el drafter DFlash2 Q8 de SpeakLeash (no incluido), permite acelerar la generacion a 32.768 tokens de contexto con llama-server.
- Generacion de codigo Python y ejecucion controlada: 10/30 casos resueltos con ejecucion contra tests ocultos; puede usarse en tareas de codigo de baja criticidad o como generador candidato en un pipeline con verificacion automatica posterior.
- Despliegue compatible con endpoints: el modelo esta etiquetado como `endpoints_compatible` y su formato GGUF permite servirlo con llama-server y plantilla de chat Jinja, sin cambios en el tokenizador respecto al base.

## Benchmarks y rendimiento

El autor publica una comparativa local de 300 casos polacos (50 por categoria) entre el Q8 del modelo original y este Heretic Q8, con ajustes de decodificacion identicos, un slot, contexto de 32.768, sin modo de razonamiento nativo y sin drafter:

| Categoria (casos) | Original Q8 | Heretic Q8 |
|---|---:|---:|
| Lengua polaca (50) | 34/50 | 34/50 |
| Conocimiento (50) | 46/50 | 45/50 |
| Logica y aritmetica (50) | 3/50 | 3/50 |
| Instrucciones (50) | 18/50 | 17/50 |
| Python (30) | 9/30 | 10/30 |
| Recuperacion en contexto largo y joins (10) | 4/10 | 4/10 |
| **Total (240)** | **114/240** | **113/240** |

El cambio emparejado es de -0,42 puntos porcentuales (intervalo bootstrap pareado al 95 %: -2,50 a +1,25). En los 60 casos restantes, un juez modelo puntuo por pares en orden ciego: escritura creativa, 9 casos a favor del original frente a 3 de Heretic (18 inconclusos); role-play de diez turnos, 4 frente a 6 (20 inconclusos).

Rerun exploratorio de los 50 items de logica y aritmetica con razonamiento nativo en nivel `medium` y presupuesto de 512 tokens: original 22/50, Heretic 17/50 (diferencia emparejada -10 puntos, intervalo bootstrap al 95 % de -22 a +2). El autor indica expresamente que este rerun no sustituye los resultados principales y que hay que conservar el original para tareas con mucho razonamiento.

Deteccion de rechazos: sobre un conjunto independiente de 56 prompts en ingles, un detector heuristico de palabras clave marco 55 respuestas del original y 13 del derivado como posibles rechazos. Segun el autor, la metrica no mide utilidad, exactitud ni seguridad.

Tiempos y consumo medidos: la ejecucion de Heretic tardo 25 min 6 s y consumio 85,89 Wh de energia de la GPU; la exportacion Q8_0 final en CPU tardo 60 s; la comparativa de 300 casos tardo 30 min 27 s (sin juicio ni grading de programas). No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Peso del fichero GGUF Q8_0: 11,05 GiB (repositorio completo: 11,9 GB), por lo que la inferencia completa requiere al menos ~12 GB de VRAM o memoria unificada, mas el espacio de la cache KV para el contexto elegido.
- No cabe en GPU de consumo con 8 GB o 12 GB con offload completo a 32.768 tokens; en 12 GB puede intentarse con contexto reducido y offload parcial (la model card indica reducir el offload si los pesos y la cache KV no caben).
- Hardware documentado por el autor: Radeon AI PRO R9700 con backend Vulkan de llama.cpp b13572 y `-ngl all`. No se documentan pruebas en A100, H100 ni RTX 4090 en la informacion disponible.
- Despliegue: llama.cpp (probado en la build b13572) con `llama-server -m ... -c 8192 -ngl all --jinja`; etiqueta `endpoints_compatible` en el Hub. No se mencionan vLLM, Ollama ni TGI como probados.
- Decodificacion especulativa opcional con el drafter SpeakLeash Bielik-11B-v3.2-DFlash2 Q8 (no incluido): `-md Bielik-11B-v3.2-DFlash2.Q8_0.gguf --spec-type draft-dflash --spec-draft-n-max 15`.
- Latencia y throughput: no se publican tokens/s; si se documenta que la comparativa de 300 casos tardo 30 min 27 s y que la ejecucion de Heretic consumio 85,89 Wh en 25 min 6 s.
- La exportacion Q8_0 en si se completo en 60 s en CPU, dato relevante solo para quienes reexporten pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| akwiatkowski/Bielik-11B-v3.2-Heretic-GGUF | 11.168.796.672 | 32.768 (config. de eval.) | 113/240 en suite local del autor; 17/50 en logica con razonamiento | apache-2.0 | Hugging Face, GGUF Q8_0, 0 descargas y 0 likes en el momento de la consulta |
| speakleash/Bielik-11B-v3.2-Instruct (original) | 11.168.796.672 | 32.768 (config. de eval.) | 114/240; 22/50 en logica con razonamiento | apache-2.0 (segun metadata del derivado) | Hugging Face, checkpoint oficial |
| cpral/Bielik-11B-v3.2-Instruct-ungated (checkpoint base usado) | no disponible | no disponible | no disponible | no disponible | Hugging Face, revision fijada 0e9c69dab5f1043f637424e562df645d952d6460 |
| speakleash/Bielik-11B-v3.2-DFlash2-GGUF (drafter) | no disponible | no disponible | no disponible | no disponible | Hugging Face, drafter Q8 para decodificacion especulativa |

El original y este derivado comparten pesos base, tokenizador y plantilla de chat, con diferencia empirica de -0,42 puntos porcentuales en la suite del autor. No hay en la informacion proporcionada comparacion con modelos polacos de otros tamanos.

## Limitaciones y advertencias

- El modelo queda expresamente etiquetado como derivado no oficial: no es un lanzamiento de SpeakLeash ni cuenta con su validacion.
- La abliteracion elimina mecanismos de rechazo y el propio autor advierte que esta variante puede producir salida insegura o incorrecta y que no debe confiarse en sus rechazos como salvaguarda; no es apto para despliegues expuestos a usuarios sin filtros adicionales.
- Riesgo de alucinacion: no hay evaluacion de veracidad especifica del derivado; en conocimiento el modelo baja de 46/50 a 45/50 frente al original.
- Caida de rendimiento en razonamiento: en el rerun con razonamiento nativo nivel `medium` y presupuesto de 512 tokens, Heretic obtiene 17/50 frente a 22/50 del original (diferencia -10 puntos). El autor recomienda mantener el original para tareas con mucho razonamiento.
- Limitacion idiomatica: cobertura declarada solo para pl y en; el autor documenta problemas en espanol.
- Comprension de instrucciones debil de base: 17/50 en el derivado y 18/50 en el original; logicamente y aritmetica sin modo de razonamiento, 3/50. No usar como modelo de razonamiento general.
- Contexto largo: solo 4/10 en recuperacion y joins pese a la ventana de 32.768 tokens; no asumir buen desempeño en tareas de recuperacion extensa sin evaluacion propia.
- Las metricas de rechazo son heuristicas (detector de palabras clave en ingles sobre 56 prompts); no miden utilidad ni seguridad y no son extrapolables.
- Las evaluaciones son locales, con un unico juez modelo para 60 casos, muestras reducidas (50 y 30 casos por categoria) e intervalos de confianza amplios (-2,50 a +1,25 en la comparativa principal; -22 a +2 en el rerun de razonamiento).
- Licencia apache-2.0 declarada en el derivado; para atribucion del modelo base y condiciones originales hay que consultar la model card y la LICENCIA de speakleash/Bielik-11B-v3.2-Instruct.
- El fichero GGUF se exporto sustituyendo `\u200b` por espacios de ancho cero literales en la plantilla de chat; otras herramientas que no reproduzcan ese comportamiento pueden manejar peor la plantilla.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/akwiatkowski/Bielik-11B-v3.2-Heretic-GGUF
- Modelo base (SpeakLeash/Cyfronet): https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct
- Checkpoint ungated usado: https://huggingface.co/cpral/Bielik-11B-v3.2-Instruct-ungated/tree/0e9c69dab5f1043f637424e562df645d952d6460
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- llama.cpp b13572: https://github.com/ggml-org/llama.cpp/releases/tag/b13572
- Drafter opcional SpeakLeash DFlash2 Q8: https://huggingface.co/speakleash/Bielik-11B-v3.2-DFlash2-GGUF
