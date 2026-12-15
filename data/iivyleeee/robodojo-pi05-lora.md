# IIvyLEEee/robodojo-pi05-lora

## Resumen

RoboDojo Pi0.5 LoRA es una colección de checkpoints de ajuste fino mediante LoRA sobre el modelo de robotica Pi0.5 de OpenPI, orientada a tareas de manipulacion robotica en el entorno RoboDojo. Lo publica el usuario IIvyLEEee en Hugging Face y cubre varias tareas concretas: insertar tubos, enchufar un cargador, apretar tornillos y insertar una llave, sobre una configuracion de acciones conjuntas ARX-X5.

El repositorio no contiene un modelo de lenguaje generalista, sino pesos de politica robotica (formato Orbax de OpenPI) entrenados para control de brazos roboticos en tareas de precision. Cada ejecucion incluye el directorio de checkpoint original, la receta de entrenamiento y el manifiesto de particiones de LeRobot, con estadisticas de normalizacion por tarea en `norm_stats.json`.

Su relevancia es practica para quienes investigan o despliegan politicas de manipulacion con OpenPI y LeRobot: ofrece variantes con LoRA solo en el experto de acciones y variantes con LoRA dual (VLM y experto de acciones), lo que permite comparar estrategias de ajuste fino con un coste de almacenamiento de 28,4 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica robotica Pi0.5 (OpenPI) con adaptadores LoRA; configuracion de acciones conjuntas ARX-X5 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoints Orbax de OpenPI (directorio `checkpoint/`), con manifiesto LeRobot y `norm_stats.json` |

## Arquitectura y entrenamiento

El material describe checkpoints finales de OpenPI Orbax para la configuracion de acciones conjuntas ARX-X5. Se distinguen dos variantes de ajuste: una con LoRA aplicado solo al experto de acciones (`insert_tubes/expert/seed0/19999/`) y otra con LoRA dual sobre el VLM y el experto de acciones (`vlm_expert`), presente en las tareas `insert_tubes`, `plug_in_charger`, `fasten_screws` e `insert_key`.

Cada ejecucion incluye la receta de entrenamiento y el manifiesto de particiones de LeRobot, y las estadisticas de normalizacion se guardan por tarea en `checkpoint/assets/<task>/norm_stats.json`. No se proporcionan en la informacion disponible datos sobre numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas adicionales mas alla del esquema LoRA y la integracion con OpenPI.

## Capacidades

- Control de robotica de manipulacion en tareas de insercion y ensamblaje: insertar tubos, enchufar un cargador, apretar tornillos e insertar una llave.
- Prediccion de acciones conjuntas para la configuracion ARX-X5.
- Ajuste fino parametrizado eficiente mediante LoRA, con variantes de LoRA solo en el experto de acciones y LoRA dual (VLM y experto de acciones).
- Integracion con el ecosistema OpenPI y LeRobot para carga de checkpoints y particiones de datos.
- Normalizacion por tarea incluida en el repositorio (`norm_stats.json`).
- No se documentan capacidades de generacion de texto, codigo, vision general, tool calling, agentes ni multilingues en la informacion disponible.

## Casos de uso

- Insercion de tubos en entorno industrial: usar `insert_tubes/vlm_expert/seed0/19999/` o la variante `expert` como politica de control para tareas de ensamblaje con tolerancias ajustadas, aprovechando las estadisticas de normalizacion incluidas.
- Enchufado de cargadores en celdas de prueba: emplear `plug_in_charger/vlm_expert/seed0/19999/` para automatizar pruebas de conectores en bancos de validacion.
- Apriete de tornillos en linea de montaje: desplegar `fasten_screws/vlm_expert/seed0/19999/` para tareas repetitivas de fijacion con control de par mediante la politica entrenada.
- Insercion de llaves en cerraduras o mecanismos: usar `insert_key/vlm_expert/seed0/19999/` en escenarios de manipulacion fina.
- Investigacion comparativa de estrategias LoRA: comparar la variante `expert` frente a `vlm_expert` en la misma tarea (`insert_tubes`) para evaluar el impacto de ajustar tambien el VLM.
- Reproduccion de experimentos: cargar los checkpoints con la configuracion Pi0.5 y las revisiones registradas en `training.json` para replicar los resultados de entrenamiento.
- Integracion en pipelines de robotica con LeRobot: utilizar el manifiesto de particiones incluido para reentrenar o evaluar sobre los mismos splits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 28,4 GB, lo que da una cota superior del almacenamiento de pesos, pero no de la memoria de inferencia.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la libreria `openpi` con checkpoints Orbax; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboDojo Pi0.5 LoRA (este) | no disponible | no disponible | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| Pi0.5 base (OpenPI) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Alternativas de politica robotica comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar el uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- Los checkpoints estan especializados en tareas concretas (insertar tubos, enchufar cargador, apretar tornillos, insertar llave) y en la configuracion ARX-X5; no se documenta generalizacion a otras tareas o robots.
- Es necesario usar la configuracion Pi0.5 y las revisiones registradas en `training.json`; una configuracion incorrecta puede invalidar la carga del checkpoint.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma porque el modelo no es de lenguaje generalista.
- No se proporcionan datos de rendimiento, latencia ni requisitos de hardware, lo que dificulta la planificacion de despliegue en produccion.
- El tamano del repositorio (28,4 GB) implica requisitos de almacenamiento y transferencia considerables.

## Enlaces

- Hugging Face: https://huggingface.co/IIvyLEEee/robodojo-pi05-lora
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
