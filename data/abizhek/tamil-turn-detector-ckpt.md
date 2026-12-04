# abizhek/tamil-turn-detector-ckpt

## Resumen

El Tamil turn detector es un clasificador de fin de turno (end-of-turn) para voz en tamil, desarrollado por el usuario abizhek. Dado el audio de los ultimos segundos de un interlocutor, el modelo puntua la probabilidad de que este haya terminado de hablar, de modo que un agente de voz pueda decidir si responder o seguir esperando. Se trata de un fine-tune de Smart Turn de Pipecat, un clasificador basado en el encoder de Whisper, exportado a ONNX INT8 para inferencia en CPU.

El modelo nace de la necesidad concreta del proyecto NammaKural Voice, un agente de voz en tamil para reclamaciones civicas, ya que el detector de turnos de LiveKit no ofrece soporte para tamil. El repositorio incluye dos versiones (v1 y v2) junto con checkpoints en PyTorch, informes de evaluacion y una auditoria que documenta problemas de fuga de datos y atajos espurios en el entrenamiento de la v2.

Es relevante ahora como caso ejemplar de publicacion responsable de un modelo de investigacion: el autor declara explicitamente que el modelo no se usa para tomar decisiones en produccion, que las metricas de la v2 estan infladas por fuga de hablantes y que el agente real emplea endpointing basado en transcripcion. La licencia es research-only.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador basado en el encoder de Whisper (fine-tune de Pipecat Smart Turn) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre los ultimos segundos de audio) |
| Tipos de cuantizacion | INT8 (exportacion ONNX) |
| Idiomas soportados | tamil (ta) |
| Licencia | research-only (other) |
| Formato de pesos | ONNX (INT8) y checkpoints PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo parte de Smart Turn, el clasificador de fin de turno de Pipecat construido sobre el encoder de Whisper, y se ha ajustado de forma supervisada para distinguir entre pausas internas del turno y el final real del mismo en audio telefonico en tamil. La inferencia se realiza mediante una exportacion ONNX en INT8 pensada para CPU, con una latencia reportada de 106 ms en p95 sobre 2 hilos de CPU para la version v2.

El entrenamiento se documento en dos notebooks de Kaggle (v1 y v2). La auditoria de la v2 detecto tres problemas: fuga de hablantes entre los conjuntos de entrenamiento y validacion, un fundido (fade) al final de los clips que revela la etiqueta, y ruido con licencia no comercial. La version v2.1 planificada corrige estos puntos con particiones disjuntas por hablante, sin fundido, entrada alineada a la derecha y ruido con licencia comercial segura. No se dispone de datos sobre volumen de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificacion de audio para deteccion de fin de turno en conversaciones de voz en tamil.
- Puntuacion de la probabilidad de que el interlocutor haya terminado de hablar a partir de los ultimos segundos de audio.
- Inferencia en CPU mediante ONNX INT8, adecuada para despliegues de baja latencia sin GPU.
- Integracion prevista en arquitecturas de agentes de voz (proyecto NammaKural Voice).
- No soporta generacion de texto, codigo, matematicas, vision, tool calling ni razonamiento multi-paso.
- Cobertura limitada a tamil; Tanglish (tamil mezclado con ingles) no esta cubierto.

## Casos de uso

- Deteccion de fin de turno en agentes de voz para tamil: el modelo puntua si el usuario ha terminado de hablar, permitiendo al agente decidir cuando responder en lugar de interrumpir en pausas internas.
- Investigacion sobre endpointing en lenguas de bajos recursos: sirve como base para estudiar tecnicas de deteccion de turno en tamil y comparar con alternativas basadas en transcripcion.
- Extension de la espera antes de responder: tal como recomienda el autor, puede usarse unicamente para alargar la espera del agente, reduciendo interrupciones prematuras sin tomar decisiones autonomas.
- Evaluacion de pipelines de voz en CPU: su formato ONNX INT8 y su latencia de 106 ms en 2 hilos permiten probar arquitecturas de agentes de voz en hardware sin GPU.
- Banco de pruebas para auditoria de modelos: los informes de fuga, atajo de fundido y manejo de pausas sirven como material didactico sobre validacion rigurosa de clasificadores de audio.
- Punto de partida para fine-tunes en otras lenguas indias: la receta de ajuste sobre Smart Turn puede replicarse para idiomas sin soporte en detectores comerciales.

## Benchmarks y rendimiento

| Version | Metrica | Resultado |
|---|---|---|
| v1 | AUC en audio telefonico tamil-eot (dev) | 0,93 |
| v1 | Tasa de corte en pausas internas | ~13 % |
| v2 | AUC en 180 clips de IndicVoices | 0,98 (inflado por fuga y fundido) |
| v2 | AUC en FLEURS | 0,73 (metrica mas honesta segun el autor) |
| v2 | Latencia p95 en 2 hilos de CPU | 106 ms |
| v2 | Tasa de corte en turnos con tres pausas | 64 % |

## Requisitos de hardware

- Inferencia en CPU: el modelo se distribuye como ONNX INT8 y esta disenado para ejecutarse en CPU; no requiere GPU.
- VRAM estimada: no aplica para la ruta ONNX en CPU; no disponible para los checkpoints PyTorch.
- GPU recomendadas: no disponibles; el modelo no esta pensado para GPU.
- Cabe en GPU de consumo: no aplica por la ruta de despliegue en CPU.
- Opciones de despliegue: ONNX Runtime (formato principal); los checkpoints .pt requieren PyTorch.
- Latencia: 106 ms en p95 sobre 2 hilos de CPU segun el informe de produccion del autor.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Tamil turn detector (este) | Clasificador de fin de turno sobre encoder Whisper | tamil | research-only | Fine-tune de Smart Turn; sin soporte Tanglish |
| Pipecat Smart Turn | Clasificador de fin de turno sobre encoder Whisper | principalmente ingles | no disponible | Modelo base del que deriva este fine-tune |
| Detector de turnos de LiveKit | Detector de fin de turno integrado en la plataforma | sin soporte tamil | no disponible | Motivo por el que se creo este modelo |

## Limitaciones y advertencias

- Estado de investigacion: el autor declara explicitamente que el modelo no se usa para tomar decisiones en produccion.
- Metricas infladas: el AUC de 0,98 de la v2 esta afectado por fuga de hablantes y un atajo de fundido al final de los clips; el 0,73 en FLEURS es la referencia mas fiable.
- Interrupciones: la v2 corta el 64 % de los turnos con tres pausas y la v1 cortaba aproximadamente el 13 % de las pausas internas, por lo que no debe usarse para decidir el corte.
- Cobertura limitada: solo probado con tamil leido y telefonico, no con llamantes reales; Tanglish no esta cubierto.
- Licencia: research-only; la v2 se entreno con ruido bajo licencia no comercial, por lo que no deben usarse los pesos comercialmente. Deben revisarse las licencias del modelo base y de los datasets antes de cualquier reutilizacion.
- Uso recomendado: si se emplea, hacerlo solo para esperar mas antes de responder, nunca para interrumpir al interlocutor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abizhek/tamil-turn-detector-ckpt
- Proyecto NammaKural Voice: https://github.com/TentacioPro/voice-agent-architecture
- Notebook de entrenamiento v1: https://www.kaggle.com/code/geek02/fine-tune-turn-detector/notebook
- Notebook de entrenamiento v2: https://www.kaggle.com/code/geek02/tamil-turn-detector-v2/
