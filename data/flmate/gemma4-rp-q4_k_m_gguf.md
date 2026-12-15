# flmate/gemma4-rp-Q4_K_M_GGUF

## Resumen

gemma4-rp-Q4_K_M_GGUF es un modelo de generacion de texto derivado de Gemma 4 12B, publicado por el usuario flmate en Hugging Face. Se trata de un ajuste fino mediante QLoRA sobre el modelo base coder3101/gemma-4-12B-it-qat-q4_0-unquantized-heretic, entrenado con el subconjunto en chino del dataset CausalLM/Kingfall-Roleplay. El modelo esta orientado especificamente a角色扮演 (roleplay) en chino, con un estilo de escritura que el autor describe como similar a Gemini.

El autor indica que el entrenamiento se realizo en una maquina local con una RTX 5060 de 8 GB de VRAM y 16 GB de RAM, con fines de uso personal. El repositorio distribuye dos artefactos: un archivo GGUF ya fusionado en cuantizacion Q4_K_M y un adaptador LoRA en formato GGUF que puede montarse por separado. El proceso de razonamiento (etiquetas think) esta desactivado por defecto.

Es relevante porque ilustra el ecosistema de ajustes comunitarios sobre modelos Gemma para nichos concretos (roleplay en chino) y porque demuestra que es posible producir adaptaciones funcionales con hardware de consumo, aunque con un alcance y validacion limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 12B; detalles especificos no disponibles) |
| Parametros totales | 12B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF fusionado) y LoRA GGUF separado |
| Idiomas soportados | zh (chino) |
| Licencia | other |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo parte de coder3101/gemma-4-12B-it-qat-q4_0-unquantized-heretic, una variante de Gemma 4 12B con cuantizacion consciente del entrenamiento (QAT) y sin censura ("heretic"). Sobre esa base se aplico un ajuste fino QLoRA utilizando el subconjunto en chino del dataset CausalLM/Kingfall-Roleplay, orientado a conversaciones de roleplay. El autor menciona que el objetivo era obtener un estilo de escritura similar al de Gemini, y que planifico el proceso con ayuda de IA.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, hiperparametros, ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que el entrenamiento se realizo en local con una RTX 5060 (8 GB VRAM) y 16 GB de RAM. El modelo fusionado se distribuye en cuantizacion Q4_K_M, y tambien se ofrece el adaptador LoRA en GGUF para montaje independiente. Las etiquetas think estan desactivadas por defecto en la configuracion de generacion.

## Capacidades

- Generacion de texto en chino orientada a roleplay y conversacion creativa.
- Estilo de escritura descrito por el autor como similar a Gemini.
- Soporte de montaje de LoRA en formato GGUF sobre el modelo base.
- Proceso de razonamiento (etiquetas think) desactivado por defecto; el autor indica que puede activarse o desactivarse segun configuracion.
- Capacidades multilingues: limitadas al chino segun la metadata (idiomas: zh).
- No se menciona soporte de tool calling, function calling, agentes ni vision (el autor indica explicitamente que no se incluye modelo de vision).
- Capacidades de codigo, matematicas o razonamiento avanzado: no documentadas en la informacion disponible.

## Casos de uso

- Roleplay conversacional en chino: el modelo esta ajustado especificamente para mantener personajes y estilo narrativo en chino, con etiquetas think desactivadas por defecto para evitar que el razonamiento interno interfiera en la respuesta visible.
- Generacion de ficcion interactiva: adecuado para historias colaborativas o juegos de texto en chino donde se requiere coherencia de personaje y tono estilistico similar a Gemini.
- Prototipado de asistentes conversacionales en chino con hardware de consumo: al distribuirse en Q4_K_M GGUF, puede ejecutarse en GPUs de 8 GB como la RTX 5060 usada por el autor, con velocidades reportadas de mas de 40 tokens por segundo.
- Experimentacion con LoRA en GGUF: el adaptador separado permite a desarrolladores probar el efecto del ajuste sobre el modelo base sin necesidad de reentrenar, montando o desmontando el LoRA en llama.cpp.
- Evaluacion de estilos de escritura: util para comparar el estilo del ajuste frente al Gemma 4 12B original en tareas de redaccion creativa en chino.
- Base para nuevos ajustes comunitarios: al ser un modelo pequeno y cuantizado, sirve como punto de partida para otros ajustes de roleplay o estilisticos en chino con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es una velocidad superior a 40 tokens por segundo en una RTX 5060 con el modelo completamente cargado en GPU, en cuantizacion Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB en Q4_K_M para un modelo de 12B (el autor lo ejecuta integramente en una RTX 5060 de 8 GB).
- GPU recomendadas: RTX 5060 8 GB (verificado por el autor), RTX 4060 Ti 16 GB, RTX 4070 o superiores; GPUs de datacenter como A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en GPUs con al menos 8 GB de VRAM en Q4_K_M.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y cualquier runtime compatible con GGUF y LoRA GGUF; vLLM y TGI no estan documentados para este repositorio.
- Latencia y throughput estimados: mas de 40 tokens por segundo en RTX 5060 segun el autor; latencia no reportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma4-rp-Q4_K_M_GGUF | 12B | no disponible | Roleplay en chino, estilo Gemini | other | GGUF y LoRA GGUF en Hugging Face |
| coder3101/gemma-4-12B-it-qat-q4_0-unquantized-heretic (base) | 12B | no disponible | Gemma 4 12B QAT sin censura | no disponible | Hugging Face |
| Gemma 4 12B original | 12B | no disponible | Proposito general | licencia Gemma (no confirmada en esta ficha) | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo se entreno para uso personal y no garantiza que satisfaga a otros usuarios.
- Licencia "other": no se especifican los terminos exactos; es necesario revisar el archivo de licencia del repositorio antes de cualquier uso comercial.
- Idioma limitado al chino segun la metadata; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a modelos de 12B ajustados para roleplay, sin benchmarks que lo cuantifiquen.
- El modelo base es una variante "heretic" sin censura, lo que implica que puede generar contenido sensible; no hay filtros documentados.
- No incluye capacidades de vision, tool calling ni agentes segun la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones multi-turno largas.
- El proceso de razonamiento (etiquetas think) esta desactivado por defecto; activarlo puede alterar el estilo de salida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flmate/gemma4-rp-Q4_K_M_GGUF
- Modelo base: https://huggingface.co/coder3101/gemma-4-12B-it-qat-q4_0-unquantized-heretic
- Dataset de entrenamiento: https://huggingface.co/datasets/CausalLM/Kingfall-Roleplay
