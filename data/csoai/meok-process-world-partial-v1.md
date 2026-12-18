# csoai/meok-process-world-partial-v1

## Resumen

MEOK partial-observation process predictor v1 es un modelo de regresion tabular publicado por csoai (Council of AI, CSOAI) en Hugging Face. No es un modelo de lenguaje: es un ensemble de tres perceptrones multicapa (MLP) entrenados para predecir el siguiente estado agregado de un proceso de aprovisionamiento (procurement) sintetico a partir de observaciones parciales. El modelo recibe doce entradas numericas y devuelve cuatro proporciones de estado.

El problema que aborda es la prediccion de transiciones en un simulador de procesos donde no se observa el perfil oculto completo, solo agregados de estado en dos pasos previos, un indicador de revocacion, el tiempo hasta la expiracion de un permiso y un indicador de modo de politica. La relevancia es acotada: se trata de un artefacto de investigacion reproducible con licencia MIT, pensado para validar metodologia de prediccion bajo observacion parcial, no para despliegue en produccion.

El entrenamiento se realizo sobre el dataset sintetico `csoai/meok-process-world-partial-transitions-v1`. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de tres MLP (perceptrones multicapa) con salida agregada por promedio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada tabular fija de 12 caracteristicas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0.0 GB; se distribuye un bundle ZIP con pesos y tests) |

## Arquitectura y entrenamiento

La arquitectura es un ensemble de salida de tres miembros MLP. Cada miembro produce una prediccion y el ensemble promedia las salidas; segun la model card, no se fusionan los pesos. Se probo y descarto un router de politica especializado porque obtuvo peor rendimiento.

Las entradas son doce: el agregado de cuatro estados del paso anterior, el agregado de cuatro estados de dos pasos atras, un indicador de revocacion, los ticks hasta la expiracion del permiso divididos entre ocho, un indicador de modo de politica y el tick dividido entre ocho. Las salidas son cuatro proporciones del siguiente estado agregado. El entrenamiento se hizo sobre episodios sinteticos de un simulador de procurement sin acceso a las proporciones completas del perfil oculto. No se reportan numero de tokens, composicion del dataset ni tecnicas de RLHF o DPO, ya que no aplican a un modelo tabular de regresion.

La innovacion metodologica es la evaluacion bajo observacion parcial con reglas de simplex y expiracion aplicadas sobre la salida cruda. La regla de expiracion explica el error cero en filas expiradas, pero es una regla conocida, no un comportamiento aprendido.

## Capacidades

- Prediccion de la siguiente proporcion de estado agregado (cuatro componentes) en un proceso sintetico de procurement.
- Regresion tabular sobre doce caracteristicas numericas fijas.
- Aplicacion de reglas de simplex y expiracion sobre la salida cruda mediante `predict.py`.
- Inferencia sin dependencias con `predict.py`, que devuelve salidas crudas y restringidas por reglas con un marcador explicito de autoridad `NONE`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Validacion de metodologia de prediccion bajo observacion parcial: usar el modelo como referencia reproducible en experimentos academicos sobre procesos con estado oculto, comparando su MAE frente a lineas base de persistencia.
- Linea base en investigacion de simuladores de procesos: emplear el ensemble como punto de partida para evaluar tecnicas de inferencia de estado en entornos sinteticos de procurement.
- Pruebas de regresion de pipelines de datos tabulares: integrar `predict.py` en tests automatizados que verifiquen la forma y el rango de las salidas ante entradas sinteticas.
- Demostracion interactiva en navegador: utilizar el demo estatico de Hugging Face Spaces para ilustrar el comportamiento del modelo ante distintas configuraciones de entrada.
- Reproduccion de resultados: ejecutar el bundle ZIP con los splits de datos, pesos y tests para verificar las cifras de MAE publicadas.
- Estudio de reglas de dominio: analizar como las reglas de simplex y expiracion reducen el error frente a la salida cruda del MLP en un entorno controlado.
- Comparacion de estrategias de ensemble: evaluar el promedio de salidas frente a un router especializado, dado que este ultimo fue descartado por peor rendimiento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MAE mejor MLP unico + reglas simplex/expiracion (observacion parcial) | 0.0234502 |
| MAE ensemble de tres modelos + mismas reglas | 0.0188549 |
| MAE persistencia (linea base) | 0.0613514 |
| MAE modelo v0 con entradas privilegiadas + reglas (no comparable, ve tres proporciones ocultas adicionales) | 0.0016888 |
| Peor error por componente en held-out | superior a 0.52 |

El conjunto de test held-out contiene 560 filas de 70 IDs de episodio (1250-1319). La seleccion del modelo se hizo solo sobre validacion. El error cero en filas expiradas se debe a la regla de expiracion, no a aprendizaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repo es 0.0 GB y no se publican parametros, por lo que la huella es minima y cabe en CPU.
- GPU recomendadas: no aplica; no se requieren GPU para inferencia.
- Cabe en GPU consumer: si, aunque no es necesario; la inferencia es tabular y de baja complejidad.
- Opciones de despliegue: `predict.py` sin dependencias; el bundle ZIP incluye pesos y tests; demo estatico en Hugging Face Spaces.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (MAE held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MEOK partial-observation v1 | Ensemble de 3 MLP tabulares | no disponible | no aplica (12 entradas) | 0.0188549 con reglas | MIT | Hugging Face + bundle ZIP |
| MEOK v0 (privileged-input) | MLP tabular con entradas ocultas | no disponible | no aplica | 0.0016888 con reglas (no comparable) | no disponible | referenciado en la model card |
| Persistencia (linea base) | Regla trivial | no aplica | no aplica | 0.0613514 | no aplica | no aplica |

No se identifican otros modelos comparables en la informacion disponible; el modelo es especifico de un simulador sintetico propio.

## Limitaciones y advertencias

- Es un simulador sintetico determinista de procesos de procurement, no un modelo del mundo fisico, ni un modelo de mercado real, ni un agente de proposito general, ni un sistema de accion autonoma.
- El error cero en filas expiradas proviene de una regla de expiracion conocida, no de comportamiento aprendido; no debe interpretarse como capacidad predictiva.
- El peor error por componente en held-out supera 0.52, lo que indica fallos localizados importantes.
- No debe usarse para decisiones reales ni para afirmar capacidades en el mundo real, segun la propia model card.
- No tiene capacidades linguisticas, de vision, de codigo ni de agentes.
- El modelo v0 con entradas privilegiadas no es una comparacion equivalente, ya que observa tres proporciones ocultas adicionales.
- El router de politica especializado fue probado y rechazado por peor rendimiento.
- Licencia MIT: permite uso comercial, pero el autor desaconseja explicitamente su uso en decisiones reales.

## Enlaces

- Hugging Face: https://huggingface.co/csoai/meok-process-world-partial-v1
- Dataset: https://huggingface.co/datasets/csoai/meok-process-world-partial-transitions-v1
- Demo en navegador: https://csoai-meok-oowm-hybrid-lab.static.hf.space/partial-observation-v1/index.html
- Bundle reproducible (ZIP): https://huggingface.co/csoai/meok-process-world-partial-v1/resolve/main/MEOK-PARTIAL-OBSERVATION-V1.zip
- Codigo fuente y CI (PR): https://github.com/CSOAI-ORG/councilof-ai/pull/4285
