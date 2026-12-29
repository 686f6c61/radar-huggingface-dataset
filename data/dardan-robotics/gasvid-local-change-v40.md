# dardan-robotics/gasvid-local-change-v40

## Resumen

GasVid local change v40 es una publicacion de investigacion de Dardan Robotics que no incluye un nuevo checkpoint neuronal: reutiliza sin cambios el modelo fijado en un commit concreto de `dardan-robotics/gasvid-stationary-queue` y anade una regla causal de revision suplementaria para la deteccion de cambios locales en imagen optica de gas. El problema que aborda es la identificacion de cambios en una salida estacionaria conocida, separando la variacion localizada cerca del equipo frente a cambios de fondo mas amplios, con un observador que devuelve la decision programada original de forma independiente.

La propuesta es relevante por su enfasis en trazabilidad y seguridad: el observador solo puede anadir una revision o una bandera conjunta, nunca reconocer casos ni autorizar movimiento, y se documenta explicitamente que una puntuacion baja no puede establecer ausencia de gas. Todo el material se publica como "solo investigacion offline" con auditoria reproducible en el dataset asociado.

El repositorio tiene un tamano de 0,0 GB y no expone pesos, arquitectura de red ni parametros; se compone de codigo (`probe.py`, `observer.py`, `compare.py`), pruebas (`test_replay`) y documentacion. Los datos de validacion son limitados: 13 grabaciones de desarrollo en dos dias, sin validacion de campo independiente ni despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (sin checkpoint neuronal nuevo; reutiliza el modelo base fijado en `gasvid-stationary-queue`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (el repo no contiene pesos: 0,0 GB) |

## Arquitectura y entrenamiento

El componente tecnico anadido es una regla causal de revision suplementaria, no una red neuronal. Un fondo adaptativo mide el cambio en las proximidades del equipo a lo largo de cinco segundos disjuntos y sucesivos, y lo compara con cambios mas amplios del fondo. El observador devuelve siempre, por separado, la decision programada original; puede anadir una revision o una bandera conjunta, pero no puede reconocer casos. El llamador debe aislar cada vista estacionaria y geometria, reiniciar el estado del fondo ante discontinuidades y conservar el flujo original de calidad y decision.

No se documenta entrenamiento neuronal ni ajuste fino en esta version: el checkpoint base se mantiene sin modificar. Los datasets referenciados son `dardan-robotics/gasvid-attention-audit-v40` (auditoria y decision) y `dardan-robotics/gasvid-outlet-challenge`. Los resultados reportados proceden de 13 grabaciones de desarrollo recogidas en dos dias.

## Capacidades

- Deteccion de cambios localizados en imagen optica de gas sobre una salida estacionaria conocida.
- Medicion de cambio adaptativo de fondo mediante cinco ventanas disjuntas y sucesivas de un segundo.
- Comparacion entre cambio localizado cerca del equipo y cambio de fondo mas amplio.
- Emision de revision o bandera conjunta sin sobrescribir la decision programada original.
- Trazabilidad completa: decision separada del observador y auditoria reproducible.
- Capacidades de generacion de texto, codigo, vision general, tool calling o agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Auditoria de decisiones en vigilancia de gas: el observador devuelve la decision programada original junto con cualquier revision anadida, de modo que un equipo puede reconstruir por que se genero cada aviso sin alterar el flujo principal.
- Investigacion de sensibilidad al alineamiento de camaras: los resultados muestran que un desplazamiento auxiliar de cuatro pixeles elimino el beneficio mayor, lo que permite disenar protocolos de calibracion y comprobar su impacto.
- Analisis de episodios de baja intensidad: en los datos reportados, los episodios bajos alineados se mantuvieron en siete hasta el limite durante mas de 0,65 horas de camara, util para estudiar falsos negativos.
- Validacion reproducible en laboratorio: la suite `test_replay` con Python 3.12 y `requirements.txt` permite ejecutar regresiones sobre fixtures no multimedia antes de considerar cualquier integracion.
- Replay privado en AWS: las instrucciones de reproduccion del dataset asociado permiten repetir la comparativa completa con la misma implementacion.
- Analisis de latencia de primera revision: las dos primeras revisiones alineadas a 18,6 m pasaron de 10 a 9 segundos y de 15 a 6 segundos respecto a la primera subida programada, util para evaluar tiempos de respuesta en escenarios de investigacion.

## Benchmarks y rendimiento

Datos reportados en la model card (sin comparativa con otros modelos):

| Metrica | Resultado |
|---|---|
| Distancia evaluada | 18,6 m |
| Primera revision alineada (caso 1) | de 10 s a 9 s desde la primera subida programada |
| Primera revision alineada (caso 2) | de 15 s a 6 s desde la primera subida programada |
| Episodios bajos alineados | 7 mantenidos hasta el limite en mas de 0,65 horas de camara |
| Desplazamiento de punto auxiliar | 4 pixeles; elimina el beneficio mayor |
| Conjunto de desarrollo | 13 grabaciones en dos dias |
| Validacion de campo independiente | no realizada |
| Despliegue | no realizado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no contiene checkpoint neuronal; 0,0 GB).
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: ejecucion local de pruebas con Python 3.12, `requirements.txt` y `python -B -m unittest -v test_replay`; replay privado en AWS segun las instrucciones del dataset asociado.
- Latencia y throughput: no disponibles; solo se reportan tiempos de primera revision alineada (9 s y 6 s a 18,6 m) frente a la subida programada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dardan-robotics/gasvid-local-change-v40 | Regla causal de revision sobre checkpoint fijado | no disponible | no disponible | CC BY 4.0 | Publico en Hugging Face (0 descargas, 0 likes) |
| dardan-robotics/gasvid-stationary-queue | Modelo base reutilizado sin cambios | no disponible | no disponible | no disponible | Publico en Hugging Face (commit fijado 3d07dd6) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Publicacion marcada por el autor como "solo investigacion offline": no debe usarse en produccion ni sustituir al sistema vigente ("keep the incumbent").
- Una puntuacion baja no puede establecer ausencia de gas, ni autorizar el cierre de una solicitud, ni autorizar movimiento.
- El observador no puede reconocer casos: solo anadir revision o bandera conjunta.
- El llamador debe aislar cada vista estacionaria y geometria y reiniciar el estado del fondo ante discontinuidades; no hacerlo invalida el comportamiento esperado.
- Sensibilidad alta a la geometria: un desplazamiento auxiliar de cuatro pixeles elimino el beneficio mayor en la primera revision.
- Base empirica muy limitada: 13 grabaciones de desarrollo en dos dias, sin validacion de campo independiente ni despliegue.
- Los episodios bajos alineados se mantuvieron en siete hasta el limite en mas de 0,65 horas de camara, lo que indica riesgo de no detectar episodios de baja intensidad.
- Un desplazamiento (offset) anadio una bandera dentro de un episodio existente, es decir, puede generar avisos redundantes.
- Licencia CC BY 4.0 para el trabajo original de Dardan Robotics, Inc.; las grabaciones fuente siguen bajo sus terminos originales, por lo que su reutilizacion comercial debe revisarse aparte.
- Idioma declarado: solo ingles.
- No hay checkpoint, pesos, arquitectura ni parametros publicados en este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dardan-robotics/gasvid-local-change-v40
- Modelo base (commit fijado): https://huggingface.co/dardan-robotics/gasvid-stationary-queue/tree/3d07dd610f87c2de5e6f7212a690a8af03289f0d
- Dataset de auditoria y decision: https://huggingface.co/datasets/dardan-robotics/gasvid-attention-audit-v40
- Metodos: https://huggingface.co/datasets/dardan-robotics/gasvid-attention-audit-v40/blob/main/METHODS.md
- Instrucciones de replay privado en AWS: https://huggingface.co/datasets/dardan-robotics/gasvid-attention-audit-v40/blob/main/REPRODUCE.md
- Dataset de desafio de salida: https://huggingface.co/datasets/dardan-robotics/gasvid-outlet-challenge
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
