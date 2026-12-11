# LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF

## Resumen

Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF es una reconstruccion del modelo base unsloth/Qwen4-35B-A3B-GGUF, publicada por el usuario LuffyTheFox bajo licencia Apache 2.0. El autor aplica un algoritmo propio denominado Genesis, descrito como una "cirugia numerica" sobre los pesos en formato GGUF y Safetensors que restaura bloques corruptos, ajusta escalas y estabiliza el espectro de pesos tensoriales sin reentrenar el modelo, con un presupuesto declarado de desviacion del 1 % en norma de Frobenius. El resultado, segun el autor, es que el modelo "escucha de verdad" las instrucciones del system prompt.

El modelo base es un MoE multimodal (pipeline image-text-to-text) con etiquetas qwen4_moe, vision y multimodal, orientado a conversacion y generacion de imagen-texto. El repositorio declara 56.376.690.560 parametros reales en safetensors, aunque el nombre comercial indica 35B-A3B (35 mil millones totales, 3 mil millones activos), una discrepancia que conviene tener en cuenta. El repo ocupa 118,4 GB y acumula 5482 descargas y 11 likes desde su creacion el 24 de noviembre de 2026.

La relevancia actual es doble: por un lado, ofrece una version GGUF lista para inferencia local de un modelo MoE multimodal de gran tamano; por otro, introduce una tecnica de "reparacion" de pesos que no cuenta con validacion independiente en la informacion disponible y que debe tratarse con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (etiqueta qwen4_moe), con componentes hc_attn_up, hc_ffn_up y ssm_conv1d segun el registro de reparacion |
| Parametros totales | 56.376.690.560 (safetensors); nombre comercial 35B |
| Parametros activos | 3B (indicado en el nombre A3B); no disponible el desglose oficial |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (BF16 como referencia; el autor recomienda una cuantizacion NVFP4 externa de jan1k) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo); modelo base en GGUF y safetensors |
| Tamano del repositorio | 118,4 GB |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-11-24 |
| Ultima actualizacion | 2026-12-10 |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de la familia Qwen4, con modulos de atencion y FFN etiquetados como hc_attn_up y hc_ffn_up, ademas de capas ssm_conv1d, lo que sugiere una hibridacion entre atencion y componentes de tipo state space. El nombre A3B implica 3 mil millones de parametros activos por token sobre un total nominal de 35B, aunque el recuento real en safetensors asciende a 56,4 mil millones, cifra que no cuadra con el nombre y que el autor no explica en la model card.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion declarada por LuffyTheFox es el algoritmo Genesis: un procedimiento de reconstruccion estadistica que corrige pesos saturados, desajustes de escala, deriva de media, bloques cero no dispersos y espectros de pesos distorsionados, operando en una base tensorial "normalized-sylvester-walsh-hadamard" y preservando el conocimiento aprendido dentro de un presupuesto del 1 % en norma de Frobenius. El autor cita como referencia parcial el paper arXiv:2605.29843. No hay evidencia independiente publicada sobre la eficacia de este procedimiento.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte multimodal declarado.
- Modo thinking controlable mediante reasoning_effort (xhigh, high, low, off) y preserve_thinking; enable_thinking=False equivale a desactivar el razonamiento.
- Razonamiento multi-paso en modo thinking.
- Soporte multilingue declarado: ingles, chino y otros idiomas (multilingual).
- Uso previsto para roleplay e instrucciones en lenguaje natural, segun el autor.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de audio.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener dialogos multi-turno con un system prompt personalizado, y el autor afirma que Genesis mejora la adherencia a las instrucciones del sistema, lo que resulta util para asistentes con personalidad fija.
- Roleplay y escritura creativa: la model card indica explicitamente que las instrucciones naturales en lenguaje humano funcionan bien para roleplay, con plantillas de system prompt proporcionadas por el autor.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede emplearse para describir, resumir o extraer informacion de capturas, diagramas y documentos escaneados.
- Razonamiento con control de coste: el parametro reasoning_effort permite usar modo off o low para respuestas rapidas y xhigh para tareas complejas, ajustando latencia y calidad en el mismo despliegue.
- Despliegue en estaciones de trabajo con GPU de consumo: el autor documenta configuracion para RTX 3060 de 12 GB con offload de pesos MoE a CPU, lo que permite ejecutar el modelo en hardware modesto.
- Experimentacion en investigacion de cuantizacion: el repo sirve como banco de pruebas para comparar tecnicas de reparacion de pesos (Genesis) frente al modelo base, dado el registro detallado de tensores reparados.
- Atencion al cliente con contexto multimodal: combinando texto e imagenes de productos o incidencias, el modelo puede gestionar conversaciones con adjuntos visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas; solo presenta el registro de reparacion con valores de escala, saturacion sigmoide y deriva de Wasserstein por tensor, que no son benchmarks de calidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo GGUF ocupa 118,4 GB, por lo que la inferencia completa en BF16 requiere un entorno con al menos esa capacidad o cuantizaciones adicionales.
- El autor documenta una configuracion funcional en RTX 3060 de 12 GB: forzar el maximo de capas MoE en CPU, offload de GPU al maximo, seed 42 y MoE Expert Cache de 4096.
- GPU recomendadas: no disponibles de forma oficial; por tamano, A100 80 GB o H100 resultan adecuadas para ejecucion completa, y GPU de consumo con offload para cuantizaciones reducidas.
- Cabe en GPU de consumo: si, segun el autor, en RTX 3060 12 GB con offload parcial a CPU.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI. No se documenta vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Uncensored-Genesis | 56,4B reales (3B activos) | no disponible | Apache 2.0 | GGUF | Reparacion Genesis, multimodal |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B nominales (3B activos) | no disponible | Apache 2.0 | GGUF | Modelo base sin reparar |
| Qwen4-35B-A3B-Genesis-Hadamard-NVFP4-GGUF (jan1k) | 35B nominales (3B activos) | no disponible | no disponible | GGUF NVFP4 | Cuantizacion NVFP4 recomendada por el autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La tecnica Genesis no cuenta con validacion independiente ni con benchmarks publicados; las afirmaciones del autor sobre mejora de adherencia a instrucciones no estan contrastadas.
- Existe una discrepancia entre el nombre comercial (35B) y el recuento real de parametros (56,4B), lo que puede inducir a error al planificar recursos.
- El modelo se presenta como "uncensored", lo que implica posibles respuestas sin filtros de seguridad; no es adecuado para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones de fidelidad publicadas.
- Idiomas documentados limitados a ingles, chino y multilingue generico; el castellano no se menciona explicitamente.
- No se documenta soporte de tool calling, lo que limita su uso en pipelines agenticos que dependan de function calling.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la estabilidad del proceso de reparacion de pesos.
- El repositorio tiene muy poca traccion (11 likes) y un unico mantenedor, con riesgo de falta de soporte a largo plazo.
- El autor indica que no planea publicar cuantizaciones adicionales por limitaciones de disco e internet, lo que reduce las opciones de despliegue ligero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizacion NVFP4 recomendada: https://huggingface.co/jan1k/Qwen4-35B-A3B-Genesis-Hadamard-NVFP4-GGUF
- Paper de referencia: https://arxiv.org/pdf/2605.29843
- System prompt base: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Base.txt
- System prompt profundo: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Deep.txt
- Discord del autor: https://discord.gg/SZ5vacTXYf
- Contacto: luffythefox@mail.ru
