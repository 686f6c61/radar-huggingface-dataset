# coreymckay/prompt-injection-distilbert

## Resumen

`prompt-injection-distilbert` es un clasificador binario de texto desarrollado por coreymckay que distingue entre entradas benignas (`benign`, etiqueta 0) e intentos de inyeccion de prompt (`injection`, etiqueta 1). Se trata de un fine-tuning de `distilbert-base-uncased`, un transformer encoder de aproximadamente 66 millones de parametros con una ventana de contexto efectiva de 256 tokens (truncando la entrada y conservando el token `[SEP]` final). El modelo nace como proyecto de un curso de Machine Learning aplicado cuyo objetivo era comparar un clasificador pequeno ajustado con un LLM como juez.

Su relevancia radica en que ofrece una alternativa ligera y desplegable en el navegador mediante ONNX y Transformers.js (formato `onnx/model_fp16.onnx`), con un rendimiento competitivo frente a un LLM judge en el conjunto de test publico de `deepset/prompt-injections` (F1 de 0,899 frente a 0,909 del LLM judge). Es un componente util para filtrar entradas antes de enviarlas a un LLM, aunque el propio autor advierte explicitamente que no debe usarse como filtro de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT) |
| Parametros totales | No disponible en la informacion proporcionada (modelo base: distilbert-base-uncased) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (entrada truncada) |
| Tipos de cuantizacion | FP16 (ONNX); cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponibles (el modelo base es en ingles; el autor senala debilidad en aleman) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`onnx/model_fp16.onnx`) |
| Tarea | Clasificacion de texto binaria (benign vs injection) |
| Libreria | Transformers.js |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `distilbert-base-uncased`, un transformer encoder destilado de BERT con 6 capas y atencion bidireccional, adaptado a una cabeza de clasificacion binaria. La entrada se trunca a 256 tokens conservando el `[SEP]` final, lo que limita el analisis a prompts relativamente cortos.

El entrenamiento utilizo aproximadamente 15.900 prompts procedentes de tres fuentes: `neuralchemy/Prompt-injection-dataset` (split "full"), `xTRAM1/safe-guard-prompt-injection` y el split de entrenamiento de 546 filas de `deepset/prompt-injections`. Se empleo entropia cruzada con pesos de clase y early stopping sobre F1 de validacion. Los pesos se exportaron a ONNX en 16 bits, verificandose que producen los mismos veredictos que el modelo original en PyTorch sobre los 1.757 prompts de test. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, dado que no es un modelo generativo.

## Capacidades

- Clasificacion binaria de texto: devuelve `benign` (0) o `injection` (1) para una entrada dada.
- Deteccion de intentos de inyeccion de prompt en texto en ingles.
- Inferencia en el navegador mediante Transformers.js y ONNX (FP16).
- Integracion como pre-filtro en pipelines que alimentan a un LLM.
- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- No soporta tool calling, agentes ni capacidades multimodales.
- Capacidad multilingue limitada: el autor senala debilidad en texto en aleman.

## Casos de uso

- Pre-filtro de seguridad en aplicaciones de chat: antes de enviar la entrada del usuario a un LLM, el clasificador puede marcar como `injection` prompts sospechosos y activar una revision o bloqueo, reduciendo el coste frente a usar un LLM judge en cada peticion.
- Clasificacion en el navegador con Transformers.js: al ejecutarse en ONNX FP16, puede desplegarse en el cliente para filtrar entradas sin enviar datos a un servidor, util en aplicaciones web con requisitos de privacidad.
- Demo interactiva y educativa: el modelo alimenta el Space `coreymckay/prompt-injection-detector`, sirviendo como ejemplo practico de comparacion entre clasificador pequeno y LLM judge.
- Evaluacion de datasets de ataques: puede usarse para etiquetar rapidamente corpus de prompts y medir la prevalencia de intentos de inyeccion en un conjunto de datos.
- Moderacion de contenido en formularios y APIs: como capa adicional en endpoints que reciben texto libre antes de procesarlo con un modelo generativo.
- Investigacion academica y prototipado: base para experimentos sobre deteccion de jailbreaks y comparativas de coste/rendimiento frente a LLM judges.
- Filtrado en pipelines de agentes: marcar entradas que intentan redirigir objetivos del agente antes de que lleguen al planificador.

## Benchmarks y rendimiento

| Conjunto de test | F1 |
|---|---|
| `deepset/prompt-injections` test split (116 prompts, nunca vistos en entrenamiento) | 0,899 (LLM judge: 0,909) |
| Test interno held-out (1.641 prompts, mismas fuentes que entrenamiento) | 0,978 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para el modelo DistilBERT base; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU con latencia baja para entradas de hasta 256 tokens.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y tambien en CPU y en el navegador via Transformers.js.
- Opciones de despliegue: Transformers.js (navegador), ONNX Runtime, y conversiones a PyTorch si se dispone del modelo original; no se documentan despliegues con vLLM, TGI o llama.cpp (no aplicables a un encoder de clasificacion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `coreymckay/prompt-injection-distilbert` | DistilBERT base (no detallado) | 256 tokens | F1 0,899 en deepset test | No disponible | Hugging Face, ONNX FP16 |
| LLM judge (referencia del autor) | No disponible | No disponible | F1 0,909 en deepset test | No disponible | No disponible |
| `deepset/prompt-injections` (dataset) | No aplica | No aplica | No aplica | No disponible | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros clasificadores especificos de inyeccion de prompt (por ejemplo, modelos de ProtectAI o similares); se indica "no disponible" para esas alternativas.

## Limitaciones y advertencias

- El autor advierte explicitamente que es un proyecto de curso y no un filtro de produccion.
- Debil en texto en aleman, en jailbreaks basados en role-play y en secuestro de objetivo ("goal hijacking") cortes.
- Aproximadamente un tercio de los ataques de entrenamiento son sinteticos, lo que puede sesgar la deteccion hacia patrones artificiales.
- Algunas etiquetas de las fuentes de entrenamiento son ruidosas.
- Ventana de contexto limitada a 256 tokens: prompts largos se truncan y pueden perder la parte del ataque.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de falsos positivos y falsos negativos en entradas ambiguas; el F1 de 0,899 en el test publico deja margen de error.
- No es un modelo generativo ni soporta tool calling, agentes o vision.
- Idiomas soportados no declarados oficialmente; el modelo base es en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coreymckay/prompt-injection-distilbert
- Demo Space: https://huggingface.co/spaces/coreymckay/prompt-injection-detector
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset `deepset/prompt-injections`: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset `neuralchemy/Prompt-injection-dataset`: https://huggingface.co/datasets/neuralchemy/Prompt-injection-dataset
- Dataset `xTRAM1/safe-guard-prompt-injection`: https://huggingface.co/datasets/xTRAM1/safe-guard-prompt-injection
