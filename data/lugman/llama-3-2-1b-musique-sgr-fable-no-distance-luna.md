# lugman/Llama-3.2-1B-MuSiQue-SGR-Fable-No-Distance-Luna

## Resumen

Llama-3.2-1B-MuSiQue-SGR-Fable-No-Distance-Luna es un ajuste fino (fine-tune) del modelo Llama-3.2-1B-Instruct de Meta, publicado por el usuario lugman en Hugging Face. Se trata de un modelo de generacion de texto de 1.235.814.400 parametros (aproximadamente 1,24 mil millones) construido sobre la arquitectura Llama 3.2, orientado a conversacion y generacion de texto en ingles. El nombre sugiere un entrenamiento sobre un dataset o configuracion especifica (MuSiQue, SGR, Fable, No-Distance, Luna), aunque la model card no documenta el proceso de entrenamiento ni los datos utilizados.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para tareas de generacion de texto y conversacion. Su relevancia practica es limitada por ahora: no tiene descargas ni likes, la model card es minima y no se han publicado resultados de benchmarks. Resulta util, sin embargo, como ejemplo de fine-tune ligero realizado con Unsloth y TRL, y como modelo de 1B parametros que puede ejecutarse en hardware de consumo.

Al derivar de Llama-3.2-1B-Instruct, hereda las caracteristicas de la familia Llama 3.2: ventana de contexto de 128.000 tokens en el modelo base, tokenizer de Llama 3 y soporte para plantillas de chat. No obstante, el fine-tune puede haber alterado el comportamiento conversacional original, y no hay documentacion que confirme que se conserven todas las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama-3.2-1B-Instruct; no verificada en el fine-tune) |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizaciones estandar de Llama (GGUF, GPTQ, AWQ) al derivar de Llama 3.2 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2, con aproximadamente 1,24 mil millones de parametros. Al estar basado en unsloth/Llama-3.2-1B-Instruct, hereda la arquitectura del Llama 3.2 1B: atencion con RoPE, normalizacion RMSNorm, activacion SwiGLU y tokenizer de Llama 3 con un vocabulario de 128.256 tokens. El modelo base emplea Grouped Query Attention (GQA) y fue entrenado por Meta con datos multilingues y un proceso de alineacion con RLHF y DPO.

El fine-tune fue realizado por lugman utilizando Unsloth y la libreria TRL de Hugging Face, segun indica la model card. Unsloth permite entrenar aproximadamente 2 veces mas rapido con menor uso de memoria, lo que sugiere un entrenamiento ligero, probablemente con LoRA o QLoRA sobre el modelo base. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO adicional, ni hiperparametros. El nombre del repositorio (MuSiQue, SGR, Fable, No-Distance, Luna) apunta a un dataset o configuracion concreta, pero no se documenta.

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno, heredadas del modelo base Llama-3.2-1B-Instruct.
- Razonamiento basico y respuesta a instrucciones, condicionado por el fine-tune.
- Generacion de codigo y matematicas sencillas, limitada por el tamano de 1B parametros.
- Soporte de plantillas de chat de Llama 3 (roles system, user, assistant).
- Capacidad multilingue limitada: la model card solo declara ingles, aunque el modelo base soporta varios idiomas.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido (thinking mode) en el fine-tune.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el modelo puede gestionar dialogos multi-turno en ingles con bajo coste computacional, adecuado para validar flujos de producto antes de escalar a modelos mayores.
- Experimentacion con fine-tuning: sirve como referencia para reproducir el pipeline de Unsloth y TRL sobre Llama 3.2 1B en entornos con GPU de consumo.
- Generacion de texto en entornos con recursos limitados: al tener 1,24B parametros, puede ejecutarse en GPU de 8 GB o incluso en CPU con cuantizacion, util para demos locales.
- Tareas de clasificacion y extraccion de informacion simple: con prompts adecuados, puede etiquetar o resumir textos cortos en ingles.
- Educacion e investigacion: modelo de bajo coste para estudiar el efecto de fine-tunes sobre modelos base pequenos y comparar comportamientos.
- Generacion de respuestas en chatbots de bajo trafico: su tamano permite desplegarlo en instancias modestas con vLLM o llama.cpp, aunque la calidad sera inferior a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 2,5 GB solo para pesos, mas overhead de activaciones y cache KV (en torno a 4-6 GB en total con contexto moderado).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,3 GB para pesos; en 4 bits, en torno a 0,7-1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para FP16; A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares; tambien en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama (previa conversion a GGUF), TGI y Text Generation Inference.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 1B parametros, se espera una latencia baja en GPU modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-SGR-Fable-No-Distance-Luna | 1,24B | 128k (heredado) | Apache 2.0 | Hugging Face |
| unsloth/Llama-3.2-1B-Instruct (base) | 1,24B | 128k | Apache 2.0 | Hugging Face |
| Meta Llama-3.2-1B-Instruct | 1,24B | 128k | Llama 3.2 Community License | Hugging Face, Meta |
| Qwen2.5-1.5B-Instruct | 1,54B | 32k | Apache 2.0 | Hugging Face |

El fine-tune no aporta mejoras documentadas frente a su modelo base, por lo que en la practica el modelo base de Unsloth o el Llama-3.2-1B-Instruct original son alternativas mas fiables al estar mejor documentadas. Qwen2.5-1.5B-Instruct ofrece un tamano similar con licencia Apache 2.0 y benchmarks publicados, lo que lo convierte en una alternativa mas solida para produccion.

## Limitaciones y advertencias

- La model card es minima: no documenta datos de entrenamiento, hiperparametros ni evaluacion, lo que impide conocer el comportamiento real del fine-tune.
- Riesgo de alucinacion elevado por el tamano reducido (1B parametros) y por la falta de alineacion documentada tras el fine-tune.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Sesgos: al derivar de Llama 3.2, puede heredar sesgos del modelo base y de los datos de fine-tune, no auditados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Llama 3.2 tiene su propia licencia de comunidad; conviene revisar la compatibilidad.
- No hay evidencia de que el fine-tune conserve las capacidades de tool calling o de contexto largo del modelo base.
- Sin descargas ni validacion de la comunidad: no se recomienda su uso en produccion sin una evaluacion previa propia.
- El nombre del repositorio sugiere un dataset especifico (MuSiQue) que podria haber especializado el modelo en tareas de razonamiento multi-hop, pero no esta confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-SGR-Fable-No-Distance-Luna
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- Llama 3.2 (Meta): https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/
