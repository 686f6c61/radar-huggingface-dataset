# ggufvault/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5-i1-GGUF

## Resumen

Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5 (edicion i1-GGUF) es una cuantizacion en formato GGUF del modelo base homonimo desarrollado por Crownelius, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de aproximadamente 4.200 millones de parametros (4,54B segun la model card) derivado de la familia Qwen 3.5, concretamente de la arquitectura `Qwen3_5ForConditionalGeneration`, y afinado mediante destilacion sobre datos de Opus 4.6, razonamiento, escritura creativa y conversacion multiturno.

El modelo resuelve el problema de ejecutar localmente, en hardware de consumo, un asistente conversacional afinado con capacidades de tool calling y modo de razonamiento, sin necesidad de infraestructura en la nube. La cuantizacion propuesta utiliza el esquema no lineal IQ4_XS con proteccion de tensores de salida y embeddings en Q8_0, calibrado con un corpus mixto (chat, herramientas, codigo y cadena de pensamiento) que busca preservar el rendimiento del modelo original con un peso de repositorio de 2,7 GB.

Su relevancia actual radica en que combina un tamano compacto, un formato directamente ejecutable en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, y una plantilla de chat ChatML lista para razonamiento y llamadas a funciones. Destaca tambien el caracter "Heretic" heredado de la linea base: la model card reporta una tasa de rechazos (refusals) de 8 sobre 100 frente a 99 sobre 100 del modelo original `unsloth/Qwen3.5-4B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `Qwen3_5ForConditionalGeneration` (familia Qwen 3.5) |
| Parametros totales | ~4,20B (metadatos Hub: 4.205.751.296); la model card indica 4,54B |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (edicion i1-GGUF / iMatrix); Q8_0 y Q6_K disponibles en el repositorio hermano |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | GGUF (quantized), libreria declarada `transformers` |

## Arquitectura y entrenamiento

La arquitectura pertenece a la familia Qwen 3.5, identificada en los metadatos como `Qwen3_5ForConditionalGeneration`, un transformer decoder-only. La plantilla Jinja2 embebida incluye marcadores de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video, lo que sugiere herencia de la infraestructura multimodal de Qwen 3.5, aunque no se confirma que la cuantizacion conserve capacidades de vision funcionales mas alla del formato de prompt.

El proceso de entrenamiento del modelo base Crownelius/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5 combina destilacion de datos procedentes de Opus 4.6 junto con conjuntos de datos como `Opus4.6-No-Reasoning-260x`, `Opus-4.6-Reasoning-2100x-formatted`, `Creative_Writing_Multiturn_Enhanced`, `dataclaw-peteromallet`, `Pony-Alpha-15k` y `Pony-Alpha-3000x-formatted`. La linea upstream es `tvall43/Qwen3.5-4B-heretic`, un afinado de `unsloth/Qwen3.5-4B` orientado a reducir rechazos. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO.

La cuantizacion propiamente dicha aplica el esquema iMatrix (i1-GGUF) con tensores de salida y embeddings protegidos en Q8_0, calibrado sobre el corpus `bartowski_v6` (GGUFVault v6 Hybrid), una mezcla de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla esta disenada para cubrir de forma estratificada chat multiturno, uso de herramientas, matematicas con cadena de pensamiento y generacion de codigo, de modo que la cuantizacion no degrade ninguna de esas areas.

## Capacidades

- Generacion de texto conversacional multiturno con plantilla ChatML (Qwen / Thinking-Ready).
- Modo de razonamiento compatible con el esquema de etiquetas think heredado de Qwen, segun indica la plantilla de chat.
- Tool calling y function calling mediante bloques `<tool_call>` con argumentos en formato JSON.
- Soporte de agentes: la model card etiqueta el modelo con `agent`, y el prompt de herramientas se incorpora al sistema.
- Destilacion de datos de Opus 4.6 en dos regimenes: sin razonamiento y con razonamiento (`Opus4.6-No-Reasoning-260x`, `Opus-4.6-Reasoning-2100x-formatted`).
- Escritura creativa y conversacion multiturno potenciada (`Creative_Writing_Multiturn_Enhanced`).
- Razonamiento matematico y generacion de codigo cubiertos por el corpus de calibracion y los datasets Pony-Alpha.
- Reduccion de rechazos: la model card reporta 8 rechazos por 100 frente a 99 por 100 del modelo original.

## Casos de uso

- Asistente local conversacional: el modelo puede gestionar conversaciones multiturno con la plantilla ChatML embebida y ejecutarse completamente en local con Ollama o LM Studio, sin enviar datos a la nube.
- Agente con herramientas de bajo coste: gracias al soporte de `<tool_call>` y la etiqueta `agent`, puede integrarse en pipelines de automatizacion que consulten APIs o ejecuten funciones con argumentos JSON.
- Generacion de codigo asistida: el calibrado incluye codigo Python de `python_code_instructions`, lo que apoya su uso para autocompletado, explicacion de codigo y refactorizacion en IDE con LM Studio o llama.cpp.
- Razonamiento matematico con cadena de pensamiento: los datos de `gsm8k` y el conjunto de razonamiento destilado permiten resolver problemas paso a paso activando el modo think.
- Escritura creativa y generacion literaria: el dataset `Creative_Writing_Multiturn_Enhanced` respalda tareas de narrativa, guiones y continuaciones creativas con consistencia multiturno.
- Despliegue en equipos de consumo: con 2,7 GB de peso y cuantizacion IQ4_XS, cabe en una GPU de 8-12 GB, habilitando asistentes personales en portatiles y estaciones de trabajo modestas.
- Prototipado de agentes en Open WebUI: el repositorio esta etiquetado para integrarse con `endpoints_compatible` y herramientas como Jan y Open WebUI, lo que permite validar rapidamente diseños de agentes antes de invertir en modelos mayores.

## Benchmarks y rendimiento

La unica comparativa de rendimiento que facilita la model card proviene de la ficha upstream `tvall43/Qwen3.5-4B-heretic` (cifras previas a la cuantizacion):

| Metrica | Este modelo | Modelo original (`unsloth/Qwen3.5-4B`) |
|---|---|---|
| Divergencia KL | 0,0361 | 0 (por definicion) |
| Rechazos | 8/100 | 99/100 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. Los metadatos del modelo base enlazan a la imagen de resultados de Qwen 3.5 `qwen3.5_small_size_score.png`, pero no se incluyen cifras numericas al respecto.

## Requisitos de hardware

- VRAM estimada: la cuantizacion IQ4_XS ocupa 2,7 GB de repositorio; se estiman entre 3 y 4 GB de VRAM para inferencia con contexto moderado, y mas si se activa el modo think con contexto largo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070 12 GB y superiores para uso local; A10G/A100/H100 para despliegue en servidor.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM; en 6 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y el repositorio hermano con Q8_0/Q6_K/Q5_K_M/Q4_K_M para mayor precision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5 i1-GGUF | ~4,2-4,54B | No disponible | Rechazos 8/100; KL 0,0361 (pre-cuantizacion) | other | ggufvault (este repo) |
| `unsloth/Qwen3.5-4B` | 4B | No disponible | Referencia: rechazos 99/100 | No disponible | Hugging Face |
| `tvall43/Qwen3.5-4B-heretic` | 4B | No disponible | Modelo upstream heretic | No disponible | Hugging Face |
| `ggufvault/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5-GGUF` | ~4,2-4,54B | No disponible | Q8_0, Q6_K, Q5_K_M, Q4_K_M | other | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar afinado sobre datos destilados de Opus 4.6 y Pony-Alpha, puede heredar sesgos y estilo de esos datasets.
- Riesgo de alucinacion: no se ha cuantificado; la ausencia de benchmarks genericos (MMLU, HumanEval, GSM8K) impide medir la fiabilidad fuera del dominio conversacional.
- Limitacion de idioma: los idiomas soportados no estan declarados; el modelo esta entrenado principalmente con datos en ingles segun las etiquetas de datasets.
- Restriccion de licencia: la licencia figura como `other`, lo que no se aclara si permite uso comercial; se recomienda revisar la ficha del modelo base antes de utilizarlo en produccion.
- Caveat de cuantizacion: IQ4_XS es una cuantizacion de 4 bits que puede degradar el razonamiento en modo think; si el caso de uso exige precision, emplear las variantes Q6_K o Q8_0 del repositorio hermano.
- Caracter "Heretic": la reduccion de rechazos a 8/100 implica menor prudencia en respuestas sensibles; debe aplicarse una capa de moderacion si se despliega directamente al publico.
- La ficha no detail la longitud de contexto, por lo que no puede garantizarse ventanas largas en conversaciones extensas.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha; se trata de una publicacion reciente sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face (cuantizacion GGUF): https://huggingface.co/ggufvault/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5-i1-GGUF
- Modelo base: https://huggingface.co/Crownelius/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5
- Linea upstream heretic: https://huggingface.co/tvall43/Qwen3.5-4B-heretic
- Modelo original Qwen 3.5 4B: https://huggingface.co/unsloth/Qwen3.5-4B
- Repositorio hermano con K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M): https://huggingface.co/ggufvault/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de resultados de benchmarks de Qwen 3.5: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
