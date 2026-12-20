# aflah/Qwen3-1.7B-SFT-Augmented-Tool-Use

## Resumen

Qwen3-1.7B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en BF16 sobre el modelo base Qwen/Qwen3-1.7B, publicado por el usuario aflah y asociado al proyecto Tool-Deference. Su proposito no es ser un asistente generalista, sino servir como artefacto de investigacion para estudiar si los modelos de lenguaje "deferencian" (aceptan sin cuestionar) respuestas erroneas devueltas por herramientas externas en flujos de tool calling.

El entrenamiento se realizo sobre 10.000 trayectorias del dataset Tool-Deference/dolci-tool-use-10k-augmented, de las cuales 1.608 contienen respuestas de herramienta corruptas (1.366 corrupciones deterministas tipo oracle y 242 corrupciones generadas por LLM en busquedas web), mientras que 8.392 filas permanecen limpias. El modelo tiene 1.720.574.976 parametros (aproximadamente 1,7 mil millones), se distribuye en safetensors con un tamano de repositorio de 3,5 GB y esta pensado para ejecutarse en una unica GPU.

Su relevancia actual radica en que aborda un fallo poco estudiado de los agentes basados en LLM: la confianza excesiva en la salida de herramientas. Al ser un modelo pequeno y de codigo abierto, permite reproducir experimentos de robustez en tool use con un coste de computo bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 1.720.574.976 (aproximadamente 1,7 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de secuencia usada en entrenamiento; el contexto nativo del modelo base no se detalla en la informacion disponible) |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en BF16 (safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoint consolidado, no sharded training state) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only denso de la familia Qwen3, y se somete a un ajuste fino supervisado de parametros completos en precision BF16. La receta de entrenamiento registrada en la model card indica: 1 epoca y 625 pasos de optimizador, longitud maxima de secuencia de 4.096 tokens, packing deshabilitado, microbatch de 1 por GPU, acumulacion de gradiente de 16 pasos y tamano de batch efectivo de 16. Se emplea un learning rate de 1e-5 con scheduler coseno, weight decay de 0,1, FlashAttention 2, gradient checkpointing para la memoria de activaciones y semilla 42, todo sobre 1 GPU.

Los datos de entrenamiento son 10.000 trayectorias con 1.608 ejemplos de respuesta de herramienta incorrecta (1.366 corrupciones deterministas oracle y 242 corrupciones de busqueda web generadas por LLM) y 8.392 filas limpias sin modificar. El objetivo es medir y modificar el comportamiento de deferencia ante errores de herramienta. No se documentan en la informacion disponible fases de RLHF, DPO ni innovaciones de decodificacion especulativa o atencion lineal; la innovacion metodologica esta en la construccion del dataset y en el protocolo de evaluacion del proyecto Tool-Deference.

## Capacidades

- Generacion de texto conversacional en formato chat (el checkpoint incluye tokenizer y chat template).
- Tool calling y function calling: el entrenamiento se centra en trayectorias de uso de herramientas.
- Razonamiento multi-paso dentro de flujos de agente con llamadas a herramientas encadenadas.
- Analisis de deferencia ante errores: el modelo esta ajustado para estudiar (y presumiblemente reducir) la aceptacion acritica de respuestas erroneas de herramientas.
- Capacidad de seguir instrucciones en el marco de conversaciones multi-turno.
- No se documentan capacidades de vision, audio, modo thinking explicito ni soporte multilingue especifico en la informacion disponible.

## Casos de uso

- Investigacion sobre robustez de agentes: el modelo sirve como sujeto experimental para medir la tasa de deferencia a respuestas erroneas de herramientas, comparando el checkpoint ajustado contra el Qwen3-1.7B original con el mismo prompt de evaluacion.
- Evaluacion de pipelines de tool calling: se puede integrar en un banco de pruebas que inyecta corrupciones oracle o generadas por LLM en las respuestas de herramientas y mide si el modelo detecta y reporta el error en lugar de aceptarlo.
- Generacion de datos sinteticos de deteccion de errores: usando el modelo en modo few-shot para producir justificaciones de por que una respuesta de herramienta es inconsistente, util para ampliar datasets de entrenamiento de agentes mas robustos.
- Prototipado de asistentes con herramientas en local: al ser un modelo de 1,7 B en BF16 (3,5 GB de pesos), cabe en una GPU consumer y permite iterar sobre prompts de sistema de tool calling sin coste de API.
- Analisis comparativo de tecnicas de SFT: el checkpoint documenta una receta reproducible (learning rate, batch efectivo, scheduler) que sirve de linea base para experimentos de ajuste fino en tareas de tool use.
- Educacion y divulgacion: como ejemplo didactico de como se construye un dataset con corrupciones controladas y como se evalua el comportamiento de un LLM frente a informacion erronea externa.
- Filtrado previo en pipelines de agentes: desplegado como clasificador ligero que marca respuestas de herramienta sospechosas antes de que un modelo mayor las consuma, reduciendo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de deferencia; solo remite al repositorio del proyecto para el codigo de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,5 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para secuencias de contexto moderadas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB de pesos. En 4 bits: alrededor de 1 GB de pesos (las cuantizaciones no estan publicadas en el repo, pero el modelo base Qwen3-1.7B admite conversiones estandar).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; A100, H100, L40S o RTX 4090 ofrecen margen amplio. En consumer, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores.
- Opciones de despliegue: transformers (receta oficial de la model card con `device_map="auto"` y `torch.bfloat16`), text-generation-inference (el repo esta marcado como compatible con endpoints), y conversiones a GGUF para llama.cpp u Ollama si se generan a partir de los safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento se ejecuto en 1 GPU con FlashAttention 2, lo que sugiere que la inferencia con esa misma libreria es la ruta esperada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-SFT-Augmented-Tool-Use (este) | 1,72 B | 4.096 (entrenamiento) | SFT para tool use y estudio de deferencia | No disponible | Hugging Face, 79 descargas |
| Qwen/Qwen3-1.7B (base) | 1,72 B | No disponible en esta ficha | Modelo generalista de la familia Qwen3 | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la coleccion Tool-Deference | No disponible | No disponible | Variantes del mismo estudio de errores de herramienta | No disponible | Coleccion en Hugging Face |

La comparativa con alternativas de la misma categoria (modelos de 1-2 B orientados a tool calling) no esta disponible en la informacion proporcionada; no se han encontrado datos de rendimiento ni de licencia de los modelos vecinos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al derivar de Qwen3-1.7B, hereda los sesgos del modelo base, pero no se cuantifican.
- Riesgo de alucinacion: inherente a un modelo de 1,7 B; el ajuste fino se centra en tool use y no se reportan evaluaciones de factualidad general.
- Limitaciones de contexto: la longitud maxima usada en entrenamiento es de 4.096 tokens; secuencias mas largas pueden degradar el comportamiento aunque el modelo base soporte mas.
- Restricciones de licencia: la licencia no esta indicada en la informacion disponible, por lo que no se puede confirmar el uso comercial. Es imprescindible verificar la licencia del modelo base Qwen3-1.7B y la del checkpoint antes de cualquier despliegue productivo.
- Caveat de identificacion: la model card enlaza al identificador `Tool-Deference/Qwen3-1.7B-SFT-Augmented-Tool-Use`, mientras que el repositorio consultado es `aflah/Qwen3-1.7B-SFT-Augmented-Tool-Use`; conviene confirmar cual es el canonico antes de integrarlo.
- Naturaleza experimental: es un checkpoint de investigacion con 79 descargas y 0 likes; no hay evidencia de validacion en produccion ni de evaluaciones independientes.
- Idiomas: no se documenta soporte multilingue especifico; el dataset de entrenamiento es en ingles presumiblemente, pero no se confirma.
- Uso responsable: el modelo esta disenado para estudiar fallos de deferencia; no debe desplegarse como asistente autonomo sin capas de validacion de respuestas de herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen3-1.7B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
