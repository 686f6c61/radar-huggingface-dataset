# capyctl/Qwen4-35B-A3B-NVFP4

## Resumen

`capyctl/Qwen4-35B-A3B-NVFP4` es un reempaquetado de compatibilidad del modelo `RadixArk/Qwen4-35B-A3B-NVFP4`, un modelo de la familia Qwen4 en formato MoE (Mixture of Experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura del identificador. No es un modelo entrenado desde cero por el autor: los pesos son una copia byte a byte de los 11 shards en safetensors del repositorio original, sin modificaciones.

El valor anadido de este repositorio es exclusivamente de integracion: renombra los campos `model_type` y `architectures` en `config.json` (`qwen4_moe` pasa a `qwen4_exp`) para que coincidan con el registro nativo de `vLLM 0.35.0` y `SGLang 1.0.0`, y promueve los ficheros de tokenizer del directorio `tokenizer-compat/` a la raiz, eliminando los ficheros `.py` personalizados para que la carga se realice con `trust_remote_code=False`. El resultado es un checkpoint que se puede desplegar en versiones estandar de esos dos motores de inferencia sin ejecutar codigo remoto.

Es relevante ahora porque los modelos MoE de esta escala (35B totales, ~3B activos) ofrecen un equilibrio entre calidad y coste de inferencia que los hace atractivos para despliegues en produccion, y este repackaging elimina la friccion habitual de compatibilidad con motores de inferencia estandar. La licencia es Apache 2.0, permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (campos `text_config` y `vision_config` en `config.json`); `model_type` renombrado a `qwen4_exp` |
| Parametros totales | 35B (segun el identificador del modelo; el recuento no ha sido verificado) |
| Parametros activos | ~3B (segun el identificador "A3B"; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato de 4 bits de NVIDIA, segun el identificador); tag de Hugging Face: "8-bit"; tag: "modelopt" |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (11 shards + `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal: el `config.json` del modelo original contiene tanto `text_config` como `vision_config`, lo que indica componentes de texto y de vision. El identificador "35B-A3B" sugiere 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, un patron tipico de MoE disperso. Sin embargo, la model card no detalla el numero de expertos, la estrategia de enrutamiento ni la dimension de las capas, por lo que estos datos deben considerarse no disponibles.

No hay informacion sobre el entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otros ajustes. Tampoco se documentan innovaciones tecnicas especificas del modelo base. Lo unico documentado en la model card es el proceso de reempaquetado: copia byte a byte de los pesos, renombrado de campos de configuracion y promocion de los ficheros de tokenizer para evitar `trust_remote_code`. El tag "modelopt" sugiere que la cuantizacion NVFP4 se genero con las herramientas de optimizacion de NVIDIA, aunque no se detalla el procedimiento.

## Capacidades

- Generacion de texto y razonamiento, inferido de la arquitectura MoE de la familia Qwen4 (no documentado explicitamente en la model card).
- Capacidades multimodales: la presencia de `vision_config` en `config.json` indica soporte de entrada de imagenes, aunque no se detallan las tareas concretas.
- Compatibilidad con `vLLM 0.35.0` y `SGLang 1.0.0` en versiones estandar, con `trust_remote_code=False`.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no estan listados en el repositorio).
- Modo de razonamiento explicito ("thinking"): no disponible.

## Casos de uso

- Despliegue en produccion con vLLM 0.35.0: el modelo se puede servir directamente con la version estandar de vLLM sin parches ni codigo remoto, lo que simplifica los pipelines de despliegue y reduce la superficie de riesgo de seguridad al no requerir `trust_remote_code`.
- Despliegue con SGLang 1.0.0: igual que el caso anterior, el renombrado de `model_type` y `architectures` permite cargar el checkpoint en SGLang estandar, util para equipos que ya tienen infraestructura basada en este motor.
- Inferencia con cuantizacion NVFP4 en GPU NVIDIA: el formato NVFP4 reduce el peso en memoria respecto a FP16/BF16, lo que permite servir un modelo de 35B totales en GPUs con menos VRAM que la requerida en precision completa; adecuado para equipos con GPUs Blackwell o Ampere/Hopper con soporte de formatos de 4 bits.
- Evaluacion comparativa de modelos MoE: al ser un checkpoint con pesos identicos al upstream, sirve como referencia para medir el impacto de la cuantizacion NVFP4 frente al modelo original en tareas de generacion de texto.
- Integracion en pipelines de inferencia con requisitos de auditoria: al no incluir ficheros `.py` personalizados, el repositorio es mas facil de auditar en entornos con politicas estrictas de ejecucion de codigo de terceros.
- Prototipado de aplicaciones multimodales: la presencia de `vision_config` sugiere capacidad de procesamiento de imagenes, util para prototipos de analisis de documentos o imagenes, aunque las tareas concretas no estan documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. El repositorio ocupa 46,9 GB en disco (11 shards en safetensors), lo que da una cota inferior aproximada para cargar los pesos completos en memoria; el formato NVFP4 deberia reducir el peso en VRAM respecto a FP16, pero no se documenta el consumo real.
- GPU recomendadas: no disponible. El formato NVFP4 es un formato de 4 bits de NVIDIA, por lo que se espera soporte en GPUs NVIDIA recientes (Blackwell y, con limitaciones, generaciones anteriores), pero no se especifica en la model card.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: `vLLM 0.35.0` y `SGLang 1.0.0` en versiones estandar, con `trust_remote_code=False`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| capyctl/Qwen4-35B-A3B-NVFP4 | 35B totales, ~3B activos (no verificado) | no disponible | apache-2.0 | Hugging Face, 46 descargas |
| RadixArk/Qwen4-35B-A3B-NVFP4 (upstream) | 35B totales, ~3B activos (no verificado) | no disponible | apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada; la unica comparacion posible es con el repositorio upstream, del que este es una copia con cambios de configuracion y tokenizer.

## Limitaciones y advertencias

- El recuento de parametros del identificador ("35B-A3B") no ha sido verificado; no se debe inferir el tamano de los pesos ni la VRAM a partir de el.
- Los pesos son byte a byte identicos al upstream; cualquier limitacion del modelo base (sesgos, alucinaciones, calidad) se hereda sin cambios.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `RadixArk/Qwen4-35B-A3B-NVFP4` y de la familia Qwen4 original.
- El tag de Hugging Face indica "8-bit" mientras que el identificador indica NVFP4 (4 bits); esta discrepancia no esta aclarada en la model card y debe verificarse antes de planificar el despliegue.
- El repositorio tiene 46 descargas y 0 likes, y fue creado en diciembre de 2026; es un reempaquetado reciente sin validacion comunitaria documentada.
- El renombrado de `model_type` a `qwen4_exp` esta pensado para `vLLM 0.35.0` y `SGLang 1.0.0`; otras versiones o motores pueden no reconocer el checkpoint.
- No se documenta el pipeline de inferencia ni el chat template mas alla de la presencia de `chat_template.jinja`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/capyctl/Qwen4-35B-A3B-NVFP4
- Modelo base (upstream): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Revision fijada del upstream: `b5e5f103d0413640b83981af5b9cb932fd0e6d53`
