# Davizig10jojo/qwen2.5-0.5b-sft-v4

## Resumen

`qwen2.5-0.5b-sft-v4` es un ajuste fino supervisado (SFT) del modelo Qwen2.5-0.5B, desarrollado por el usuario Davizig10jojo, orientado a portugués brasileño. Se construye sobre un checkpoint intermedio (`qwen2.5-0.5b-cpt-shard-4`) que recibió entrenamiento continuado (CPT) con aproximadamente 209 millones de tokens en portugués, y después un SFT de una época sobre un mix de 142.802 ejemplos (60,9 millones de tokens, ~98 % portugués y ~2 % inglés).

El objetivo declarado es disponer de un asistente conversacional pequeño que pueda ejecutarse en un móvil de gama media (Moto G34 5G) mediante llama.cpp y PocketPal, con una cuantización Q4_K_M de 398 MB. El modelo tiene 494 millones de parámetros, ventana de contexto de 2048 tokens en entrenamiento y licencia Apache-2.0, aunque el mix de datos incluye una fuente con licencia CC-BY-NC-4.0 que condiciona su uso comercial.

Su relevancia radica en mostrar una receta reproducible de CPT + SFT de bajo coste (una sola GPU T4 con Unsloth) para adaptar un modelo de 0,5B a un idioma distinto del original y a un escenario de despliegue en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (longitud de secuencia de entrenamiento; no se indica ventana nativa ampliada) |
| Tipos de cuantizacion | GGUF Q4_K_M (398 MB); safetensors en fp32/fp16 segun repo |
| Idiomas soportados | Portugues (pt), ingles (en) |
| Licencia | Apache-2.0 (con caveat por datos CC-BY-NC en el mix) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only denso con atención completa y sin mecanismos MoE. Sobre esa base se aplicó primero un CPT en portugués brasileño de unos 209 millones de tokens (shard 4), y después un SFT de una época sobre el mix `Davizig10jojo/SFT-Mix-PT-BR-v4`, compuesto por 142.802 ejemplos y 60,9 millones de tokens, con una proporción aproximada de 98 % portugués y 2 % inglés. La fuente principal del mix es gigaverbo v3 (muestreada), complementada con wiki_chat_pt, Dolci/Aya, Canarim, destilaciones propias filtradas (Blazer V4, Qwen, Nemotron y Kimi/DeepSeek en proporciones pequeñas) y ejemplos de identidad y memoria escritos a mano.

La receta de entrenamiento usa formato ChatML con tokenización multi-turno turno a turno, cálculo de pérdida únicamente sobre la respuesta del asistente y un peso 10x para el token terminador `<|endoftext|>` (id 151643) en la pérdida. Se entrenó con Unsloth en una GPU T4, con learning rate 1e-5, scheduler coseno, warmup del 3 %, batch efectivo 32 (batch 1 con acumulación 32) y secuencia de 2048. La pérdida de validación descendió de 1,3447 a 0,9929 (validación nueva del mix v4, no comparable directamente con la del mix v3). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en portugués brasileño e inglés, con identidad de asistente definida y variada.
- Conversación multi-turno con memoria del contexto inmediato (se verificó que recuerda nombre y ciudad mencionados en el primer turno).
- Respuestas factuales cortas (por ejemplo, capital de Brasil) y aritmética sencilla (47+38=85) verificadas en fp32.
- Terminación controlada de la generación mediante el token `<|endoftext|>` (151643), con 12/12 generaciones correctas en fp32 y 8/8 en llama-cli con la configuración de PocketPal.
- Soporte de plantilla ChatML/Qwen2.5 y stop strings `<|endoftext|>` y `<|im_end|>`.
- Capacidad de ejecución en dispositivo móvil mediante llama.cpp/PocketPal.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso avanzado, visión, audio ni modo de pensamiento.

## Casos de uso

- Asistente conversacional local en móvil: el modelo está entrenado y verificado para ejecutarse en un Moto G34 5G con llama.cpp/PocketPal usando Q4_K_M (398 MB), lo que permite conversaciones en portugués sin conexión y sin coste de API.
- Aplicaciones de chat en portugués brasileño con presupuesto de cómputo mínimo: con 494 millones de parámetros y 2048 tokens de secuencia, es adecuado para respuestas cortas en entornos con poca VRAM o en CPU.
- Prototipado rápido de asistentes de dominio acotado: la receta de CPT + SFT con Unsloth en una T4 sirve como plantilla para adaptar un modelo pequeño a un idioma o a un conjunto de ejemplos propio.
- Educación e investigación sobre ajuste fino de bajo coste: el modelo documenta pérdida de validación, hiperparámetros y verificaciones locales, lo que lo convierte en un caso reproducible para estudiar CPT y SFT en modelos de 0,5B.
- Generación de respuestas factuales breves y tareas simples (capitales, sumas, listas cortas) en entornos embebidos donde no cabe un modelo mayor.
- Evaluación de cuantización GGUF: el checkpoint incluye un Q4_K_M con metadatos de EOS correctos, útil para comparar calidad fp32 frente a cuantizada en un modelo pequeño.
- Base para experimentos de identidad y memoria conversacional: los ejemplos escritos a mano de identidad y memoria permiten estudiar cómo un modelo de 0,5B mantiene persona y contexto en turnos cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento reportados son verificaciones locales cualitativas: 12/12 generaciones terminadas correctamente por el token 151643 en fp32, 8/8 en llama-cli con la configuración de PocketPal, identidad variada sin citar empresa, multi-turno con recuperación de nombre y ciudad, y aciertos en capital de Brasil y en 47+38=85. La pérdida de validación pasó de 1,3447 a 0,9929.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en Q4_K_M (archivo de 398 MB más overhead de contexto); aproximadamente 1-2 GB en fp16 y 2-3 GB en fp32.
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM; el entrenamiento se realizó en una NVIDIA T4.
- Cabe en GPU consumer: sí, en prácticamente cualquier tarjeta moderna (GTX 1050 Ti, RTX 3050, RTX 4090) y también en CPU.
- Despliegue: llama.cpp, PocketPal (móvil), Ollama (si se empaqueta el GGUF), y servidores compatibles con safetensors; el repo está marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles de forma numérica; el autor reporta ejecución funcional en un Moto G34 5G con N Predict limitado a ~200 tokens y temperatura ~0,6, top_p 0,95, top_k 30 y repeat penalty ~1,15.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| qwen2.5-0.5b-sft-v4 | 494 M | 2048 (entrenamiento) | pt, en | Apache-2.0 (datos NC en el mix) | SFT sobre CPT en PT-BR, orientado a móvil |
| Qwen2.5-0.5B (base) | ~494 M | 32K (nativo Qwen2.5) | multilingüe | Apache-2.0 | Modelo original sin ajuste específico en PT-BR |
| SmolLM2-360M | ~360 M | 8K | inglés principalmente | Apache-2.0 | Alternativa pequeña para dispositivo, no enfocada a portugués |
| Gemma 2 2B | ~2,6 B | 8K | multilingüe | Gemma Terms | Mayor tamaño y calidad, requiere más VRAM |

No se dispone de benchmarks comparativos publicados para este checkpoint; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de 0,5B: las recetas largas son débiles y, en decodificación greedy, la generación puede no terminar dentro del límite en algunos prompts.
- Los poemas tienden a ser repetitivos.
- Se ha observado algún desliz factual puntual en el GGUF (por ejemplo, situar la capital en el estado de São Paulo); conviene verificar información importante en otras fuentes.
- Riesgo de alucinación elevado por el tamaño reducido del modelo y por la ventana de contexto de 2048 tokens.
- El mix de datos incluye Canarim con licencia CC-BY-NC-4.0 (uso no comercial), lo que condiciona el uso comercial del modelo aunque la licencia declarada del checkpoint sea Apache-2.0; el autor indica que entró en el mix para uso personal y gratuito.
- Cobertura lingüística limitada a portugués brasileño e inglés; no hay evaluación en otros idiomas.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no es adecuado para pipelines que requieran esas funciones.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción comunitaria ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-sft-v4
- Modelo base intermedio: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-cpt-shard-4
- Dataset del mix de SFT: https://huggingface.co/datasets/Davizig10jojo/SFT-Mix-PT-BR-v4
- Qwen2.5-0.5B original: https://huggingface.co/Qwen/Qwen2.5-0.5B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PocketPal: no disponible
