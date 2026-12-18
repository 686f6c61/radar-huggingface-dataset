# focustiki/eigentiki

## Resumen

eigentiki es un adaptador LoRA de tipo SFT entrenado sobre el modelo base google/gemma-2-9b-it, publicado por el usuario focustiki en Hugging Face. Su objetivo es especializar un modelo de 9.000 millones de parametros en tareas de agente de codigo y uso de herramientas (tool calling), partiendo de un conjunto de 6.238 ejemplos limpios de sesiones de agente de programacion (focustiki/sft-coding-agent-traces).

El adaptador se entreno con QLoRA de 4 bits usando Unsloth y enmascaramiento de perdida solo en los turnos de completado, lo que concentra el aprendizaje en las respuestas del asistente y en las llamadas a herramientas. El resultado seleccionado (run_2) alcanza una eval_loss de 0,4379 con rango LoRA 32 y longitud de secuencia 8192, manteniendo el rendimiento del modelo base en HumanEval (65,24% pass@1) y una tasa del 100% de JSON valido en las tareas de tool calling evaluadas.

Es relevante porque demuestra un flujo reproducible de ajuste fino ligero para convertir un modelo instruct generalista en un agente de codigo con formato de llamada a herramientas, con licencia Apache 2.0 y pesos en safetensors. El repositorio ocupa 1,8 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) con adaptador LoRA sobre google/gemma-2-9b-it |
| Parametros totales | 9.000 millones (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (longitud de secuencia usada en entrenamiento); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | 4 bits (QLoRA/bnb-4bit) durante entrenamiento e inferencia segun el ejemplo de uso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 montado sobre google/gemma-2-9b-it, un transformer decoder-only de 9.000 millones de parametros. El entrenamiento se realizo con QLoRA de 4 bits mediante Unsloth, con enmascaramiento de perdida solo en los turnos de completado (valor -100 en tokens de sistema, usuario y salida de herramienta), de modo que el gradiente se aplica unicamente a las respuestas del asistente y a las llamadas a herramientas.

Se probaron tres configuraciones y se selecciono la de menor eval_loss en el conjunto de validacion. La ganadora (run_2) usa learning rate 0,0001, rango LoRA 32 y longitud de secuencia 8192, con eval_loss 0,4379 y train_loss 0,4849. Las otras dos configuraciones fueron run_1 (lr 0,0002, r 16, seq 4096; eval_loss 0,5167) y run_3 (lr 0,00005, r 64, seq 8192; eval_loss 0,4417). El dataset de entrenamiento contiene 6.238 ejemplos de sesiones de agente de codigo.

## Capacidades

- Generacion de codigo en Python, evaluada sobre las 164 pruebas oficiales de HumanEval con decodificacion greedy.
- Uso de herramientas (tool calling) con etiquetas de llamada a herramienta y salida en JSON; el autor reporta 100% de tasa de etiqueta y 100% de JSON valido en 5 tareas de prueba.
- Razonamiento de agente de varios pasos orientado a sesiones de programacion, segun la composicion del dataset de trazas.
- Conversacion instruct heredada del modelo base google/gemma-2-9b-it.
- Capacidades multilingues: no disponibles en la informacion.
- Vision, audio o modo de razonamiento extendido: no disponibles en la informacion.

## Casos de uso

- Asistente de programacion en IDE o terminal: el adaptador responde en formato de agente con llamadas a herramientas estructuradas en JSON, lo que permite integrarlo en bucles de ejecucion de comandos y edicion de archivos con contexto de hasta 8192 tokens.
- Automatizacion de tareas de refactorizacion: el modelo puede recibir el contenido de un archivo y devolver una llamada a herramienta con el parche propuesto, aprovechando el entrenamiento con trazas reales de sesiones de agente.
- Generacion de codigo en pipelines de CI: con tool calling y JSON valido al 100% en las pruebas del autor, puede actuar como paso de generacion o correccion de codigo dentro de un flujo automatizado.
- Evaluacion comparativa de adaptadores LoRA: el repositorio incluye los informes JSON de HumanEval del modelo base y del adaptador, lo que lo convierte en una referencia reproducible para medir retencion de habilidad tras el ajuste fino.
- Prototipado de agentes de codigo en entornos con recursos limitados: al cargarse en 4 bits con Unsloth, el adaptador puede ejecutarse en una unica GPU de consumo para experimentos de investigacion.
- Fine-tuning posterior: al ser un adaptador LoRA sobre Gemma 2 9B, puede servir como punto de partida para nuevos ajustes con datos propios de agente sin reentrenar el modelo base completo.

## Benchmarks y rendimiento

| Metrica | Base (gemma-2-9b-it-bnb-4bit) | eigentiki |
|---|---|---|
| HumanEval pass@1 (164 problemas) | 65,24% (107/164) | 65,24% (107/164) |
| Retencion de habilidad vs base | Linea base | 100% (0,0% de caida) |
| Tasa de etiqueta de llamada a herramienta | 100% (5/5) | 100% (5/5) |
| Tasa de JSON valido en tool calling | 100% (5/5) | 100% (5/5) |

Los resultados se obtuvieron con decodificacion greedy sobre las 164 pruebas oficiales de HumanEval en Python y 5 tareas de formato JSON de llamada a herramienta. Los informes completos (eval_focustiki_eigentiki.json y eval_unsloth_gemma-2-9b-it-bnb-4bit.json) estan almacenados en el repositorio.

## Requisitos de hardware

- VRAM estimada en 4 bits: aproximadamente 6-8 GB para el modelo base de 9B mas el adaptador y las activaciones con contexto de 8192 tokens (estimacion orientativa; no publicada por el autor).
- VRAM estimada en 16 bits (bf16): alrededor de 18-20 GB, segun el tamano del base de 9B.
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 con contexto largo; RTX 4090 (24 GB) para bf16 o 4 bits.
- GPU de consumo: cabe en tarjetas de 8-12 GB en cuantizacion de 4 bits, como RTX 3060 12 GB o RTX 4070.
- Opciones de despliegue: el ejemplo oficial usa Unsloth (FastLanguageModel con load_in_4bit=True); al ser un adaptador LoRA sobre Gemma 2, puede desplegarse con vLLM o TGI soportando adaptadores, o fusionarse con el base y convertirse a GGUF para llama.cpp u Ollama (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eigentiki (este modelo) | 9B + LoRA | 8192 (entrenamiento) | 65,24% (4 bits, greedy) | Apache 2.0 | Hugging Face |
| google/gemma-2-9b-it | 9B | No disponible en la informacion | 65,24% (4 bits, greedy, segun el autor) | Gemma Terms of Use (no disponible en detalle) | Hugging Face |
| Adaptadores de agente de codigo comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada por el autor es frente al modelo base google/gemma-2-9b-it en cuantizacion de 4 bits, donde eigentiki iguala el pass@1 de HumanEval y mantiene el 100% de validez en las tareas de tool calling evaluadas. No se han publicado comparativas frente a otros adaptadores de agente de codigo en la informacion disponible.

## Limitaciones y advertencias

- El adaptador se entreno con solo 6.238 ejemplos, por lo que su cobertura de dominios de programacion y de formatos de herramientas puede ser limitada.
- La evaluacion de tool calling se realizo sobre solo 5 tareas, una muestra demasiado pequena para garantizar robustez en produccion.
- El rendimiento en HumanEval es identico al del base, lo que indica que el ajuste no mejora la generacion de codigo en ese benchmark; su aporte se centra en el formato de agente.
- Riesgo de alucinacion en llamadas a herramientas y en argumentos JSON fuera de los casos vistos en entrenamiento; no hay evaluacion publicada al respecto.
- Idiomas soportados no disponibles; el dataset de trazas es de codigo y presumiblemente en ingles, aunque no se detalla.
- La licencia del adaptador es Apache 2.0, pero el uso esta sujeto tambien a los terminos del modelo base Gemma 2, que no se detallan en la informacion disponible.
- El modelo no registra descargas ni likes en el momento de la consulta y no tiene pipeline declarado, lo que sugiere un estado temprano o experimental.
- No se documentan requisitos de hardware, latencia ni throughput medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/focustiki/eigentiki
- Dataset de entrenamiento: https://huggingface.co/datasets/focustiki/sft-coding-agent-traces
- Codigo y notebooks: https://github.com/tolani007/sft-coding-agent
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
