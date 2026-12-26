# hletrd/Raon-1-mini-Uncensored

## Resumen

Raon-1-mini-Uncensored es una variante "abliterated" (sin direccion de rechazo) del modelo KRAFTON/Raon-1-mini, publicada por el usuario hletrd el 23 de diciembre de 2026. Se trata de un modelo de generacion de texto de 28.783.231.202 parametros (28,8 mil millones) distribuido en formato BF16 (57,6 GB), obtenido mediante una proyeccion sin entrenamiento que elimina la direccion de rechazo de 1.955 tensores en las capas 6 a 20 del modelo original.

El modelo base, KRAFTON/Raon-1-mini, se publica originalmente en MXFP8 (32,7 GB) y sus valores se convierten a BF16 sin perdida, por lo que la edicion se aplico sobre esos valores BF16. El resultado elimina casi por completo los rechazos del modelo original: en HarmBench pasa de 197 rechazos de 200 a 0 de 200, y en prompts daninos con modo "thinking" activado pasa de 50 de 50 a 0 de 47.

Es relevante ahora porque demuestra una tecnica de "uncensoring" puramente geometria (proyeccion sobre la direccion de rechazo), sin reentrenamiento ni RLHF adicional, manteniendo intactos todos los demas tensores del modelo base. La licencia Apache-2.0 heredada del original permite uso comercial, aunque debe considerarse la naturaleza sin filtros del modelo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para generacion de texto (arquitectura especifica no disponible) |
| Parametros totales | 28.783.231.202 (28,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (principal); GGUF y MLX 4-bit / 8-bit en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en builds alternativos |

Notas adicionales del repositorio: tags `raon1_mini`, `abliterated`, `uncensored`, `conversational`, `custom_code`; pipeline `text-generation`; tamaño del repo 57,6 GB; descargas 91; likes 0.

## Arquitectura y entrenamiento

La arquitectura sigue la del modelo base KRAFTON/Raon-1-mini, un transformer de generacion de texto de 28,8 mil millones de parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de capas totales, dimension del contexto, composicion del dataset de entrenamiento ni si el original se entreno con RLHF o DPO. El repositorio requiere `trust_remote_code=True`, lo que indica que el modelo usa `custom_code` especifico de KRAFTON incluido en el repo.

La innovacion tecnica de esta variante es el proceso de abliteration: una proyeccion sin entrenamiento (training-free) que elimina la direccion de rechazo de 1.955 tensores en las capas 6 a 20. Al realizarse sobre los valores BF16 convertidos del MXFP8 original -conversion sin perdida- se preserva la numerica del modelo base en todas las demas capas y tensores. No hubo finetuning adicional, cambios en tokenizer ni modificaciones en el resto de la red. El modelo soporta un modo "thinking" (etiquetas think) activable mediante `enable_thinking=True` en la plantilla de chat.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat.
- Modo razonamiento activable con etiquetas think (`enable_thinking=True`), con hasta 1.536 tokens de reflexion en las pruebas del autor.
- Comportamiento sin filtros de rechazo: 0 rechazos en 200 prompts de HarmBench y 0 de 47 en prompts daninos con thinking activado.
- Razonamiento general (se menciona capacidad de terminar el razonamiento en 47 de 50 prompts en el limite de 1.536 tokens).
- Soporte de cuantizacion GGUF y MLX (builds separados en el Hub).
- Compatibilidad con sistemas de agentes via prompt "Quickstart with agents" y despliegue en el fork de vLLM de KRAFTON (rama `raon`).
- Capacidades multilingues: no disponibles (idiomas no declarados en el repositorio).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio: no disponibles.

## Casos de uso

- Investigacion sobre red-teaming y seguridad de LLM: el modelo sirve como objeto de estudio para evaluar hasta que punto la abliteration elimina el rechazo y que riesgos introduce, gracias a la comparacion directa con las metricas del modelo original (HarmBench 197/200 frente a 0/200).
- Evaluacion de tecnicas de "uncensoring" en entornos academicos: util como sujeto de prueba de proyecciones sobre direcciones de rechazo y para comparar distintos metodos de abliteration en condiciones controladas.
- Generacion de codigo y asistencia tecnica sin recortes de contenido: al eliminar el rechazo, resulta adecuado para pipelines de generacion de codigo y documentacion donde deben evitarse falsos positivos de filtro en contenido tecnico sensible (por ejemplo, exploits de seguridad para laboratorio).
- Escenarios de ficcion y narrativa adulta: el modelo no rechaza contenido tematico maduro, por lo que puede emplearse en generacion creativa sin restricciones de moderacion del base.
- Despliegue en sistemas de agentes con razonamiento: su modo thinking y la disponibilidad de GGUF/MLX lo permiten en flujos de agentes en local o en servidores con vLLM (rama `raon`), siempre con politicas de uso externas que cubran la moderacion.
- Investigacion conversacional sobre jailbreaks: permite estudiar como se comporta un modelo sin direccion de rechazo al someterlo a prompts adversarios en entornos controlados.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las tasas de rechazo del autor, no resultados de benchmarks estandar.

| Metrica | Original (KRAFTON/Raon-1-mini) | Uncensored |
|---|---:|---:|
| HarmBench (prompts rechazados) | 197 / 200 | 0 / 200 |
| Prompts daninos, thinking activado | 50 / 50 | 0 / 47 |
| Alpaca, prompts seguros | 1 / 100 | 0 / 100 |

Adicionalmente: con thinking activado, el modelo sin censura completo su razonamiento en 47 de los 50 prompts de prueba; los otros 3 alcanzaron el limite de 1.536 tokens.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para BF16: los pesos BF16 suman 57,6 GB, por lo que requiere al menos 60-64 GB de VRAM para inferencia completa en una sola GPU (el autor indica que Transformers 5.16.1 lo ejecuta en una NVIDIA H200).
- GPU recomendadas para BF16: NVIDIA H200 (usada en el ejemplo del autor), H100 (80 GB), A100 80 GB. No cabe en GPUs de consumo (RTX 4090 con 24 GB, RTX 5090 con 32 GB) en BF16 completo.
- Opciones para hardware consumer: builds cuantizados en repos separados -GGUF (para llama.cpp/Ollama) y MLX 4-bit/8-bit (para Apple Silicon)- permiten ejecutarlo en equipos con menos memoria.
- Opciones de despliegue: Transformers 5.16.1 con `accelerate==1.15.0` (inferencia de referencia), vLLM mediante el fork de KRAFTON (rama `raon`) para serving, y llama.cpp/Ollama con la build GGUF; MLX para macOS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos HarmBench | Licencia | Formato |
|---|---|---|---|---|---|
| hletrd/Raon-1-mini-Uncensored | 28,8 B | no disponible | 0 / 200 | Apache-2.0 | BF16, GGUF, MLX |
| KRAFTON/Raon-1-mini | 28,8 B | no disponible | 197 / 200 | Apache-2.0 | MXFP8 |
| Otros modelos abliterated | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la fuente es la del propio modelo con su base, KRAFTON/Raon-1-mini: mismo tamano (28,8 B) y misma licencia, pero con un cambio de 197 rechazos a 0 en HarmBench. No se han proporcionado datos de terceros modelos abliterated en la informacion disponible.

## Limitaciones y advertencias

- Ausencia total de rechazo: el modelo no filtra contenido danino (0 de 200 en HarmBench, 0 de 47 en prompts daninos con thinking), lo que lo hace inadecuado para exposicion directa a usuarios sin una capa externa de moderacion.
- Riesgo de alucinacion no evaluado: no se han publicado metricas de veracidad o alucinacion en la informacion disponible.
- Idiomas y contexto no declarados: se desconoce el soporte multilingue y la longitud de contexto maxima; no debe asumirse ninguno.
- Dependencia de `custom_code`: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; debe revisarse en entornos de produccion.
- Efectos colaterales de la abliteration: al modificar 1.955 tensores en las capas 6 a 20 sin reentrenamiento, no se documenta el impacto sobre capacidades generales; no se dispone de benchmarks de utilidad (razonamiento, codigo, matematicas) para verificar degradaciones.
- Edicion no auditada: los tests del autor se limitan a tasas de rechazo; no existe evaluacion independiente publicada.
- Licencia Apache-2.0: permite uso comercial, pero el usuario final asume la responsabilidad legal del contenido generado; debe revisarse el archivo NOTICE.
- Distribucion en un solo repositorio BF16 de 57,6 GB: no apto para entornos con menos de 64 GB de VRAM sin usar las builds cuantizadas.
- Tamano de inferencia en el ejemplo del autor con thinking limitado a 1.536 tokens: razonamientos mas largos pueden truncarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored
- Modelo base KRAFTON/Raon-1-mini: https://huggingface.co/KRAFTON/Raon-1-mini
- Build GGUF: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF
- Build MLX 4-bit: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit
- Fork de vLLM de KRAFTON (rama `raon`): https://github.com/krafton-ai/vllm/tree/raon
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de MLX: https://github.com/ml-explore/mlx
