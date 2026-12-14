# flintglass/Gemma-4-26B-A4B-PrismTest

## Resumen

Gemma-4-26B-A4B-PrismTest es un ajuste fino mediante LoRA SFT (r=32) del modelo base google/gemma-4-26b-a4b-it, desarrollado por Flintglass Labs y publicado en Hugging Face bajo licencia Apache-2.0. El modelo está especializado en una tarea muy concreta: la generación automática de tests unitarios de casos límite, con énfasis en mutation testing, sobre código Python. Se entrenó exclusivamente con el corpus sintético flintglass/PrismTest-Hard-Corpus, compuesto por tests verificados por mutación, sin comentarios y distribuidos en 14 dominios de ingeniería.

El interés del modelo radica en su especialización extrema: frente al modelo base sin ajustar, mejora la tasa de detección de mutantes ocultos (Clean Mutation Kill Rate) del 26,90 % al 65,05 %, y reduce drásticamente la longitud media de los tests generados (de 49,9 a 21,2 líneas) y el consumo de tokens (de 710,6 a 230,1). Todo ello manteniendo una tasa de falsos positivos del 0 % sobre código limpio. Es una pieza pensada para integrarse en pipelines de agentes de código y flujos de CI/CD orientados a calidad de software.

El modelo se distribuye en formato safetensors BF16 (51,6 GB de repositorio) y cuenta con cuantizaciones GGUF publicadas en un repositorio separado. El idioma soportado declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), ajuste LoRA SFT sobre google/gemma-4-26b-a4b-it |
| Parametros totales | 26B (según el identificador del modelo base; no verificado) |
| Parametros activos | 4B (según el identificador del modelo base; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repositorio principal); GGUF disponible en repositorio separado (tipos concretos no disponibles) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base google/gemma-4-26b-a4b-it, un transformer de tipo mixture-of-experts con 26B parámetros totales y 4B activos según la nomenclatura del identificador (datos no verificados en la información disponible). Sobre ese base se aplicó un ajuste fino LoRA con rango r=32 mediante supervisión (SFT), entrenado exclusivamente con el dataset sintético flintglass/PrismTest-Hard-Corpus.

El corpus de entrenamiento es 100 % sintético y fue generado mediante un pipeline dual-model de oráculos de mutación (google/gemma-4-26b-a4b-it + openai/gpt-oss-120b) bajo licencia Apache-2.0. Los splits de entrenamiento, validación y test usan dominios de ingeniería estrictamente disjuntos y módulos únicos, con los comentarios eliminados mediante tokenize. El checkpoint seleccionado corresponde a la época 2, elegido estrictamente por mejor Clean Mutation Kill Rate en validación (57,25 % sobre 300 módulos). No se dispone de información sobre número de tokens de entrenamiento, uso de RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades

- Generación de tests unitarios de casos límite en Python, con foco en mutation testing.
- Generación de código en general, heredada del modelo base.
- Razonamiento y matemáticas básicas, heredados del modelo base (no evaluados específicamente en la información disponible).
- Soporte de conversación multi-turno (pipeline text-generation, etiqueta conversational).
- Uso como agente de código dentro de flujos automatizados (etiqueta coding-agent).
- Capacidad multilingüe limitada al inglés según la model card.
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Generación automática de tests unitarios en CI/CD: el modelo produce tests de casos límite compactos (media de 21,2 líneas y 230,1 tokens por módulo) que pueden insertarse en pipelines de integración continua para cubrir regresiones sin intervención manual.
- Mutation testing automatizado: con un 65,05 % de Clean Mutation Kill Rate sobre mutantes ocultos, el modelo es adecuado para generar tests que detecten mutaciones sutiles introducidas por herramientas como mutmut o cosmic-ray.
- Agentes de código autónomos: integrado como componente de generación de tests dentro de un agente que recibe un módulo, genera tests, los ejecuta en sandbox y reporta resultados.
- Auditoría de calidad de código legado: dado un módulo sin cobertura, el modelo puede generar una batería inicial de tests de casos límite para elevar la cobertura antes de refactorizaciones.
- Revisión de pull requests: uso como paso previo en un pipeline que exige tests para cada cambio, reduciendo el tiempo de revisión manual.
- Evaluación comparativa de modelos de código: el modelo sirve como referencia especializada en tareas de testing para benchmarking interno frente a modelos generalistas.
- Formación y documentación técnica: generación de ejemplos de tests bien construidos y concisos para guías de estilo o material didáctico.

## Benchmarks y rendimiento

Evaluación sobre PrismTest-Hard (hard_test, n = 500 módulos, 2.000 mutantes ocultos, 4 dominios no vistos), con temperature=0.0, max_tokens=768 y sandbox aislado de Python 3.10. El Clean Mutation Kill Rate está estrictamente condicionado a un 100 % de aprobación en clean_code (0 % de falsos positivos).

| Modelo | Clean Mutation Kill Rate ↑ | All-4 Kill@1 ↑ | Clean Pass Rate ↑ | Avg Test Lines | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/Gemma-4-26B-A4B-PrismTest (Ep 2) | 65,05 % | 49,20 % | 74,00 % | 21,2 | 230,1 |
| google/gemma-4-26b-a4b-it (base sin ajustar) | 26,90 % | 24,20 % | 53,80 % | 49,9 | 710,6 |
| Gemma-4-31B-IT | 64,10 % | 57,60 % | 71,40 % | 41,9 | 578,6 |
| GPT-OSS-120B | 39,60 % | 35,80 % | 41,80 % | 50,2 | 664,3 |
| Qwen3.6-35B-A3B | 33,05 % | 25,60 % | 36,80 % | 64,0 | 768,0 |
| Qwen3.8-27B | 24,30 % | 20,80 % | 40,60 % | 68,7 | 765,7 |
| DeepSeek-V3.2 | 18,10 % | 17,40 % | 32,40 % | 70,7 | 763,1 |

Nota: los baselines frontier de OpenRouter se evaluaron zero-shot sin ajuste fino sobre este corpus. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible de forma verificada; el repositorio ocupa 51,6 GB en safetensors, lo que orienta a un requisito de al menos ~52 GB de VRAM en BF16 para carga completa, sin dato oficial confirmado.
- Cuantizaciones GGUF disponibles en flintglass/Gemma-4-26B-A4B-PrismTest-GGUF, lo que permite reducir el requisito de memoria (tipos concretos no disponibles).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio en BF16 sugiere que no cabe en GPU de consumo sin cuantización.
- Opciones de despliegue: llama.cpp/Ollama vía GGUF; vLLM y TGI no documentados en la información disponible.
- Latencia y throughput estimados: no disponibles. Como referencia indirecta, el modelo genera una media de 230,1 tokens por respuesta en la tarea evaluada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Clean Mutation Kill Rate | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismTest | 26B (4B activos, no verificado) | no disponible | 65,05 % | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| google/gemma-4-26b-a4b-it | 26B (4B activos, no verificado) | no disponible | 26,90 % | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 64,10 % | Apache-2.0 | Hugging Face |
| GPT-OSS-120B | 120B | no disponible | 39,60 % | no disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35B (3B activos) | no disponible | 33,05 % | no disponible | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 18,10 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo está especializado en generación de tests unitarios en Python; su rendimiento en otras tareas de código o lenguajes distintos no está documentado.
- El entrenamiento es 100 % sintético y procede de un único corpus, lo que puede introducir sesgos de distribución hacia los patrones de ese generador.
- El idioma declarado es únicamente inglés; el soporte multilingüe no está garantizado.
- Riesgo de alucinación en la generación de tests: aunque el Clean Mutation Kill Rate está condicionado a 0 % de falsos positivos sobre código limpio en el conjunto de evaluación, no hay garantía fuera de ese dominio.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-26b-a4b-it puede tener sus propios términos que conviene revisar antes de producción.
- El modelo tiene muy pocas descargas (26) y 0 likes en el momento de la ficha; no hay evidencia de uso en producción ni de validación independiente.
- La información sobre longitud de contexto, tokenizador y requisitos de hardware no está disponible en la documentación publicada.
- Las métricas de benchmarks provienen del propio autor y no han sido replicadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismTest
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismTest-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTest-Hard-Corpus
- Corpus relacionado (PrismDiff): https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Corpus relacionado (PrismPatch): https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
