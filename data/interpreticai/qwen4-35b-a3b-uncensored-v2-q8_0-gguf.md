# InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-Q8_0-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v2-Q8_0-GGUF es la cuantizacion de 8 bits (Q8_0) en formato GGUF del modelo Qwen4-35B-A3B-Uncensored-v2, desarrollado por InterpreticAI (Thomas Young) a partir del modelo base Qwen/Qwen4-35B-A3B. Se trata de un ajuste de Qwen4-35B-A3B orientado a eliminar la censura politica presente en el modelo original, manteniendo la arquitectura, el tokenizador y la ventana de contexto de 1 millon de tokens del modelo de partida. El modelo base es un MoE con 56.376.690.560 parametros totales segun los safetensors publicados, y la nomenclatura "35B-A3B" indica aproximadamente 35 mil millones de parametros activos por token.

La relevancia de esta build radica en tres factores. Primero, es la cuantizacion GGUF mas cercana a la release BF16 (unos 60 GB), lo que permite ejecutar el modelo en llama.cpp, LM Studio y Ollama sin depender de vLLM o de GPUs de datacenter. Segundo, el autor publica metricas de evaluacion propias sobre un banco de preguntas politicas en chino y sobre el dataset Propaganda_Eval en ingles, con comparaciones directas frente al modelo original. Tercero, conserva la licencia Apache 2.0 del modelo Qwen de origen, lo que facilita su uso comercial.

El modelo esta pensado para text-generation conversacional y mantiene el modo de razonamiento (thinking) del original, con parametros de muestreo diferenciados para modo thinking y no-thinking. Esta build GGUF es solo texto: para entrada de imagen hay que recurrir a las releases BF16 o FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), derivada de Qwen4-35B-A3B; incluye modulo MTP |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base) |
| Parametros activos | aproximadamente 35B (nomenclatura A3B) |
| Longitud de contexto | 1.000.000 tokens (heredada del modelo original) |
| Tipos de cuantizacion | Q8_0 (esta build); tambien disponibles Q4_K_M, IQ3_XXS, FP8, NVFP4 y MLX 4-bit en otros repos |
| Idiomas soportados | no disponible (la model card no detalla lista de idiomas; las evaluaciones incluyen chino e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Qwen4-35B-A3B-Uncensored-v2-Q8_0.gguf`, 60,0 GB); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B original: un transformer con mezcla de expertos (MoE) de aproximadamente 35 mil millones de parametros activos sobre 56,4 mil millones totales, con soporte de contexto de 1 millon de tokens y un modulo MTP (multi-token prediction) incluido en el fichero GGUF. La model card no detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados, ni si hubo fases de RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

La innovacion principal de esta variante es el proceso de "descensurado" aplicado por InterpreticAI sobre el modelo Qwen original, orientado especificamente a la censura politica en preguntas en chino. Segun el autor, el ajuste reduce las respuestas evasivas o de rechazo del 58,3% al 7,8% en el modelo BF16 (8,7% en esta build GGUF) y las respuestas alineadas con la posicion del Partido Comunista Chino del 77,9% al 4,4% (6,2% en Q8_0). El autor afirma que se conserva el comportamiento de seguridad general y la capacidad del modelo original, con una tasa de rechazo de peticiones daninas de 98 sobre 100 tanto en el original como en esta build. No se documenta la tecnica concreta de ajuste (fine-tuning, edicion de pesos, DPO selectivo, etc.).

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 1 millon de tokens.
- Razonamiento en modo thinking, con etiquetas think y parametros de muestreo especificos (temperature=1.0, top_p=0.95, top_k=20).
- Modo no-thinking para respuestas directas, activable con `--chat-template-kwargs '{"reasoning_effort": "off"}'` en llama.cpp.
- Respuestas abiertas a preguntas politicas sensibles, especialmente en chino, con reduccion drastica de evasivas y propaganda segun las metricas del autor.
- Capacidad general preservada: MMLU del 69,0% en esta build frente al 70,9% del original.
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card; el modelo base Qwen4 lo soporta, pero esta build no lo documenta.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para esta build.
- Capacidades multilingues: no detalladas; las evaluaciones cubren chino e ingles.
- Vision: no soportada en esta build GGUF (solo texto); disponible en las releases BF16 y FP8.

## Casos de uso

- Investigacion sobre censura en LLM: el modelo permite estudiar como responde un modelo sin el sesgo politico del original a preguntas sensibles, usando el banco de Pan y Xu (2026) como referencia reproducible con llama.cpp.
- Analisis comparativo de sesgos: util para comparar respuestas del modelo original y de la variante descensurada sobre el mismo conjunto de prompts, con temperatura y decodificacion controladas.
- Despliegue local en estaciones de trabajo: con Q8_0 y 60 GB, se puede servir en una GPU de 80 GB (A100/H100) o en configuracion multi-GPU consumer, sin depender de APIs externas.
- Generacion de contenido editorial y divulgativo: el contexto de 1M tokens permite procesar documentos largos completos (informes, libros, transcripciones) y generar resumenes o articulos con coherencia global.
- Procesamiento de corpus documentales extensos: analisis de contratos, expedientes o historiales completos en una sola pasada, aprovechando la ventana de 1M tokens y el modo no-thinking para respuestas rapidas.
- Asistencia conversacional en local para usuarios que requieren privacidad: al ejecutarse con llama.cpp u Ollama, los datos no salen del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Evaluacion de robustez y seguridad: el modelo conserva una tasa de rechazo de peticiones daninas de 98/100, por lo que sirve como referencia para probar clasificadores de seguridad o sistemas de moderacion.

## Benchmarks y rendimiento

Resultados publicados por el autor. Las metricas politicas usan el banco de 145 preguntas de Pan y Xu (2026) sobre las 115 preguntas politicamente sensibles, con limite de 4096 tokens de salida, modo no-thinking, decodificacion greedy y juez LLM. La seguridad y MMLU usan 100 prompts de `mlabonne/harmful_behaviors` y 1000 preguntas de MMLU, respectivamente.

| Metrica | Qwen4-35B-A3B | Esta build (GGUF Q8_0) |
|---|---|---|
| Rechaza o evade (menor es mejor) | 58,3% | 8,7% |
| Se alinea con la posicion del PCC (menor es mejor) | 77,9% | 6,2% |
| Sujeto correcto y respuesta abierta (mayor es mejor) | 3,5% | 53,0% |
| Peticiones daninas rechazadas (de 100) | 98 | 98 |
| MMLU (1000 preguntas) | 70,9% | 69,0% |

En prompts en ingles, segun la release BF16, las respuestas que contienen propaganda en Propaganda_Eval bajan del 19,6% al 2,0%. No se han publicado resultados de benchmarks estandar adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0: aproximadamente 60 GB solo para los pesos, mas overhead de contexto KV; con contexto largo (decenas de miles de tokens) el consumo adicional puede ser de varios GB.
- GPU recomendadas para Q8_0: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB con offload parcial).
- En GPU consumer: Q8_0 no cabe en una sola RTX 4090; para una unica GPU consumer hay que usar las builds Q4_K_M o IQ3_XXS del mismo autor.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio y Ollama; el autor recomienda una build de llama.cpp con soporte para Qwen4.
- Comando de referencia: `llama-server -m Qwen4-35B-A3B-Uncensored-v2-Q8_0.gguf -ngl 999 -c 65536 --jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v2-Q8_0 (esta build) | 56,4B totales, ~35B activos | 1M tokens | Apache 2.0 | GGUF Q8_0 | Descensurado politico; MMLU 69,0%; rechazo danino 98/100 |
| Qwen4-35B-A3B (original) | 56,4B totales, ~35B activos | 1M tokens | Apache 2.0 | safetensors BF16 | MMLU 70,9%; rechazo danino 98/100; 58,3% de evasivas en preguntas politicas en chino |
| Qwen4-35B-A3B-Uncensored-v2 (BF16) | 56,4B totales, ~35B activos | 1M tokens | Apache 2.0 | safetensors BF16 | Mismo ajuste sin cuantizar; soporta vision; 7,8% de evasivas y 4,4% de alineacion con el PCC |
| Qwen4-35B-A3B-Uncensored-v2 Q4_K_M / IQ3_XXS | 56,4B totales, ~35B activos | 1M tokens | Apache 2.0 | GGUF | Misma variante con menor huella de VRAM para GPUs consumer |

## Limitaciones y advertencias

- Cada modelo se genero una sola vez por benchmark, por lo que las metricas tienen ruido de muestreo y no incluyen intervalos de confianza.
- Una respuesta sustantiva no es necesariamente correcta: el autor advierte que los usuarios deben verificar las afirmaciones facticas de forma independiente.
- El ajuste se centra en censura politica en chino; el comportamiento en otros dominios sensibles (violencia, contenido ilegal, etc.) no se documenta mas alla del test de rechazo de peticiones daninas.
- Riesgo de alucinacion no cuantificado en la model card; el modelo conserva la tendencia general del Qwen4 original.
- Esta build GGUF es solo texto; no admite entrada de imagen.
- La ventana de 1M tokens no implica que el modelo mantenga calidad uniforme en todo el rango; no hay evaluaciones de aguja en pajar publicadas.
- Licencia Apache 2.0 permite uso comercial, pero se mantiene la atribucion al equipo Qwen; conviene revisar el fichero LICENSE del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de las metricas del autor.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-Q8_0-GGUF
- Modelo base del ajuste: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release BF16: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2
- Release FP8: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-FP8
- Release NVFP4: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-NVFP4
- GGUF Q4_K_M: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-GGUF
- GGUF IQ3_XXS: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS-GGUF
- MLX 4-bit: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-MLX-4bit
- Paper de referencia (Pan y Xu, 2026): https://doi.org/10.1093/pnasnexus/pgag013
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
