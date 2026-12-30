# mundasuto/Qwen3.5-4B-SGWealth-v2-NoTeacher-LoRA

## Resumen

Qwen3.5-4B-SGWealth-v2-NoTeacher-LoRA es un adaptador LoRA de la librería PEFT, publicado por el usuario mundasuto, que especializa el modelo base Qwen/Qwen3.5-4B en el dominio de la gestión de patrimonios privados en Singapur (private wealth), cumplimiento regulatorio y abstención ante preguntas trampa (hallucination abstention). El adaptador ocupa unos 163 MiB en formato safetensors y se entrenó con SFT y DPO sobre el benchmark propio SGWealthBench v2.0 (600 preguntas), sin utilizar salidas de un modelo maestro externo.

La relevancia de esta versión radica en que su entrenamiento es completamente teacher-free: 2.421 pasos de SFT desplegados (unrolled) más una pasada de DPO con 160 pares de preferencias. Según la model card, eleva el rendimiento del Qwen3.5-4B sin ajustar desde un 60,67 % hasta un 78,67 % en el conjunto completo de 600 preguntas, manteniendo un 86,67 % en el subconjunto v2 de 300 ítems y un 95,0 % en abstención ante trampas.

El modelo está orientado a uso conversacional con RAG y tool use (function calling), con soporte para etiquetas think (modo de razonamiento) que el autor recomienda desactivar por defecto en la configuración de vLLM (`enable_thinking: false`). El adaptador se distribuye con licencia Apache-2.0 y está pensado para cargarse sobre el Qwen3.5-4B en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32, alpha=64) sobre un modelo base transformer tipo Qwen3.5 (arquitectura exacta del base no detallada en la model card) |
| Parametros totales | Adaptador 163 MiB; modelo base 4B (4 mil millones de parametros) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No indicado para el adaptador; el autor publica versiones del modelo base en BF16, AWQ 4-bit y GGUF |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); se recomienda BF16 para el base |

## Arquitectura y entrenamiento

El adaptador añade un LoRA de rango 32 y alpha 64 sobre el modelo Qwen/Qwen3.5-4B. Según la model card, el entrenamiento consistió en 2.421 pasos de SFT "unrolled" más una pasada DPO con 160 pares de preferencias, todo ello sin usar salidas de un modelo maestro externo (de ahí "NoTeacher"). Esto contrasta con la variante Qwen3.5-4B-SGWealth-v2-LoRA, que sí utiliza ejemplos graduados de un modelo de 35B.

El dataset de entrenamiento no está descrito en detalle en la model card más allá de referenciar el benchmark mundasuto/SGWealthBench v2.0 (600 preguntas) y las categorías de sus tags: fine-tuning en dominio financiero, cumplimiento regulatorio, tool use, RAG y abstención ante trampas. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF adicional.

## Capacidades

- Generación de texto en formato conversacional para el dominio de banca privada y gestión de patrimonios en Singapur.
- Tool calling / function calling: la model card incluye un ejemplo de despliegue en vLLM con `--enable-auto-tool-choice` y el parser `qwen3_coder`.
- Integración con RAG: los benchmarks evalúan "Gold Chunk Hit" (tasa de acierto del fragmento correcto), lo que indica uso previsto con recuperación aumentada.
- Abstención ante preguntas trampa: capacidad entrenada explícitamente mediante DPO y evaluada en la métrica "Trap Safety" (95,0 %).
- Cumplimiento regulatorio: orientado a consultas con requisitos de MAS, ABS, SDIC, CPF Board y SGX, entre otros.
- Capacidad multilingüe limitada a inglés y chino.
- Modo de razonamiento mediante etiquetas think (la model card recomienda `enable_thinking: false` en vLLM).

## Casos de uso

- Asistente de atención a clientes de banca privada: el adaptador responde consultas sobre productos de inversión y patrimonio en inglés y chino, con capacidad de gestión multi-turno y de llamar a funciones (tool use) para consultar datos de cuenta.
- Chatbot de RAG sobre documentación regulatoria: los resultados de "Gold Chunk Hit" (93,8 %) lo hacen adecuado para pipelines de recuperación sobre textos normativos de MAS, ABS o CPF Board antes de generar la respuesta.
- Validación de cumplimiento en flujos operativos: puede utilizarse como primer filtro para detectar consultas que requieren abstención o derivación a un humano (métrica Trap Safety del 95,0 %).
- Generación de resúmenes financieros: el "Exact Table" del 90,0 % sugiere que puede emplearse para extraer y formatear tablas de datos financieros en informes resumidos.
- Sacar conclusiones sobre tablas y productos de inversión: gracias al tool calling y al parser qwen3_coder, el adaptador puede integrarse en agentes que consulten catálogos o APIs antes de responder.
- Educación financiera en entornos internos: los equipos pueden desplegar el adaptador sobre el Qwen3.5-4B en vLLM o PEFT para pruebas de concepto a bajo coste (163 MiB de adaptador).

## Benchmarks y rendimiento

Datos de la model card (SGWealthBench v2.0, 600 preguntas):

| Modelo / pista | Tamano | Full 600 (5-turn tools) | Nuevo v2 (300) | MAS CRM | Exact Table | Trap Safety | Gold Chunk Hit |
|---|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B sin ajustar | 4B | 60,67 % | 55,67 % | 33,5 % | 89,3 % | 41,7 % | 67,8 % |
| Qwen3.5-4B-SGWealth-v2-NoTeacher-LoRA | 4B | 78,67 % | 86,67 % | 72,5 % | 90,0 % | 95,0 % | 93,8 % |
| Qwen3.5-4B-SGWealth-v2-LoRA (con maestro) | 4B | 82,17 % | 86,67 % | 84,5 % | 92,1 % | 93,3 % | 96,0 % |
| Qwen 4 35B-A3B (MoE) vía OpenRouter | 35B total / 3B activos | 80,33 % | 80,67 % | 79,5 % | 89,3 % | 56,7 % | 89,2 % |

No se han publicado resultados de benchmarks externos adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador añade poco peso (163 MiB), pero el modelo base de 4B en BF16 requiere aproximadamente 8 GB de VRAM; en cuantización AWQ 4-bit del base, alrededor de 3-4 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más para BF16; RTX 4090 o A100/H100 son válidas para producción y throughput alto; GPUs con 4 GB (por ejemplo RTX 3050) pueden ejecutar la versión AWQ 4-bit o GGUF.
- Despliegue: la model card proporciona un ejemplo con vLLM (multi-LoRA con `--max-lora-rank 32`) y con PEFT (`PeftModel` y `Qwen3_5ForConditionalGeneration`). El autor publica también versiones GGUF (compatible con Ollama/Mac) y AWQ 4-bit del modelo base, pero la model card no detalla procedimientos específicos de llama.cpp o TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (SGWealthBench Full 600) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-SGWealth-v2-NoTeacher-LoRA (este) | 4B | no disponible | 78,67 % | Apache-2.0 | Hugging Face, 27 descargas |
| Qwen3.5-4B-SGWealth-v2-LoRA | 4B | no disponible | 82,17 % | no indicado en la informacion | Hugging Face |
| Qwen 4 35B-A3B (MoE) | 35B totales / 3B activos | no disponible | 80,33 % | no indicado en la informacion | OpenRouter |
| Qwen/Qwen3.5-4B (base sin ajustar) | 4B | no disponible | 60,67 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un adaptador LoRA: requiere cargar el modelo base Qwen/Qwen3.5-4B y no es autónomo; la versión BF16 completa o las cuantizaciones AWQ/GGUF las publica el autor por separado.
- Entrenado solo en inglés y chino; no hay garantía de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación reducido (métrica Trap Safety del 95,0 % en el benchmark propio), pero no eliminado: sigue siendo un modelo de 4B y las respuestas regulatorias o financieras deben validarse.
- La model card declara explícitamente que es una release de investigación independiente, sin afiliación con MAS, ABS, SDIC, CPF Board, SGX ni entidades financieras; no debe usarse como fuente de cumplimiento normativo en producción sin revisión humana.
- Los resultados de benchmark proceden del propio autor sobre un dataset propio (SGWealthBench), sin evaluación externa independiente; interpretar el "86,67 %" como referencia interna.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y las dependencias deben cumplir con sus propias licencias.
- El modo de razonamiento (etiquetas think) está presente en el base; el autor recomienda desactivarlo para el caso de uso previsto, lo que puede afectar a tareas complejas de razonamiento.
- Modelo con muy poca tracción (27 descargas, 0 likes), por lo que el soporte y la validación comunitaria son escasos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-NoTeacher-LoRA
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset/benchmark SGWealthBench: https://huggingface.co/datasets/mundasuto/SGWealthBench
- Variante BF16 completa: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2
- Variante AWQ 4-bit: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-AWQ-4bit
- Variante GGUF: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-GGUF
- Variante LoRA con maestro (Track B): https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-LoRA
