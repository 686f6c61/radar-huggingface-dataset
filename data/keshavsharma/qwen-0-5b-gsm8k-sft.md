# keshavsharma/qwen-0.5b-gsm8k-sft

## Resumen
`keshavsharma/qwen-0.5b-gsm8k-sft` es un ajuste fino completo (SFT) del modelo Qwen2.5-0.5B, desarrollado por el usuario de Hugging Face keshavsharma, orientado a la resolucion de problemas matematicos de tipo escolar del conjunto GSM8K. El modelo se entrena para responder con un formato especifico de etiquetas de razonamiento (`<thinking>...</thinking>`) seguidas de la respuesta en `<answer>...</answer>`, lo que lo convierte en la primera etapa de una cadena de dos pasos que alimenta modelos posteriores ajustados con GRPO.

Con solo 0,5 mil millones de parametros y una ventana de contexto no especificada en la model card, el modelo se posiciona como una pieza ligera y reproducible para experimentar con tecnicas de razonamiento matematico en hardware muy modesto. Su relevancia radica en que sirve como punto de partida documentado para pipelines de RL (GRPO) sobre un modelo base pequeno, con una receta de entrenamiento transparente (7.473 preguntas, 1 epoca, AdamW, lr 1e-5, PyTorch puro sin TRL).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el entrenamiento fue en fp32) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpetas `best/` y `checkpoint-234/`) |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-0.5B, un transformer decoder-only de 0,5 B de parametros, y se somete a un ajuste fino completo (no LoRA) sobre el conjunto de entrenamiento de GSM8K: 7.473 preguntas durante 1 epoca. El entrenamiento emplea perdida de prediccion del siguiente token calculada unicamente sobre la respuesta (la parte del prompt queda enmascarada), optimizador AdamW con tasa de aprendizaje 1e-5 sin planificador, tamano de lote 32 (234 pasos totales) y pesos en precision fp32. El bucle de entrenamiento se implementa en PyTorch puro, sin TRL.

No se documentan innovaciones arquitectonicas propias; la novedad esta en la receta de datos y el formato de salida: etiquetas `<thinking>` y `<answer>` que estandarizan el razonamiento paso a paso. La model card reporta la evolucion de la perdida de validacion sobre las primeras 200 preguntas de test de GSM8K: 1.080 en el paso 0 (modelo base), 0.483 en el paso 100, 0.473 en el paso 200 y 0.470 en el paso 234, que es el valor seleccionado para `best/`. No se menciona RLHF, DPO ni otra fase de alineamiento.

## Capacidades
- Generacion de texto en ingles y resolucion de problemas matematicos de tipo GSM8K.
- Produccion de razonamiento paso a paso etiquetado (`<thinking>`) y respuesta final estructurada en `<answer>`.
- Especializacion en aritmetica escolar multi-paso (fracciones, sumas, restas, problemas verbales).
- Generacion determinista recomendada (`do_sample=False`, hasta 512 tokens nuevos en el ejemplo).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta soporte multilingue: la model card solo declara ingles (`en`).
- No se documenta vision, audio ni modo de pensamiento adicional al formato de etiquetas propio.

## Casos de uso
- Evaluacion reproducible de SFT en matematicas: el modelo permite reproducir el pipeline de ajuste completo sobre GSM8K (7.473 preguntas, 234 pasos) en una unica GPU pequena, gracias a los 0,5 B de parametros y pesos en fp32 accesibles en hardware de consumo.
- Linea base para RL con GRPO: segun la model card, los modelos `qwen-0.5b-gsm8k-grpo` y `qwen-0.5b-openinstruct-grpo` parten de la carpeta `best/` de este modelo, por lo que sirve como punto de partida documentado para experimentos de aprendizaje por refuerzo.
- Extraccion automatica de respuestas numericas: el formato `<answer>...</answer>` permite parsear la solucion con una expresion regular en scripts de evaluacion o correccion automatica de ejercicios escolares.
- Prototipado educativo de tutoria matematica: con prompts limitados a problemas verbales de primaria, el modelo genera una cadena de razonamiento explicita que puede mostrarse al estudiante.
- Investigacion sobre formatos de razonamiento: sirve para estudiar si la etiqueta `<thinking>` mejora la precision frente a respuestas directas, comparando con el modelo base Qwen2.5-0.5B.
- Despliegue en entornos con recursos muy limitados: al ser un modelo de 0,5 B, puede ejecutarse en CPU o en GPU de gama media-baja para tareas de generacion corta (hasta 512 tokens nuevos en el ejemplo).
- Generacion de datos sinteticos para matematicas: el modelo puede usarse para producir trazas de razonamiento etiquetadas sobre nuevos problemas, aprovechando la estructura fija de salida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks sobre GSM8K test en la informacion disponible; la model card indica explicitamente que la exactitud en GSM8K test aun no se ha medido. Unicamente se reportan perdidas de validacion sobre las primeras 200 preguntas de test de GSM8K:

| Paso | Perdida de validacion |
|---|---|
| 0 (modelo base) | 1.080 |
| 100 | 0.483 |
| 200 | 0.473 |
| 234 (`best/`) | 0.470 |

Advertencia de la propia model card: la perdida de validacion se calcula sobre un subconjunto del conjunto de test de GSM8K, por lo que la seleccion de `best/` introduce una pequena fuga de datos de test.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2 GB en fp16/bf16 para los 0,5 B de parametros (carpeta `best/`); en fp32 serian unos 2 GB solo de pesos mas activaciones; cuantizado a 8 bits o 4 bits cabe por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien es viable en GPU de datacenter como A100 o H100, aunque sobran recursos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2-4 GB de VRAM, e incluso en CPU con baja latencia para secuencias cortas.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `AutoTokenizer`, `device_map="auto"`); no se documentan conversiones a GGUF, vLLM, TGI ni Ollama, aunque el formato safetensors es compatible con pipelines estandar de transformers.
- Latencia y throughput estimados: no disponibles; la unica referencia es la generacion con `max_new_tokens=512` y `do_sample=False` del ejemplo de uso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keshavsharma/qwen-0.5b-gsm8k-sft | 0,5 B | no disponible | SFT matematico GSM8K con etiquetas thinking/answer | no disponible | Hugging Face |
| Qwen/Qwen2.5-0.5B | 0,5 B | no disponible | Modelo base generalista | no disponible en la informacion | Hugging Face (base oficial) |
| keshavsharma/qwen-0.5b-gsm8k-grpo | 0,5 B | no disponible | RL (GRPO) sobre GSM8K partiendo de este SFT | no disponible | Hugging Face |
| keshavsharma/qwen-0.5b-openinstruct-grpo | 0,5 B | no disponible | RL (GRPO) sobre OpenInstruct partiendo de este SFT | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado (exactitud en GSM8K u otras metricas) para ninguno de estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- La licencia no esta declarada en la model card; conviene verificar la licencia del modelo base Qwen2.5-0.5B antes de cualquier uso comercial.
- La model card advierte de una fuga parcial de datos: la carpeta `best/` se selecciono por perdida de validacion calculada sobre un subconjunto del conjunto de test de GSM8K (primeras 200 preguntas).
- La exactitud en GSM8K test no se ha medido todavia; la model card recomienda ejecutar `eval_grpo.py` sin `--grpo-only` para obtenerla.
- El modelo solo declara soporte de ingles; no se documenta rendimiento multilingue.
- El prompt debe coincidir exactamente con el formato de entrenamiento (`"Think and answer the following question:\n" + pregunta + "\nResponse:"`); variaciones del prompt pueden degradar la calidad o romper el formato de etiquetas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen2.5-0.5B y entrenarse solo en GSM8K, no hay evaluacion de sesgos ni de riesgo de alucinacion fuera del dominio matematico.
- No se documentan cuantizaciones oficiales, adaptadores ni versiones convertidas a GGUF; la carpeta `checkpoint-234/` incluye `optimizer.pt` ademas de los pesos, por lo que su uso en inferencia debe apuntar a `best/`.
- Contexto maximo no especificado en la model card; debe asumirse el heredado de Qwen2.5-0.5B pero sin confirmacion en la documentacion facilitada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/keshavsharma/qwen-0.5b-gsm8k-sft
- Modelo GRPO derivado (GSM8K): https://huggingface.co/keshavsharma/qwen-0.5b-gsm8k-grpo
- Modelo GRPO derivado (OpenInstruct): https://huggingface.co/keshavsharma/qwen-0.5b-openinstruct-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Conjunto de datos GSM8K: https://huggingface.co/datasets/openai/gsm8k
