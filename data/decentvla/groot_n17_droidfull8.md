# DecentVLA/groot_n17_droidfull8

## Resumen

GR00T N1.7 on DROID droidfull8 es un conjunto de cinco checkpoints completos del modelo de vision-lenguaje-accion (VLA) GR00T N1.7, exportados por el usuario DecentVLA como parte de su experimento "droidfull8" sobre el dataset DROID. El repositorio no contiene un modelo entrenado desde cero, sino cinco variantes de un mismo entrenamiento: dos rondas de agregacion federada FedAvg (rondas 100 y 200), dos rondas de entrenamiento centralizado (rondas 40 y 80) y un checkpoint base sin entrenar como referencia.

El interes tecnico del repositorio es que permite comparar directamente el rendimiento de un esquema de aprendizaje federado (FedAvg) frente a un entrenamiento centralizado sobre el mismo dataset robotico DROID, algo poco frecuente en el ecosistema de modelos VLA. Los cinco exports han superado la comprobacion de recarga `Gr00tPolicy` de Isaac-GR00T, pero no se ha ejecutado evaluacion en RoboLab, por lo que no hay metricas de politica publicadas.

El modelo esta orientado a control robotico de proposito general a partir de instrucciones en lenguaje natural e imagenes, con arquitectura GR00T N1.7 (no se detallan parametros, contexto ni datos de entrenamiento en la informacion disponible). El repositorio ocupa 68.1 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (vision-lenguaje-accion, VLA); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo robotico orientado a instrucciones en lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors (exports compatibles con Isaac-GR00T) |

## Arquitectura y entrenamiento

Se trata de un modelo de la familia GR00T N1.7, un VLA disenado para mapear observaciones visuales e instrucciones en lenguaje natural a acciones de robot. La informacion proporcionada no detalla la arquitectura interna (backbone visual, componente de lenguaje, cabecera de acciones), el numero de parametros ni la longitud de contexto.

El entrenamiento se realizo sobre el dataset DROID (Droid Full, variante droidfull8) y se exportaron cinco checkpoints que cubren dos regimenes: agregacion federada FedAvg en las rondas 100 y 200, y entrenamiento centralizado en las rondas 40 y 80, mas un checkpoint base sin entrenar como referencia. Todos los exports pasaron la comprobacion de recarga `Gr00tPolicy` de Isaac-GR00T. No se especifican hiperparametros, numero de tokens, composicion del dataset ni si hubo etapas de RLHF o DPO. La receta de entrenamiento y exportacion esta publicada en el runbook del repositorio `decent-vla`.

## Capacidades

- Control robotico guiado por lenguaje: generacion de acciones a partir de observaciones visuales e instrucciones en lenguaje natural, dentro del pipeline de Isaac-GR00T.
- Compatibilidad con `Gr00tPolicy`: los cinco checkpoints se recargan correctamente en Isaac-GR00T.
- Comparacion federado vs centralizado: el repositorio permite evaluar el efecto de FedAvg frente a entrenamiento centralizado en el mismo dataset.
- Checkpoint base como referencia: permite medir la ganancia de entrenamiento frente a un modelo sin entrenar.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modos especiales (thinking, vision, audio): no disponibles; el modelo es de robotica, no de chat general.

## Casos de uso

- Investigacion en aprendizaje federado para robotica: comparar los checkpoints FedAvg (rondas 100 y 200) con los centralizados (rondas 40 y 80) sobre DROID para medir la brecha entre ambos regimenes en tareas de manipulacion.
- Evaluacion de politicas VLA en simulacion: cargar los exports con Isaac-GR00T y ejecutar evaluaciones en RoboLab (no realizada por el autor) para obtener metricas de exito por tarea.
- Reproduccion de experimentos: usar la receta publicada en el runbook de `decent-vla` para replicar el entrenamiento droidfull8 y validar los resultados.
- Baseline para nuevos experimentos: emplear `droidfull8_base` como referencia sin entrenar al comparar tecnicas de ajuste sobre DROID.
- Integracion en pipelines de robotica con Isaac-GR00T: desplegar cualquiera de los cinco checkpoints como politica de control en entornos compatibles con `Gr00tPolicy`.
- Estudio de convergencia: analizar la evolucion entre rondas (100 vs 200 en FedAvg; 40 vs 80 en centralizado) para decidir presupuesto de entrenamiento en futuros experimentos.
- Seleccion de checkpoint para produccion robotica: elegir entre variantes federadas y centralizadas segun los requisitos de privacidad de datos y coste de comunicacion del despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecuto evaluacion en RoboLab, y no se proporcionan metricas de exito, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 68.1 GB en safetensors, lo que da una cota inferior del espacio en disco necesario; la VRAM depende del numero de parametros (no disponible) y del tipo de cuantizacion (no documentada).
- GPU recomendadas: no disponibles. Por el tamano del repositorio, es previsible que se requieran GPU de centro de datos (A100, H100) para cargar los pesos completos en precision nativa, pero no hay datos confirmados.
- Cabe en GPU consumer: no disponible; no se documenta soporte para RTX 4090 ni cuantizaciones que lo permitan.
- Opciones de despliegue: Isaac-GR00T (`Gr00tPolicy`) es el unico runtime confirmado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto, rendimiento ni licencia de este modelo, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de la misma categoria (otros VLA como OpenVLA, pi0 o GR00T N1 base). La unica comparacion interna posible es entre los cinco checkpoints del propio repositorio:

| Checkpoint | Variante | Ronda | Evaluacion RoboLab |
|---|---|---|---|
| `droidfull8_fedavg_r0100/` | FedAvg | 100 | no ejecutada |
| `droidfull8_fedavg_r0200/` | FedAvg | 200 | no ejecutada |
| `droidfull8_cent_r0040/` | Centralizado | 40 | no ejecutada |
| `droidfull8_cent_r0080/` | Centralizado | 80 | no ejecutada |
| `droidfull8_base/` | Sin entrenar | base | no ejecutada |

## Limitaciones y advertencias

- Ausencia de evaluacion: no se ha ejecutado RoboLab, por lo que no hay evidencia publicada de rendimiento de politica; solo se confirma que los checkpoints recargan en Isaac-GR00T.
- Licencia no disponible: no se especifica licencia, lo que impide determinar si el uso comercial esta permitido.
- Sin datos de arquitectura ni parametros: no se puede estimar coste de inferencia, VRAM ni latencia a partir de la informacion publicada.
- Modelo de robotica, no de chat: no esta pensado para generacion de texto general, codigo ni tareas de lenguaje; su uso fuera de pipelines VLA no esta documentado.
- Sesgos conocidos: no disponibles; al entrenarse sobre DROID, es previsible una dependencia del dominio y de las condiciones de captura de ese dataset, pero no se documenta.
- Riesgo de alucinacion en acciones: no evaluado; no hay datos sobre seguridad o robustez de las politicas generadas.
- Repositorio de investigacion: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Tamano del repo (68.1 GB): requiere almacenamiento y ancho de banda considerables para descarga y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/DecentVLA/groot_n17_droidfull8
- Runbook de entrenamiento y exportacion (DecentVLA droidfull8 GR00T): https://github.com/kevinDuan1/decent-vla/blob/droidfull8-groot-v1/examples/droid/README_droidfull8_groot.md
