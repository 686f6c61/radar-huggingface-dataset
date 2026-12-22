# mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2

## Resumen

Tenet-14B-Qwen3-Unslop-v2 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-14B publicado por el usuario de Hugging Face mr-andrey-isachenko dentro de su proyecto Tenet (tenet-lab). El modelo se presenta como una variante "unslop" orientada a reducir respuestas genéricas y rechazos, con soporte declarado de razonamiento, modo thinking, tool calling, uso agéntico y generación de código. Emplea la arquitectura transformer densa de Qwen3-14B, con 14.768.307.200 parámetros totales.

El modelo se distribuye en safetensors (BF16/FP8) y en una escalera de cuantizaciones GGUF oficiales alojadas en un repositorio compañero (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0). Su relevancia actual radica en que propone un pipeline propio de evaluación y cuantización protegida (receta CKA) para preservar el comportamiento del modelo tras la compresión, algo poco habitual en fine-tunes comunitarios de esta escala.

La licencia es Apache-2.0 y el modelo declara soporte para inglés, chino y ruso. El autor publica además un informe de sistemas con DOI en Zenodo y un repositorio de código abierto (tenet-lab) con CLI, kernels y benchmarks asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, FP8, GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer denso de 14.768 millones de parámetros. El autor declara haber aplicado un pipeline propio denominado Tenet v2 (etiquetas H15, H16, H14+ y H17) que incluye ajuste con GRPO (Group Relative Policy Optimization) y técnicas de "unslop" para reducir rechazos y respuestas genéricas. Los tags del repositorio mencionan además "lancet" y "thinking", lo que sugiere intervenciones sobre subespacios de representación y preservación del modo de razonamiento.

Los conjuntos de datos declarados en la model card son mr-andrey-isachenko/Tenet-Contrast-TriAnchor, mr-andrey-isachenko/Tenet-Unslop-Arena-Bench y mr-andrey-isachenko/Tenet-Incident-SQL-RLVR. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset. El autor publica un informe de sistemas con DOI (10.5281/zenodo.24845085) y un paper v4 con DOI (10.5281/zenodo.24945467) donde se detalla la metodología. Se menciona una receta de cuantización "CKA-protected" para GGUF destinada a preservar la ortogonalidad del subespacio Lancet tras la compresión.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo thinking (etiquetas think).
- Generación de código y tareas de programación.
- Tool calling y function calling (tag "tool-use").
- Uso agéntico y razonamiento multi-paso (tag "agentic").
- Capacidades multilingües declaradas en inglés, chino y ruso.
- Reducción de rechazos y respuestas genéricas ("unslop"), con una tasa declarada de slop y rechazo del 8,33 % en EQ-Bench Creative Writing & Slop.
- Compatibilidad con endpoints y despliegue vía vLLM, llama.cpp, Ollama y LM Studio.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés, chino y ruso con un modo thinking que permite razonar antes de responder; su orientación "unslop" reduce respuestas evasivas o plantillas genéricas.
- Generación de código en producción: el soporte de tool calling y el tag de coding permiten integrarlo en pipelines de CI/CD para generación de parches, revisión de código o llamadas a herramientas externas.
- Agentes autónomos multi-paso: el tag "agentic" y el modo thinking lo hacen adecuado para bucles de razonamiento con llamadas a herramientas, aunque conviene validar el comportamiento en tareas largas dada la ausencia de benchmarks de agencia publicados.
- Análisis de incidentes y SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico en consultas SQL de solo lectura; el autor reporta 6/6 en comprobaciones SQL read-only para la variante CKA-Q4_K_M.
- Escritura creativa controlada: la métrica de slop y rechazo (8,33 %) indica un ajuste orientado a prosa menos formulaica, útil en generación de contenido editorial o narrativo.
- Despliegue en hardware de consumo: las cuantizaciones GGUF oficiales (Q4_K_M, Q5_K_M, Q6_K, Q8_0) permiten ejecutar el modelo en GPUs de consumo y en Mac mediante llama.cpp u Ollama.
- Evaluación comparativa de cuantizaciones: el pipeline Tenet OpenEvals y la receta CKA permiten estudiar el impacto de la cuantización en el comportamiento del modelo, útil para investigadores interesados en compresión de LLM.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals, vLLM; no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,25 |
| IFEval | Instruction-level Strict Accuracy | 0,444444 |
| GSM8K | Strict Match | 0,05 |
| GSM8K | Accuracy | 0,05 |
| GSM8K | Flexible Extract | 0,25 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,083333 |

El autor reporta además puntuaciones de Arena House de 91,67–95,83 HP en variantes GGUF de 4 bits, con 5/10 puertas de release superadas, y una tasa de fuga FP8 del 2,5898 %. Estos datos proceden de la model card y no están verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 30 GB para los pesos (14,77 B parámetros × 2 bytes), más overhead de KV cache.
- VRAM estimada en FP8: aproximadamente 15 GB para los pesos.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 9–10 GB; Q5_K_M y Q6_K en torno a 11–13 GB; Q8_0 en torno a 16 GB.
- GPU recomendadas: A100 40 GB o H100 para BF16; L4, A10G o RTX 4090 para FP8 y cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q4_K_M a Q8_0, y en GPUs de 12–16 GB con cuantizaciones de 4 bits.
- Opciones de despliegue: vLLM (recomendado por el autor para FP8/BF16), llama.cpp, Ollama, LM Studio, text-generation-inference.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-14B-Qwen3-Unslop-v2 | 14,77 B | no disponible | Apache-2.0 | Fine-tune comunitario de Qwen3-14B con pipeline unslop y GGUF CKA |
| Qwen/Qwen3-14B | 14,77 B | no disponible | Apache-2.0 | Modelo base oficial; referencia directa |
| Qwen2.5-14B | 14,7 B | no disponible | Apache-2.0 | Generación anterior de la familia Qwen |
| Llama-3.1-8B | 8 B | no disponible | Llama 3.1 Community | Alternativa de menor tamaño, licencia más restrictiva |

No se dispone de comparativas de rendimiento verificadas frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks declarados (IFEval 0,25 estricto, GSM8K 0,05 estricto) son bajos y no están verificados de forma independiente; conviene validar el modelo en la tarea concreta antes de adoptarlo.
- El modelo es un fine-tune comunitario con 0 likes y 11.624 descargas en el momento de la consulta; la adopción en producción es limitada y el soporte comunitario es escaso.
- La longitud de contexto no está documentada en la información disponible; no debe asumirse la ventana de Qwen3-14B sin verificación.
- El autor advierte de que los cuantizadores automáticos de terceros degradan la ortogonalidad del subespacio Lancet y comprimen uniformemente las puertas del router; recomienda usar solo los GGUF oficiales con protección CKA.
- Riesgo de alucinación no cuantificado; el modo thinking puede incrementar el coste de inferencia y la latencia.
- Licencia Apache-2.0 permite uso comercial, pero el modelo hereda los sesgos y limitaciones del base Qwen3-14B, no evaluados en la información proporcionada.
- Los idiomas declarados son en, zh y ru; el rendimiento en castellano no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Website: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
- Benchmark SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Dataset SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Colección Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- DOI informe de sistemas: https://doi.org/10.5281/zenodo.24845085
- DOI paper v4: https://doi.org/10.5281/zenodo.24945467
