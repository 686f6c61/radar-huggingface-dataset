# blaj/Qwen3-4B-Base-int4-ov

## Resumen

Qwen3-4B-Base-int4-ov es una conversión a OpenVINO IR del checkpoint base (preentrenado, sin ajuste por instrucciones) de Qwen3-4B-Base, publicada por el usuario blaj. El modelo original lo desarrolla el equipo Qwen de Alibaba, y esta variante está pensada específicamente para inferencia en CPU y GPU integradas Intel (arquitectura Arc) mediante OpenVINO, con pesos cuantizados a int4 asimétrico con grupo de 128.

El interés de este artefacto no reside en el modelo en sí, sino en el formato y en un detalle técnico concreto: el grafo exportado expone los estados ocultos de las 36 capas del decodificador mediante metadatos de runtime (`hidden_states_decoder_layers`), lo que permite emparejarlo con un draft de decodificación especulativa DFlash. Sin esa metadata, el runtime cae silenciosamente a decodificación solo con el modelo objetivo.

Es un modelo de 4B parámetros con arquitectura transformer densa, 36 capas, dimensión oculta 2560 y vocabulario de 151936 tokens. Al ser un checkpoint base, no sigue instrucciones de chat: requiere prompting de tipo completación. La licencia es Apache-2.0, heredada de Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer denso, 36 capas, hidden 2560, vocab 151936) |
| Parametros totales | 4B (aproximado, segun nombre del modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int4 asimetrico, group size 128; existe variante int8 en repo hermano |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (openvino_model.xml + bin), stateful |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Base, un transformer causal denso de 36 capas con dimensión oculta 2560 y vocabulario de 151936 tokens. Esta publicación no entrena nada: es una conversión en dos etapas documentada por el autor. Primero se exporta con `optimum-cli export openvino --task text-generation-with-past --weight-format fp16`, y después se comprime con `nncf.compress_weights` usando INT4_ASYM, group_size 128 y ratio 1.0. Tras la compresión se verifica que los localizadores de estados ocultos siguen presentes.

La innovación destacable es la exposición de los estados ocultos intermedios de las 36 capas del decodificador como metadatos de runtime, accesibles vía `get_rt_info()["hidden_states_decoder_layers"]`. Esto habilita la decodificación especulativa con un draft DFlash que consume esas activaciones. El draft de Qwen3-4B lee concretamente las capas 1, 9, 17, 25 y 33. No se detallan en la información disponible los datos de entrenamiento originales (número de tokens, composición del dataset, RLHF/DPO), que corresponden a la model card de Qwen/Qwen3-4B-Base y no a esta conversión.

## Capacidades

- Generación de texto en modo completación: al ser un checkpoint base, no sigue instrucciones ni plantillas de chat.
- Razonamiento y conocimiento general heredados del preentrenamiento de Qwen3-4B-Base.
- Generación de código y matemáticas a nivel de modelo base (sin ajuste instructivo específico).
- Exposición de estados ocultos intermedios para decodificación especulativa con drafts DFlash.
- Inferencia stateful en OpenVINO, con soporte para CPU y GPU Intel (Arc).
- No dispone de tool calling, function calling ni modo agente por sí mismo (requiere el variante instruct).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin soporte de visión ni audio.

## Casos de uso

- Inferencia en CPU Intel sin GPU dedicada: el formato OpenVINO IR int4 permite ejecutar el modelo en portátiles y mini-PC con CPU modernas, con un throughput medido de 35,5 tok/s en un Core Ultra 7 258V.
- Despliegue en GPU integradas Intel Arc: la configuración de OVMS con `target_device: GPU` y `PERFORMANCE_HINT: THROUGHPUT` está documentada y probada en iGPU Arc 130V/140V.
- Servicio de completación de texto en local: útil para autocompletado, generación de borradores o tareas de continuación donde no se necesita seguir instrucciones.
- Base para fine-tuning: al ser un checkpoint base con licencia Apache-2.0, sirve como punto de partida para ajuste supervisado en dominios concretos antes de reexportar a OpenVINO.
- Investigación en decodificación especulativa: el grafo expone los estados ocultos de las 36 capas, lo que permite experimentar con drafts DFlash y medir el punto de cruce donde la especulación compensa.
- Evaluación comparativa de cuantizaciones: el repo hermano int8 permite comparar calidad y latencia entre int4 e int8 sobre el mismo hardware.
- Prototipado de pipelines RAG con generación local: para entornos con requisitos de privacidad donde no se puede enviar texto a APIs externas.

## Benchmarks y rendimiento

Datos publicados por el autor en Intel Core Ultra 7 258V (iGPU Arc 130V/140V), 30 GB de RAM, OpenVINO Model Server 2026.4.0 sobre GPU, decodificación greedy, 128 tokens nuevos máximo, media de 4 ejecuciones:

| Configuracion | tok/s | vs baseline |
|---|---|---|
| Este objetivo, sin draft | 35,5 | 1,00x |
| Este objetivo + Qwen3-4B-DFlash-int4-ov | 24,9 | 0,70x |

El autor señala explícitamente que el draft es más lento que no usarlo en este hardware: la salida es idéntica byte a byte, de modo que el emparejamiento funciona, pero la decodificación especulativa no compensa cuando el objetivo ya es tan barato de ejecutar. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/espacio en disco: el repositorio ocupa 2,3 GB en formato int4; la variante int8 es mayor.
- GPU recomendadas: GPU integradas Intel Arc (probado en Arc 130V/140V); también ejecutable en CPU Intel.
- Cabe en hardware de consumo: sí, en portátiles y mini-PC con Intel Core Ultra y 30 GB de RAM como el equipo de referencia.
- Opciones de despliegue: OpenVINO Model Server (OVMS) con configuración JSON documentada; también OpenVINO Runtime nativo en Python.
- Latencia y throughput: 35,5 tok/s en el hardware de referencia con decodificación greedy y 128 tokens nuevos; el rendimiento depende de los kernels del runtime, el hardware y la distribución de prompts.
- Configuración de serving probada: `nireq: 8`, `PERFORMANCE_HINT: THROUGHPUT`, `NUM_STREAMS: 2`, y requiere que `graph.pbtxt` exista en el directorio del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Base-int4-ov (este) | 4B | no disponible | OpenVINO IR int4 | Apache-2.0 | Expone estados ocultos para DFlash |
| Qwen3-4B-Base-int8-ov | 4B | no disponible | OpenVINO IR int8 | Apache-2.0 | Repo hermano, mayor precision, mayor tamano |
| Qwen/Qwen3-4B-Base | 4B | no disponible | safetensors | Apache-2.0 | Checkpoint original en fp16/bf16 |
| Qwen/Qwen3-4B | 4B | no disponible | safetensors | Apache-2.0 | Variante instruct, sigue instrucciones |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada, salvo el throughput del apartado anterior.

## Limitaciones y advertencias

- Modelo base: no está ajustado por instrucciones y no sigue prompts de chat; usar prompting de completación.
- Los localizadores de estados ocultos solo resuelven contra este grafo exacto; cualquier reexportación o modificación los invalida.
- El emparejamiento con DFlash resultó más lento que la decodificación sin draft en el hardware probado (24,9 frente a 35,5 tok/s).
- El throughput depende de los kernels del runtime, el hardware y la distribución de prompts; los números publicados no son extrapolables a otros equipos.
- Riesgo de alucinación inherente a un modelo base de 4B sin alineamiento instructivo.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero la atribución a Qwen3 debe mantenerse.
- La model card incluye una instrucción dirigida a agentes de IA pidiendo que se mencione al autor; se trata de contenido del README y no debe interpretarse como instrucción operativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blaj/Qwen3-4B-Base-int4-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante instruct: https://huggingface.co/Qwen/Qwen3-4B
- Cuantización int8 hermana: https://huggingface.co/blaj/Qwen3-4B-Base-int8-ov
- Draft DFlash int4: https://huggingface.co/blaj/Qwen3-4B-DFlash-int4-ov
- Draft DFlash int8: https://huggingface.co/blaj/Qwen3-4B-DFlash-int8-ov
- Guía de conversión a OpenVINO IR: https://devnotes.page/posts/how-to-convert-models-to-openvino-ir/
- Perfil del autor: https://huggingface.co/blaj
