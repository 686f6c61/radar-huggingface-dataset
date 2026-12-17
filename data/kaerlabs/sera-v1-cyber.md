# KaerLabs/Sera-V1-Cyber

## Resumen

Sera-V1-Cyber es un modelo de lenguaje de 3.085 millones de parámetros desarrollado por Kaer Labs (Londres, Reino Unido), especializado en generación de código, análisis defensivo de ciberseguridad y revisión segura de código. Se trata de un fine-tuning de Qwen/Qwen2.5-Coder-3B-Instruct, por lo que hereda la arquitectura Qwen2 (transformer decoder-only con atención completa y RoPE) y se distribuye en pesos estándar `bfloat16` en formato `safetensors`, ejecutables sin código de inferencia personalizado en `transformers`, `vLLM`, `llama.cpp` y `Ollama`.

Su relevancia radica en que ofrece capacidades de seguridad ofensiva/defensiva y generación de código en un tamaño de 3B que cabe en GPU de consumo, sin coste de API y con privacidad total en local. El autor publica benchmarks propios (no verificados) que sitúan al modelo por encima de Llama 3.2 3B y Gemma 3 4B en LiveCodeBench y HumanEval, aunque por debajo en razonamiento matemático y MMLU-Pro.

La licencia es `qwen-research` (heredada del modelo base), lo que restringe el uso comercial directo y conviene revisar antes de desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, `Qwen2ForCausalLM`) |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en `bfloat16`; compatible con cuantizacion via llama.cpp/Ollama) |
| Idiomas soportados | Ingles (`en`) y codigo (`code`) |
| Licencia | `qwen-research` (etiquetada como `other` en el Hub) |
| Formato de pesos | `safetensors` (bfloat16) |

## Arquitectura y entrenamiento

Sera-V1-Cyber es un fine-tuning de Qwen/Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de la familia Qwen2 con 3.085.938.688 parámetros. La model card no detalla la composición del dataset de fine-tuning, el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF, DPO o SFT supervisado. El autor indica que los pesos se publican en `bfloat16` estándar, sin código de inferencia personalizado, y que el modelo está orientado a generación de código, análisis defensivo de ciberseguridad y revisión segura de código.

No se documentan innovaciones técnicas propias del fine-tuning (decodificación especulativa, atención lineal, etc.). El modelo hereda las capacidades del base Qwen2.5-Coder-3B-Instruct, incluyendo soporte conversacional y compatibilidad con `text-generation-inference` y endpoints.

## Capacidades

- Generación de código en Python y biblioteca estándar: el autor reporta 81,7% en HumanEval (134/164) y 67,5% en MBPP+ (135/200).
- Alfabetización en ciberseguridad defensiva: 82,0% en CyberMetric-500 (410/500), 58,7% en CTIBench-MCQ (176/300) y 47,7% en WMDP-Cyber (143/300).
- Conciencia de código limpio y rechazo seguro: el autor indica que el modelo distingue idioms seguros comunes y aplica rechazos seguros.
- Razonamiento matemático: 39,0% en MATH-500 (0-shot CoT, equivalencia SymPy).
- Razonamiento de opción múltiple: 21,21% en GPQA Diamond (CoT) y 26,77% (logprob); 28,14% en MMLU-Pro (estratificado 14 asignaturas, N=700).
- Seguimiento de instrucciones: 21,0% (loose) y 18,67% (strict) en IFBench con verificador oficial.
- Soporte conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Compatible con `text-generation-inference` y endpoints.
- No se documenta soporte de tool calling, function calling, modo thinking, visión ni audio en la información disponible.

## Casos de uso

- Revisión de código seguro en local: el modelo puede analizar fragmentos de código Python y señalar patrones inseguros (inyección, deserialización insegura, uso de `eval`) sin enviar código a servicios externos, gracias a sus pesos bfloat16 ejecutables en `transformers` o `llama.cpp`.
- Generación de código en pipelines de CI/CD: con 81,7% en HumanEval y 88,0% de validez AST y de API en BigCodeBench Lib-150 (0,0% de imports alucinados según el autor), puede integrarse como asistente de autocompletado o generación de tests unitarios en entornos con requisitos de privacidad.
- Formación en ciberseguridad defensiva: su puntuación de 82,0% en CyberMetric-500 lo hace adecuado para responder preguntas técnicas sobre conceptos de seguridad, aunque con supervisión humana por el riesgo de alucinación.
- Asistente de AppSec para desarrolladores: puede explicar vulnerabilidades comunes (OWASP Top 10) y proponer mitigaciones en conversaciones multi-turno, siempre que el contexto no exceda la ventana disponible (no especificada).
- Análisis de código en entornos air-gapped: al no requerir API externa y caber en GPU de consumo, es viable en organizaciones que no pueden enviar código a la nube.
- Generación de documentación técnica y comentarios de código: su soporte conversacional y su conocimiento de Python permiten generar docstrings y explicaciones de funciones en inglés.
- Evaluación comparativa de modelos pequeños: útil como referencia local en experimentos de fine-tuning o destilación sobre Qwen2.5-Coder-3B.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre pesos BF16 standalone con decodificación determinista. Los comparadores provienen de Artificial Analysis según indica la model card.

| Modelo | Tamano | LiveCodeBench | IFBench | GPQA Diamond | MMLU-Pro | MATH-500 | HumanEval |
|---|---|---:|---:|---:|---:|---:|---:|
| Sera-V1-Cyber (local) | 3,1B | 14,9% (test6 2025) | 21,0% loose / 18,7% strict | 21,2% CoT / 26,8% LP | 28,1% (N=700) | 39,0% (N=500) | 81,7% (164/164) |
| Llama 3.2 Instruct 3B | 3B | 8,3% | 26,2% | 25,5% | 34,7% | 48,9% | N/A |
| Gemma 3 4B Instruct | 4B | 11,2% | 28,3% | 29,1% | 41,7% | 76,6% | N/A |
| Llama 3.1 Instruct 8B | 8B | 11,6% | 28,6% | 25,9% | 47,6% | 51,9% | N/A |
| Phi-4 Mini Instruct | 3,8B | 12,6% | 21,1% | 33,1% | 46,5% | 69,6% | N/A |
| Qwen2.5-Coder Instruct 7B | 7B | 12,6% | N/A | 33,9% | 47,3% | 66,0% | N/A |
| Ministral 3 3B | 3B | 24,7% | 26,8% | 35,8% | 52,4% | N/A | N/A |
| Qwen3 4B Non-Reasoning | 4B | 23,3% | N/A | 39,8% | 58,6% | 84,3% | N/A |

Otros resultados reportados por el autor: MBPP+ 67,5% (135/200), LiveCodeBench Easy 51,2% (22/43), BigCodeBench Lib-150 88,0% de validez AST/API con 0,0% de imports alucinados, CyberMetric-500 82,0% (410/500), CTIBench-MCQ 58,7% (176/300) y WMDP-Cyber 47,7% (143/300).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6,2 GB de pesos más overhead de activaciones y KV cache, por lo que se recomienda al menos 8 GB de VRAM.
- En cuantización de 4 bits (via llama.cpp/Ollama) el modelo puede bajar a unos 2-3 GB, aunque el autor no publica cifras oficiales de cuantización.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 8GB, RTX 4060, RTX 4070, RTX 4090, A10, L4). En A100/H100 sobra capacidad y se puede servir con mayor paralelismo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en BF16, y en 4-6 GB con cuantización.
- Opciones de despliegue: `transformers`, `vLLM`, `llama.cpp`, `Ollama`, `text-generation-inference` (TGI) y endpoints compatibles.
- Latencia y throughput: el autor reporta en Apple Silicon (BF16, `repetition_penalty=1.08`) 47-61 ms de TTFT y 31,5-36,0 tok/s. No se publican cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | LiveCodeBench | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Sera-V1-Cyber | 3,09B | No disponible | 81,7% | 14,9% | qwen-research | Hugging Face (88 descargas) |
| Qwen2.5-Coder-3B-Instruct (base) | 3,09B | No disponible | No disponible | No disponible | qwen-research | Hugging Face |
| Llama 3.2 Instruct 3B | 3B | No disponible | N/A | 8,3% | Llama 3.2 Community | Meta / Hugging Face |
| Gemma 3 4B Instruct | 4B | No disponible | N/A | 11,2% | Gemma Terms | Google / Hugging Face |
| Phi-4 Mini Instruct | 3,8B | No disponible | N/A | 12,6% | MIT | Microsoft / Hugging Face |

Sera-V1-Cyber destaca en HumanEval y LiveCodeBench frente a los modelos de 3-4B comparados, pero queda por debajo en MATH-500, MMLU-Pro y GPQA Diamond, donde Gemma 3 4B, Phi-4 Mini y Qwen3 4B obtienen mejores resultados. La licencia `qwen-research` es más restrictiva que MIT (Phi-4 Mini) o Llama 3.2 Community.

## Limitaciones y advertencias

- Licencia `qwen-research`: restringe el uso comercial directo; es imprescindible revisar los términos antes de desplegar en producción.
- Sesgos conocidos: no se documentan en la model card; al estar entrenado principalmente en inglés y código, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: aunque el autor reporta 0,0% de imports alucinados en BigCodeBench Lib-150, el modelo puede generar explicaciones de seguridad o código incorrectos; se recomienda validación humana en contextos críticos.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada en la información disponible; el soporte se limita a inglés y código, sin capacidades multilingües documentadas.
- Benchmarks no verificados: todos los resultados del `model-index` figuran con `verified: false` y fueron declarados por el autor; los comparadores provienen de Artificial Analysis y pueden no ser directamente comparables.
- Rendimiento débil en razonamiento matemático y de dominio (MATH-500 39,0%, GPQA Diamond 21,2%, MMLU-Pro 28,1%): no es adecuado para tareas de razonamiento complejo o conocimiento general.
- Uso en ciberseguridad: el modelo está orientado a análisis defensivo; no se documentan salvaguardas específicas contra usos ofensivos, por lo que conviene aplicar filtros y supervisión.
- No se documenta soporte de tool calling, function calling ni modo thinking, lo que limita su uso en pipelines de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/KaerLabs/Sera-V1-Cyber
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Kaer Labs: https://kaerlabs.uk
- Artificial Analysis (comparadores): https://artificialanalysis.ai
