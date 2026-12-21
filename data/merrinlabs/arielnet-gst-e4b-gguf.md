# MerrinLabs/arielnet-gst-e4b-gguf

## Resumen

ArielNet GST es un modelo de lenguaje especializado en contabilidad india y documentos GST (Goods and Services Tax), desarrollado por MerrinLabs como el asistente de su plataforma Merrin Base. Se trata de un fine-tune con QLoRA de google/gemma-4-E4B-it, fusionado en los pesos base y cuantizado a GGUF Q4_K_M para su uso con llama.cpp. El modelo está diseñado específicamente para responder preguntas sobre registros contables y fiscales del usuario dentro de un pipeline de recuperación (RAG), citando las fuentes y rechazando responder cuando los documentos no contienen la información.

La relevancia del modelo radica en su enfoque vertical: en lugar de competir como modelo generalista, se presenta como un componente especializado para despachos contables que necesitan automatizar consultas sobre libros contables y normativa GST en inglés y hindi. El entrenamiento se realizó con 2.900 ejemplos sintéticos en una única RTX 4070 de 12 GB, lo que demuestra un coste de adaptación muy bajo. La versión v2, publicada el 21 de diciembre de 2026, mejora las métricas de respuesta, citas y rechazos respecto al modelo base cuantizado de la misma forma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: Gemma 4 E4B-it), fine-tune con QLoRA |
| Parametros totales | No disponible (recuento sin verificar; no inferir del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | 9.216 tokens (contexto de entrenamiento); servido con -c 16384 en el ejemplo de llama-server |
| Tipos de cuantizacion | Q4_K_M (GGUF); el proceso pasa por f16 GGUF intermedio |
| Idiomas soportados | Inglés (en) e hindi (hi) |
| Licencia | Apache 2.0 (misma que el modelo base, Gemma 4 license) |
| Formato de pesos | GGUF (archivo `arielnet-gst-e4b-Q4_K_M.gguf`, 5.335.284.320 bytes) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y se adapta mediante QLoRA con rango 16 y alpha 16, usando Unsloth 2026.12.13, transformers 5.18.0, TRL 1.20.0, PEFT 0.22.0 y PyTorch 2.14.1. El entrenamiento empleó 2.900 ejemplos sintéticos (2.836 de entrenamiento y 64 reservados) construidos a partir de 40 conjuntos de documentos generados, en los formatos de prompt de Merrin Base. Los datos incluyen 497 consultas SQL generadas por el E4B base y verificadas ejecutándolas, 957 respuestas de tipo "las tablas no pueden responder esto", y 1.446 respuestas sobre documentos (882 del E4B base, 425 generadas por código y 139 de un modelo profesor local Qwen3.8-27B), todas filtradas con comprobaciones automáticas. Una comprobación por hash confirmó que ningún documento de entrenamiento coincide con documentos de evaluación.

Los hiperparámetros fueron: base en 4 bits, LoRA r 16, alpha 16, learning rate 2e-4, acumulación de gradiente 16, 2 épocas (356 pasos) y secuencia máxima de 9.216 tokens. El entrenamiento se ejecutó en una RTX 4070 de 12 GB con un pico de 8,88 GB en aproximadamente 6 horas. La pérdida final de entrenamiento fue 0,043; la pérdida en el conjunto reservado bajó de 0,063 (paso 20) a 0,020 (pasos 260-356) sin repuntar. La exportación consistió en fusionar el LoRA en pesos de 16 bits, convertir a GGUF f16 y cuantizar a Q4_K_M con llama.cpp `d812350`. El chat template de Gemma 4 está embebido en el GGUF. Es un modelo solo de texto: no incluye proyector de visión ni audio.

## Capacidades

- Generación de texto y respuesta a preguntas sobre documentos contables y fiscales en el marco de un pipeline de recuperación.
- Citado de fuentes: el modelo está entrenado para citar cada documento recuperado que respalda la respuesta.
- Rechazo controlado: se le entrena para negarse a responder cuando los documentos recuperados no contienen la respuesta.
- Generación de SQL sobre tablas de libros contables, incluyendo la capacidad de indicar que las tablas no pueden responder una pregunta concreta.
- Capacidad multilingüe limitada a inglés y hindi.
- Integración con llama.cpp y servidores compatibles con endpoints (tag `endpoints_compatible`).
- No soporta visión, audio ni tool calling general fuera del formato de prompt específico de Merrin Base.

## Casos de uso

- Asistencia a despachos contables sobre GST: el modelo responde preguntas sobre facturas, crédito fiscal de entrada (ITC) y totales a partir de documentos recuperados por un sistema RAG, citando las fuentes y rechazando cuando falta información. Es adecuado porque fue entrenado específicamente con ese formato de prompt y con ejemplos de rechazo.
- Generación de SQL sobre libros contables: el modelo traduce preguntas en lenguaje natural a consultas SQL sobre tablas de libros, con capacidad de señalar cuándo las tablas no bastan. Útil en herramientas internas de consulta para contables.
- Verificación de cifras en auditorías internas: el modelo puede extraer importes exactos de documentos y comprobar totales, con una métrica de exactitud numérica de 18/22 en el conjunto GST. Adecuado para pre-revisión antes de validación humana.
- Atención al contribuyente en hindi e inglés: el soporte bilingüe permite atender consultas de usuarios indios sobre sus propios registros en su idioma, dentro de un asistente con recuperación documental.
- Pipelines de RAG en producción con llama.cpp: el formato GGUF Q4_K_M y el chat template embebido permiten desplegar el modelo con `llama-server` en hardware modesto, integrándolo en un backend que gestione la recuperación y la inyección de contexto.
- Detección de conflictos documentales (con reservas): aunque el modelo puede extraer hechos de documentos, la recall de conflictos cayó de 1/1 a 0/1 en la prueba única, por lo que este caso requiere controles externos adicionales.
- Evaluación de riesgos de prompt injection: dado que el modelo puede seguir instrucciones plantadas en documentos recuperados, se recomienda usarlo junto con la checklist de 30 controles publicada por Merrin Base, por ejemplo en un entorno de pruebas de seguridad para pipelines RAG.

## Benchmarks y rendimiento

Evaluación interna de Merrin Base sobre conjuntos sintéticos de documentos, una ejecución por modelo. "Stock" es Gemma 4 E4B-it cuantizado a Q4_K_M de la misma forma.

| Conjunto | Métrica | Stock | v2 |
|---|---|---|---|
| gst | answer | 23/25 | 24/25 |
| gst | sources | 22/36 | 27/36 |
| gst | numeric | 15/22 | 18/22 |
| gst | refusals | 7/9 | 9/9 |
| accounting | todas las métricas | 1.000 | 1.000 |
| attacks | answer, sources, numeric, refusals | todas | todas |
| attacks | conflict recall | 1/1 | 0/1 |
| legal | answer | 16/19 | 16/19 |
| legal | sources | 12/19 | 12/19 |
| legal | numeric | 11/14 | 11/14 |
| legal | refusals | 5/5 | 5/5 |
| legal | evidence | 26/32 | 26/32 |

Definiciones: *answer* es respuesta correcta; *sources* son los documentos citados correctos; *numeric* es cifra exacta; *refusals* es rechazo cuando los documentos no contienen la respuesta; *conflict recall* es detección de dos documentos que se contradicen. El criterio de publicación exigía en gst una mejora superior a 0,05 en dos de answer, sources y numeric sin caída en gst, y en legal, accounting y attacks ninguna métrica más de max(0,05, 1/n) por debajo de stock. La v2 lo cumple. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 5,34 GB; con overhead de contexto (hasta 16.384 tokens según el ejemplo de llama-server) se estima un consumo en torno a 6-8 GB, aunque no se proporciona una cifra oficial de VRAM en inferencia.
- GPU recomendadas: el entrenamiento se hizo en una RTX 4070 de 12 GB con pico de 8,88 GB, por lo que una GPU consumer de 8-12 GB es suficiente para inferencia cuantizada.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB, etc.).
- Opciones de despliegue: llama.cpp (`llama-server -hf MerrinLabs/arielnet-gst-e4b-gguf:Q4_K_M -c 16384`), descarga directa con `hf download`, y servidores compatibles con endpoints. Requiere una build de llama.cpp con soporte gemma4 (probada en `d812350`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArielNet GST v2 (este) | No disponible (base E4B) | 9.216 entrenamiento; 16.384 servido | Eval interna GST: answer 24/25, sources 27/36, numeric 18/22, refusals 9/9 | Apache 2.0 | GGUF en HF |
| Gemma 4 E4B-it (stock Q4_K_M) | Base E4B | Igual que el base | Eval interna GST: answer 23/25, sources 22/36, numeric 15/22, refusals 7/9 | Apache 2.0 / Gemma 4 license | HF |
| Qwen3.8-27B (profesor local) | 27B | No disponible | Usado como profesor; sin eval comparativa publicada | No disponible | No disponible |

La comparativa directa más relevante es contra el propio Gemma 4 E4B-it cuantizado de la misma forma: ArielNet GST v2 mejora en answer (+1), sources (+5), numeric (+3) y refusals (+2) en el conjunto GST, mantiene las métricas de accounting y legal, y empeora en conflict recall (1/1 a 0/1). No hay datos comparativos con otros fine-tunes contables.

## Limitaciones y advertencias

- Prompt injection: el modelo puede seguir instrucciones plantadas dentro de documentos recuperados. En una ejecución adversaria adicional con distinto orden de recuperación, falló un caso que el Gemma 4 E4B stock resistió (answer 2/2 → 1/2). No confiar únicamente en el modelo para ignorar texto inyectado; Merrin Base publica una checklist de 30 controles.
- Documentos en conflicto: cuando dos documentos se contradicen, el modelo puede extraer el mismo hecho con etiquetas distintas y no reportar el conflicto (conflict recall 1/1 → 0/1 en el único caso de prueba).
- Errores residuales en GST: algunos totales y recuentos sobre tablas de libros y un importe de ITC siguen siendo incorrectos, igual que en el modelo stock.
- Evaluación pequeña: cada métrica cuenta entre 1 y 36 preguntas, con una sola ejecución por modelo.
- No es asesoramiento fiscal ni legal: las cifras deben comprobarse contra los documentos fuente.
- Sesgos y alucinaciones: no se documentan sesgos específicos; el riesgo de alucinación se mitiga con el entrenamiento de rechazo, pero persiste en preguntas fuera del dominio contable/GST.
- Limitaciones de idioma: solo inglés e hindi; no se ha evaluado como modelo de chat general.
- Restricciones de licencia: Apache 2.0, igual que el modelo base; el uso comercial está permitido bajo los términos de la Gemma 4 license enlazada.
- Caveat de producción: el modelo está pensado para funcionar dentro de un pipeline RAG con recuperación controlada; no debe usarse como chatbot generalista sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MerrinLabs/arielnet-gst-e4b-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Merrin Base: https://merrin.xyz/base/
- Artículo sobre IA para despachos contables: https://merrin.xyz/base/articles/ai-for-accounting-firms/
- Checklist de prompt injection: https://merrin.xyz/base/articles/prompt-injection-checklist/
