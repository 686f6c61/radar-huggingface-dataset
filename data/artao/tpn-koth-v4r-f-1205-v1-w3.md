# artao/tpn-koth-v4r-f-1205-v1-w3

## Resumen

tpn-koth-v4r-f-1205-v1-w3 es una cuantizacion GGUF del modelo SmolLM2-135M-Instruct de Hugging Face, generada y evaluada por True Performance Network (TPN), un sistema de benchmarks y competiciones de modelos. El autor del repositorio es el usuario artao y el modelo se presenta como ganador de la competicion "King of the TPN" con identificador koth-v4r-f-1205 (version 1). Se trata, por tanto, de una variante derivada de un modelo base ya existente y no de un entrenamiento original.

El modelo base, SmolLM2-135M-Instruct, es un transformer decoder-only de 134,5 millones de parametros disenado para generacion de texto con instrucciones, pensado para ejecutarse en entornos con recursos muy limitados. La variante publicada aqui mantiene ese tamano (134.515.008 parametros) y se distribuye en formato GGUF con un peso de repositorio de aproximadamente 0,1 GB, lo que la hace apta para inferencia en CPU y dispositivos de gama baja.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo con capacidades ampliadas, sino de una cuantizacion optimizada y validada por un framework de evaluacion externo. Su interes principal reside en las metricas de fidelidad publicadas (KL medio de 0,061 frente al modelo original, reteniendo el 94,1 % de las predicciones) y en su participacion en una competicion de eficiencia. No obstante, la informacion disponible sobre licencia, idiomas y capacidades concretas es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (nivel de cuantizacion concreto no disponible) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (model.gguf) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros desarrollado por Hugging Face. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esos datos pertenecen a la model card original de SmolLM2 y no se reproducen aqui.

Lo especifico de esta publicacion es el proceso de cuantizacion y validacion realizado por True Performance Network. El modelo se genero a partir de artao/c43-d8be-b en el commit 99f8aadb73388a14df0d819b14c7a503cc2ef97e, produciendo un unico archivo model.gguf. La model card indica el uso de imatrix (matriz de importancia para cuantizacion) y reporta una memoria GPU medida de 540.672 KB durante la evaluacion. La validacion de fidelidad compara las predicciones token a token frente al modelo base original en el commit 12fd25f, con un KL medio de 0,061 nats, una retencion del 94,1 % y un incremento de perplejidad del 4,9 %. Ademas, se reporta un KL de 0,3022 nats en P99 sobre el corpus privado de la competicion (puntuacion KL 0,7392).

## Capacidades

- Generacion de texto conversacional, heredada del modelo base SmolLM2-135M-Instruct.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano del modelo (135M parametros).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo thinking: no disponible.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere integracion con infraestructura de inferencia estandar, aunque no se detalla el alcance.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: al ocupar unos 0,1 GB y requerir unos 540 MB de memoria GPU, permite levantar un chatbot de pruebas en portatiles o instancias pequenas sin infraestructura dedicada.
- Inferencia en CPU y dispositivos de borde: el formato GGUF y el reducido tamano lo hacen apto para ejecutarse en Raspberry Pi, mini-PCs o moviles mediante llama.cpp, Ollama o motores compatibles.
- Generacion de texto de bajo coste en pipelines por lotes: tareas como resumen de textos cortos, clasificacion o reescritura donde el coste por token es critico y no se requiere alta calidad.
- Educacion e investigacion sobre cuantizacion: sirve como caso de estudio para analizar el impacto de la cuantizacion GGUF en la fidelidad de las predicciones, gracias a las metricas KL publicadas.
- Evaluacion comparativa de frameworks: util como sujeto de pruebas en benchmarks de eficiencia (memoria, latencia) frente a otras cuantizaciones del mismo modelo base.
- Filtrado y preprocesado en sistemas mayores: puede actuar como modelo auxiliar para tareas de normalizacion, etiquetado ligero o generacion de borradores antes de pasar a un modelo mayor.

## Benchmarks y rendimiento

| Benchmark | Puntuacion | ± stderr | Ajuste | Fecha |
|---|---:|---|---|---|
| Fluid Knowledge | 1,9 | – | 0-shot | 2026-12-02 |

Ademas, se reportan las siguientes metricas de fidelidad frente al modelo base:

| Comprobacion | Comparado con | KL medio | Retencion | Perplejidad | Fecha |
|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ 12fd25f | 0,061 | 94,1 % | +4,9 % | 2026-10-23 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para esta variante.

## Requisitos de hardware

- VRAM estimada: aproximadamente 540 MB segun la medicion de GPU reportada por el autor (540.672 KB). En la practica, un modelo de 135M en GGUF puede ejecutarse con menos de 1 GB de memoria en funcion de la cuantizacion y la longitud de contexto.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, motores compatibles con GGUF y, dado el tag endpoints_compatible, potencialmente plataformas de inferencia gestionada. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| tpn-koth-v4r-f-1205-v1-w3 | 134,5M | no disponible | GGUF | no disponible | Cuantizacion validada por TPN |
| SmolLM2-135M-Instruct (base) | 135M | no disponible | safetensors | no disponible | Modelo original de Hugging Face |
| Qwen2.5-0.5B-Instruct | 494M | 32K | safetensors, GGUF | Apache 2.0 | Alternativa de mayor tamano y contexto conocido |
| Llama 3.2 1B Instruct | 1,2B | 128K | safetensors, GGUF | Llama 3.2 Community License | Mayor capacidad, mas recursos |

La comparativa se limita a caracteristicas generales, ya que no se dispone de resultados de benchmarks comunes entre estos modelos en la informacion proporcionada. El modelo aqui descrito es el de menor tamano del grupo y el unico con metricas de fidelidad publicadas frente a su base.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; debe consultarse la licencia del modelo base SmolLM2-135M-Instruct antes de cualquier despliegue en produccion.
- Idiomas soportados no documentados: no hay garantia de calidad multilingue mas alla de lo que ofrezca el modelo base.
- Capacidad limitada por el tamano: con 135M parametros, es propenso a errores de razonamiento, alucinaciones y baja coherencia en tareas complejas o contextos largos.
- Longitud de contexto no disponible: no se puede planificar su uso en escenarios que requieran ventanas amplias sin verificar la configuracion del GGUF.
- Fidelidad no perfecta: retiene el 94,1 % de las predicciones del original, con un incremento de perplejidad del 4,9 %; puede haber degradacion en tareas sensibles.
- Modelo derivado sin entrenamiento propio: no incorpora mejoras de capacidades respecto al base, solo optimizacion de formato y cuantizacion.
- Sin adopcion verificable: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Origen en una competicion: las metricas publicadas (Fluid Knowledge 1,9) deben interpretarse en el contexto del benchmark de TPN y no como comparables directas con benchmarks academicos estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/artao/tpn-koth-v4r-f-1205-v1-w3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Modelo fuente de la cuantizacion: https://huggingface.co/artao/c43-d8be-b
- TPN Workbench (evaluacion): https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
