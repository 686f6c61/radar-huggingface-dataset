# chickenpwny/granite-3b-code-lora

## Resumen

`chickenpwny/granite-3b-code-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `ibm-granite/granite-3b-code-instruct` de IBM. Lo publica el usuario chickenpwny en Hugging Face bajo licencia Apache 2.0. No se trata de un modelo completo, sino de un conjunto de pesos delta que debe cargarse junto al modelo base mediante la librería PEFT. El repositorio ocupa aproximadamente 0,1 GB, lo que corresponde al tamano tipico de un adaptador LoRA y no al de un modelo de 3.000 millones de parametros.

La model card es extremadamente escasa: indica que se trata del checkpoint-272 de un directorio `trainer_outputs/`, que se entreno con un script llamado `lora_finetune.py` y que el dataset utilizado no esta confirmado. No se registra ninguna evaluacion, no se especifica la composicion de los datos de entrenamiento ni el proposito concreto del ajuste fino. El estado del repositorio se declara como privado en la propia model card, aunque el repositorio es publicamente accesible, y se aclara que el modelo base no esta incluido.

Por tanto, la relevancia practica de esta ficha es limitada: se trata de un adaptador de investigacion sin documentacion tecnica sustancial, sin benchmarks y con un dataset de entrenamiento desconocido. Resulta util unicamente como ejemplo de flujo de trabajo PEFT sobre la familia Granite Code de IBM, o para quien quiera inspeccionar los pesos del adaptador. Cualquier uso en produccion requeriria una evaluacion independiente previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer decoder-only (modelo base Granite 3B Code) |
| Parametros totales | no disponible (el adaptador ocupa ~0,1 GB; el modelo base tiene 3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en el adaptador; el modelo base `granite-3b-code-instruct-2k` sugiere 2.048 tokens (no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. La tecnica LoRA congela los pesos del modelo base e inserta matrices de baja dimensionalidad en determinadas capas, de modo que solo se entrenan esos parametros adicionales. El repositorio contiene unicamente esos pesos delta, que deben combinarse con `ibm-granite/granite-3b-code-instruct` en tiempo de carga mediante PEFT.

Segun la model card, el adaptador corresponde al checkpoint-272 de un directorio `trainer_outputs/` y se entreno con un script `lora_finetune.py`. No se especifica el numero de tokens de entrenamiento, la composicion del dataset (la propia card indica "dataset not confirmed"), ni si hubo RLHF, DPO o cualquier otra etapa de alineamiento. Tampoco se documentan el rango del adaptador, el alpha, el dropout ni las capas objetivo. No hay informacion sobre innovaciones tecnicas adicionales.

## Capacidades

- Las capacidades heredadas dependen integramente del modelo base `ibm-granite/granite-3b-code-instruct`: generacion de codigo, instrucciones y razonamiento basico.
- No se documenta ninguna capacidad especifica anadida por el adaptador.
- Soporte de tool calling / function calling: no disponible (depende del modelo base; no confirmado para este adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Inspeccion y estudio de adaptadores LoRA: el repositorio sirve para examinar la estructura de pesos de un adaptador PEFT entrenado sobre Granite Code, util en docencia o investigacion sobre fine-tuning eficiente.
- Reproduccion de pipelines PEFT: permite practicar la carga de un adaptador con `PeftModel.from_pretrained` junto al modelo base y verificar el flujo completo de inferencia.
- Punto de partida para fine-tuning adicional: un desarrollador podria continuar el entrenamiento del adaptador sobre su propio dataset, dado que la licencia Apache 2.0 lo permite, aunque deberia validar antes la calidad del checkpoint recibido.
- Experimentacion con modelos de codigo de 3B en entornos con recursos limitados: combinado con el modelo base cuantizado, cabe en GPUs de consumo, lo que facilita pruebas de generacion de codigo en local.
- Comparacion de checkpoints intermedios: al ser el checkpoint-272, puede usarse para estudiar la evolucion del entrenamiento frente a otros checkpoints del mismo `trainer_outputs/` si estuvieran disponibles.
- Pruebas de integracion con vLLM o TGI mediante fusion del adaptador: permite evaluar el rendimiento del modelo fusionado en un servidor de inferencia, siempre tras una evaluacion de calidad propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Evaluation: not recorded".

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base. Para Granite 3B en FP16 se estiman en torno a 6-7 GB; en cuantizacion de 4 bits, aproximadamente 2-3 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: el modelo base de 3B cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090; para despliegue en servidor, A100 o H100 son sobredimensionadas pero validas.
- Cabe en GPU de consumo: si, siempre que se utilice el modelo base cuantizado o en FP16 con al menos 8 GB de VRAM.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; fusion del adaptador (`merge_and_unload`) para usar con vLLM, TGI o llama.cpp (previa conversion a GGUF); Ollama solo si se genera previamente el modelo fusionado y convertido.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| chickenpwny/granite-3b-code-lora (este) | adaptador sobre 3B | no disponible | Apache 2.0 | Hugging Face (4 descargas) | Sin evaluacion ni dataset documentado |
| ibm-granite/granite-3b-code-instruct | 3B | 2k (segun variante) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial de IBM, con model card completa |
| Qwen2.5-Coder-3B-Instruct | 3B | 32k (segun variante) | Apache 2.0 | Hugging Face | Alternativa de codigo de tamano similar, con benchmarks publicados |
| DeepSeek-Coder-1.3B-Instruct | 1,3B | 16k (segun variante) | DeepSeek License | Hugging Face | Alternativa mas pequena, con benchmarks publicados |

La comparacion directa con el adaptador es limitada porque este no aporta benchmarks propios; en la practica, la comparacion relevante es entre el modelo base y sus alternativas.

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay benchmarks, ni evaluacion cualitativa, ni registro de metricas de entrenamiento.
- Dataset de entrenamiento desconocido ("dataset not confirmed"): imposible determinar que sesgos, dominios o datos contaminados puede haber incorporado el adaptador.
- La model card declara el estado como "private" pese a ser accesible publicamente; conviene tratar el artefacto con cautela.
- Riesgo de alucinacion: heredado del modelo base y potencialmente agravado por un ajuste fino no documentado.
- Limitaciones de contexto e idioma: no documentadas; el modelo base de 3B tiene una ventana reducida (2k en la variante referenciada) y capacidades multilingues limitadas.
- Licencia Apache 2.0 permite uso comercial, pero la falta de documentacion y evaluacion hace desaconsejable su uso en produccion sin validacion propia.
- Solo es un adaptador: requiere descargar el modelo base por separado y cargarlo con PEFT; no funciona de forma autonoma.
- Numero de descargas muy bajo (4) y cero likes: no hay evidencia de uso comunitario ni de validacion por terceros.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/chickenpwny/granite-3b-code-lora
- Modelo base: https://huggingface.co/ibm-granite/granite-3b-code-instruct
- Libreria PEFT: https://github.com/huggingface/peft
- Documentacion de Transformers sobre PEFT: https://huggingface.co/docs/transformers/peft
