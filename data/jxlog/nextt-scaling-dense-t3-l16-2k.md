# jxlog/nextt-scaling-dense-t3-l16-2k

## Resumen

NextTransformer dense-T3-L16 es un modelo de lenguaje de tipo transformer denso desarrollado por jxlog como parte del estudio de leyes de escalado (scaling laws) NextTransformer, concretamente la celda `dense-T3-L16` del protocolo `nextt-scale-2k-v1`. No es un modelo pensado para uso en produccion, sino un punto de medida experimental dentro de una malla de entrenamientos con presupuesto de computo fijo de 1e20 FLOPs teoricos, destinado a estudiar como escala el rendimiento con el tamano y los datos.

El modelo tiene 268.435.514 parametros (aproximadamente 268 millones), 16 capas, anchura de 1.024, 8 cabezas de atencion y FFN de 4.096, con una longitud de contexto de 2.048 tokens. Se entreno sobre 55.189.700.608 tokens (unos 55,2 mil millones) durante 52.633 actualizaciones, con vocabulario de 32.768 tokens, atencion causal completa y sin value embeddings. La validacion final reporta un BPB de 0,728188 y un CORE-22 de 0,251195.

Su relevancia es metodologica: forma parte de una familia de modelos publicados con trazabilidad completa (registro de ejecucion, curva de validacion por paso y puntuaciones CORE verificables), lo que permite reproducir y auditar los resultados del estudio de escalado. La licencia MIT facilita su reutilizacion con fines de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (NextTransformer), atencion causal completa |
| Parametros totales | 268.435.514 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (checkpoint publicado en precision de entrenamiento, sin variantes GGUF/AWQ) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`model.pt`) |

Otros datos de configuracion: 16 capas, anchura 1.024, 8 cabezas, FFN 4.096, vocabulario 32.768, sin value embeddings. Semilla 42, revision fijada de ClimbMix (`c694fefb…`). Tamano del repositorio: 1,0 GB.

## Arquitectura y entrenamiento

Se trata de un transformer denso con atencion causal completa, sin mecanismos de mezcla de expertos ni atencion lineal, y sin value embeddings. La configuracion corresponde a una celda concreta (T3) de una malla de escalado: 16 capas, anchura 1.024, 8 cabezas y FFN de 4.096, con contexto de 2.048 tokens y vocabulario de 32.768.

El entrenamiento se realizo bajo el protocolo congelado `nextt-scale-2k-v1` con un presupuesto fijo de 1e20 FLOPs teoricos, consumiendo 55.189.700.608 tokens en 52.633 actualizaciones (FLOPs de entrenamiento reportados: 1,000004e20). El dataset es una revision fijada de ClimbMix. La model card no detalla si hubo fases de RLHF, DPO o ajuste por instrucciones; los resultados publicados son de validacion en tareas CORE y perplejidad (BPB), no de alineamiento. La innovacion principal no es arquitectonica sino de trazabilidad: el registro de ejecucion, la curva de validacion por paso y las puntuaciones completas de las 22 tareas CORE se publican en el repositorio upstream y son verificables con `python -m nexttransformer.scaling.export --check`.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el contexto de 2.048 tokens.
- Modelado de lenguaje y prediccion de siguiente token; sus metricas publicadas son BPB y CORE-22, no tareas generativas de instrucciones.
- Razonamiento y conocimiento medido mediante el conjunto CORE-22 (22 tareas de evaluacion de modelos de lenguaje).
- Capacidades multilingues: no disponibles; la model card no especifica idiomas ni composicion linguistica del dataset.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Soporte de agentes o razonamiento multi-paso: no disponible; no se documenta.
- Vision, audio o modo thinking: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Investigacion sobre leyes de escalado: el modelo sirve como punto de medida dentro de la malla NextTransformer para ajustar curvas de rendimiento frente a parametros y tokens; su configuracion y registro de ejecucion estan fijados y son reproducibles.
- Reproduccion de experimentos: al publicarse el checkpoint exacto (SHA-256 documentado) y la configuracion hasheada, permite replicar el BPB y el CORE-22 reportados y validar pipelines de evaluacion propios.
- Baseline academico de ~268M parametros: util como referencia densa en estudios comparativos con arquitecturas alternativas (MoE, SSM) bajo el mismo presupuesto de FLOPs.
- Pruebas de infraestructura de entrenamiento e inferencia: su tamano (1 GB de checkpoint) permite validar herramientas de carga de state dicts, evaluacion y exportacion en entornos modestos.
- Experimentos de tokenizacion: con vocabulario de 32.768 y dataset ClimbMix fijado, sirve para estudiar efectos del tokenizador en modelos de escala pequena.
- Fine-tuning exploratorio de bajo coste: al ser un modelo denso de 268M con licencia MIT, puede ajustarse en una unica GPU consumer para tareas de clasificacion o modelado de dominio, aunque sin garantias de calidad conversacional.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| BPB de validacion final | 0,728188 |
| CORE-22 (prompts completos) | 0,251195 |
| Tokens de entrenamiento | 55.189.700.608 |
| FLOPs de entrenamiento | 1,000004e20 |
| Actualizaciones | 52.633 |

No se han publicado en la informacion disponible resultados desglosados por tarea (MMLU, HumanEval, GSM8K u otras) ni comparaciones con modelos de referencia. Solo se dispone del agregado CORE-22 y del BPB.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 1,0 GB en el repositorio; con 268M parametros, en fp32 son aproximadamente 1,07 GB y en fp16/bf16 unos 0,54 GB, mas memoria para activaciones y cache KV (pequena con contexto de 2.048).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; A100, H100, RTX 4090, RTX 3090 o incluso GPUs de gama media son validas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al publicarse como state dict de PyTorch, requiere cargar la configuracion y el checkpoint con el codigo de NextTransformer; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI ni conversiones a GGUF.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con modelos de la misma categoria en la informacion proporcionada. Como referencia de categoria, se trata de un modelo denso de ~268M parametros con contexto de 2.048 tokens; alternativas como GPT-2 small (124M), Pythia-410M o SmolLM-360M ocupan un rango de tamano comparable, pero no se han publicado metricas cruzadas en esta ficha. Los datos de comparacion se indican como no disponibles.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no esta ajustado por instrucciones ni alineado; no debe usarse como asistente conversacional en produccion.
- Contexto limitado a 2.048 tokens, insuficiente para tareas de documento largo o conversaciones multi-turno extensas.
- Idiomas soportados no documentados; se desconoce la cobertura linguistica y el sesgo del dataset ClimbMix.
- Riesgo de alucinacion y de generar contenido incorrecto o sesgado, comun en modelos de esta escala sin alineamiento.
- Sin datos publicados sobre sesgos, toxicidad o evaluaciones de seguridad.
- No se documentan formatos de cuantizacion ni soporte en runtimes de inferencia estandar; la integracion requiere el codigo de NextTransformer.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado ni validado para ello; el usuario asume la responsabilidad del uso.
- Metricas limitadas a BPB y CORE-22 agregado; no hay desglose por tarea que permita estimar rendimiento en casos concretos.

## Enlaces

- Hugging Face: https://huggingface.co/jxlog/nextt-scaling-dense-t3-l16-2k
- Repositorio NextTransformer: https://github.com/Interactive-Active-AI/NextTransformer
- Registro de ejecucion y resultados: `results/scaling/runs/dense-T3-L16.json` en el repositorio upstream
- Verificacion: `python -m nexttransformer.scaling.export --check`
