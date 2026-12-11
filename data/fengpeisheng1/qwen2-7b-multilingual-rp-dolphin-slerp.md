# fengpeisheng1/Qwen2-7B-Multilingual-RP-dolphin-slerp

## Resumen

Qwen2-7B-Multilingual-RP-dolphin-slerp es un modelo de lenguaje de 7.615.616.512 parametros (~7,6 mil millones) creado por el usuario fengpeisheng1 mediante la fusion de dos modelos Qwen2-7B preexistentes: maywell/Qwen2-7B-Multilingual-RP y dphn/dolphin-2.9.2-qwen2-7b. No se trata de un entrenamiento desde cero, sino de un merge de pesos con la tecnica SLERP (spherical linear interpolation) aplicada capa a capa mediante la herramienta LazyMergekit. El objetivo declarado por la configuracion es combinar las capacidades multilingues y de roleplay del modelo de maywell con el ajuste instructivo/uncensored del Dolphin 2.9.2 de Cognitive Computations.

El modelo hereda la arquitectura transformer decoder-only de la familia Qwen2, con 28 capas (el rango de capas fusionado es [0, 28]) y un tokenizador multilingue basado en BPE. Al ser un merge, no dispone de una model card propia mas alla de la configuracion YAML del merge y un snippet de uso con transformers; no se documentan datos de entrenamiento adicionales, benchmarks ni evaluaciones.

Su relevancia es limitada y de nicho: se publica como experimento de fusion de pesos orientado a conversacion multilingue y roleplay, con cero descargas y cero likes en el momento de la consulta, y sin licencia declarada. Resulta util como ejemplo practico de merge SLERP con parametros `t` variables por tipo de capa (atencion y MLP) para quienes investigan tecnicas de model merging, pero no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), 28 capas fusionadas |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del Qwen2 base, sin confirmar) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; compatible con cuantizacion estandar via llama.cpp/GGUF, no verificada) |
| Idiomas soportados | No disponible (el modelo base de maywell se declara multilingue, pero no se detalla la lista) |
| Licencia | No disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es el resultado de un merge SLERP entre dos checkpoints Qwen2-7B. La configuracion YAML especifica dos fuentes con `layer_range: [0, 28]`, metodo `merge_method: slerp`, modelo base `maywell/Qwen2-7B-Multilingual-RP` y un parametro `t` dependiente del tipo de modulo: para `self_attn` toma los valores [0, 0,2, 0,35, 0,5, 0,7] y para `mlp` los valores [0,7, 0,5, 0,35, 0,2, 0], con un valor por defecto de 0,35 para el resto de modulos. El `dtype` de salida es bfloat16. Esta interpolacion esferica por capas y por tipo de modulo busca preservar las representaciones de atencion de un modelo y las de MLP del otro en proporciones distintas.

No hay entrenamiento adicional, RLHF, DPO ni ajuste fino posterior al merge. Tampoco se documentan el numero de tokens de entrenamiento de los modelos origen, la composicion del dataset ni innovaciones tecnicas propias. La unica "innovacion" es la receta de merge, generada automaticamente con LazyMergekit, que aplica un gradiente lineal de `t` entre atencion y MLP para mezclar las contribuciones de ambos checkpoints.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de los dos Qwen2-7B base.
- Roleplay y conversacion de personaje, por la influencia de Qwen2-7B-Multilingual-RP.
- Respuestas instructivas y con menor sesgo de rechazo, por la influencia de Dolphin 2.9.2.
- Capacidad multilingue declarada en el nombre del modelo base de maywell, aunque sin lista de idiomas confirmada.
- Soporte de plantilla de chat via `tokenizer.apply_chat_template`, segun el snippet de uso.
- Tool calling / function calling: no disponible (no se documenta).
- Modo thinking, vision o audio: no disponible (no se documenta).
- Razonamiento matematico y generacion de codigo: no evaluado ni documentado.

## Casos de uso

- Experimentacion con model merging: el modelo sirve como referencia reproducible de una receta SLERP con `t` variable por tipo de capa, util para investigadores que estudian como afecta la interpolacion de atencion y MLP al comportamiento final.
- Roleplay y narrativa interactiva: la mezcla con Qwen2-7B-Multilingual-RP lo hace adecuado para prototipos de chatbots de personaje en entornos de ocio, con conversaciones multi-turno.
- Asistente conversacional multilingue de prototipo: para demos internas donde se quiera comparar el comportamiento del merge frente a los modelos origen en varios idiomas.
- Generacion de texto creativo sin filtros agresivos: la influencia de Dolphin 2.9.2 reduce los rechazos, util para escritura de ficcion y guiones en entornos controlados.
- Base para fine-tuning ligero: al ser un checkpoint Qwen2-7B estandar en safetensors, puede servir como punto de partida para LoRA/QLoRA sobre dialogos.
- Evaluacion comparativa de merges: util como linea base en estudios de calidad de merges frente a los dos modelos padres y a otros merges de la comunidad Qwen2.
- Despliegue didactico en local: con ~7,6 B parametros en bfloat16 (~15,2 GB de repo) se puede ejecutar en GPUs de 24 GB con cuantizacion, para talleres y pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16/float16: ~15,2 GB de pesos, mas overhead de activaciones y cache KV; en la practica requiere ~16-18 GB para contexto corto.
- VRAM estimada en cuantizacion 8 bits: ~8-9 GB; en 4 bits: ~5-6 GB (estimaciones teoricas, no verificadas para este merge).
- GPU recomendadas para precision completa: A100 40 GB, H100, L40S, RTX A6000.
- GPU consumer: cabe en RTX 4090 (24 GB) en bfloat16 con contexto moderado; en RTX 3090/4080 (16-24 GB) conviene cuantizar; en GPUs de 8-12 GB solo en 4 bits.
- Opciones de despliegue: transformers (segun el snippet del autor), vLLM, TGI, llama.cpp/Ollama tras conversion a GGUF, y LM Studio.
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2-7B-Multilingual-RP-dolphin-slerp | ~7,6 B | No disponible | No disponible | Hugging Face (0 descargas) | Merge SLERP de dos Qwen2-7B |
| maywell/Qwen2-7B-Multilingual-RP | ~7,6 B | No disponible | No disponible | Hugging Face | Modelo padre, orientado a RP multilingue |
| dphn/dolphin-2.9.2-qwen2-7b | ~7,6 B | No disponible | No disponible | Hugging Face | Modelo padre, instructivo/uncensored |
| Qwen2-7B-Instruct (Alibaba) | ~7,6 B | 131.072 tokens (segun model card oficial de Qwen2) | Apache 2.0 (segun model card oficial) | Hugging Face, ModelScope | Modelo oficial de referencia |

## Limitaciones y advertencias

- No se declara licencia: el uso comercial es incierto y depende de las licencias de los modelos padres (Qwen2 base y los checkpoints de maywell y dphn), que deben verificarse por separado.
- Al ser un merge sin evaluacion, no hay garantia de que las capacidades de los modelos padres se conserven; los merges SLERP pueden degradar coherencia o instruccion.
- Riesgo de alucinacion propio de un modelo de 7 B sin RLHF posterior al merge; no hay datos de evaluacion de fidelidad.
- El modelo Dolphin 2.9.2 esta disenado para reducir rechazos, lo que puede aumentar la probabilidad de contenido sensible o inapropiado; requiere moderacion en produccion.
- Idiomas soportados no documentados: el caracter multilingue se infiere del nombre del modelo padre, no de una evaluacion.
- Longitud de contexto no confirmada para este merge; no asumir la ventana extendida de Qwen2 sin verificar.
- Cero descargas y cero likes: sin validacion comunitaria ni reportes de calidad.
- No se documentan sesgos especificos; al heredar de Qwen2 y Dolphin, es previsible que arrastre sesgos de los datasets originales, no medidos.
- Fecha de creacion futura en los metadatos (2026-12-11), lo que sugiere un artefacto de generacion automatica y refuerza la falta de curacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengpeisheng1/Qwen2-7B-Multilingual-RP-dolphin-slerp
- Modelo padre 1: https://huggingface.co/maywell/Qwen2-7B-Multilingual-RP
- Modelo padre 2: https://huggingface.co/dphn/dolphin-2.9.2-qwen2-7b
- Herramienta de merge LazyMergekit: https://colab.research.google.com/drive/1obulZ1ROXHjYLn6PPZJwRR6GzgQogxxb?usp=sharing
- Repositorio mergekit: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
