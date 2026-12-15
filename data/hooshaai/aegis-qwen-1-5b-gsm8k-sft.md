# Hooshaai/aegis-qwen-1.5b-gsm8k-sft

## Resumen

Hooshaai/aegis-qwen-1.5b-gsm8k-sft es un adaptador LoRA de tipo PEFT entrenado mediante QLoRA/SFT sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Lo desarrolla el usuario Hooshaai con el objetivo de mejorar el razonamiento matematico estructurado en varios pasos, y se evalua junto al conjunto de datos Hooshaai/aegis-gsm8k-bench dentro del espacio Hooshaai/RL_AEGIS. El adaptador se publica bajo licencia MIT y esta orientado a generacion de texto conversacional en ingles.

El modelo hereda la arquitectura y la ventana de contexto del modelo base Qwen2.5-1.5B-Instruct, es decir, un transformer denso de aproximadamente 1.500 millones de parametros. El adaptador LoRA emplea lora_alpha 16 y lora_dropout 0.05, y se distribuye en formato safetensors compatible con la libreria peft. El repositorio ocupa aproximadamente 0,0 GB, lo que confirma que solo contiene los pesos del adaptador y no una copia completa del modelo base.

La relevancia de esta ficha radica en que el propio autor declara el estado del modelo como experimental y sin evaluacion formal publicada. Es un ejemplo de adaptador de alineacion de bajo coste para tareas de razonamiento matematico, pero no debe tratarse como un modelo listo para produccion sin una validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-1.5B-Instruct); adaptador LoRA sobre el modelo base |
| Parametros totales | Aproximadamente 1.500 millones en el modelo base; numero exacto de parametros del adaptador no disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el ejemplo de uso emplea bfloat16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer denso de la familia Qwen2.5. El entrenamiento se realizo mediante QLoRA/PEFT con ajuste supervisado (SFT) sobre el conjunto de datos Hooshaai/aegis-gsm8k-bench, orientado a razonamiento matematico estructurado en varios pasos. La configuracion del adaptador incluye lora_alpha 16, lora_dropout 0.05 e inference_mode activado, segun adapter_config.json.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card menciona el espacio Hooshaai/RL_AEGIS como espacio de arquitectura y evaluacion, pero no detalla el procedimiento de alineacion. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento matematico estructurado en varios pasos, objetivo principal del ajuste SFT sobre GSM8K.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno, segun la etiqueta conversational del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este adaptador.
- Soporte de agentes y razonamiento multi-paso general: no documentado especificamente para este adaptador.
- Capacidades multilingues: la model card declara unicamente ingles.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Prototipado de razonamiento matematico: el adaptador puede emplearse para experimentar con la resolucion de problemas aritmeticos de varios pasos sobre GSM8K, ya que el ajuste SFT se ha orientado especificamente a ese tipo de tareas.
- Investigacion en alineacion de bajo coste: sirve como referencia para estudiar el efecto de un adaptador LoRA sobre un modelo base pequeno en tareas de razonamiento, dado que el autor publica el dataset y el espacio de evaluacion asociados.
- Comparacion de tecnicas de SFT: al ser un adaptador PEFT con configuracion documentada (lora_alpha 16, lora_dropout 0.05), puede usarse como linea base en experimentos que comparen distintas configuraciones de LoRA.
- Educacion y tutoria matematica asistida: en un entorno controlado y con validacion humana, el modelo puede generar explicaciones paso a paso de problemas aritmeticos en ingles.
- Integracion en pipelines de investigacion con Transformers y PEFT: el ejemplo de uso de la model card permite cargar el adaptador sobre el modelo base en bfloat16 con device_map automatico, lo que facilita su incorporacion en cuadernos y scripts de evaluacion.
- Evaluacion de robustez y alucinacion: al tratarse de un modelo experimental sin benchmark publicado, puede utilizarse para disenar pruebas de estres que midan la fiabilidad del razonamiento matematico antes de considerar usos mas serios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el estado del benchmark es "Experimental / Unbenchmarked" y que la puntuacion formal de evaluacion sobre un conjunto de validacion reproducible esta pendiente de publicacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Al tratarse de un adaptador sobre un modelo base de aproximadamente 1.500 millones de parametros, la inferencia en bfloat16 requiere cargar el modelo base completo; el adaptador anade una huella minima.
- GPU recomendadas: no disponibles en la informacion proporcionada. El ejemplo de la model card usa torch_dtype bfloat16 y device_map automatico, lo que permite ejecucion en GPU con memoria suficiente para el modelo base.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada; depende de la cuantizacion aplicada al modelo base, que no se documenta.
- Opciones de despliegue: la model card documenta el uso con Transformers y PEFT (PeftModel.from_pretrained). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de evaluacion |
|---|---|---|---|---|
| Hooshaai/aegis-qwen-1.5b-gsm8k-sft | Aproximadamente 1.500 millones (base) + adaptador LoRA | No disponible | MIT | Experimental / sin benchmark publicado |
| Qwen/Qwen2.5-1.5B-Instruct | Aproximadamente 1.500 millones | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Modelo base publicado por Qwen |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con otros adaptadores o modelos de razonamiento matematico de tamano similar.

## Limitaciones y advertencias

- Estado experimental: la propia model card califica el adaptador como "Experimental / Unbenchmarked", sin puntuacion formal de evaluacion publicada.
- Riesgo de alucinacion: al ser un ajuste SFT sobre un modelo de 1.500 millones de parametros, el riesgo de respuestas incorrectas en razonamiento matematico complejo es relevante y no ha sido cuantificado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: la model card declara unicamente ingles, por lo que el rendimiento en castellano no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no se documenta para el adaptador; depende del modelo base.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia que debe verificarse por separado.
- Caveat de produccion: no se recomienda su despliegue en produccion sin una evaluacion independiente y reproducible sobre conjuntos de validacion propios.
- Dependencia del modelo base: el adaptador no es autonomo; requiere cargar Qwen/Qwen2.5-1.5B-Instruct junto con los pesos LoRA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/aegis-qwen-1.5b-gsm8k-sft
- Dataset asociado: https://huggingface.co/datasets/Hooshaai/aegis-gsm8k-bench
- Espacio de arquitectura y evaluacion: https://huggingface.co/spaces/Hooshaai/RL_AEGIS
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Politica de uso de IA citada en la model card: https://tahamajlesi.me/ai-policy/
