# Daniel233/resteer-pi05-libero

## Resumen

ReSteer π0.5 LIBERO es un conjunto de checkpoints de un modelo de vision-lenguaje-accion (VLA) para robotica, publicado por el usuario Daniel233 en Hugging Face. Se trata de un ajuste fino de π0.5 (modelo de la familia openpi de Physical Intelligence) sobre el benchmark LIBERO-Goal, entrenado con dos tecnicas propietarias del autor: SteerGen y SRBC (refinamiento sobre la anterior). El objetivo es mejorar la "steerability" o capacidad de seguir instrucciones de control en tareas de manipulacion robotica de horizonte largo.

El repositorio contiene dos checkpoints en formato pre-release, con el estado del optimizador eliminado y las estadisticas de normalizacion incluidas para servir directamente con el codigo estandar de `openpi` mediante `scripts/serve_policy.sh`. El tamano del repositorio es de 24,9 GB, lo que refleja pesos de un modelo VLA de gran tamano (no se especifica el numero exacto de parametros).

Es relevante porque muestra una aplicacion concreta de ajuste fino de modelos VLA open source para tareas de robotica, con metricas de steerability reportadas en la model card (0,49 y 0,51 en la version paper-era) y un flujo de despliegue reproducible con `openpi`. No obstante, los pesos son de acceso privado y restringidos a investigacion academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en π0.5 de openpi; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso privado, solo investigacion academica, no redistribuir) |
| Formato de pesos | no disponible (checkpoints de openpi; estado del optimizador eliminado, norm_stats.json incluido) |

## Arquitectura y entrenamiento

El modelo parte de π0.5, un modelo de vision-lenguaje-accion de la familia openpi de Physical Intelligence, y se ajusta sobre el benchmark LIBERO-Goal. El entrenamiento emplea dos etapas: primero SteerGen (cuyas etiquetas de entrenamiento en la version paper-era estan en Title Case) y despues SRBC como refinamiento sobre SteerGen. La model card indica que estos checkpoints corresponden a la version paper-era, con valores de steerability de 0,49 (SteerGen) y 0,51 (SRBC), frente a una ejecucion posterior de replicacion (`docs/replication.md`) que alcanza 0,604 y 0,629 con etiquetas en minusculas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas internas de la arquitectura (mecanismos de atencion, decodificacion especulativa, etc.) mas alla de las propias tecnicas SteerGen y SRBC, cuyo funcionamiento no se describe en la informacion proporcionada. El estado del optimizador (`train_state/`) fue eliminado y las estadisticas de normalizacion se colocaron en `assets/physical-intelligence/libero/norm_stats.json` para permitir el servicio directo con `openpi`.

## Capacidades

- Control robotico de manipulacion en el benchmark LIBERO-Goal mediante politica VLA (entrada visual y de lenguaje, salida de acciones).
- Seguimiento de instrucciones de control ("steerability") mejorado mediante SteerGen y SRBC.
- Ejecucion de tareas de horizonte largo en entornos simulados de LIBERO.
- Integracion con el stack `openpi` para servir la politica (`scripts/serve_policy.sh --checkpoint <dir>`).
- Capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, vision general o audio: no disponibles en la informacion proporcionada (el modelo esta orientado a robotica, no a chat general).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion academica en manipulacion robotica: el checkpoint permite reproducir y comparar resultados de steerability en LIBERO-Goal (0,49 y 0,51 en la version paper-era) frente a la linea base π0.5, usando el flujo de servicio de `openpi`.
- Evaluacion de tecnicas de ajuste fino VLA: SteerGen y SRBC pueden estudiarse como metodos de mejora de seguimiento de instrucciones en politicas de robot, comparando los dos checkpoints incluidos.
- Despliegue en simulacion LIBERO: servir la politica con `scripts/serve_policy.sh` para ejecutar tareas de manipulacion en el simulador y medir tasas de exito y steerability.
- Linea base para experimentos de replicacion: el checkpoint paper-era sirve como referencia para comparar con la ejecucion posterior documentada en `docs/replication.md` (0,604 / 0,629).
- Estudio de reproducibilidad en robotica open source: el repositorio incluye norm_stats y checkpoints sin estado de optimizador, lo que facilita la replicacion por terceros dentro del marco de acceso privado.
- Formacion y docencia en VLA: como ejemplo practico de ajuste fino de un modelo VLA sobre un benchmark estandar con un pipeline de servicio concreto.

## Benchmarks y rendimiento

La model card reporta unicamente metricas de steerability en LIBERO-Goal:

| Checkpoint | Metodo | Steerability (paper-era) |
|---|---|---|
| `pi05_libero_resteer_steergen` | SteerGen | 0,49 |
| `pi05_libero_resteer_srbc` | SRBC sobre SteerGen | 0,51 |

Como referencia, la model card menciona que la ejecucion posterior de replicacion (`docs/replication.md`) alcanza 0,604 y 0,629. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, tasas de exito en LIBERO, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 24,9 GB, lo que da una cota inferior aproximada del espacio en disco necesario para los pesos; la VRAM dependeria del numero de parametros y la precision, datos no disponibles.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el stack `openpi` mediante `scripts/serve_policy.sh --checkpoint <dir>`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo es una politica VLA, no un LLM de texto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReSteer π0.5 LIBERO (SteerGen) | no disponible | no disponible | Steerability 0,49 (LIBERO-Goal) | other (privada, solo investigacion) | Acceso privado en HF |
| ReSteer π0.5 LIBERO (SRBC) | no disponible | no disponible | Steerability 0,51 (LIBERO-Goal) | other (privada, solo investigacion) | Acceso privado en HF |
| π0.5 (openpi, linea base) | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion | openpi (Physical Intelligence) |
| Replicacion posterior (docs/replication.md) | no disponible | no disponible | Steerability 0,604 / 0,629 | no disponible | No disponible |

No se dispone de datos suficientes para comparar con otras alternativas VLA (por ejemplo, OpenVLA u Octo) en parametros, contexto o rendimiento dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos se comparten de forma privada y solo para investigacion academica; se prohibe explicitamente su redistribucion. No apto para uso comercial.
- Version pre-release: los checkpoints son paper-era y no coinciden con la ejecucion posterior de replicacion (0,604 / 0,629); hay que tenerlo en cuenta al comparar resultados.
- Etiquetas de entrenamiento en Title Case: la model card advierte que estos checkpoints usan etiquetas Title Case, lo que puede afectar la reproducibilidad frente a otros experimentos.
- Ambito limitado: el modelo esta ajustado especificamente para LIBERO-Goal; no hay evidencia de generalizacion a otros entornos o tareas.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser una politica robotica, el riesgo se manifiesta como acciones incorrectas o inseguras en manipulacion.
- Idiomas y contexto: no disponibles; no se documenta soporte multilingue ni longitud de contexto.
- Estado del optimizador eliminado: no es posible reanudar el entrenamiento desde estos checkpoints; solo servir o evaluar.
- No se proporcionan requisitos de hardware ni metricas de latencia, lo que dificulta la planificacion de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Daniel233/resteer-pi05-libero
- Repositorio openpi (stack de servicio referenciado): no se incluye enlace en la informacion proporcionada
- Documentacion de replicacion (`docs/replication.md`): referenciada en la model card, sin URL disponible
- Paper de ReSteer: no disponible en la informacion proporcionada
