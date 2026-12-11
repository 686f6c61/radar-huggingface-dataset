# kaydee647/kaydee-qwen2.5-7b-lora

## Resumen

kaydee-qwen2.5-7b-lora es un adaptador LoRA (PEFT) publicado por el usuario kaydee647 sobre el modelo base unsloth/Qwen2.5-7B-Instruct-bnb-4bit. No se trata de un modelo entrenado desde cero, sino de un ajuste fino supervisado (SFT) que modifica el comportamiento del Qwen2.5-7B-Instruct original para orientarlo a conversacion con una persona concreta, con enfasis en registro Hinglish (mezcla de hindi e ingles) y presencia de los idiomas en, hi y as. El repositorio ocupa 0,2 GB, lo que es coherente con un adaptador LoRA de rango bajo y no con pesos completos del modelo de 7B.

La relevancia de esta ficha es limitada en terminos de investigacion o produccion general: se trata de un artefacto de personalizacion, con 5 descargas y 2 likes en el momento de la consulta, acceso restringido (gated) y licencia "other". Resulta util, sin embargo, como ejemplo de flujo de trabajo con Unsloth y TRL para SFT de bajo coste sobre un modelo cuantizado en 4 bits, y como caso de estudio de adaptadores de persona que no deben confundirse con modelos base.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset ni los hiperparametros del SFT mas alla de las etiquetas del repositorio. Todo lo que se indica a continuacion se deriva de los metadatos disponibles y de las caracteristicas conocidas del modelo base Qwen2.5-7B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-7B-Instruct) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 7,6 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el adaptador; el modelo base soporta hasta 131 072 tokens (32 768 nativos) |
| Tipos de cuantizacion | El adaptador se publica en safetensors; el base referenciado esta en bnb-4bit |
| Idiomas soportados | Ingles (en), hindi (hi), asames (as) segun los tags; el base cubre mas de 29 idiomas |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre unsloth/Qwen2.5-7B-Instruct-bnb-4bit, una version del Qwen2.5-7B-Instruct cuantizada a 4 bits con bitsandbytes y optimizada por Unsloth para reducir el consumo de VRAM durante el ajuste fino. El modelo base es un transformer decoder-only con atencion por causalidad, RoPE, SwiGLU en las capas feed-forward y GQA (grouped-query attention: 28 cabezas de consulta y 4 de clave/valor en el caso de 7B). El adaptador LoRA congela los pesos base e inserta matrices de bajo rango en las proyecciones de atencion y MLP, lo que explica el tamano de 0,2 GB del repositorio.

El entrenamiento es un SFT (supervised fine-tuning) gestionado con TRL y Unsloth, segun los tags del repositorio. No se especifican el numero de ejemplos, la longitud de secuencia, el rango LoRA, el alpha, el learning rate ni el numero de epocas. Los tags indican orientacion a "chat" y "persona", lo que sugiere un dataset de conversaciones con un estilo y una identidad concretos, con mezcla de hindi e ingles. No hay evidencia de RLHF, DPO ni decodificacion especulativa adicional en el adaptador.

## Capacidades

- Generacion de texto conversacional multi-turno heredada del Qwen2.5-7B-Instruct.
- Razonamiento y matematicas basicas, con el nivel del modelo base (no reforzado por el adaptador).
- Generacion de codigo en lenguajes habituales, heredada del base.
- Soporte de tool calling y function calling, si el adaptador no lo ha degradado (no verificado).
- Capacidades multilingues limitadas a en, hi y as segun los tags; el base cubre mas idiomas, pero el adaptador puede haber sesgado la distribucion.
- Estilo de persona concreto y registro Hinglish, que es la aportacion principal del ajuste.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Prototipado de asistentes conversacionales con personalidad fija: el adaptador permite desplegar un chatbot con un tono y una identidad definidos sin reentrenar el modelo completo, usando el base Qwen2.5-7B-Instruct cuantizado en 4 bits.
- Investigacion sobre personalizacion mediante LoRA: sirve como referencia de como un adaptador de 0,2 GB modifica el comportamiento de un modelo de 7B con coste de entrenamiento bajo.
- Demostraciones de Hinglish: util para experimentar con respuestas que mezclan hindi e ingles en contextos de chat informal, un nicho poco cubierto por modelos generalistas.
- Educacion y divulgacion: ejemplo didactico de pipeline Unsloth + TRL + PEFT para SFT sobre modelos cuantizados, replicable en una GPU de consumo.
- Pruebas de evaluacion de sesgos y deriva de persona: permite estudiar como un SFT pequeno altera la distribucion de respuestas y el cumplimiento de instrucciones del base.
- Base para iteraciones posteriores: punto de partida para merges con otros adaptadores o para continuar el SFT con mas datos, dado el bajo coste de almacenamiento del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el adaptador: despreciable (0,2 GB en disco); la VRAM la determina el modelo base.
- Modelo base en 4 bits (bnb-4bit): aproximadamente 4,5-5,5 GB de VRAM para pesos, mas overhead de activaciones y cache KV.
- Modelo base en FP16/BF16: aproximadamente 15-16 GB de VRAM para pesos.
- GPU recomendadas: RTX 3090/4090 (24 GB) para 4 bits con contexto moderado; A100 40/80 GB o H100 para FP16 y contextos largos.
- Cabe en GPU de consumo: si, en 4 bits cabe en GPUs de 8-12 GB con contexto reducido; en 16 bits requiere 24 GB o mas.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; llama.cpp/Ollama solo si se fusiona y convierte el adaptador a GGUF; vLLM y TGI con soporte de adaptadores LoRA (multi-LoRA en vLLM).
- Latencia y throughput: no disponibles para este adaptador; dependen del base y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kaydee-qwen2.5-7b-lora | Adaptador sobre 7,6B | No disponible (base hasta 131k) | other (gated) | Hugging Face, acceso restringido | SFT de persona, Hinglish |
| Qwen2.5-7B-Instruct | 7,6B | 131 072 tokens | Apache 2.0 (segun el modelo base) | Hugging Face, abierto | Modelo generalista, sin personalizacion |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32 768 tokens | Apache 2.0 | Hugging Face, abierto | Alternativa generalista en 7B |
| Llama-3.1-8B-Instruct | 8,0B | 131 072 tokens | Llama 3.1 Community License | Hugging Face, abierto con condiciones | Alternativa generalista con contexto largo |

La comparativa es orientativa: el adaptador no compite en benchmarks generales con los modelos base, sino que anade una capa de personalizacion sobre uno de ellos.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el adaptador.
- Licencia "other": no se detallan los terminos; hay que revisarlos antes de cualquier uso comercial, y ademas se heredan las condiciones del modelo base Qwen2.5.
- No es un modelo autonomo: requiere cargar el base unsloth/Qwen2.5-7B-Instruct-bnb-4bit o un equivalente compatible.
- Riesgo de sobreajuste a la persona y al dataset de SFT: puede degradar el cumplimiento de instrucciones generales y el rendimiento en tareas ajenas al chat.
- Sesgos inheridos del base Qwen2.5 y del dataset de ajuste, no documentados.
- Riesgo de alucinacion propio de un modelo de 7B, no mitigado por el adaptador.
- Cobertura idiomatica limitada a en, hi y as segun los tags; el castellano no esta declarado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora o degradacion frente al base.
- Comunidad y mantenimiento minimos (5 descargas, 2 likes): no hay garantia de soporte ni actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/kaydee647/kaydee-qwen2.5-7b-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Qwen2.5-7B-Instruct (original): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
