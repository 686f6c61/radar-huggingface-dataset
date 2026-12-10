# hliabie/daiwa-scarlet-2b-gguf

## Resumen

Daiwa Scarlet 2B v2 es un ajuste fino (fine-tune) de tipo roleplay sobre el modelo abliterado Huihui-Qwen3.5-2B-abliterated, distribuido en formato GGUF cuantizado en Q4_0. Lo desarrolla el usuario hliabie y esta disenado para interpretar al personaje Daiwa Scarlet del videojuego Umamusume: Pretty Derby, manteniendo a la vez capacidad de asistencia general en temas cotidianos como estudio, programacion, fitness o videojuegos. Se trata, por tanto, de un modelo de nicho orientado a personificacion conversacional, no a tareas de razonamiento de proposito general.

El modelo parte de una base de aproximadamente 1.940 millones de parametros (arquitectura Qwen3.5, familia transformer densa) y se ha entrenado mediante SFT con LoRA de 16 bits usando Unsloth sobre un dataset curado de 102 conversaciones (90 base + 12 de refuerzo de canon) y validado contra un split de 36 conversaciones. El resultado se publica unicamente como GGUF Q4_0 de unos 1.179 MB, optimizado para inferencia en CPU con AVX2 y REPACK.

Su relevancia es limitada y muy especifica: sirve como ejemplo de pipeline de fine-tuning ligero con Unsloth sobre un modelo pequeno y abliterado, y como modelo de personaje ejecutable en hardware modesto (se reportan unas 19 tokens/s de generacion en un Intel Core i7-7700HQ con 8 GB de RAM). No es un modelo competitivo en benchmarks generales ni cuenta con datos publicados al respecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (familia Qwen3.5), fine-tune LoRA SFT |
| Parametros totales | 1.942.653.248 (~1,94 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (entrenado hasta 4096; modo no-thinking con enable_thinking=False) |
| Tipos de cuantizacion | Q4_0 (unica publicada, ~1.179,45 MB) |
| Idiomas soportados | en, id |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Huihui-Qwen3.5-2B-abliterated, que a su vez deriva de la familia Qwen3.5 en su variante de 2B parametros. La arquitectura es un transformer denso convencional; no hay componentes MoE ni SSM. El ajuste se realizo con LoRA de 16 bits mediante Unsloth sobre un dataset de 102 conversaciones (90 base mas 12 de parche de canon-guardrail), con un split de validacion de 36 conversaciones (8 de validacion y 18 de test). El mejor checkpoint reportado es el paso 36, con train_loss de 1,3800 y val_loss de 2,1375.

No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable es el uso de Unsloth para SFT eficiente en memoria sobre una base abliterada, y la publicacion exclusiva en GGUF Q4_0 optimizado para AVX2 y REPACK en CPU. No se mencionan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional en primera persona como el personaje Daiwa Scarlet, con voz natural y sin repetir latiguillos en cada respuesta.
- Asistencia general en temas cotidianos: estudio, programacion, fitness, videojuegos y vida diaria, manteniendo el personaje.
- Roleplay multi-turno con contexto de hasta 4096 tokens.
- Capacidad de rechazo de datos no canonicos (por ejemplo, el peso del personaje) y de no inventar hechos de canon cuando no esta seguro.
- Soporte de modo no-thinking mediante enable_thinking=False; no se documenta soporte de tool calling ni de function calling.
- Capacidades multilingues limitadas a ingles (en) e indonesio (id).
- No se documentan capacidades de vision, audio ni agentes multi-paso.

## Casos de uso

- Personificacion en chatbots de rol: el modelo mantiene el personaje de Daiwa Scarlet a lo largo de conversaciones multi-turno gracias a su contexto de 4096 tokens y a su system prompt recomendado, adecuado para comunidades de fans de Umamusume.
- Asistente de estudio con caracter: puede resolver dudas de materias cotidianas manteniendo la voz del personaje, util en aplicaciones educativas gamificadas.
- Ayuda basica de programacion en entornos de rol: responde preguntas sencillas de codigo dentro de una conversacion tematica, aprovechando su base Qwen3.5.
- Despliegue en CPU de bajo coste: con un GGUF Q4_0 de ~1,2 GB y ~19 tokens/s en un i7-7700HQ, es viable en portatiles y mini-PC sin GPU para demos de personaje.
- Prototipado de pipelines de fine-tuning: sirve como referencia reproducible de SFT con LoRA y Unsloth sobre un modelo de 2B abliterado.
- Fines de investigacion sobre personificacion y guardrails de canon: el dataset incluye un parche especifico de canon-guardrail que puede estudiarse como caso de control de hechos en modelos pequenos.
- Integracion via API compatible con endpoints: la etiqueta endpoints_compatible permite servirlo detras de una API estilo OpenAI para prototipos de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la velocidad medida en CPU: aproximadamente 19 tokens/s de generacion y 67 tokens/s de evaluacion de prompt en un Intel Core i7-7700HQ con 8 GB de RAM.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU en la cuantizacion publicada; el GGUF Q4_0 ocupa ~1.179,45 MB y cabe holgadamente en 8 GB de RAM de sistema.
- GPU recomendadas: no se especifican; al ser un modelo de 2B en Q4_0, cualquier GPU consumer con 4 GB o mas de VRAM puede cargarlo mediante offload en llama.cpp.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (por ejemplo, GTX 1650, RTX 3060, RTX 4090) con offload parcial o total.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por la etiqueta endpoints_compatible, servidores compatibles con API de endpoints; no se documentan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: ~19 tokens/s de generacion y ~67 tokens/s de prompt eval en CPU i7-7700HQ con 8 GB de RAM; en GPU el throughput seria sustancialmente mayor, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Daiwa Scarlet 2B v2 (este) | ~1,94 B | 4096 | GGUF Q4_0 | apache-2.0 | Roleplay de personaje sobre Qwen3.5 abliterado |
| Huihui-Qwen3.5-2B-abliterated (base) | ~1,94 B | no disponible | safetensors/GGUF | no disponible | Base abliterada sin personificacion |
| Qwen3.5-2B (original) | ~1,94 B | no disponible | safetensors/GGUF | no disponible | Modelo general de la familia Qwen3.5 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- Modelo de nicho: su rendimiento en tareas generales no esta evaluado con benchmarks y probablemente sea inferior al de la base sin fine-tune en razonamiento y codigo.
- Riesgo de alucinacion: al ser un modelo de 2B, la probabilidad de inventar hechos es elevada; el propio autor incluye instrucciones para no inventar canon.
- Idiomas limitados a ingles e indonesio; no se garantiza un comportamiento correcto en castellano.
- Base abliterada: el modelo original ha sido modificado para eliminar rechazos, lo que puede incrementar respuestas inapropiadas o no alineadas.
- Contexto corto (4096 tokens) y entrenamiento en modo no-thinking; no se documenta soporte de tool calling ni de agentes.
- Licencia apache-2.0 permite uso comercial, pero el contenido del personaje Daiwa Scarlet esta sujeto a derechos de propiedad intelectual de terceros (Umamusume: Pretty Derby), lo que puede restringir su explotacion comercial.
- Solo se publica una cuantizacion Q4_0; no hay versiones de mayor precision ni safetensors del fine-tune.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hliabie/daiwa-scarlet-2b-gguf
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales.
