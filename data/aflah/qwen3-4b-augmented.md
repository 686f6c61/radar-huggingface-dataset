# aflah/qwen3-4b-augmented

## Resumen

`aflah/qwen3-4b-augmented` es un checkpoint de ajuste fino completo (SFT de parametros completos en BF16) derivado de `Qwen/Qwen3-4B`, un transformer decoder-only denso de 4.022 millones de parametros. El modelo lo publica el usuario `aflah` en Hugging Face, pero el README describe el trabajo como parte del proyecto Tool Deference, orientado a estudiar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas (tool responses) durante el uso de function calling.

El entrenamiento emplea 10.000 trayectorias del dataset `Tool-Deference/dolci-tool-use-10k-augmented`, de las cuales 1.608 contienen respuestas erroneas de herramientas (1.366 corrupciones deterministas tipo oraculo y 242 corrupciones generadas por LLM en busquedas web) y 8.392 filas limpias sin modificar. El objetivo no es tanto maximizar el rendimiento general como disponer de un checkpoint controlado para analizar el fenomeno de deferencia a herramientas.

Su relevancia actual es metodologica: proporciona un punto de comparacion reproducible (receta, semilla, hiperparametros y datos publicos) para investigar robustez de agentes frente a salidas corruptas de APIs, un fallo critico en pipelines de agentes en produccion. El contexto nativo de Qwen3-4B es de 32.768 tokens, aunque el entrenamiento se realizo con longitud maxima de 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; 4.096 tokens de longitud maxima durante el SFT |
| Tipos de cuantizacion | BF16 nativo; no se publican cuantizaciones GGUF/AWQ/GPTQ en el repositorio |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoint consolidado, no sharded), libreria transformers, bf16 |
| Tamano del repositorio | 8,1 GB |
| Modelo base | Qwen/Qwen3-4B |
| Metodo de ajuste | SFT de parametros completos, 1 epoca, 625 pasos de optimizador |
| Dataset de entrenamiento | Tool-Deference/dolci-tool-use-10k-augmented (10.000 ejemplos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `Qwen/Qwen3-4B`: un transformer decoder-only denso con atencion por grupos de consultas (GQA) y atencion causal estandar, sin mezcla de expertos. El ajuste fino es de parametros completos en precision BF16, con FlashAttention 2, gradient checkpointing y una sola GPU. La receta usa learning rate 1e-5, scheduler coseno, weight decay 0,1, micro-batch de 1 con acumulacion de gradiente de 16 pasos (batch efectivo de 16), packing desactivado, longitud maxima de 4.096 tokens y semilla 42. No se documenta RLHF, DPO ni preferencias humanas; es exclusivamente SFT supervisado.

La innovacion tecnica no reside en la arquitectura sino en la construccion del conjunto de datos: 10.000 trayectorias de uso de herramientas, de las que 1.608 incorporan respuestas incorrectas inyectadas de forma controlada (1.366 corrupciones deterministas tipo oraculo y 242 corrupciones de busqueda web generadas por LLM), manteniendo 8.392 filas limpias. Este diseno permite medir la tasa de deferencia del modelo ante informacion erronea devuelta por una herramienta, comparando el comportamiento antes y despues del ajuste. El checkpoint publicado es un estado consolidado e incluye tokenizer y plantilla de chat.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat incluida en el repositorio.
- Soporte de tool calling y function calling, reforzado especificamente mediante SFT sobre trayectorias de uso de herramientas.
- Razonamiento multi-paso dentro de trayectorias de agente con llamadas encadenadas a herramientas.
- Modo de razonamiento (etiquetas think) heredado del modelo base Qwen3-4B.
- Capacidad multilingue heredada de Qwen3-4B, aunque no se documenta el listado de idiomas en la informacion disponible.
- Capacidad de evaluacion de robustez: el checkpoint esta pensado para medir si el modelo cede ante respuestas de herramienta incorrectas.
- No se documentan capacidades de vision, audio ni generacion de imagenes.

## Casos de uso

- Investigacion sobre deferencia a herramientas: usar el checkpoint junto con el codigo del proyecto para medir la tasa de aceptacion de respuestas erroneas de APIs y comparar con el modelo base sin ajustar, gracias a que la receta y la semilla estan publicadas.
- Construccion de agentes con function calling: integrar el modelo como planificador que decide que herramienta invocar y como interpretar su salida, aprovechando el entrenamiento especifico en trayectorias de tool use.
- Evaluacion de pipelines RAG y busqueda web: el dataset incluye corrupciones de busqueda web generadas por LLM, por lo que el modelo es util para probar como reacciona un agente ante resultados de recuperacion manipulados o ruidosos.
- Asistentes conversacionales con herramientas: desplegar el modelo en entornos donde el asistente debe encadenar consultas a APIs (calendario, bases de datos, calculadoras) con contexto de hasta 32.768 tokens en inferencia.
- Generacion de codigo asistida por herramientas: el soporte de tool calling permite integrar el modelo en flujos donde genera codigo y verifica resultados ejecutando funciones o tests, aunque el foco del ajuste es el uso de herramientas, no el rendimiento en HumanEval.
- Analisis de fallos en produccion: emplear el checkpoint como sonda para identificar patrones de deferencia (por ejemplo, aceptar un precio o un dato erroneo devuelto por una API) antes de desplegar agentes reales.
- Fine-tuning posterior: al ser un checkpoint consolidado en BF16 con tokenizer y plantilla de chat, sirve como punto de partida para ajustes adicionales en tareas de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (4.022 millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda entre 10 y 12 GB de VRAM para contexto moderado.
- Cuantizacion en 8 bits: aproximadamente 4 GB de pesos; en 4 bits: aproximadamente 2 GB de pesos, mas cache KV.
- GPU recomendadas para BF16: NVIDIA A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia con contexto amplio.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4080, RTX 3090 y, con cuantizacion de 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (etiqueta `text-generation-inference` presente), endpoints compatibles; vLLM, llama.cpp y Ollama son compatibles con la arquitectura Qwen3-4B, aunque el repositorio no publica pesos GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/qwen3-4b-augmented | 4,02 mil millones | 32.768 tokens (base); SFT a 4.096 | SFT de parametros completos para tool use y estudio de deferencia | No disponible | Hugging Face, 81 descargas |
| Qwen/Qwen3-4B (base) | 4,02 mil millones | 32.768 tokens | Modelo generalista con modo de razonamiento y soporte de agentes | Apache 2.0 segun el modelo base (no verificado en esta ficha) | Hugging Face, ampliamente descargado |
| Tool-Deference/Qwen3-4B-SFT-Augmented-Tool-Use | 4,02 mil millones | 32.768 tokens (base); SFT a 4.096 | Checkpoint equivalente del proyecto Tool Deference | No disponible | Hugging Face, coleccion Tool Deference |

El checkpoint de `aflah` parece una replica o espejo del checkpoint `Tool-Deference/Qwen3-4B-SFT-Augmented-Tool-Use` citado en el README, con la misma receta y dataset; la diferencia observable es el numero de descargas y la ausencia de una coleccion asociada en el repositorio de `aflah`.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue en produccion.
- El ajuste se realizo con longitud maxima de 4.096 tokens, por debajo del contexto nativo de 32.768 tokens del modelo base; el comportamiento mas alla de 4.096 tokens no esta validado por el entrenamiento.
- El conjunto de datos incluye deliberadamente respuestas erroneas de herramientas; el modelo puede haber aprendido patrones asociados a esas corrupciones que afecten a su fiabilidad en tool calling fuera del dominio de evaluacion.
- Riesgo de alucinacion inherente a los modelos de 4.000 millones de parametros, especialmente en tareas de razonamiento complejo y contextos largos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- El numero de descargas (81) y de likes (0) es bajo, por lo que no hay evidencia comunitaria de calidad ni de estabilidad en produccion.
- El repositorio ocupa 8,1 GB para un modelo de 4.022 millones de parametros en BF16, lo que sugiere la inclusion de archivos adicionales (tokenizer, plantilla de chat u otros); conviene revisar el contenido antes de descargarlo.
- No se publican pesos cuantizados oficiales; cualquier cuantizacion GGUF o AWQ seria una conversion de terceros no validada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/qwen3-4b-augmented
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion Tool Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Checkpoint equivalente citado en el README: https://huggingface.co/Tool-Deference/Qwen3-4B-SFT-Augmented-Tool-Use
