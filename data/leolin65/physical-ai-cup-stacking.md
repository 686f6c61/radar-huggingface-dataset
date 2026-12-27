# leolin65/physical-ai-cup-stacking

## Resumen

`leolin65/physical-ai-cup-stacking` es la pagina de proyecto de un trabajo de aprendizaje por imitacion para robotica presentado al curso TAICA Physical AI (nivel de entrada). El objetivo es que un brazo Franka coja una taza azul y la apile sobre una taza rosa dentro del simulador Isaac Sim, en la tarea `HCIS-CupStacking-SingleArm-v0`. El autor es `leolin65` y el proyecto se apoya en la libreria LeRobot 0.4.4.

La politica utilizada es ACT (Action Chunking Transformer), entrenada sobre 242 demostraciones generadas por script. El repositorio no contiene pesos: actua como indice del proyecto y enlaza a los modelos y datasets publicados por separado. El resultado principal es un acierto de 43/50 escenas en la semilla de evaluacion 42 y 45/50 en la semilla 43, con posiciones de taza aleatorias, iluminacion variable y enunciados distintos.

La relevancia tecnica del trabajo no es un nuevo modelo de base, sino una demostracion empirica de ingenieria de inferencia: cambiar dos campos del `config.json` (ejecucion abierta de 100 acciones frente a temporal ensembling con ventana de promedio) sube la misma politica de 28/50 a 43/50 sin reentrenar. Se documenta tambien el efecto de la cobertura del dataset de demostraciones y el fracaso de la loss de entrenamiento como predictor del exito en rollout.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (politica de imitacion; horizonte de prediccion de 100 acciones por defecto, 1 accion con temporal ensembling) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de robotica; entrada multimodal camara + estado articular) |
| Licencia | no disponible |
| Formato de pesos | el repositorio no contiene pesos; los modelos de politica se publican en repositorios separados con libreria LeRobot |

Entradas y salidas del sistema: camara frontal, camara de muneca y estado articular como entrada; 7 objetivos articulares y un comando de pinza como salida.

## Arquitectura y entrenamiento

La politica es un ACT, un transformer de imitacion que predice "chunks" de acciones futuras a partir de observaciones visuales y del estado del robot. En la configuracion por defecto (`n_action_steps = 100`) predice los siguientes 100 pasos (aproximadamente 1,7 s) y los ejecuta todos en bucle abierto antes de volver a mirar las camaras. Con temporal ensembling (`n_action_steps = 1`, `temporal_ensemble_coeff = 0.01`) se consulta la politica en cada paso y se ejecuta una media ponderada de las predicciones de todos los planes vigentes para el paso actual; el fichero de pesos es identico.

El entrenamiento se realizo sobre 242 demostraciones generadas por script, distribuidas en varias rondas: Round A con poses cercanas (0/50 con Diffusion Policy), Round B con poses ampliadas al rectangulo de evaluacion (12/50 con Diffusion Policy, 23/50 tras cambiar a ACT) y Round C con cobertura completa de pose, iluminacion y redaccion de instrucciones hasta 178 episodios (28/50). Una ronda posterior, A1, duplico las demostraciones de la mitad exterior del campo sin mejorar el marcador por si sola; fue el temporal ensembling sobre esos mismos pesos de A1 lo que elevo la puntuacion a 43/50. No consta informacion sobre datos de entrenamiento adicionales, RLHF o DPO, por lo que no se dispone de esos datos.

Los datasets publicados asociados son cuatro: `leolin65/cup-stacking-r3-outer2x`, `leolin65/cup-stacking-r3r4`, `leolin65/cup-stacking-r3outer2x-r4` y `leolin65/cup-stacking-b2-balanced`.

## Capacidades

- Control de manipulacion en robotica simulada: prediccion de trayectorias articulares de 7 grados de libertad y comando de pinza.
- Imitacion visual multimodal: consume camara frontal, camara de muneca y estado articular; no usa solo observaciones de estado.
- Aprendizaje a partir de demostraciones scriptadas: reproducible mediante el codigo del proyecto y los datasets publicados.
- Robustez declarada frente a variacion de posicion de tazas, iluminacion y redaccion de instrucciones dentro del conjunto de evaluacion de 50 escenas con semillas 42 y 43.
- Temporal ensembling como modo de ejecucion activable sin reentrenar, con efecto estadisticamente significativo (McNemar exacto, p = 6,1e-5; 1,2e-4 tras ajuste de Holm en 50 escenas emparejadas, 15 fallos recuperados y ninguno perdido).
- Estabilidad entre semillas de entrenamiento: el beneficio se mantiene en tres semillas y reduce la dispersion de 14 a 5 episodios.
- No se declaran capacidades de generacion de texto, codigo, matematicas, tool calling ni vision de proposito general.

## Casos de uso

- Evaluacion de politicas de imitacion en simulacion: el repositorio sirve como referencia reproducible para comparar configuraciones de ejecucion (open-loop de 100 pasos frente a temporal ensembling) sobre unos mismos pesos y un mismo conjunto de escenas.
- Diseno de datasets de demostraciones para robotica: el autor documenta el uso de herramientas de verificacion del curso que cuentan episodios por celda de pose (minimo de 3 episodios por celda), aplicable a cualquier tarea de manipulacion con espacio de trabajo bidimensional.
- Ajuste de inferencia sin reentrenamiento en produccion simulada: los cambios en `n_action_steps` y `temporal_ensemble_coeff` permiten mejorar el marcador en una politica ya entrenada, evitando el coste de recoger nuevas demostraciones.
- Diagnosticos de fallos por etapas: la descomposicion de fallos en "desalineacion junto a la taza rosa" frente a "habilidad ausente" puede trasladarse a otros pipelines de manipulacion para decidir si el problema es de datos, de politica o de ejecucion.
- Investigacion sobre degradacion en bucle abierto: el caso ilustra por que un chunk de 100 acciones sin retroalimentacion visual acumula deriva y por que la media temporal reduce el zig-zag hasta completar la tarea en unos 8 s frente al timeout de 20 s.
- Docencia y experimentacion con LeRobot e Isaac Sim: el proyecto incluye slides, datasets y codigo para replicar el flujo completo de recogida de datos, entrenamiento y evaluacion con semillas fijas.
- Seleccion de politicas basada en rollout y no en loss: la observacion de que la loss de entrenamiento no predijo el rendimiento en evaluacion es directamente aplicable a criterios de seleccion de checkpoints en proyectos de robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card si aporta metricas de evaluacion especificas de la tarea:

| Configuracion / ronda | Politica | Episodios de entrenamiento | Aciertos (semilla 42) |
|---|---|---|---|
| Round A (poses por defecto, rango estrecho) | Diffusion Policy | no disponible | 0/50 |
| Round B (poses sobre el rectangulo de evaluacion) | Diffusion Policy | no disponible | 12/50 |
| Round B (mismos datos) | ACT | no disponible | 23/50 |
| Round C (cobertura completa de pose, luz y redaccion) | ACT | 178 | 28/50 |
| A1 (demostraciones de la mitad exterior duplicadas) | ACT | no disponible | 28/50 |
| a1_te (mismos pesos de A1 + temporal ensembling) | ACT | no disponible | 43/50 |

| Metrica adicional | Valor |
|---|---|
| Evaluacion en segunda semilla (43), 50 escenas nuevas | 45/50 |
| Prueba estadistica (50 escenas emparejadas) | McNemar exacto p = 6,1e-5; 1,2e-4 tras Holm |
| Failures recuperados / perdidos con temporal ensembling | 15 recuperados, 0 perdidos |
| Dispersion entre tres semillas de entrenamiento | de 14 episodios a 5 |
| Tiempo por escena en evaluacion | 20 s de limite; exito tipico hacia 8 s con temporal ensembling |

Comparativa de ajustes de inferencia sobre los mismos pesos de A1 en una escena (observacion cualitativa, no puntuacion):

| Modo de ejecucion | Resultado en la escena |
|---|---|
| Un plan cada 100 pasos, sin promedio | Falla la taza |
| Re-planificar cada 25 pasos, sin promedio | Deposita la taza junto a la rosa |
| Re-planificar cada paso, solo el plan mas reciente | Flota, no llega a levantar la taza |
| Temporal ensembling | Apila la taza hacia los 8 s |

## Requisitos de hardware

- No se dispone de datos de VRAM, GPU recomendadas, latencia ni throughput en la informacion proporcionada.
- Por la naturaleza del sistema, el entrenamiento y la evaluacion requieren un entorno de simulacion Isaac Sim (`HCIS-CupStacking-SingleArm-v0`) y la libreria LeRobot 0.4.4; no consta el hardware concreto utilizado.
- El codigo publicado incluye una rama denominada `aarch64-spark`, lo que sugiere soporte para arquitecturas ARM de tipo workstation, pero no se especifica el dispositivo de ejecucion.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI; el despliegue previsto es mediante LeRobot en el simulador.
- Los repositorios de modelos enlazados (por ejemplo `leolin65/act_r3_outer2x_a1_te`) no aparecen con tamano en esta ficha; el repositorio de proyecto indica 0,0 GB porque no contiene pesos.

## Comparativa con modelos similares

| Modelo | Tipo de politica | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `leolin65/physical-ai-cup-stacking` (ACT + temporal ensembling) | ACT | no disponible | Horizonte de 100 acciones (1 con temporal ensembling) | 43/50 y 45/50 | no disponible | Hugging Face (pagina de proyecto) |
| Diffusion Policy (misma tarea, Round A y B) | Diffusion Policy | no disponible | no disponible | 0/50 en Round A; 12/50 en Round B | no disponible | descrito en la model card |
| ACT por defecto (mismos pesos de A1, sin temporal ensembling) | ACT | no disponible | 100 acciones en bucle abierto | 28/50 | no disponible | mismo proyecto |

No se conocen modelos comparables fuera del propio proyecto en la informacion disponible; la unica comparativa documentada es interna a las variantes del mismo autor.

## Limitaciones y advertencias

- El repositorio `leolin65/physical-ai-cup-stacking` no contiene pesos: es una pagina de proyecto con enlaces a los checkpoints y datasets.
- La licencia no esta declarada; no se puede asumir uso comercial sin consultar al autor.
- Los resultados (43/50 y 45/50) corresponden a un entorno simulado concreto (`HCIS-CupStacking-SingleArm-v0` en Isaac Sim). No hay evidencia de transferencia a un brazo fisico ni a otra tarea.
- El conjunto de pruebas es de 50 escenas con cupos aleatorios, iluminacion y redaccion de instrucciones; el campo de evaluacion es un rectangulo bidimensional, de modo que las conclusiones sobre cobertura no se extrapolan directamente a espacios de trabajo 3D o multiobjeto.
- La evaluacion usa dos semillas (42 y 43) y ambas fueron empleadas en la regla de seleccion, lo que introduce un posible sesgo de seleccion optimista.
- El beneficio del temporal ensembling se demuestra en esta tarea y con este modelo; no se garantiza el mismo margen en politicas con otra arquitectura o en tareas con contacto fisico mas complejo.
- La loss de entrenamiento no predijo el rendimiento en evaluacion; cualquier criterio de seleccion de checkpoint basado solo en loss es inadecuado en este caso.
- La cobertura del dataset es critica: con poses de la taza solo en la esquina cercana el modelo obtuvo 0/50, por lo que datos mal muestreados pueden invalizar el entrenamiento aunque la loss converja.
- El ejecucion en bucle abierto de 100 acciones introduce deriva acumulada: un plan ligeramente incorrecto no se corrige hasta agotar el chunk, lo que se tradujo en fallos por desalineacion junto a la taza rosa.
- No consta informacion sobre sesgos, riesgos de alucinacion ni comportamiento multilingue por tratarse de un modelo de robotica sin salida de lenguaje natural.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/leolin65/physical-ai-cup-stacking
- Checkpoint enviado (ACT, Round A1 con temporal ensembling): https://huggingface.co/leolin65/act_r3_outer2x_a1_te
- Dataset principal (Round 3, outer2x): https://huggingface.co/datasets/leolin65/cup-stacking-r3-outer2x
- Codigo del proyecto (rama `aarch64-spark`): https://github.com/JoeW00/physical-ai26-course-project/tree/aarch64-spark
- Slides del proyecto: https://huggingface.co/spaces/leolin65/physical-ai-cup-stacking-slides
- Datasets adicionales citados: `leolin65/cup-stacking-r3r4`, `leolin65/cup-stacking-r3outer2x-r4`, `leolin65/cup-stacking-b2-balanced` (en https://huggingface.co/datasets/)
