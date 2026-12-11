# hksharma2004/citeqa-qwen3-4b-grpo-h1-wc

## Resumen

citeqa-qwen3-4b es un ajuste fino del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario hksharma2004 para la competición White Circle Halo, cuyo objetivo es la generación de respuestas con citas verificables en tareas de question answering sobre documentos (grounded QA). El modelo responde únicamente a partir de las secciones de documento que se le proporcionan y acompaña cada afirmación con una cita textual con formato `[S<n>: "span exacto"]`, de modo que una aplicación puede validar cada cita mediante una simple comparación de cadenas. Cuando la respuesta no está en las secciones, devuelve exactamente la cadena `Not found in the provided documents.`

El modelo tiene 4.022.468.096 parámetros (aproximadamente 4B) y se distribuye bajo licencia Apache 2.0 en formato safetensors para la librería transformers. Está entrenado exclusivamente en inglés y especializado en documentación de software (Kubernetes, PostgreSQL, Django, Python) y páginas de agencias del gobierno estadounidense (CDC, OSHA, FTC). No realiza recuperación propia: el pipeline de RAG debe aportar las secciones numeradas.

Su relevancia radica en que aborda uno de los problemas prácticos más acuciantes de los sistemas RAG en producción, la atribución fiable de respuestas, mediante un entrenamiento en dos fases (SFT con LoRA y GRPO offline) que eleva la precisión con citas verificables del 0,6049 al 0,9228 y reduce la tasa de citas alucinadas del 0,152 al 0,0139, manteniendo prácticamente intactas las capacidades generales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA sobre Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explícita; entrenado con hasta 7 secciones y unos 14.000 caracteres de contexto |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4B parámetros, y se ajusta en dos etapas. La primera es un SFT con LoRA (rango 64, 2 épocas, tasa de aprendizaje 1e-4) sobre el dataset citeqa-sft, compuesto por preguntas generadas por DeepSeek-V4.1-Flash y Qwen3-235B-A22B-2507 a partir de documentación con licencias permisivas, con cada respuesta de referencia validada por un verificador de citas; se incluye además un 15% de respuestas muestreadas del modelo base para preservar sus habilidades generales.

La segunda etapa es un GRPO offline (LoRA rango 32, 1 época, tasa de aprendizaje 1e-5) sobre citeqa-grpo-h1-wc, que contiene 242 prompts difíciles, cada uno con hasta 8 respuestas muestreadas del modelo tras el SFT, conservando únicamente aquellas en las que el modelo SFT obtenía una recompensa media de 0,85 o inferior. La función de recompensa combina el verificador de citas con 0,5 veces la puntuación de cinco políticas de White Circle: afirmación no respaldada, cita que no respalda su afirmación, cita de pasaje completo, rechazo incorrecto y relleno. Ambas etapas se ejecutaron en una única GPU H100 en Modal, y el repositorio de entrenamiento permite reproducir el proceso desde los datasets públicos.

## Capacidades

- Generación de respuestas extractivas con citas verificables: cada afirmación se acompaña de una cita textual con formato `[S<n>: "span exacto"]` que puede validarse por comparación de cadenas.
- Rechazo controlado: cuando la respuesta no está en las secciones proporcionadas, devuelve exactamente `Not found in the provided documents.`
- Question answering sobre documentación técnica y páginas gubernamentales en inglés.
- Conversación multi-turno mediante plantilla de chat (etiqueta conversational).
- Conservación de capacidades generales del modelo base: IFEval 82,0%, MMLU-Pro 57,0%, GSM8K 92,67% y BFCL 92,67%, lo que sugiere razonamiento, matemáticas y tool calling funcionales, aunque no se detallan explícitamente en la model card.
- No realiza recuperación propia: requiere que el pipeline externo aporte las secciones numeradas.

## Casos de uso

- Asistentes de documentación técnica con atribución verificable: el modelo responde preguntas sobre manuales de Kubernetes, PostgreSQL, Django o Python citando el fragmento exacto de la sección correspondiente, y la aplicación puede validar cada cita antes de mostrarla al usuario.
- Sistemas RAG en atención al cliente: integrado tras un recuperador que numere las secciones, el modelo genera respuestas concisas con citas que el operador puede auditar, reduciendo el riesgo de respuestas inventadas.
- Cumplimiento normativo y consulta de políticas: sobre páginas de CDC, OSHA o FTC, el modelo extrae la respuesta con cita textual, lo que facilita la trazabilidad y la auditoría regulatoria.
- Verificación automática de respuestas en pipelines de CI: el formato de cita permite un chequeo por string match, de modo que un test automatizado puede rechazar respuestas con citas inválidas antes de publicarlas.
- Asistentes internos sobre bases de conocimiento: con hasta 7 secciones y unos 14.000 caracteres de contexto, cubre consultas sobre procedimientos y guías internas con rechazo explícito cuando la información no está disponible.
- Generación de respuestas auditables en entornos regulados: la tasa de citas alucinadas del 1,39% y la precisión de rechazo del 100% lo hacen adecuado para flujos donde cada afirmación debe poder rastrearse a una fuente.
- Evaluación de calidad de recuperadores: al medir la precisión con citas verificables sobre secciones recuperadas, sirve como juez o componente de evaluación en experimentos de retrieval.

## Benchmarks y rendimiento

Resultados sobre 108 preguntas retenidas de 41 documentos no vistos en entrenamiento (split test de hksharma2004/citeqa-eval), media de 3 semillas, vLLM, temperatura 0,7, top_p 0,8, top_k 20.

| Medida | Qwen3-4B-Instruct-2507 | citeqa-qwen3-4b |
|---|---|---|
| Precisión con fundamento (respuesta correcta con todas las citas literales, o rechazo correcto) | 0,6049 | 0,9228 |
| Validez de citas (proporción de citas encontradas literalmente) | 0,5965 | 0,9719 |
| Tasa de citas alucinadas | 0,152 | 0,0139 |
| Precisión en preguntas respondibles | 0,5688 | 0,9384 |
| Recall de rechazo | 0,8125 | 0,8333 |
| Precisión de rechazo | 1,0 | 1,0 |
| IFEval (%) | 82,44 | 82,0 |
| MMLU-Pro (%) | 55,0 | 57,0 |
| GSM8K (%) | 93,44 | 92,67 |
| BFCL (%) | 92,83 | 92,67 |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, unos 8 GB de pesos más overhead de activaciones y caché KV; en cuantización de 8 bits, alrededor de 4-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones a partir del tamaño de 4B parámetros; no se publican cifras oficiales).
- GPU recomendadas: H100 o A100 para entrenamiento y despliegue de referencia (el autor entrenó en una H100); para inferencia, RTX 4090, RTX 3090, L40S o A10G son suficientes en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8 bits y en tarjetas con 4-6 GB en 4 bits, siempre que se disponga de pesos cuantizados (no publicados en el repo).
- Opciones de despliegue: transformers (código de ejemplo en la model card), vLLM (usado en la evaluación), text-generation-inference (etiqueta text-generation-inference) y endpoints compatibles; llama.cpp u Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput: no disponibles de forma explícita; al ser un modelo denso de 4B en una H100, se espera un throughput alto, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión con fundamento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| citeqa-qwen3-4b | 4,02B | ~14.000 caracteres de contexto de entrenamiento | 0,9228 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | No disponible | 0,6049 | Apache 2.0 | Hugging Face |
| Alternativas especializadas en citas de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos especializados en grounded QA con citas verificables en la información proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Solo inglés: no soporta castellano ni otros idiomas.
- Dominio restringido: entrenado sobre documentación de software (Kubernetes, PostgreSQL, Django, Python) y páginas del gobierno estadounidense (CDC, OSHA, FTC); el rendimiento fuera de estos dominios no está caracterizado.
- Recall de rechazo de 0,8333, inferior al 0,8958 tras el SFT solo: el GRPO sobre prompts difíciles respondibles hizo al modelo ligeramente más propenso a responder en lugar de rechazar.
- No realiza recuperación propia: depende de que el pipeline externo aporte las secciones numeradas; si el recuperador falla, el modelo no puede compensarlo.
- El verificador comprueba que la cita existe y contiene la respuesta, pero que la frase circundante diga lo que la cita dice solo se entrenó a través de las políticas de White Circle, no mediante verificación directa.
- Riesgo de alucinación residual: tasa de citas alucinadas del 1,39%, no nula.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las licencias de los documentos fuente usados en entrenamiento y las del modelo base.
- Contexto de entrenamiento limitado a unas 7 secciones y 14.000 caracteres; no se documenta el comportamiento con contextos más largos.
- No se publican pesos cuantizados ni cifras de latencia/throughput, lo que complica la planificación de despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-grpo-h1-wc
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset SFT: https://huggingface.co/datasets/hksharma2004/citeqa-sft
- Dataset GRPO: https://huggingface.co/datasets/hksharma2004/citeqa-grpo-h1-wc
- Dataset de evaluación: https://huggingface.co/datasets/hksharma2004/citeqa-eval
- Demo y writeup: https://huggingface.co/spaces/hksharma2004/citeqa
- Repositorio de entrenamiento Halo: https://github.com/whitecircle/halo
