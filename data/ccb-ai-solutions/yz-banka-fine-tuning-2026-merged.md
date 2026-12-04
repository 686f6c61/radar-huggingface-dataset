# ccb-ai-solutions/yz-banka-fine-tuning-2026-merged

## Resumen

yz-banka-fine-tuning-2026-merged es un ajuste fino del modelo Qwen3.5-9B desarrollado por CCB AI Solutions (Burçin Saraç) para responder preguntas sobre documentación interna bancaria en turco. El modelo está especializado en generación aumentada por recuperación (RAG) con fundamentación estricta: responde únicamente a partir de los fragmentos de documento proporcionados, cita cada afirmación con etiquetas del tipo `[Kn]` y rechaza responder cuando la información no está en los documentos. Se trata de la versión fusionada (merge) del adaptador LoRA lora-p4 sobre los pesos base en bf16.

El modelo resuelve un problema concreto: reducir las afirmaciones sin respaldo documental en asistentes de atención al cliente y consultas internas del sector bancario turco. Según la model card, el ajuste reduce las respuestas con afirmaciones no fundamentadas del 17 % al 4 % y acorta la longitud de respuesta de 123 a 55 tokens de media. El razonamiento extendido está desactivado por diseño (`enable_thinking=False`).

Con 9.653 millones de parámetros y licencia Apache 2.0, el modelo se distribuye en formato safetensors (bf16, 19,3 GB en 4 shards) y también está disponible en cuantizaciones GGUF Q8_0 y Q4_K_M. Su ámbito lingüístico declarado es exclusivamente el turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B), con módulo de visión heredado del modelo base |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el ejemplo de despliegue usa `max-model-len 16384` |
| Tipos de cuantizacion | bf16 (principal), GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 19,3 GB), GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer Qwen3.5-9B, sobre el que se aplicó un ajuste fino mediante LoRA (adaptador lora-p4). Esta versión concreta es el resultado de fusionar los 128 pares de matrices del adaptador en los pesos base con la fórmula W + 2·B·A en float32, guardando el resultado en bf16. Se conservaron intactos el config, el tokenizer, la plantilla de chat y la sección de visión del modelo base.

El ajuste se entrenó sobre el dataset ccb-ai-solutions/yz-banka-fine-tuning-2026, orientado a preguntas y respuestas fundamentadas sobre documentos bancarios. El formato de entrenamiento incluye un system prompt específico con seis reglas (uso exclusivo de los fragmentos, prioridad de la norma vigente sobre la derogada, corrección de premisas falsas, cita obligatoria con `[Kn]`, frase de rechazo literal cuando no hay información y límite de 120 palabras). La evaluación se realizó con temperature 0,6, top_p 0,95 y semilla fija por pregunta, comparando contra el modelo base y contra el adaptador original. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de respuestas fundamentadas en fragmentos de documento proporcionados en el contexto, con citación explícita mediante etiquetas `[Kn]`.
- Rechazo controlado: emite la frase literal "Belgelerde bu soruya yanıt verecek bilgi bulunmuyor." cuando los documentos no cubren la pregunta.
- Resolución de conflictos normativos: prioriza la disposición vigente sobre la derogada cuando ambas aparecen en el contexto.
- Corrección de premisas falsas en la pregunta del usuario a partir de la evidencia documental.
- Comprensión y generación en turco, con mejora medida en gramática turca (seneca-trbench: de 82,5 % a 90,8 %).
- Respuestas concisas, limitadas a 120 palabras y con una media de 55 tokens de salida.
- Razonamiento extendido desactivado por diseño; no se recomienda su activación.
- Herencia del módulo de visión del modelo base Qwen3.5-9B, aunque no se documenta su uso en el ajuste.
- No se documenta soporte de tool calling ni de razonamiento multi-paso en la información disponible.

## Casos de uso

- Asistencia interna bancaria sobre normativa: el modelo responde consultas de empleados citando el fragmento exacto (`[Kn]`) de los procedimientos internos, lo que permite auditar cada afirmación contra el documento fuente.
- Atención al cliente con base documental: integrado en un pipeline RAG, gestiona preguntas sobre productos, comisiones y condiciones citando las cláusulas correspondientes y evitando inventar datos contractuales.
- Cumplimiento normativo y auditoría: la reducción de afirmaciones sin respaldo del 17 % al 4 % lo hace adecuado para flujos donde una respuesta inventada tiene consecuencias regulatorias.
- Gestión de documentación con versiones: su regla de priorizar la norma vigente sobre la derogada encaja en repositorios documentales con histórico de versiones y fechas de vigencia.
- Detección de cobertura documental: al devolver la frase de rechazo cuando no hay evidencia, sirve para identificar lagunas en la base de conocimiento y priorizar la creación de nuevos documentos.
- Despliegue en infraestructura limitada: las cuantizaciones GGUF Q4_K_M y Q8_0 mantienen una precisión del 93,7 % y 93,8 % respectivamente en las pruebas del autor, lo que permite servir el modelo en hardware más modesto con llama.cpp.
- Generación de respuestas breves para interfaces conversacionales: con 55 tokens de media por respuesta, reduce coste de inferencia y latencia en comparación con el modelo base (123 tokens).

## Benchmarks y rendimiento

Resultados publicados en la model card. Las comparaciones con el adaptador lora-p4 se realizaron con 695 preguntas de test, 8 fragmentos por pregunta, temperature 0,6, top_p 0,95 y semilla fija; el juez fue Claude Opus 5.5 en evaluación ciega. Los intervalos de confianza al 95 % se calcularon con bootstrap emparejado por pregunta.

| Medición | Modelo base | lora-p4 | Diferencia (puntos, IC 95 %) |
|---|---:|---:|---|
| Juez, dos splits de test (695 preguntas) | 86,9 % | 90,7 % | +3,8 (+1,8 a +5,9) |
| Juez, documentos vistos en entrenamiento (255) | 88,6 % | 93,1 % | +4,5 (+1,6 a +7,6) |
| Juez, documentos nuevos (440) | 85,9 % | 89,3 % | +3,4 (+0,7 a +6,2) |
| Juez, test oculto (233 preguntas, una pasada) | 84,3 % | 90,3 % | +6,0 (+2,1 a +9,9) |
| Comprobaciones de código, dos splits de test | 89,1 % | 94,5 % | +5,5 (+3,0 a +8,1) |
| Respuestas con afirmaciones sin respaldo | 17 % | 4 % | no disponible |
| YZ Saha Testi 2026 RAG, fuera de dominio (100 preguntas) | 70,0 | 72,5 | +2,5 (−4,5 a +9,5) |
| Gramática turca, seneca-trbench (120 preguntas) | 82,5 % | 90,8 % | +8,3 (+0,8 a +15,8) |
| Conocimiento general, Global-MMLU turco (288 preguntas) | 79,5 % | 74,3 % | −5,2 (−9,7 a −0,7) |
| Tokens de salida por respuesta | 123 | 55 | no disponible |

Rendimiento de la versión fusionada frente al adaptador (mismas 695 preguntas, 3 de diciembre):

| Versión | Entorno | Correctas (comprobaciones de código) | Diferencia frente a lora-p4 (IC 95 %) | Mismo resultado | Tokens por respuesta |
|---|---|---:|---|---:|---:|
| lora-p4 (adaptador) | vLLM 0.33.0 | 93,8 % | referencia | — | 55 |
| Modelo fusionado (bf16) | vLLM 0.33.0 | 93,7 % | −0,1 (−0,9 a +0,6) | 99,0 % | 55 |
| GGUF Q8_0 | llama.cpp v1.1.0 | 93,8 % | 0,0 (−1,6 a +1,6) | 95,7 % | 55 |
| GGUF Q4_K_M | llama.cpp v1.1.0 | 93,7 % | −0,1 (−1,9 a +1,6) | 94,7 % | 56 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19,3 GB solo para pesos, más overhead de KV cache y activaciones; se recomienda un mínimo de 24 GB.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en producción con vLLM; L40S o RTX 6000 Ada como alternativas de 48 GB.
- GPU de consumo: el modelo en bf16 no cabe en GPUs de 24 GB o menos con margen suficiente; las cuantizaciones GGUF Q4_K_M (en torno a 6 GB de pesos) y Q8_0 (en torno a 10 GB) sí permiten ejecución en RTX 4090, RTX 3090 o GPUs con 12-24 GB mediante llama.cpp.
- Opciones de despliegue: vLLM (validado en la versión 0.33.0 con `--max-model-len 16384`), llama.cpp (validado en v1.1.0 con los GGUF), transformers con `device_map="auto"` y dtype bfloat16.
- Latencia y throughput: no se publican cifras de latencia ni de tokens por segundo en la información disponible. Sí se conoce la longitud media de salida (55 tokens), lo que reduce el coste por petición frente al modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| yz-banka-fine-tuning-2026-merged | 9,65 B | no disponible (ejemplo con 16k) | Apache 2.0 | RAG fundamentado en turco bancario | Hugging Face, GGUF |
| Qwen/Qwen3.5-9B (base) | 9 B aprox. | no disponible | no disponible | Modelo generalista | Hugging Face |
| yz-banka-fine-tuning-2026-lora | 9,65 B (base) + adaptador | no disponible | Apache 2.0 | Mismo ajuste en formato LoRA | Hugging Face |

La comparación con alternativas de otros autores especializadas en RAG bancario en turco no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Ámbito lingüístico limitado al turco; el rendimiento en otros idiomas no está evaluado.
- Degradación del conocimiento general: Global-MMLU turco baja del 79,5 % al 74,3 % (−5,2 puntos), por lo que no es adecuado como modelo de propósito general.
- Dependencia estricta del formato: los resultados se midieron con un system prompt y una estructura de mensaje de usuario concretos; usarlo con otro formato puede degradar la fundamentación y las citas.
- El razonamiento extendido debe permanecer desactivado (`enable_thinking=False`); activarlo se sale de las condiciones de evaluación.
- Riesgo residual de alucinación: aunque las afirmaciones sin respaldo bajan al 4 %, no desaparecen; en dominios regulados se recomienda verificación humana o comprobaciones automáticas adicionales.
- Variabilidad entre ejecuciones: dos pasadas del mismo adaptador difirieron 0,7 puntos (94,5 % frente a 93,8 %), lo que aconseja no interpretar diferencias pequeñas como mejoras reales.
- El modelo fusionado no supera al adaptador: la diferencia es de −0,1 puntos con solapamiento de resultados del 99,0 %, por lo que la elección entre ambos es operativa, no de calidad.
- La evaluación se apoya en un juez automático (Claude Opus 5.5) además de comprobaciones de código; los porcentajes del juez dependen de ese evaluador.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y de los datos de entrenamiento antes de un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ccb-ai-solutions/yz-banka-fine-tuning-2026-merged
- Adaptador LoRA (modelo principal del trabajo): https://huggingface.co/ccb-ai-solutions/yz-banka-fine-tuning-2026-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de ajuste fino: https://huggingface.co/datasets/ccb-ai-solutions/yz-banka-fine-tuning-2026
- Repositorio con informe, configuración de entrenamiento y resultados por pregunta: https://github.com/ccb-ai-solutions/yz-banka-fine-tuning-2026
- DOI del trabajo: https://doi.org/10.5281/zenodo.24786451
