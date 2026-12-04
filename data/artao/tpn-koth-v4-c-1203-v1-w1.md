# artao/tpn-koth-v4-c-1203-v1-w1

## Resumen

tpn-koth-v4-c-1203-v1-w1 es un modelo de generacion de texto derivado de HuggingFaceTB/SmolLM2-135M-Instruct mediante cuantizacion con imatrix, publicado por el usuario artao dentro del ecosistema True Performance Network (TPN), una plataforma de evaluacion comparativa de modelos cuantizados. El modelo se presenta como ganador ("King of the TPN") de la competicion interna koth-v4-c-1203, version 1.

Se trata de un modelo de arquitectura transformer de tipo decoder-only con 134.515.008 parametros totales (aproximadamente 135 millones), lo que lo situa en la gama ultraligera. Su proposito no es ofrecer capacidades nuevas respecto al modelo base, sino preservar la mayor fidelidad posible a las predicciones del original tras el proceso de cuantizacion: la model card reporta una KL media de 0,061 nats frente a SmolLM2-135M-Instruct y una retencion del 94,1 % de las predicciones next-token del modelo de referencia.

El interes practico es acotado pero claro: es un artefacto de cuantizacion GGUF pensado para despliegue en entornos con recursos minimos, con una huella de memoria GPU medida de 540.672 KB (unos 528 MB). No obstante, la informacion publica es muy escasa: no hay datos de licencia, idiomas, composicion del dataset ni resultados de benchmarks estandar mas alla de una unica metrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con imatrix (calibracion por matriz de importancia); nivel de bits no especificado |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`model.gguf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a SmolLM2-135M-Instruct, un transformer decoder-only de la familia SmolLM2 de Hugging Face. El modelo publicado no ha sido reentrenado: se trata de una cuantizacion del checkpoint artao/c43-d8be-b (commit 99f8aadb) generada con imatrix, una tecnica que usa estadisticas de activacion sobre un corpus de calibracion para asignar precision de forma no uniforme a los pesos y reducir la degradacion respecto al modelo original.

No se dispone de informacion sobre el corpus de calibracion, el numero de tokens empleado, ni sobre procesos de RLHF o DPO especificos de esta variante (los del modelo base no se detallan en la informacion proporcionada). La innovacion tecnica declarada es la propia metodologia de evaluacion de TPN: se mide la divergencia KL por capa frente al modelo de referencia, con un resultado de 0,061 nats de KL media, 94,1 % de retencion de predicciones y un incremento de perplejidad del 4,9 % respecto a SmolLM2-135M-Instruct.

## Capacidades

- Generacion de texto conversacional, heredada del ajuste instructivo del modelo base.
- Razonamiento basico y respuesta a instrucciones de complejidad baja, limitado por el tamano de 135 M de parametros.
- Generacion de codigo y matematicas a nivel elemental; no es un modelo especializado en estas tareas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamano del modelo lo hace inadecuado para estos flujos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto: sirve para validar integraciones con llama.cpp u Ollama antes de escalar a modelos mayores, gracias a su huella de memoria de aproximadamente 528 MB.
- Despliegue en dispositivos de borde y entornos embebidos: con 135 M de parametros y cuantizacion GGUF, cabe en CPU y en GPUs integradas, lo que permite ejecucion local sin acelerador dedicado.
- Pruebas de regresion de infraestructura: util como sujeto de prueba en sistemas de evaluacion de cuantizaciones (por ejemplo, replicando la metodologia de fidelidad KL de TPN) por su bajo coste de inferencia.
- Generacion de texto auxiliar de baja criticidad: completado de plantillas, respuestas cortas o clasificacion ligera donde la latencia y el coste priman sobre la calidad.
- Educacion y experimentacion: modelo asequible para estudiar los efectos de la cuantizacion con imatrix comparando sus salidas con las del modelo base.
- Filtrado o preprocesado en cascada: uso como primer estadio de un sistema mayor que derive las peticiones complejas a un modelo de mayor capacidad.

## Benchmarks y rendimiento

| Benchmark | Resultado | ± stderr | Setting | Fecha |
|---|---:|---|---|---|
| Fluid Knowledge | 1,9 | – | 0-shot | 2026-12-02 |

| Comprobacion de fidelidad | Comparado con | KL media | Retencion | Perplejidad | Fecha |
|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ 12fd25f | 0,061 | 94,1 % | +4,9 % | 2026-10-23 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 528 MB segun la medicion de GPU reportada en la model card (540.672 KB); el nivel de cuantizacion concreto no se especifica.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; el modelo esta pensado para entornos de bajos recursos, no para aceleradores de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| tpn-koth-v4-c-1203-v1-w1 | 134,5 M | no disponible | GGUF | no disponible | Cuantizacion imatrix de SmolLM2-135M-Instruct |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135 M | no disponible | safetensors | no disponible | Modelo base de referencia, ajuste instructivo |
| Modelos de la gama <200 M (p. ej. variantes Qwen2.5-0.5B o TinyLlama) | 0,5 B – 1,1 B | variable | safetensors, GGUF | variable | Alternativas de mayor tamano con capacidades superiores; datos concretos no disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo de 135 M de parametros: capacidad de razonamiento, conocimiento factual y coherencia limitadas; no apto para tareas complejas ni produccion de alta exigencia.
- Riesgo elevado de alucinacion, inherente a los modelos de este tamano.
- La cuantizacion introduce una divergencia medible: 0,061 nats de KL media y un 4,9 % mas de perplejidad respecto al modelo base, con perdida del 5,9 % de las predicciones originales.
- Licencia no especificada en la informacion disponible: no se puede confirmar el uso comercial; debe verificarse antes de cualquier despliegue productivo.
- Idiomas soportados no declarados; no se garantiza un comportamiento multilingue adecuado.
- Longitud de contexto no documentada en la informacion proporcionada.
- Procedencia: artefacto generado automaticamente por True Performance Network a partir de otro checkpoint (artao/c43-d8be-b); la trazabilidad del proceso de cuantizacion mas alla de lo indicado no esta documentada.
- Sin descargas ni valoraciones en el momento de la consulta: no hay evidencia de uso en comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artao/tpn-koth-v4-c-1203-v1-w1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Checkpoint de origen: https://huggingface.co/artao/c43-d8be-b
- Plataforma de evaluacion TPN: https://bench.trueperformancenetwork.com
- Otros modelos TPN Workbench: https://huggingface.co/models?other=tpn-workbench
