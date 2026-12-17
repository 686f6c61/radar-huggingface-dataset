# Daetsmar/Azoelka-AI-4B-AzoProc

## Resumen

Azoelka AI 4B AzoProc es un modelo de lenguaje conversacional bilingue (ruso e ingles) de 4.055.498.240 parametros (~4,06B) publicado por el usuario Daetsmar en Hugging Face. Se trata de un fine-tuning mediante QLoRA (rank 16) de la familia Qwen, segun los tags del repositorio y la propia model card, entrenado con Unsloth sobre una NVIDIA Tesla T4. El modelo se distribuye fusionado (sin adaptador LoRA separado) y con licencia Apache 2.0.

Su relevancia es limitada pero concreta: es un ejemplo de fine-tuning ligero y de bajo coste (una sola T4) orientado a un asistente conversacional bilingue ru/en con reglas de comportamiento especificas ("reglas AzoProc"), que incluyen un estilo amistoso y una prohibicion explicita de chistes sobre madres y padres. El contexto no esta declarado en la informacion disponible, aunque al derivar de Qwen es previsible que herede una ventana amplia; no obstante, no se confirma en los datos proporcionados.

El modelo tiene 369 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy incipiente y poca validacion comunitaria. No se han publicado benchmarks ni evaluaciones cuantitativas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen (fine-tuning QLoRA sobre base Qwen; version concreta no disponible) |
| Parametros totales | 4.055.498.240 (~4,06B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); cuantizaciones concretas no disponibles |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de una base de la familia Qwen (tags `qwen3`) y se ha adaptado mediante QLoRA con rango 16, usando la libreria Unsloth y una GPU NVIDIA Tesla T4. El adaptador LoRA contaba con 33.030.144 parametros entrenables, que posteriormente se fusionaron en los pesos finales, de modo que el repositorio contiene un modelo completo y no requiere cargar adaptadores adicionales. La loss final de entrenamiento se situa en el rango aproximado de 0,66 a 0,70, segun la model card.

No se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica la version exacta de Qwen utilizada como base ni la longitud de contexto nativa. La model card advierte que el modelo puede referirse a si mismo como "Qwen" si no se le proporciona instruccion, lo que es coherente con un fine-tuning relativamente ligero sobre la base original.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con comprension declarada de jerga y transliteracion (translit).
- Retencion de contexto conversacional: la model card afirma que recuerda el nombre del interlocutor y el hilo del dialogo.
- Estilo de respuesta amistoso y reglas de comportamiento integradas ("reglas AzoProc"), con rechazo explicito de chistes sobre madres y padres.
- Formato de chat compatible con `apply_chat_template` de `transformers`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Asistente conversacional bilingue ru/en de bajo coste: el modelo puede desplegarse en una GPU consumer o incluso en CPU con GGUF para mantener conversaciones multi-turno en ruso e ingles, aprovechando su tamano de 4B y su licencia Apache 2.0.
- Prototipado rapido de chatbots con reglas de moderacion: las reglas AzoProc integradas (prohibicion de chistes sobre padres) sirven como ejemplo de como inyectar politicas de contenido mediante fine-tuning en lugar de solo con system prompt.
- Educacion y demostracion de QLoRA: el modelo es un caso practico de fine-tuning con Unsloth en una T4, util como referencia para talleres o tutoriales de ajuste de modelos Qwen.
- Despliegue local con Ollama o LM Studio: al ofrecer GGUF, puede ejecutarse en portatiles o estaciones sin GPU dedicada para tareas de chat y generacion de texto en ruso.
- Generacion de texto creativo y conversacional en ruso: util para borradores, respuestas informales o generacion de dialogos en aplicaciones donde el ruso es el idioma principal.
- Base para nuevos fine-tunings: al estar fusionado y con licencia permisiva, puede servir como punto de partida para adaptaciones especificas de dominio en ruso o ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 8-9 GB para los 4,06B parametros, mas overhead de activaciones y cache KV.
- VRAM estimada con cuantizacion GGUF Q4: del orden de 2,5-3,5 GB, apta para GPUs consumer de 6-8 GB.
- GPU recomendadas: NVIDIA Tesla T4 (la usada en entrenamiento), RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores con cuantizacion; en fp16 requiere al menos 10-12 GB para margen comodo.
- Opciones de despliegue: `transformers` con `device_map="auto"`, Ollama (`ollama run hf.co/Daetsmar/Azoelka-AI-4B-AzoProc`), LM Studio con GGUF, y potencialmente vLLM o TGI si se confirma compatibilidad con la arquitectura Qwen subyacente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Azoelka AI 4B AzoProc | ~4,06B | no disponible | Apache 2.0 | ru, en | Hugging Face (safetensors, GGUF) |
| Qwen2.5-3B / Qwen3-4B (base) | ~3-4B | no disponible en esta ficha | Apache 2.0 (segun version) | multilingue | Hugging Face |
| Gemma 2 2B | ~2,6B | no disponible en esta ficha | Gemma Terms | multilingue | Hugging Face |
| Llama 3.2 3B | ~3,2B | no disponible en esta ficha | Llama 3.2 Community License | multilingue | Hugging Face |

La comparativa se limita a modelos de tamano similar de la familia Qwen, Gemma y Llama; no se dispone de datos de rendimiento del modelo Azoelka para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real frente a la base Qwen es desconocido.
- La model card advierte que el modelo puede identificarse como "Qwen" si no se le da instruccion, lo que indica un alineamiento debil de identidad.
- El fine-tuning se realizo con QLoRA rank 16 en una T4, lo que sugiere un ajuste ligero y posible olvido catastrofico de capacidades de la base.
- La longitud de contexto no esta documentada; no debe asumirse la de Qwen sin verificacion.
- El soporte multilingue se limita a ruso e ingles; otros idiomas pueden degradarse.
- Riesgo de alucinacion no evaluado; como todo modelo de 4B, es previsible en tareas factuales.
- Las reglas AzoProc estan integradas en el modelo y en el system prompt por defecto; su robustez frente a jailbreaks no esta verificada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones de la base Qwen subyacente.
- Repositorio con muy poca traccion (369 descargas, 0 likes) y sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Daetsmar/Azoelka-AI-4B-AzoProc
- Perfil del autor: https://huggingface.co/Daetsmar
- Unsloth (framework de entrenamiento citado): https://github.com/unslothai/unsloth
- Qwen (familia base citada): https://huggingface.co/Qwen
