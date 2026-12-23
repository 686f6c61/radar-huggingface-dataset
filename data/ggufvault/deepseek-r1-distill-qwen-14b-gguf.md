# ggufvault/DeepSeek-R1-Distill-Qwen-14B-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-14B-GGUF es una versión cuantizada en formato GGUF del modelo DeepSeek-R1-Distill-Qwen-14B, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de 14.770 millones de parámetros basado en la arquitectura Qwen2ForCausalLM, obtenido mediante destilación del modelo de razonamiento DeepSeek-R1 sobre la base Qwen2-14B. El modelo está pensado para generación de texto conversacional con capacidades de razonamiento paso a paso (etiquetas think), matemáticas y código.

La relevancia de esta publicación radica en que ofrece pesos cuantizados con K-Quants estáticos (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generados con llama.cpp, lo que permite ejecutar un modelo de 14,77B en hardware local mediante Ollama, llama.cpp, LM Studio, Jan o Open WebUI. El contexto máximo declarado es de 131.072 tokens y la licencia es MIT, lo que facilita su uso tanto académico como comercial.

El repositorio ocupa 39,3 GB e incluye plantilla de chat ChatML compatible con modo razonamiento, heredada del modelo base. La calibración de las cuantizaciones se realizó con un corpus híbrido (bartowski_v6) que combina chat multi-turno, tool calling, matemáticas de cadena de pensamiento y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 14.770.033.664 (14,77B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; el modelo base Qwen2 tiene soporte multilingue, pero no se detalla aqui) |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors en deepseek-ai/DeepSeek-R1-Distill-Qwen-14B) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2 (Qwen2ForCausalLM) con 14,77B de parámetros. No es un modelo MoE: todos los parámetros están activos en cada inferencia. El modelo original DeepSeek-R1-Distill-Qwen-14B se obtuvo destilando el comportamiento de razonamiento de DeepSeek-R1 sobre la base Qwen2-14B, de modo que el modelo resultante hereda la capacidad de generar cadenas de razonamiento antes de la respuesta final (etiquetas think) y la plantilla de chat ChatML de Qwen.

Esta publicación concreta no entrena el modelo, sino que aplica cuantización estática K-Quants mediante llama.cpp. La calibración se realizó con el corpus bartowski_v6, una mezcla estratificada de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5 (chat multi-turno), openai/gsm8k (matemáticas CoT) e iamtarun/python_code_instructions_18k_alpaca (código). Los parámetros de muestreo por defecto del modelo base son temperature=0.6 y top_p=0.95. No se dispone de información sobre el número exacto de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO en esta ficha.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento paso a paso mediante etiquetas think (modo thinking heredado de DeepSeek-R1).
- Razonamiento matemático y resolución de problemas de competición (AIME, MATH-500, CNMO en el modelo base).
- Generación y comprensión de código, incluyendo tareas de programación competitiva (LiveCodeBench, Codeforces) en el modelo base.
- Soporte de tool calling / function calling, reforzado por la composición del corpus de calibración (incluye datos de tool calling).
- Capacidades multilingües: no detalladas en esta model card; el modelo base Qwen2 tiene soporte multilingüe, pero no se especifica la lista de idiomas.
- Contexto largo de hasta 131.072 tokens, útil para documentos extensos y conversaciones largas.
- Compatible con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Asistente de razonamiento local en estación de trabajo: ejecutar el modelo cuantizado en Q5_K_M o Q4_K_M con llama.cpp u Ollama para resolver problemas matemáticos y lógicos sin enviar datos a la nube, aprovechando el modo thinking para mostrar el razonamiento.
- Atención al cliente automatizada: gestionar conversaciones multi-turno con contexto largo (hasta 128K tokens) para mantener el historial de un cliente y consultar documentación extensa en la misma ventana.
- Generación de código en pipelines de desarrollo: integrar el modelo vía API compatible con OpenAI (endpoints_compatible) para autocompletar, revisar o explicar código, con soporte de tool calling para invocar herramientas de CI/CD.
- Análisis de documentos largos: resumir o extraer información de contratos, informes o artículos que superen decenas de miles de tokens gracias a la ventana de 131.072 tokens.
- Prototipado de agentes con razonamiento multi-paso: usar el modo thinking para tareas que requieren planificación y descomposición en subtareas, ejecutando el modelo en local con LM Studio o Jan.
- Educación y tutoría: explicar conceptos matemáticos o de programación paso a paso, mostrando el razonamiento intermedio antes de la respuesta final.
- Evaluación de modelos en investigación: disponer de una referencia cuantizada reproducible (Q8_0 como aproximación cercana al modelo original) para comparar el impacto de la cuantización en tareas de razonamiento.

## Benchmarks y rendimiento

La model card incluye las cifras del modelo base DeepSeek-R1-Distill-Qwen-14B copiadas de la model card oficial, pero la tabla visible en la información proporcionada corresponde a DeepSeek-R1 (671B MoE) y a modelos de referencia como Claude-3.5-Sonnet, GPT-4o, OpenAI o1-mini y OpenAI o1-1217, no a los resultados específicos del modelo destilado de 14B. La segunda tabla (AIME 2024, MATH-500, GPQA Diamond, LiveCodeBench, CodeForces) aparece truncada y solo muestra la fila de GPT-4o-0513. No se han publicado en la información disponible resultados de benchmarks específicos del modelo DeepSeek-R1-Distill-Qwen-14B ni de sus versiones cuantizadas GGUF.

Para referencia, las cifras del modelo DeepSeek-R1 completo (671B, 37B activos) que aparecen en la model card son:

| Benchmark | DeepSeek R1 |
|---|---|
| MMLU (Pass@1) | 90,8 |
| MMLU-Pro (EM) | 84,0 |
| DROP (3-shot F1) | 92,2 |
| GPQA-Diamond (Pass@1) | 71,5 |
| LiveCodeBench (Pass@1-COT) | 65,9 |
| Codeforces (Percentile) | 96,3 |
| AIME 2024 (Pass@1) | 79,8 |
| MATH-500 (Pass@1) | 97,3 |

Estas cifras corresponden al modelo de 671B, no al destilado de 14B, y no deben atribuirse a esta publicación.

## Requisitos de hardware

- VRAM estimada para inferencia (14,77B parámetros): aproximadamente 15,7 GB en Q8_0, 12,5 GB en Q6_K, 10,5 GB en Q5_K_M y 8,9 GB en Q4_K_M, sumando overhead de contexto KV cache (que crece con la longitud de contexto, hasta 128K tokens).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para Q8_0 con contexto largo; RTX 4090 (24 GB) para Q8_0 o Q6_K con contexto moderado; RTX 4080/4070 Ti (16 GB) para Q5_K_M o Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q8_0 y contexto moderado; en GPUs de 16 GB con Q5_K_M o Q4_K_M; en GPUs de 12 GB con Q4_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio declara compatibilidad con endpoints (endpoints_compatible).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-14B-GGUF (esta publicacion) | 14,77B | 131.072 | MIT | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizacion de ggufvault del destilado de R1 sobre Qwen2-14B |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-14B | 14,77B | 131.072 | MIT | safetensors | Modelo base sin cuantizar |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-32B | 32B | no disponible en esta ficha | MIT (segun modelo base) | safetensors | Version mayor del mismo destilado; requiere mas VRAM |
| Qwen2-14B (base) | 14,77B | 131.072 | Apache 2.0 (segun Qwen2) | safetensors | Modelo base sin destilacion de razonamiento |

No se dispone en la información proporcionada de comparativas con otros modelos cuantizados equivalentes (por ejemplo, versiones GGUF de terceros del mismo modelo base) ni de cifras de rendimiento del destilado de 14B frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en esta model card; al tratarse de un destilado de DeepSeek-R1 sobre Qwen2, puede heredar sesgos de ambos modelos base.
- Riesgo de alucinación: el modo thinking puede producir cadenas de razonamiento plausibles pero incorrectas; conviene validar las respuestas en tareas críticas.
- Limitaciones de contexto o idioma: el contexto máximo es de 131.072 tokens, pero el rendimiento efectivo con contextos muy largos no está documentado en esta ficha; la lista de idiomas soportados no está disponible.
- Restricciones de licencia: licencia MIT, lo que permite uso comercial y modificación con atribución; no obstante, conviene revisar las condiciones del modelo base y del modelo Qwen2 subyacente.
- Caveats para producción: la cuantización introduce pérdida de precisión respecto al modelo en safetensors; Q8_0 es la opción más fiel, mientras que Q4_K_M sacrifica calidad por menor VRAM. El contexto largo incrementa el consumo de memoria KV cache. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación.
- La model card advierte de que las variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) están en un repositorio separado y no en este.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-14B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Repositorio de variantes iMatrix iQuants: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-14B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
