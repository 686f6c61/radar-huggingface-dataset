# myaRyonosiku/Llama-Synapse-English-3D-v5

## Resumen

Llama-Synapse-English-3D-v5 es un modelo de investigación de muy pequeño tamaño (en torno a 1,3-1,8 millones de parámetros según la fuente consultada) publicado por el usuario myaRyonosiku en Hugging Face. Se presenta como un modelo de arquitectura personalizada ("custom-architecture", "dynamic-routing") orientado a prompts cortos en inglés, con un codificador Transformer de entrada, un decodificador espacial y un mecanismo aprendido de copia de palabras completas desde el prompt.

El modelo está diseñado para tareas muy acotadas, como identificar quién envió un objeto o actualizar una cantidad en una conversación. Su relevancia es puramente experimental: sirve como banco de pruebas para estudiar mecanismos de enrutamiento dinámico y copia léxica en modelos de escala mínima, no como un asistente de propósito general.

El repositorio se creó y actualizó el 30 de diciembre de 2026, no registra descargas ni "likes", y su tamaño en disco es de 0,0 GB en el momento de la consulta. La licencia no está declarada en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada ("custom-architecture", "dynamic-routing"): codificador Transformer + decodificador espacial + mecanismo de copia de palabras |
| Parametros totales | 1.842.125 según metadatos del Hub; 1.334.063 según la model card (dato discrepante) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (entrada recomendada por el autor) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible en metadatos; la model card remite a los términos de Llama 3.1 |
| Formato de pesos | safetensors (carga mediante loader PyTorch propio, `synapse_v5.py`) |

## Arquitectura y entrenamiento

La model card describe un codificador Transformer para la entrada, un decodificador espacial y un mecanismo aprendido que puede copiar palabras completas del prompt. El checkpoint publicado corresponde al número 407 ("Dynamic Synapse, checkpoint 407"). El vocabulario empleado en los experimentos comparativos es de 2.048 tokens.

El entrenamiento se apoya en ejemplos sintéticos generados por un profesor ("synthetic teacher examples") a partir del dataset Everyday Conversations (HuggingFaceTB/everyday-conversations-llama3.1-2k). La comparación con líneas base usa un pool de 13.757 ejemplos y 1.720 actualizaciones. El autor advierte explícitamente que los presupuestos de entrenamiento no son equivalentes: Dynamic Synapse hereda pesos de etapas anteriores y usa un muestreo distinto y supervisión adicional para paráfrasis y posiciones de palabras. No se indica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés para prompts cortos (hasta 128 tokens).
- Resolución de tareas de extracción de entidades en conversaciones: identificar quién envió un objeto ("Who sent the coconut?").
- Actualización de cantidades numéricas en el contexto de una conversación.
- Copia de palabras completas desde el prompt mediante un mecanismo aprendido.
- Enrutamiento dinámico ("dynamic-routing") como innovación de arquitectura.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Extracción de remitente en conversaciones sintéticas: el modelo responde preguntas del tipo "¿quién envió X?" sobre prompts cortos, útil como componente de un pipeline de pruebas de mecanismos de copia léxica.
- Actualización de cantidades en diálogo: permite mantener el estado numérico de una conversación corta, por ejemplo cuando se modifica una cifra mencionada previamente.
- Banco de pruebas de arquitecturas: sirve para comparar mecanismos de enrutamiento dinámico frente a Transformers encoder-decoder de 1M, 3M y 10M parámetros entrenados desde cero.
- Investigación sobre copia léxica: permite estudiar cómo un modelo de escala mínima recupera tokens ausentes de su vocabulario de salida copiándolos del contexto.
- Evaluación de generalización a paráfrasis: el conjunto de 192 preguntas con sintaxis fija y vocabulario sustituido permite medir robustez ante variaciones léxicas.
- Docencia y experimentación en CPU: al ser un modelo de ~1,3M parámetros con loader PyTorch propio, se puede ejecutar en un portátil sin GPU para ilustrar conceptos de arquitectura y entrenamiento.
- Prototipado de tareas de seguimiento de estado: en dominios muy acotados (inventario, pedidos simples) podría servir como prueba de concepto, siempre que el vocabulario y las plantillas coincidan con los datos de entrenamiento.

## Benchmarks y rendimiento

Los datos provienen de la model card y miden corrección por tarea con decodificación greedy limitada a 40 tokens.

| Modelo | Palabras familiares en combinaciones nuevas | Prompts estándar | Redacción y vocabulario nuevos | Prompts cortos mixtos |
|---|---:|---:|---:|---:|
| Dynamic Synapse v5 | 507/512 (99,0 %) | 320/320 (100 %) | 188/192 (97,9 %) | 197/216 (91,2 %) |
| Transformer 1M | 480/512 (93,8 %) | 136/320 (42,5 %) | 10/192 (5,2 %) | 34/216 (15,7 %) |
| Transformer 3M | 479/512 (93,6 %) | 146/320 (45,6 %) | 0/192 (0 %) | 36/216 (16,7 %) |
| Transformer 10M | 476/512 (93,0 %) | 133/320 (41,6 %) | 0/192 (0 %) | 33/216 (15,3 %) |
| Transformer 1M con copia de tokens | 496/512 (96,9 %) | 147/320 (45,9 %) | 13/192 (6,8 %) | 41/216 (19,0 %) |

Datos adicionales de la model card: al sustituir nombres, objetos y cantidades por valores del entrenamiento manteniendo la sintaxis, el Transformer de 10M pasó de 0 a 178 aciertos y Dynamic Synapse de 188 a 190. En el conjunto de 216 prompts, Dynamic Synapse acertó 95 de 99 preguntas cuya respuesta de referencia contenía un token ausente de las salidas de entrenamiento, frente a 0/99 de las cuatro líneas base. En agradecimientos y despedidas, el Transformer de 10M obtuvo 12/12 y Dynamic Synapse 4/12. La coincidencia exacta con el texto de referencia fue de 305/320 en prompts estándar y 197/216 en mixtos.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para ~1,3-1,8M parámetros; el modelo está pensado para ejecutarse en CPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer es sobrada, y ni siquiera es necesaria.
- Cabe en GPU consumer: sí, en cualquier tarjeta, e incluso en CPU sin aceleración.
- Opciones de despliegue: loader PyTorch propio (`synapse_v5.py`) con `torch==2.10.0`, `tokenizers==0.22.2` y `safetensors==0.7.0`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica que funciona offline tras la instalación y que se recomiendan entradas de hasta 128 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (prompts estándar) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dynamic Synapse v5 | 1,3M-1,8M | 128 tokens | 320/320 (100 %) | no disponible (remite a Llama 3.1) | Hugging Face, 0 descargas |
| Transformer 1M (línea base del autor) | ~1M | no disponible | 136/320 (42,5 %) | no disponible | solo como referencia en la model card |
| Transformer 3M (línea base del autor) | ~3M | no disponible | 146/320 (45,6 %) | no disponible | solo como referencia en la model card |
| Transformer 10M (línea base del autor) | ~10M | no disponible | 133/320 (41,6 %) | no disponible | solo como referencia en la model card |

No se dispone de comparación con modelos de propósito general de la familia Llama, ya que este modelo no comparte pesos ni escala con ellos.

## Limitaciones y advertencias

- El propio autor advierte que los resultados no aíslan el efecto de la arquitectura ni establecen capacidad lingüística general; los presupuestos de entrenamiento difieren entre modelos.
- Algunos conjuntos de evaluación influyeron en el desarrollo o la aceptación del modelo, por lo que las cifras pueden estar sesgadas.
- Los 320 prompts estándar contienen solo 209 entradas normalizadas distintas.
- El modelo falla en instrucciones no familiares y en agradecimientos y despedidas (4/12 frente a 12/12 de un Transformer de 10M).
- Contexto muy limitado (128 tokens) y solo inglés.
- Vocabulario de 2.048 tokens; depende críticamente de la copia léxica del prompt.
- Licencia no declarada en el Hub; la model card menciona los términos de Llama 3.1 y aclara que no incluye pesos de Meta Llama, lo que genera ambigüedad sobre el uso comercial.
- Repositorio sin descargas ni "likes" y con tamaño de 0,0 GB en la consulta, lo que sugiere que los pesos pueden no estar disponibles o estar incompletos.
- Discrepancia entre el número de parámetros de los metadatos del Hub (1.842.125) y el de la model card (1.334.063).
- Riesgo alto de alucinación fuera del dominio de entrenamiento; no apto para producción en tareas abiertas.
- Requiere un loader propio, lo que complica su integración con herramientas estándar de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/myaRyonosiku/Llama-Synapse-English-3D-v5
- Dataset de referencia: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
- Términos de Llama 3.1: https://www.llama.com/llama3_1/license/
