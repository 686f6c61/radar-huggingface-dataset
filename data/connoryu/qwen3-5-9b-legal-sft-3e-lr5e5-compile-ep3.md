# ConnorYU/Qwen3.5-9B-legal-sft-3e-lr5e5-compile-ep3

## Resumen

ConnorYU/Qwen3.5-9B-legal-sft-3e-lr5e5-compile-ep3 es un ajuste fino (SFT) del modelo base unsloth/Qwen3.5-9B, publicado por el usuario ConnorYU. Se trata de un modelo multimodal de tipo image-text-to-text orientado a generacion de texto y conversacion, afinado sobre datos del dominio legal segun indica el nombre del repositorio ("legal-sft"). El identificador tambien codifica los hiperparametros del entrenamiento: 3 epocas, learning rate 5e-5 y uso de compilacion (torch.compile) durante el ajuste.

El modelo conserva la arquitectura del Qwen3.5-9B original (familia Qwen3.5, tag qwen3_5 en Hugging Face) y cuenta con 9.653.104.368 parametros totales segun los pesos en safetensors, lo que lo situa en la categoria de modelos de ~9.700 millones de parametros. El pipeline declarado es image-text-to-text, por lo que hereda la capacidad de procesar imagenes ademas de texto, aunque la model card no detalla el entrenamiento multimodal ni el dataset legal utilizado.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un modelo derivado de un base reciente (Qwen3.5-9B) con licencia Apache 2.0, cero descargas y cero likes en el momento de la consulta, y una model card minima que no documenta el dataset, los benchmarks ni las capacidades reales del ajuste. Es un ejemplo tipico de finetune comunitario publicado sin evaluacion, util para quien quiera reproducir el pipeline de Unsloth+TRL sobre un dominio especifico, pero no recomendable para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precision original; no se publican GGUF ni AWQ) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 19,3 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del base unsloth/Qwen3.5-9B, que pertenece a la familia Qwen3.5 de Alibaba. La model card no describe la arquitectura interna (numero de capas, dimension oculta, tipo de atencion, si usa atencion lineal o hibrida), por lo que esos datos deben consultarse en la ficha del modelo base. El pipeline declarado image-text-to-text indica que el base es multimodal, con un codificador visual y un decoder de lenguaje, aunque el ajuste legal probablemente se haya centrado en texto.

El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, segun la model card, con los hiperparametros reflejados en el nombre del repositorio: 3 epocas, learning rate 5e-5 y compilacion (torch.compile). No se especifica el numero de tokens de entrenamiento, la composicion del dataset legal, si hubo RLHF/DPO posterior ni si se congelaron capas. Tampoco se documenta el uso de tecnicas como LoRA/QLoRA (aunque Unsloth suele implicar PEFT) ni si los pesos publicados son el modelo fusionado completo o adaptadores. El tamano del repo (19,3 GB) es coherente con pesos completos en bf16 de ~9.700 millones de parametros mas posibles ficheros del codificador visual.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del base Qwen3.5-9B.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), aunque no se documenta el alcance del ajuste multimodal.
- Ajuste especifico para dominio legal segun el nombre del repositorio; sin documentacion del dataset ni de las tareas concretas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la model card solo declara ingles ("en"), aunque el base Qwen3.5 probablemente soporte mas idiomas; no confirmado para este finetune.
- Modo thinking o razonamiento explicito: no disponible.

## Casos de uso

- Asistente de consulta legal en ingles: el modelo puede responder preguntas sobre terminologia y conceptos juridicos en ingles, aprovechando el ajuste SFT sobre datos legales, aunque requiere validacion humana por el riesgo de alucinacion.
- Clasificacion y extraccion de informacion en documentos legales: resumen de contratos, extraccion de clausulas o identificacion de partes, usando el modelo como componente de un pipeline de NLP juridico.
- Generacion de borradores de clausulas y textos legales estandar en ingles: plantillas de contratos, avisos o politicas, siempre con revision por un profesional.
- Investigacion academica sobre finetuning de dominio: sirve como caso de estudio reproducible del pipeline Unsloth + TRL sobre un base Qwen3.5-9B con hiperparametros documentados en el nombre del repo.
- Prototipado de asistentes multimodales en legaltech: al heredar el pipeline image-text-to-text, puede procesar capturas o documentos escaneados junto con texto, aunque la calidad en vision no esta evaluada.
- Base para un ajuste posterior (continued pretraining o DPO): al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para experimentos adicionales de alineacion en el dominio legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 19-20 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda 24 GB o mas para contexto corto.
- Cuantizacion: no se publican versiones GGUF ni AWQ/GPTQ; habria que generarlas con herramientas como llama.cpp o AutoAWQ a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bf16 sin cuantizar; RTX 4090 (24 GB) puede funcionar en bf16 con contexto limitado o tras cuantizar a 8 bits.
- GPU de consumo: cabe en RTX 4090/3090 (24 GB) en bf16 con contexto moderado; en GPUs de 16 GB o menos seria necesario cuantizar (no hay GGUF oficial).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag incluido), vLLM y llama.cpp/Ollama tras conversion a GGUF. Unsloth no es un runtime de inferencia en produccion.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-legal-sft-3e-lr5e5-compile-ep3 | 9,65 B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Finetune legal comunitario sin evaluacion |
| unsloth/Qwen3.5-9B (base) | ~9,7 B | no disponible | Apache 2.0 (heredada) | Hugging Face | Modelo base multimodal; referencia directa |
| Qwen3.5-9B oficial (Alibaba) | ~9,7 B | no disponible | Apache 2.0 (segun familia) | Hugging Face | Version original con model card completa |
| Finetunes legales de 7-8 B (p. ej. variantes de Llama/Mistral) | 7-8 B | variable | variable (a menudo restrictiva) | Hugging Face | Alternativas de tamano similar; datos no disponibles para comparar rendimiento |

La comparacion cuantitativa de rendimiento no es posible porque no hay benchmarks publicados para este finetune ni datos de evaluacion en la informacion proporcionada.

## Limitaciones y advertencias

- Model card minima: no se documenta el dataset legal, el numero de tokens, la composicion ni el proceso de anotacion, lo que impide auditar el ajuste.
- Riesgo elevado de alucinacion en dominio legal: un SFT pequeno sobre un base generalista no garantiza precision juridica; cualquier salida debe ser revisada por un profesional.
- Sesgos desconocidos: al no documentarse los datos de entrenamiento, no se pueden evaluar sesgos de genero, raza, jurisdiccion o ideologia.
- Idioma: solo se declara ingles; el uso en castellano no esta garantizado ni evaluado.
- Contexto: se desconoce la longitud de contexto efectiva tras el ajuste; el base Qwen3.5-9B puede tener una ventana mayor, pero no se confirma aqui.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad legal del uso recae en el integrador.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion por terceros.
- No hay versiones cuantizadas publicadas, lo que complica el despliegue en hardware de consumo.
- El pipeline image-text-to-text sugiere capacidades de vision, pero no se documenta si el ajuste legal preservo o degradó esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-legal-sft-3e-lr5e5-compile-ep3
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
