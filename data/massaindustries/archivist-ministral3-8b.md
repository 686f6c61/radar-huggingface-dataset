# massaindustries/archivist-ministral3-8b

## Resumen
Archivist es un adaptador LoRA de tipo PEFT, no un modelo independiente, entrenado sobre la base mistralai/Ministral-3-8B-Instruct-2512-BF16. Lo desarrolla el usuario massaindustries en el contexto de la competicion Halo (categoria ft-mistral) y esta orientado a una tarea muy concreta: limpieza de datos con abstencion calibrada. En lugar de maximizar la cobertura de respuestas, el adaptador aprende a devolver un valor canonico con una confianza calibrada o un `null` cuando no puede garantizar el acierto, de modo que un humano revise solo los campos marcados.

La relevancia del modelo reside en su comportamiento frente al error silencioso. Segun la model card, con un presupuesto de error silencioso del 1 %, Archivist resuelve automaticamente el 99,7 % de los campos de texto, mientras que el mejor modelo general probado (128B) resuelve el 8,0 % con el mismo criterio. El adaptador ocupa 178 MB y se aplica sobre unos 17 GB de pesos BF16, por lo que cabe en una GPU de 24 GB.

El adaptador solo modifica la torre de lenguaje; la torre de vision Pixtral permanece congelada. Su ambito es la extraccion y normalizacion de campos en pipelines de limpieza de datos, no la conversacion general ni el razonamiento abierto. La model card insiste en que las cifras de cobertura se refieren a la distribucion de corrupcion del entrenamiento y no a precision OCR general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Ministral-3-8B (torre de lenguaje + torre de vision Pixtral) |
| Parametros totales | 8,4B en la torre de lenguaje + 0,4B en la torre de vision (modelo base); adaptador LoRA de 178 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo documenta BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter_model.safetensors), configuracion PEFT en adapter_config.json |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 |
| Rango LoRA | r=32, alpha=64, dropout 0,05, tarea CAUSAL_LM |
| Modulos objetivo | proyecciones de atencion y MLP de la torre de lenguaje (`language_model.layers.*.{self_attn,mlp}`); torre de vision congelada |
| Tamano del repositorio | 0,4 GB |
| Descargas | 217 |
| Fecha de creacion | 2026-12-08 |

## Arquitectura y entrenamiento
El adaptador se aplica mediante PEFT sobre Ministral-3-8B-Instruct-2512-BF16, un modelo multimodal que combina una torre de lenguaje de 8,4B parametros con una torre de vision Pixtral de 0,4B. El LoRA tiene rango 32, alpha 64 y dropout 0,05, y actua sobre las proyecciones de atencion y MLP de las capas del lenguaje; la torre de vision queda congelada y procesa las imagenes exactamente igual que en el modelo base. El repositorio incluye tokenizer, plantilla de chat y el procesador de imagenes de Pixtral.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica declarada es la abstencion calibrada: el modelo devuelve un valor canonico con una confianza calibrada o `null`, de forma que la cobertura se pueda ajustar a un presupuesto de error silencioso. El entrenamiento esta orientado a la distribucion de corrupcion de un pipeline de limpieza de datos, no a conocimiento general. La evaluacion oficial de cinco fuentes reporta 0,703117 frente a 0,000164 del modelo base, y 0,728478 en un conjunto retenido disjunto (cota inferior conservadora de 0,683598), sin fuga entre evaluacion y entrenamiento.

## Capacidades
- Extraccion y normalizacion de campos de texto con contrato JSON: devuelve un valor canonico o `null` por campo.
- Confianza calibrada por campo, pensada para fijar un presupuesto de error silencioso (por ejemplo, 1 %).
- Abstencion explicita: el modelo rechaza los campos que no puede resolver con la confianza requerida.
- Procesamiento de imagenes a traves de la torre Pixtral del modelo base (documentos escaneados, recibos), aunque el adaptador no modifica esa torre.
- Razonamiento de varios pasos dentro del presupuesto de tokens de la tarea de extraccion.
- Conocimiento general preservado: MMLU-200 + ARC-200 zero-shot en 0,785 frente a 0,780 del base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible; la model card no menciona etiquetas think.

## Casos de uso
- Limpieza de datos en pipelines ERP: el modelo recibe lineas de log, filas CSV o texto de factura y devuelve valores canonicos con confianza calibrada; los campos marcados como `null` se derivan a revision humana, lo que evita que un valor erroneo llegue al ERP sin revisar.
- Extraccion de campos en facturas y recibos escaneados: con la torre Pixtral del base procesa la imagen y el adaptador normaliza los campos de texto; en el conjunto SROIE obtiene un F1 de campo de 0,806945 frente a 0,518 del base.
- Enriquecimiento de datos con presupuesto de error controlado: en despliegues donde el coste de un falso acierto es alto, se fija un umbral de confianza y solo se aceptan automaticamente los campos que superan ese umbral, revisando el resto.
- Normalizacion de catalogos y maestros de datos: el adaptador puede mapear variantes de nombres, direcciones o codigos a una forma canonica y abstenerse cuando la variante es ambigua.
- Procesamiento por lotes en infraestructura propia: al ser un LoRA de 178 MB sobre un base BF16 que cabe en 24 GB de VRAM, se puede servir en una GPU de gama alta de un solo nodo con vLLM y modo LoRA.
- Auditoria de calidad de datos: la confianza calibrada permite priorizar la revision humana por riesgo, en lugar de revisar una muestra aleatoria.
- Despliegue con vLLM como servidor compatible con OpenAI: se sirve el base con `--enable-lora` y `--max-lora-rank 32` y se invoca el adaptador por su nombre en el campo `model`.

## Benchmarks y rendimiento
Resultados de la model card. Las filas zero-shot usan una sola semilla, temperatura 0,7 y un presupuesto de 8192 tokens en lugar de 384.

| Modelo (zero-shot, mismos 540 elementos de texto) | Cobertura @ 1 % | Error silencioso |
|---|---|---|
| Archivist (8B, entrenado) | 0,996904 | 0,003865 |
| Ministral-3-8B base | 0,002064 | 0,098315 |
| Mistral Medium 3.5 | 0,080495 | 0,072374 |
| GLM 5.3 | 0,023220 | 0,032437 |
| Mistral Large 4 | 0,001548 | 0,039263 |
| Qwen 3.5 122B | 0,004644 | 0,056809 |

| Evaluacion | Archivist | Base 8B |
|---|---|---|
| Eval oficial de cinco fuentes | 0,703117 | 0,000164 |
| Conjunto retenido disjunto | 0,728478 (cota inferior 0,683598) | no disponible |
| SROIE test, 361 recibos limpios, F1 de campo | 0,806945 | 0,518000 |
| MMLU-200 + ARC-200, zero-shot | 0,785 | 0,780 |

La cobertura se mantiene en 0,997 con un presupuesto del 0,5 % y cae a 0,36 con un presupuesto del 0,1 %, punto en el que la confianza deja de separar aciertos de errores. Con un presupuesto del 5 %, GLM 5.3, Qwen 3.5 y Mistral Large 4 alcanzan entre 0,93 y 0,99 de cobertura.

## Requisitos de hardware
- VRAM: 24 GB contienen el modelo base en BF16 (unos 17 GB) mas el adaptador de 178 MB.
- GPU recomendadas: A100 80GB (usada en las comprobaciones externas de la model card) y, por capacidad, H100; una RTX 4090 de 24 GB es suficiente para BF16 segun la cifra declarada.
- Cabe en GPU de consumo con 24 GB o mas; por debajo de esa cifra no hay datos de cuantizacion en la informacion disponible.
- Despliegue con vLLM: `vllm serve mistralai/Ministral-3-8B-Instruct-2512-BF16 --enable-lora --lora-modules archivist=massaindustries/archivist-ministral3-8b --max-lora-rank 32`. El valor de `--max-lora-rank` debe ser al menos 32, ya que vLLM usa 16 por defecto y rechaza el adaptador.
- Despliegue con Transformers + PEFT: `AutoModelForImageTextToText` y `PeftModel`, que es lo que usa el arnes de evaluacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Cobertura @ 1 % | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Archivist | 8,4B + 0,4B (base) + LoRA | Adaptador PEFT especializado | 0,996904 | no disponible | Hugging Face, 217 descargas |
| Ministral-3-8B-Instruct | 8,4B + 0,4B | Modelo base multimodal | 0,002064 | no disponible | Hugging Face (mistralai) |
| Mistral Medium 3.5 | no disponible | Modelo general | 0,080495 | no disponible | API zero-shot |
| GLM 5.3 | no disponible | Modelo general | 0,023220 | no disponible | API zero-shot |
| Qwen 3.5 122B | 122B (aproximado por el nombre) | Modelo general | 0,004644 | no disponible | API zero-shot |

La comparacion no es homogenea: Archivist es un adaptador entrenado especificamente para la tarea de abstencion calibrada, mientras que los modelos generales se evaluaron zero-shot con un presupuesto de 8192 tokens. La model card senala que, con un presupuesto del 5 %, los modelos generales alcanzan una cobertura de 0,93 a 0,99, por lo que la ventaja de Archivist se concentra en presupuestos de error muy bajos.

## Limitaciones y advertencias
- El 99,7 % de cobertura corresponde a la distribucion de corrupcion del entrenamiento, no a precision OCR general.
- Fuera de su distribucion la calibracion se degrada: en escaneos limpios de SROIE, el 10 % de los valores aceptados son erroneos.
- Con un presupuesto del 0,1 % la cobertura cae a 0,36 porque la confianza deja de separar aciertos de errores.
- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el base de unos 17 GB y adjuntarlo.
- Solo modifica la torre de lenguaje; las capacidades de vision son las del modelo base y no se han ajustado.
- La model card no documenta sesgos conocidos, idiomas soportados ni licencia, por lo que el uso comercial no se puede verificar con la informacion disponible.
- Riesgo de alucinacion en campos fuera de la distribucion de entrenamiento; el mecanismo de abstencion mitiga el error silencioso pero no lo elimina.
- No hay datos publicados de latencia ni de throughput.
- La evaluacion zero-shot de los modelos comparados usa una sola semilla y un presupuesto de tokens distinto, lo que limita la comparacion directa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/massaindustries/archivist-ministral3-8b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio de la competicion Halo y fork de envio con predicciones y codigo de puntuacion: no disponible como URL en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
