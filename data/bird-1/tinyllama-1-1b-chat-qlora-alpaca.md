# Bird-1/tinyllama-1.1b-chat-qlora-alpaca

## Resumen

Bird-1/tinyllama-1.1b-chat-qlora-alpaca es un ajuste fino (fine-tuning) del modelo TinyLlama-1.1B-Chat, publicado en Hugging Face por el usuario Bird-1 bajo licencia Apache 2.0. El nombre del repositorio indica que se ha aplicado un entrenamiento con QLoRA (cuantizacion de 4 bits con adaptadores LoRA) sobre el dataset Alpaca, una coleccion clasica de instrucciones en ingles orientada al ajuste supervisado de modelos conversacionales.

El modelo base, TinyLlama-1.1B-Chat, es un transformer decoder-only de aproximadamente 1.100 millones de parametros desarrollado por el equipo TinyLlama (StatNLP, SUTD) y entrenado sobre 3 billones de tokens. Este ajuste concreto hereda esa arquitectura y tamano, por lo que su interes practico reside en la posibilidad de ejecutarlo en hardware muy modesto (incluso CPU o GPUs de gama de entrada) para tareas de generacion de texto e instrucciones sencillas.

La relevancia de esta ficha es limitada pero concreta: se trata de un experimento de ajuste fino de bajo coste. La model card publicada no incluye informacion sobre datos de entrenamiento, hiperparametros, evaluaciones ni idiomas soportados, por lo que la mayor parte de las especificaciones tecnicas se infieren del modelo base y del nombre del repositorio, y se marcan como no disponibles cuando no se pueden confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de TinyLlama-1.1B-Chat) |
| Parametros totales | ~1.100 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (heredada del modelo base) |
| Tipos de cuantizacion | QLoRA (entrenamiento en 4 bits); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | no disponibles (el dataset Alpaca es predominantemente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (probablemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo base TinyLlama-1.1B-Chat es un transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU, rotary positional embeddings (RoPE) y atencion con Grouped-Query Attention (GQA), disenado para ser eficiente en inferencia. Fue preentrenado sobre 3 billones de tokens segun el paper de TinyLlama (Zhang et al., 2023) y posteriormente ajustado con instrucciones y preferencias para la variante Chat.

El ajuste publicado en este repositorio aplica QLoRA, una tecnica que congela los pesos del modelo base cuantizados a 4 bits (normalmente NF4) e introduce adaptadores LoRA de bajo rango entrenables. El dataset empleado, segun el nombre del repositorio, es Alpaca, compuesto por alrededor de 52.000 pares instruccion-respuesta generados con modelos de lenguaje. No se dispone de informacion sobre hiperparametros (rango LoRA, alpha, learning rate, numero de epocas), composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO adicionales. Tampoco se documenta ninguna innovacion tecnica propia mas alla del uso de QLoRA.

## Capacidades

- Generacion de texto conversacional e instrucciones sencillas, heredadas del ajuste Alpaca.
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano de 1.1B parametros.
- Generacion de codigo simple y explicaciones tecnicas breves.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el dataset Alpaca es mayoritariamente en ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Ventana de contexto de 2.048 tokens, suficiente para conversaciones cortas.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el modelo puede desplegarse en una sola GPU de gama de entrada o incluso en CPU, lo que permite validar flujos de chat multi-turno antes de migrar a modelos mayores.
- Generacion de texto en dispositivos con recursos limitados: su tamano de 1.1B parametros permite ejecucion en entornos edge o portatiles sin GPU dedicada, usando cuantizaciones de 4 bits.
- Educacion y experimentacion con QLoRA: sirve como ejemplo reproducible de ajuste fino de bajo coste sobre un modelo pequeno, util para cursos y tutoriales de fine-tuning.
- Clasificacion y extraccion de informacion simple: tareas de etiquetado de texto corto o extraccion de entidades en ingles, donde el contexto de 2.048 tokens es suficiente.
- Generacion de borradores y resumenes de documentos breves: articulos cortos o correos electronicos, con la limitacion de que la calidad es inferior a la de modelos de mayor tamano.
- Base para ajustes especificos de dominio: al estar bajo Apache 2.0, puede reentrenarse con QLoRA sobre datasets propios (atencion al cliente, soporte tecnico) sin restricciones de licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB en FP16, alrededor de 1,2 GB en cuantizacion de 4 bits (estimacion a partir del tamano del modelo base, no confirmada para este ajuste).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); tambien funciona en A100/H100 para despliegues por lotes, aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con bitsandbytes para cuantizacion en carga.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 1.1B parametros, se espera una latencia baja en GPU de consumo, pero no hay mediciones publicadas para este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bird-1/tinyllama-1.1b-chat-qlora-alpaca | ~1.1B | 2.048 | Apache 2.0 | Hugging Face (0 descargas) |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 | ~1.1B | 2.048 | Apache 2.0 | Hugging Face (ampliamente usado) |
| Qwen/Qwen2.5-1.5B-Instruct | ~1.5B | 32.768 | Apache 2.0 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | ~1.2B | 131.072 | Llama 3.2 Community License | Hugging Face |

El modelo de Bird-1 comparte arquitectura y tamano con TinyLlama-1.1B-Chat, del que deriva, pero carece de evaluaciones publicadas y de traccion en la comunidad (0 descargas, 0 likes). Frente a alternativas como Qwen2.5-1.5B-Instruct o Llama-3.2-1B-Instruct, ofrece una ventana de contexto mucho menor (2.048 frente a 32.768 y 131.072 tokens respectivamente) y no documenta mejoras medibles.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card no describe datos de entrenamiento, hiperparametros ni evaluaciones, lo que impide verificar la calidad del ajuste.
- Riesgo elevado de alucinacion: modelos de 1.1B parametros tienden a inventar hechos, especialmente en tareas de conocimiento general.
- Sesgos conocidos: no documentados, pero heredados del dataset Alpaca (generado por modelos) y del preentrenamiento de TinyLlama, con posible sesgo de idioma hacia el ingles y sesgos de genero o culturales.
- Limitacion de contexto: 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Limitacion de idioma: no se confirma soporte de castellano; el ajuste Alpaca es predominantemente en ingles, por lo que el rendimiento en espanol sera previsiblemente bajo.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de TinyLlama conviene revisar la licencia del modelo base (tambien Apache 2.0) y la procedencia del dataset Alpaca.
- Caveat para produccion: con 0 descargas y sin evaluaciones, no se recomienda su uso en produccion sin una validacion propia exhaustiva; es preferible partir del modelo base TinyLlama-1.1B-Chat o de alternativas mejor documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/Bird-1/tinyllama-1.1b-chat-qlora-alpaca
- Modelo base TinyLlama-1.1B-Chat: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Paper de TinyLlama: https://arxiv.org/abs/2401.02385
- Dataset Alpaca: https://huggingface.co/datasets/tatsu-lab/alpaca
- Paper de QLoRA: https://arxiv.org/abs/2305.14314
