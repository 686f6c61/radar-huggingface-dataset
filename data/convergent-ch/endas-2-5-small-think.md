# Convergent-ch/Endas-2.5-Small-Think

## Resumen

Endas 2.5 Small Think es un sistema multiagente ("Army of Models") publicado por Convergent-ch que no dispone de pesos propios, sino que orquesta un equipo de modelos existentes mediante el script `endas.py` sobre Ollama. El componente central es un divisor de entrada basado en Qwen3.5-4B (Alibaba Cloud, Apache-2.0) en modo thinking, que analiza cada peticion y la descompone en tareas etiquetadas como `CALC`, `SOLVE`, `CODE` y `TEXT`, derivando cada subtarea a un modelo especializado del equipo.

El equipo combina Qwen3.5-4B (4B, planificador), Quasar 3.0 2B (2B, programacion y problemas verbales), Quasar 3.2-Math-8.1M (8,1M, aritmetica verificada con calculadora) y Endas 2.5 Mini Writer (246M, redaccion de resultados calculados), sumando aproximadamente 6,3B de parametros contados una sola vez. La propuesta es relevante porque demuestra que la orquestacion de modelos pequenos con verificacion externa (calculadora, runner de Python y runner de tests) puede superar a un modelo de 2B aislado en tareas aritmeticas y de codigo, con una huella total modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema multiagente orquestado (sin pesos propios); divisor Qwen3.5-4B en modo thinking |
| Parametros totales | Aproximadamente 6,3B (suma de los miembros del equipo, cada peso contado una vez) |
| Parametros activos | No aplica (no es un modelo MoE unico; es orquestacion de modelos separados) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (depende de los modelos subyacentes en Ollama) |
| Idiomas soportados | Ingles (english first) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (el repositorio contiene `endas.py`; los pesos residen en los repositorios de cada modelo miembro) |

## Arquitectura y entrenamiento

Endas 2.5 Small Think no es un transformer entrenado de forma conjunta, sino un pipeline de orquestacion. El divisor, Qwen3.5-4B, no ha sido fine-tuned: se guia mediante un prompt de planificacion y opera en modo thinking, generando primero notas de razonamiento y despues lineas de plan (`CALC`, `SOLVE`, `CODE`, `TEXT`) que enrutan cada subtarea al miembro correspondiente del equipo. Para peticiones de conocimiento y chat, las notas del divisor constituyen directamente la respuesta, ya que en pruebas resultaron mejores que la salida del escritor pequeno; el escritor (Endas 2.5 Mini Writer, 246M) se emplea solo para verbalizar resultados calculados y codigo.

El flujo hereda el diseno de Endas 2.5 Mini, con la diferencia clave de que el divisor piensa antes de planificar y de que las peticiones de conocimiento se responden directamente desde las notas del divisor. La verificacion se realiza con herramientas externas: una calculadora para aritmetica, un runner de Python y un runner de tests. El runner de Python ejecuta programas con `python -I -S` en una carpeta temporal, con limite de 10 s, importacion restringida a una lista corta de modulos matematicos y bloqueo de acceso a ficheros, procesos y red antes de la ejecucion.

## Capacidades

- Generacion de texto y respuesta a peticiones de conocimiento y chat directamente desde las notas del divisor en modo thinking.
- Razonamiento multi-paso mediante planificacion explicita en lineas `CALC`, `SOLVE`, `CODE` y `TEXT`.
- Aritmetica verificada: productos grandes, sumas, porcentajes y parentesis, con calculadora como comprobacion.
- Resolucion de problemas verbales (GSM8K) delegando en Quasar 3.0 2B.
- Generacion de codigo con ejecucion contra tests (HumanEval) mediante runner de Python y runner de tests.
- Orquestacion multiagente: reparto de subtareas entre miembros especializados del equipo.
- Soporte de modo thinking en el divisor (etiquetas think).
- Capacidades multilingues limitadas: ingles como idioma principal.
- No se documenta soporte de tool calling generico, vision, audio ni function calling fuera de las herramientas internas del pipeline.

## Casos de uso

- Automatizacion de calculos financieros y porcentajes: el pipeline enruta operaciones aritmeticas al miembro Quasar 3.2-Math-8.1M y las valida con calculadora, lo que reduce errores en tareas como "15% de 840" frente a un modelo aislado.
- Resolucion de problemas matematicos verbales: GSM8K con 78/100 en los problemas 100-199, adecuado para asistencia educativa o generacion de ejercicios resueltos con verificacion.
- Generacion y validacion de codigo en pipelines de desarrollo: el miembro Quasar 3.0 2B produce codigo y el runner de tests lo ejecuta contra pruebas (HumanEval 68/100), util como paso de pre-validacion en CI o como asistente local de programacion.
- Asistente local en hardware de consumo: el sistema completo cabe en una RTX 3060 Ti con Ollama, con respuestas de 4-23 s, apropiado para entornos sin GPU de datacenter.
- Prototipado de arquitecturas multiagente: `endas.py` sirve como referencia reproducible para investigar orquestacion de modelos pequenos con verificacion externa.
- Clasificacion y enrutado de peticiones mixtas: el divisor descompone consultas que combinan calculo, codigo y texto (por ejemplo, "What is 15% of 840? Also, why is the sky blue?"), aunque el autor advierte que las peticiones mixtas no siempre se resuelven por completo.
- Evaluacion comparativa de estrategias de razonamiento: permite contrastar modo thinking frente a no-thinking en modelos pequenos con el mismo conjunto de pruebas.

## Benchmarks y rendimiento

| Test | Endas 2.5 Small Think | Endas 2.5 Mini | Quasar 3.0 2B solo | 2B con thinking |
|---|---:|---:|---:|---:|
| Aritmetica: 100 problemas generados (productos grandes, sumas, porcentajes, parentesis) | 96/100 | 96/100 | 53/100 | - |
| GSM8K, problemas de test 100-199 | 78/100 | 77/100 | 73/100 | 68/100 |
| HumanEval, primeras 100 tareas (codigo ejecutado contra tests) | 68/100 | 66/100 | 64/100 | - |
| Planes: 206 peticiones held-out, mismos tipos de tarea en el mismo orden | 190/206 | 195/206 | - | - |

Notas del autor: solo la brecha en aritmetica es claramente significativa; con 100 problemas, una diferencia de 2-5 puntos esta dentro del ruido. Qwen3.5-4B aislado no se midio en estas suites. La comprobacion de planes usa las etiquetas de los datos de entrenamiento de Mini, y el divisor de Small Think nunca se entreno en ese formato, lo que explica su puntuacion ligeramente inferior. El cambio que permite al divisor responder preguntas de conocimiento directamente se introdujo despues del test de chat, por lo que no esta medido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor reporta ejecucion en una RTX 3060 Ti (8 GB) con Ollama, lo que sugiere que el equipo completo cabe en 8 GB en cuantizaciones habituales de Ollama.
- GPU recomendadas: RTX 3060 Ti como referencia medida por el autor; no se documentan pruebas en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: si, segun la referencia de RTX 3060 Ti.
- Opciones de despliegue: Ollama (flujo documentado con `ollama pull qwen3.5:4b` y `ollama create` para cada miembro); no se documentan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: 4-23 s por respuesta corta en RTX 3060 Ti, debido a que el divisor piensa primero. No se reporta throughput en tokens por segundo.
- Nota de acceso: Endas 2.5 Mini Writer requiere acceso bajo peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Endas 2.5 Small Think | ~6,3B (equipo) | No disponible | Aritmetica 96/100, GSM8K 78/100, HumanEval 68/100 | Apache-2.0 | Publico en Hugging Face (writer bajo peticion) |
| Endas 2.5 Mini | ~3,06B (equipo) | No disponible | Aritmetica 96/100, GSM8K 77/100, HumanEval 66/100 | No disponible en la informacion | Publico en Hugging Face |
| Quasar 3.0 2B solo | 2B | No disponible | Aritmetica 53/100, GSM8K 73/100, HumanEval 64/100 | No disponible en la informacion | Publico en Hugging Face |
| Endas 2.5 Medium Coder | ~15B (equipo) | No disponible | No disponible | No disponible en la informacion | Publico en Hugging Face |

## Limitaciones y advertencias

- Velocidad: 4-23 s por respuesta corta en RTX 3060 Ti, penalizado por el modo thinking del divisor.
- Peticiones mixtas: se manejan mejor que en Endas 2.5 Mini, pero no siempre de forma completa.
- Idioma: ingles primero; el soporte de otros idiomas no esta documentado.
- Alucinacion: el sistema depende de modelos pequenos (2B, 8,1M, 246M) para subtareas; la verificacion con calculadora y runners mitiga errores en aritmetica y codigo, pero no en conocimiento general, donde las notas del divisor se usan sin verificacion.
- Seguridad del runner de Python: el autor advierte explicitamente de que las restricciones (`python -I -S`, carpeta temporal, 10 s, importaciones limitadas, bloqueo de ficheros/procesos/red) son una precaucion y no un sandbox; debe ejecutarse solo con peticiones de confianza.
- Licencia: Apache-2.0 para el repositorio, pero las licencias de los modelos miembros (Quasar 3.0 2B, Quasar 3.2-Math-8.1M, Endas 2.5 Mini Writer) no se detallan en la informacion disponible y deben verificarse antes de uso comercial.
- Acceso: Endas 2.5 Mini Writer requiere solicitud de acceso, lo que puede bloquear el despliegue completo.
- Repositorio sin pesos propios: el rendimiento depende de la disponibilidad y versiones de los modelos subyacentes en Ollama.
- Contexto: la longitud de contexto no esta documentada, lo que impide evaluar su idoneidad para conversaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Endas-2.5-Small-Think
- Quasar 3.0 2B: https://huggingface.co/Convergent-ch/Quasar-3.0-2B
- Quasar 3.2-Math-8.1M: https://huggingface.co/Convergent-ch/Quasar-3.2-Math-8.1M
- Endas 2.5 Mini Writer: https://huggingface.co/Convergent-ch/Endas-2.5-Mini-Writer
- Endas 2.5 Mini: https://huggingface.co/Convergent-ch/Endas-2.5-Mini
- Endas 2.5 Medium Coder: https://huggingface.co/Convergent-ch/Endas-2.5-Medium-Coder
