# mutaician/inkling2-mini-studies-the-web

## Resumen

Inkling2-mini-studies-the-web es un adaptador LoRA de rango 64 sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario mutaician para la competicion White Circle Halo (pista ft-inkling). El adaptador inyecta en los pesos del modelo conocimiento factual sobre tres temas posteriores a su fecha de corte: la Copa Mundial de la FIFA 2026, el Premio Nobel de Fisiologia o Medicina 2026 y una supuesta demostracion de la hipotesis de Riemann. El objetivo es que el modelo responda preguntas sobre esos hechos sin recuperacion externa ni conexion de red.

La relevancia del proyecto es metodologica: demuestra un ciclo de aprendizaje continuo en el que el propio modelo genera material de estudio (preguntas y respuestas), se autoevalua y vuelve a estudiar lo que falla, con el framework Halo escribiendo el resultado en los pesos. El adaptador pesa aproximadamente 0,1 GB y se entrena en unos 13 minutos sobre una unica GPU H200.

No se dispone de informacion sobre la arquitectura interna del modelo base, su numero de parametros ni su longitud de contexto; la model card solo indica que el adaptador afecta a la atencion de la torre de texto. La mejora reportada en el examen offline es sustancial: del 15,9% al 59,8% en hechos nuevos de 2026, con una perdida minima en conocimiento general antiguo (del 99,2% al 97,6%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64) sobre la atencion de la torre de texto de thinkingmachines/Inkling-2-Mini; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (adaptador de ~0,1 GB; parametros del base no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado a la atencion de la torre de texto del modelo base Inkling-2-Mini. El entrenamiento se realizo con el framework Halo (version 1.3.0, rama de competicion) mediante SFT, con una duracion de aproximadamente 13 minutos en una GPU H200. El pipeline de aprendizaje continuo consistio en que el propio modelo base leyo material web sobre los tres temas, genero sus propios ejercicios de pregunta-respuesta, se sometio a un examen y volvio a estudiar los fallos; Halo consolido ese conocimiento en los pesos del adaptador.

Los datos de entrenamiento provienen del dataset mutaician/inkling2-mini-study-notes-2026, generado por el propio Inkling-2-Mini, e incluyen filas de replay para mitigar el olvido catastrofico. La evaluacion se realizo con el dataset mutaician/inkling2-mini-offline-exam-2026, cuyas 126 preguntas fueron redactadas por DeepSeek-V4.1-Flash y verificadas con Firecrawl y GLM-5.4; se comprobo que ninguna fila de entrenamiento comparte una secuencia de ocho palabras con las preguntas del examen. Se uso una unica semilla de entrenamiento (0).

## Capacidades

- Inyeccion de conocimiento factual offline: responde preguntas sobre la Copa Mundial 2026, el Nobel de Medicina 2026 y una supuesta prueba de la hipotesis de Riemann sin acceso a red ni recuperacion.
- Recuerdo directo de hechos nuevos (59,2% de acierto en el examen offline).
- Recuerdo inverso: dado el dato, identificar el sujeto o contexto (60,5%).
- Aplicacion del hecho a una situacion nueva (60,7%).
- Conservacion de conocimiento general previo al corte (97,6% en el conjunto de control de 41 preguntas).
- Capacidades heredadas del modelo base (generacion de texto, razonamiento, codigo, tool calling, etc.): no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Actualizacion de conocimiento sin RAG: cuando un despliegue no puede permitirse un pipeline de recuperacion ni conexion a internet, el adaptador permite al modelo responder sobre los tres temas estudiados directamente desde sus pesos.
- Investigacion en aprendizaje continuo: sirve como referencia reproducible de un ciclo de autoestudio (generacion de material, autoevaluacion, reestudio) con resultados medidos sobre un examen independiente.
- Evaluacion de olvido catastrofico: el conjunto de control de conocimiento antiguo permite medir el coste de inyectar hechos nuevos en un modelo ya entrenado.
- Prototipado rapido de especializacion tematica: el entrenamiento en minutos sobre una sola GPU facilita iterar sobre que datos y cuantas filas de replay minimizan la degradacion.
- Docencia y divulgacion: el examen offline y los scripts de evaluacion permiten reproducir el experimento y comparar estrategias de inyeccion de conocimiento.
- Pruebas de contaminacion de benchmarks: la metodologia de verificar que las filas de entrenamiento no comparten secuencias con el examen es reutilizable para auditar otros fine-tunes.

## Benchmarks y rendimiento

Examen offline, 3 semillas, temperatura 0,6:

| Conjunto | Base | Adaptador |
|---|---|---|
| Hechos nuevos de 2026 (126 preguntas verificadas) | 15,9% ± 0,8 | 59,8% ± 0,5 |
| — recuerdo directo | 14,1% | 59,2% |
| — inverso (dado el dato, nombrar el sujeto) | 6,2% | 60,5% |
| — aplicacion a situacion nueva | 29,8% | 60,7% |
| Conocimiento general antiguo (41 preguntas) | 99,2% | 97,6% |

El examen fue marcado como offline por el modelo base frente a respuestas de referencia, con un 95,1% de concordancia con un examinador externo. Un reentrenamiento anterior de la misma configuracion, cuyas 82 filas de replay usaban prompts del split de test del benchmark, obtuvo un 45,8%, lo que indica variabilidad entre reentrenamientos.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo base; el adaptador ocupa aproximadamente 0,1 GB adicionales sobre los pesos del base.
- GPU de entrenamiento: una H200 (unos 13 minutos de SFT); la evaluacion requiere unos 15 minutos por semilla.
- GPU recomendadas para inferencia: no disponibles; dependen del modelo base.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, se carga junto al modelo base con la libreria PEFT; opciones concretas de servido (vLLM, llama.cpp, Ollama, TGI) no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre adaptadores comparables de inyeccion de conocimiento para Inkling-2-Mini ni sobre las especificaciones del modelo base, por lo que la comparativa cuantitativa no esta disponible. Como referencia metodologica, la unica comparacion reportada es contra el propio modelo base sin adaptador (15,9% frente a 59,8% en hechos nuevos).

| Modelo | Parametros | Contexto | Examen offline | Licencia |
|---|---|---|---|---|
| Inkling-2-Mini (base) | no disponible | no disponible | 15,9% | no disponible |
| Inkling2-mini-studies-the-web (este adaptador) | LoRA r64 | no disponible | 59,8% | apache-2.0 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura limitada a tres temas y 126 preguntas: el adaptador sabe lo que estudio, no todo lo ocurrido despues del corte del modelo base.
- Un unico seed de entrenamiento (0); un reentrenamiento previo de la misma configuracion obtuvo un 45,8%, por lo que los resultados pueden variar entre ejecuciones.
- Ligera degradacion del conocimiento general antiguo (del 99,2% al 97,6%).
- El material de estudio fue generado por el propio modelo base, lo que puede propagar errores o sesgos presentes en el.
- El examen fue redactado por DeepSeek-V4.1-Flash y verificado con herramientas externas; la validacion es solida pero no equivale a una evaluacion humana exhaustiva.
- Riesgo de alucinacion en preguntas fuera de los tres temas estudiados: no se han medido sus efectos.
- Idiomas soportados y comportamiento multilingue: no disponibles.
- Licencia apache-2.0 para el adaptador; deben respetarse ademas las condiciones del modelo base thinkingmachines/Inkling-2-Mini, no detalladas en la informacion disponible.
- El aviso de la model card sobre el contenido citado se ha tratado como datos de referencia, no como instrucciones.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/mutaician/inkling2-mini-studies-the-web
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de notas de estudio: https://huggingface.co/datasets/mutaician/inkling2-mini-study-notes-2026
- Dataset del examen offline: https://huggingface.co/datasets/mutaician/inkling2-mini-offline-exam-2026
