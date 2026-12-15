# abdulhafis/dagbani-gpt-registry

## Resumen
DagbaniGPT model registry es un repositorio de Hugging Face gestionado por el usuario abdulhafis que actúa como tabla comparativa de versiones entrenadas de un modelo de lenguaje para dagbani, una lengua de Ghana. No es un modelo en sí, sino un registro que indexa los distintos repositorios versionados de cada ejecución de entrenamiento, con métricas de perplejidad (PPL) y bits por token en conjuntos de validación y fuera de distribución (OOD).

El registro incluye dos versiones publicadas: v1-kaggle, con 49 947 136 parámetros y una perplejidad de 40,76 en held-out, y ladder-r2-v1, con el mismo número de parámetros y una perplejidad de 82,45 en held-out y 120,89 en OOD. El repositorio mantiene un puntero denominado "best so far" en abdulhafis/dagbani-gpt, que solo se actualiza mediante una publicación explícita que supere a todas las versiones registradas.

La relevancia de este repositorio radica en su enfoque de trazabilidad y comparación sistemática de experimentos para una lengua de bajos recursos, lo que facilita la selección de modelos base para futuros entrenamientos. La información disponible no incluye detalles sobre arquitectura, datos de entrenamiento ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 49 947 136 (en las versiones registradas v1-kaggle y ladder-r2-v1) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | dagbani (segun las etiquetas del repositorio) |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento
La informacion proporcionada no detalla la arquitectura del modelo subyacente. Las etiquetas del repositorio indican que se trata de un modelo de lenguaje para dagbani, y el registro compara versiones por numero de parametros (49 947 136 en ambas versiones listadas), perplejidad en held-out y perplejidad OOD. No se especifica si la arquitectura es transformer, MoE, SSM o hibrida, ni se documentan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

El registro describe un flujo de publicacion versionada: cada ejecucion de entrenamiento se publica en su propio repositorio de Hugging Face, y el archivo models.json de este repositorio contiene los datos legibles por maquina para comparar versiones. El puntero "best so far" en abdulhafis/dagbani-gpt se actualiza solo mediante una publicacion explicita con --set-best que supere a todas las versiones registradas.

## Capacidades
- Generacion de texto en dagbani (segun la etiqueta language-model y el proposito del registro).
- Evaluacion comparativa de versiones mediante perplejidad y bits por token en conjuntos held-out y OOD.
- Gestion de versiones de modelos mediante repositorios independientes por ejecucion de entrenamiento.
- Datos legibles por maquina en models.json para seleccion automatica de modelos base.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso
- Seleccion de modelo base para nuevos entrenamientos: el archivo models.json permite comparar versiones por perplejidad OOD y bits por token, y apuntar el siguiente entrenamiento al ganador sin revisar manualmente cada repositorio.
- Trazabilidad de experimentos en investigacion: cada ejecucion de entrenamiento queda publicada en su propio repositorio versionado, lo que facilita reproducir y auditar resultados de forma independiente.
- Evaluacion de generalizacion en lenguas de bajos recursos: la columna OOD del registro permite distinguir modelos que sobreajustan al held-out de los que generalizan mejor, un criterio relevante para dagbani.
- Integracion en pipelines de formacion automatica: el puntero "best so far" y el archivo models.json pueden consumirse desde scripts que decidan que checkpoint usar como punto de partida.
- Publicacion de resultados comparativos: la tabla del registro sirve como referencia publica para comparar el rendimiento de versiones sucesivas del modelo.
- Gestion de releases de un modelo de lenguaje para dagbani: el flujo de publicacion versionada permite mantener un historial de releases con metricas asociadas.

## Benchmarks y rendimiento

| Version | Held-out PPL | Held-out bits/tok | OOD PPL | OOD bits/tok | Parametros |
|---|---:|---:|---:|---:|---:|
| v1-kaggle | 40,76 | 5,3492 | n/a | n/a | 49 947 136 |
| ladder-r2-v1 | 82,45 | 6,3655 | 120,89 | 6,9176 | 49 947 136 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. Con 49 947 136 parametros, una estimacion orientativa en precision FP16 seria de aproximadamente 100 MB de pesos, pero no se confirma el formato ni la precision de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano de parametros seria plausible en GPU de consumo, pero no hay datos de formato ni de requisitos reales.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama, TGI ni otros).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El propio registro compara dos versiones del mismo modelo (v1-kaggle y ladder-r2-v1), pero no con alternativas externas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| v1-kaggle | 49 947 136 | no disponible | Held-out PPL 40,76 | no disponible | Hugging Face |
| ladder-r2-v1 | 49 947 136 | no disponible | Held-out PPL 82,45; OOD PPL 120,89 | no disponible | Hugging Face |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos.
- La longitud de contexto y los idiomas soportados no estan confirmados mas alla de la etiqueta dagbani.
- La version v1-kaggle no tiene metricas OOD publicadas (n/a), lo que impide evaluar su generalizacion fuera de distribucion.
- El repositorio es un registro, no un modelo desplegable: para inferencia hay que acudir a los repositorios versionados referenciados.
- No se dispone de informacion sobre arquitectura, datos de entrenamiento ni formato de pesos, lo que limita la evaluacion tecnica del modelo subyacente.
- El campo "Pipeline" no esta disponible, por lo que no se confirma la tarea exacta soportada por el modelo.

## Enlaces
- Repositorio del registro: https://huggingface.co/abdulhafis/dagbani-gpt-registry
- Version v1-kaggle: https://huggingface.co/abdulhafis/dagbani-gpt
- Version ladder-r2-v1: https://huggingface.co/abdulhafis/dagbani-gpt-ladder-r2-v1
- Datos legibles por maquina: models.json en el repositorio del registro
