# Dvjosef/reg-gate-de-qwen2.5-3b-mlx

## Resumen

reg-gate-de-qwen2.5-3b-mlx es un adaptador LoRA (QLoRA en 4 bits) entrenado sobre el modelo base mlx-community/Qwen2.5-3B-Instruct-4bit, publicado por el usuario Dvjosef. Su proposito es actuar como una "puerta de registro" (reg-gate) especializada en ingenieria de datos: clasifica anomalias de ingestion, transformacion y reconciliacion en pipelines ETL y devuelve la salida en JSON compacto. Cuando el log recibido no pertenece al dominio (por ejemplo, incidencias ajenas al pipeline), el adaptador emite la cadena literal `HALT: out_of_scope_pipeline_issue`.

El adaptador tiene rango 16 y cubre 24 capas, y fue entrenado en un Apple M4 con 16 GB de memoria unificada usando la libreria `mlx-lm`. El repositorio ocupa 0,1 GB, lo que refleja que solo se distribuyen los pesos del adaptador y no el modelo completo. La licencia es MIT y el unico idioma declarado es ingles.

Su relevancia radica en que ejemplifica el patron de adaptadores pequenos y baratos para tareas de clasificacion estructurada en entornos Apple Silicon, donde el coste de inferencia es minimo y la salida es directamente consumible por sistemas automatizados de monitorizacion de datos. Al estar basado en Qwen2.5-3B-Instruct, hereda la ventana de contexto y las capacidades del modelo base, aunque la ficha no documenta mediciones propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA de rango 16 sobre 24 capas |
| Parametros totales | No disponible de forma explicita; el modelo base Qwen2.5-3B-Instruct tiene 3,09 mil millones de parametros y el adaptador anade una fraccion minima |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | Base en 4 bits (QLoRA); el adaptador se distribuye en formato MLX |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | MLX (libreria `mlx`, orientado a Apple Silicon) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 aplicado sobre 24 capas del modelo base Qwen2.5-3B-Instruct cuantizado a 4 bits en formato MLX. El entrenamiento se realizo con QLoRA sobre un Apple M4 con 16 GB de memoria unificada, empleando `mlx-lm` como framework. La tarea de ajuste es de clasificacion estructurada: mapear registros de anomalias de ingenieria de datos (ingestion, transformacion y reconciliacion) a un esquema JSON compacto, y detectar entradas fuera de dominio mediante una salida centinela (`HALT: out_of_scope_pipeline_issue`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni hiperparametros detallados mas alla del rango 16 y las 24 capas indicadas. El autor referencia un repositorio en GitHub (Devjosef/reg-gate) que contiene el codigo, una CLI con el modo `--mode de` y un arnes de politicas (policy harness), pero esos detalles no estan recogidos en la model card proporcionada.

## Capacidades

- Clasificacion de anomalias de ingenieria de datos: ingestion, transformacion y reconciliacion.
- Generacion de salida estructurada en JSON compacto, pensada para consumo automatico.
- Deteccion de entradas fuera de dominio mediante la emision de `HALT: out_of_scope_pipeline_issue`.
- Inferencia local en Apple Silicon mediante la libreria MLX.
- Hereda del modelo base Qwen2.5-3B-Instruct las capacidades generales de generacion de texto, aunque el adaptador esta especializado en la tarea de clasificacion descrita.
- Soporte de tool calling, agentes y razonamiento multi-paso: no documentado de forma especifica para este adaptador.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Monitorizacion de pipelines ETL en produccion: el adaptador recibe registros de error de ingestion, transformacion o reconciliacion y devuelve un JSON compacto con la categoria de anomalia, lo que permite enrutar alertas de forma automatica sin postprocesado complejo.
- Filtrado de ruido en sistemas de alertas: ante logs que no pertenecen al pipeline (por ejemplo, incidencias de red o de aplicacion), el modelo emite `HALT: out_of_scope_pipeline_issue`, evitando que el sistema de alertas genere falsos positivos.
- Clasificacion de incidencias en plataformas de datos: integrado en un servicio que consume eventos de un bus de mensajes y etiqueta cada fallo con una taxonomia fija de reconciliacion, transformacion o ingestion.
- Automatizacion de tickets de soporte de datos: el modelo preclasifica el ticket en una categoria estructurada antes de asignarlo a un equipo, reduciendo el tiempo de triaje.
- Validacion de calidad de datos en lotes: procesamiento por lotes de registros historicos para etiquetar anomalias y construir un dataset de auditoria con salida JSON uniforme.
- Ejecucion local en portatiles Apple Silicon: al tratarse de un adaptador de 0,1 GB sobre una base de 4 bits, puede desplegarse en un Mac con 16 GB de memoria unificada para tareas de clasificacion sin depender de la nube.
- Arnés de politicas y pruebas de regresion: el autor proporciona un policy harness en el repositorio GitHub que permite validar que el adaptador respeta las reglas de clasificacion antes de desplegarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se realizo en un Apple M4 con 16 GB de memoria unificada, y el adaptador ocupa 0,1 GB, por lo que la huella total depende del modelo base cuantizado a 4 bits.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con al menos 16 GB de memoria unificada, segun el entorno de entrenamiento declarado. No se documentan requisitos para GPU NVIDIA.
- Compatibilidad con GPU de consumo: si, en equipos Apple Silicon; no hay datos sobre RTX 4090 u otras GPU NVIDIA porque el formato es MLX.
- Opciones de despliegue: `mlx-lm` (libreria declarada) y la CLI del repositorio GitHub con `--mode de`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del adaptador que permitan una comparativa cuantitativa. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| reg-gate-de-qwen2.5-3b-mlx (este) | Base 3B + adaptador LoRA r16 | No disponible | MIT | MLX | Especializado en clasificacion ETL en JSON |
| Qwen2.5-3B-Instruct (base) | 3,09B | No disponible en la informacion | No disponible en la informacion | Safetensors/GGUF/MLX | Modelo generalista sin ajuste de dominio |
| Adaptadores LoRA equivalentes para clasificacion | Variable | Variable | Variable | Variable | No disponible |

No se conocen alternativas directamente comparables publicadas con la misma tarea y el mismo formato MLX en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en una unica tarea (clasificacion de anomalias ETL); fuera de ese dominio su comportamiento no esta garantizado y depende del modelo base.
- Idioma limitado al ingles segun la model card; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en la salida JSON: al ser un modelo generativo, puede producir claves o valores no conformes al esquema si no se valida la salida.
- La deteccion de entradas fuera de dominio depende de la cadena centinela `HALT: out_of_scope_pipeline_issue`; no se documenta la tasa de falsos positivos o negativos de esta regla.
- Dependencia del formato MLX: no es directamente desplegable en entornos NVIDIA sin conversion, lo que limita la portabilidad.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct tiene su propia licencia que debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Dvjosef/reg-gate-de-qwen2.5-3b-mlx
- Repositorio GitHub (codigo, CLI y policy harness): https://github.com/Devjosef/reg-gate
- Modelo base: https://huggingface.co/mlx-community/Qwen2.5-3B-Instruct-4bit
