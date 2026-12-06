# fbaldassarri/meta-llama_Llama-3.1-8B-auto_round-int8-gs64-asym

## Resumen

Este repositorio contiene una version cuantizada a INT8 del modelo Llama 3.1 8B de Meta, publicada por el usuario fbaldassarri. La cuantizacion se ha realizado con Intel AutoRound v0.16.1, un algoritmo de cuantizacion de solo pesos (weight-only quantization, WoQ) basado en SignRound que ajusta los parametros de redondeo mediante descenso de gradiente por signos. El resultado es un checkpoint de 8 bits con grupo de tamano 64 y esquema asimetrico, pensado para inferencia eficiente en CPU Intel, iGPU Arc (via intel-extension-for-pytorch) y NPU de las series Core Ultra (via OpenVINO).

El modelo base es Llama 3.1 8B, un transformer causal denso de Meta con 8.030 millones de parametros en su version original, ventana de contexto de 128.000 tokens y soporte para ocho idiomas. Esta version cuantizada conserva la arquitectura y la tokenizacion del original, pero reduce el peso de los pesos a 8 bits, lo que segun el autor facilita el despliegue en hardware Intel sin GPU dedicada.

Es relevante porque ejemplifica el flujo de cuantizacion reproducible con AutoRound sobre un modelo abierto de referencia, e incluye telemetria del proceso de calibracion (32 bloques, 128 muestras, 200 iteraciones, 512 tokens de secuencia). No obstante, el repositorio tiene cero descargas y cero likes, y la model card advierte explicitamente `inference: false`, por lo que debe tratarse como un artefacto experimental de cuantizacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Llama 3.1), cuantizado INT8 weight-only |
| Parametros totales | 2.932.084.736 (segun safetensors del repo cuantizado; el modelo base original declara 8.030 millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1 8B; no se especifica en la model card del repo cuantizado) |
| Tipos de cuantizacion | INT8, group size 64, asimetrica (sym=false), WoQ SignRound (AutoRound) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (formato auto_round), library transformers |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B, un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, entrenado por Meta sobre un corpus multilingue de aproximadamente 15 billones de tokens (dato del modelo base, no confirmado en la model card de este repo). Sobre ese checkpoint, fbaldassarri aplica cuantizacion de solo pesos con Intel AutoRound: los pesos se redondean a INT8 con granularidad de grupo de 64 y escala asimetrica, mientras que las activaciones permanecen en bfloat16 durante la inferencia.

El proceso de calibracion se ejecuto en CPU con `torch.bfloat16` como dtype de carga, 128 muestras de calibracion, 200 iteraciones de ajuste SignSGD, secuencia de 512 tokens y batch de 4, con una duracion registrada de 33.826,4 segundos (unas 9,4 horas). La model card incluye telemetria de perdida de reconstruccion por bloque, pero los valores reportados son todos 0.00000, lo que impide evaluar la calidad real de la cuantizacion a partir de esos datos. El autor proporciona una receta de replicacion mediante el pipeline `auto-round-pipeline` y un script directo con `auto_round.AutoRound`.

## Capacidades

- Generacion de texto y completion: es un modelo base, no instruct, por lo que se usa con prompts de texto sin formato de chat.
- Razonamiento y conocimiento general heredados de Llama 3.1 8B.
- Generacion de codigo y matematicas (capacidades del modelo base, no verificadas en esta version cuantizada).
- Soporte multilingue para en, de, fr, it, pt, hi, es y th.
- No se documenta soporte de tool calling ni function calling en esta model card.
- No se documenta modo thinking, vision ni audio.
- No se documenta capacidad de agentes o razonamiento multi-paso.

## Casos de uso

- Prototipado de completion de texto en estaciones de trabajo Intel sin GPU dedicada: el checkpoint INT8 puede cargarse con transformers y ejecutarse en CPU o iGPU Arc mediante intel-extension-for-pytorch, lo que permite experimentar con Llama 3.1 8B en portatiles Core Ultra.
- Evaluacion de cuantizacion en pipelines de investigacion: util para comparar la perdida de calidad de AutoRound INT8 gs64 asimetrico frente al modelo original en tareas de perplejidad y generacion.
- Despliegue en NPU de portatiles Core Ultra: la model card indica compatibilidad con OpenVINO, lo que permite ejecutar inferencia local de bajo consumo en equipos sin GPU.
- Generacion de texto por lotes en servidores CPU: al ser un modelo base, encaja en tareas de continuacion de texto, resumen extractivo o generacion de borradores donde no se requiere formato conversacional.
- Reproduccion de recetas de cuantizacion: el repositorio documenta paso a paso como regenerar el artefacto con `auto-round-pipeline`, util para equipos que quieran estandarizar su propio proceso de cuantizacion.
- Benchmarking de hardware Intel: sirve como carga de trabajo de referencia para medir throughput y latencia de INT8 en CPU, iGPU y NPU Intel en entornos de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetria interna de perdida de reconstruccion por bloque durante la calibracion, con valores todos a 0.00000, que no constituyen una evaluacion de calidad downstream.

## Requisitos de hardware

- VRAM estimada: al ser INT8 con group size 64, el checkpoint ocupa aproximadamente 11,5 GB en disco; en memoria, los pesos INT8 rondan los 8 GB mas escalas y overhead, por lo que se recomienda al menos 10-12 GB de memoria disponible.
- GPU recomendadas: el autor orienta el artefacto a CPU Intel, iGPU Arc (Core Ultra) y NPU (AI Boost en Core Ultra). No se documenta soporte especifico para A100, H100 o RTX 4090 en esta model card.
- Cabe en GPU consumer: si, en teoria, en GPUs con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090), aunque el autor no lo valida ni lo recomienda explicitamente.
- Opciones de despliegue: transformers con `device_map="auto"`, intel-extension-for-pytorch (CPU/iGPU Arc), OpenVINO (NPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI, aunque el tag `text-generation-inference` aparece en los metadatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/meta-llama_Llama-3.1-8B-auto_round-int8-gs64-asym | 2.932 millones (safetensors del repo) | 128.000 (heredado) | INT8 gs64 asimetrica (AutoRound) | llama3.1 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.1-8B | 8.030 millones | 128.000 | bfloat16 original | llama3.1 | Hugging Face, ampliamente usado |
| Otras cuantizaciones INT8 de Llama 3.1 8B (p. ej. GPTQ/AWQ de la comunidad) | ~8.000 millones | 128.000 | INT8/INT4 GPTQ, AWQ | llama3.1 | Hugging Face, variable |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de rendimiento de este checkpoint frente a alternativas. No hay benchmarks publicados que permitan situarlo frente a otras cuantizaciones.

## Limitaciones y advertencias

- La model card declara `inference: false`, lo que sugiere que el autor no garantiza que el artefacto funcione correctamente para inferencia tal cual.
- Los valores de perdida de reconstruccion reportados son todos 0.00000, lo que impide verificar la calidad de la cuantizacion; podria tratarse de un fallo de telemetria.
- El numero de parametros en safetensors (2.932 millones) no coincide con los 8.030 millones del modelo base, lo que genera dudas sobre la integridad del checkpoint.
- Es un modelo base, no ajustado para instrucciones: no responde bien a formatos de chat ni a instrucciones complejas sin un ajuste posterior.
- Riesgo de alucinacion inherente a Llama 3.1 8B, no evaluado en esta version cuantizada.
- Sesgos conocidos del modelo base de Meta, no mitigados en esta cuantizacion.
- La licencia llama3.1 impone restricciones de uso comercial y requiere aceptar los terminos de Meta; revisar antes de desplegar en produccion.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- La receta de replicacion apunta a un repositorio (`git.epicdynamic.com`) no estandar, lo que dificulta la auditoria externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/meta-llama_Llama-3.1-8B-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Framework Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de replicacion: https://git.epicdynamic.com/auto-round-pipeline
