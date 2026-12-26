# Nanthasit/sakthai-context-1.5b-merged-v2

## Resumen

SakThai Context 1.5B Merged V2 es un ajuste fino del modelo base Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario Nanthasit dentro de la familia "SakThai" (House of Sak), orientado a generación de texto conversacional y, en particular, a tool calling y function calling para agentes. El modelo se ha construido mediante la fusión de pesos (merged) a partir de ajustes supervisados sobre datasets propios del autor (sakthai-combined-v6, sakthai-combined-v7 y sakthai-irrelevance-supplement), e incorpora 1.543.714.304 parámetros totales con licencia Apache 2.0.

Su relevancia actual es limitada: la propia model card lo marca explícitamente como DEPRECATED y superseded por la generación "Leak-Checked SakThai" de diciembre de 2026. Los resultados verificados en BF16 de diciembre de 2026 lo sitúan en un 6,0 % de precisión estricta en sakthai-bench-v2 y un 1,4 % de AST en BFCL v3, cifras muy por debajo de las alternativas de la misma familia. Por tanto, es un modelo útil únicamente como referencia histórica o para experimentación sobre el pipeline de fusión, no para producción.

A pesar de su nombre ("context"), la información disponible no documenta una ventana de contexto extendida distinta de la del modelo base, y el modelo solo declara soporte de inglés. Su interés técnico reside en que demuestra un flujo de trabajo reproducible de SFT + merge sobre un modelo de 1,5B con despliegue en CPU, llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo base: Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible (el autor menciona compatibilidad con llama.cpp y Ollama) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers); tags indican compatibilidad con llama.cpp/Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parámetros con atención causal estándar. Sobre esa base, el autor aplica ajuste supervisado (SFT) con datasets propios (sakthai-combined-v6, sakthai-combined-v7 y un suplemento de irrelevancia, sakthai-irrelevance-supplement) y posteriormente fusiona los pesos resultantes, de ahí el sufijo "merged". No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

Los tags del repositorio sugieren que el entrenamiento se ha orientado a conversación, tool calling y function calling, con compatibilidad declarada para inferencia en CPU. No se describen innovaciones técnicas específicas (decodificación especulativa, atención lineal, atención híbrida, etc.). La model card advierte de que la versión ha sido superada por modelos entrenados sobre sakthai-cycle-suite-v1 con comprobación de fugas de datos.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling y function calling en formato JSON.
- Soporte declarado para agentes y llamadas a múltiples herramientas en un mismo turno (multi-tool).
- Inferencia en CPU mediante llama.cpp y Ollama, según los tags del repositorio.
- Compatibilidad con la librería transformers y con text-generation-inference / endpoints compatibles.
- No se documentan capacidades de visión, audio, razonamiento avanzado ni modo "thinking".

## Casos de uso

- Experimentación académica con pipelines de SFT y fusión de pesos sobre modelos de 1,5B: sirve como referencia reproducible para comparar técnicas de merge.
- Prototipado de asistentes conversacionales simples en entornos sin GPU: su compatibilidad con llama.cpp y Ollama permite desplegarlo en portátiles con CPU.
- Evaluación comparativa de tool calling en inglés: útil para reproducir la metodología de SakThai Bench v2 antes de migrar a la generación v8.
- Integración en pruebas unitarias de pipelines de agentes: puede emplearse como modelo de bajo coste para validar formatos de llamada a herramientas.
- Investigación sobre suplementos de irrelevancia: el dataset sakthai-irrelevance-supplement sugiere uso para estudiar cuándo el modelo decide no invocar una herramienta.
- Base educativa: ejemplo práctico de cómo se construye y publica un modelo derivado en el Hub con model-index y benchmarks.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por terceros, aunque marcados como verificados en el model-index):

| Benchmark | Métrica | Valor | Fecha |
|---|---|---|---|
| SakThai Bench v2 | Selection Accuracy | 48,0 % | 2026-12-15 |
| SakThai Bench v2 | Arguments Accuracy | 6,0 % | 2026-12-15 |
| SakThai Bench v2 | Strict Accuracy | 6,0 % | 2026-12-15 |
| Internal tool-call smoke test | multi-tool correctness (pass@3) | 100 % | 2026-07-31 |
| Internal tool-call smoke test | valid JSON rate | 100 % | 2026-07-31 |

La model card añade además resultados en BF16 de diciembre de 2026: 6,0 % strict en sakthai-bench-v2 y 1,4 % AST en BFCL v3. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Con 1,54B parámetros, la inferencia en FP16 ocupa aproximadamente 3,1 GB de pesos (coherente con el tamaño del repo de 3,1 GB), y en cuantizaciones de 4 bits se puede reducir por debajo de 1 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: no se especifican; por tamaño cabe en tarjetas consumer (RTX 3060/4060 en adelante) y en Apple Silicon.
- Cabe en consumer GPU: sí, por tamaño (1,5B), aunque no se describen pruebas formales.
- Opciones de despliegue: transformers, text-generation-inference (tag text-generation-inference), llama.cpp, Ollama y endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto | BFCL v3 AST | bench-v2 sel | Licencia |
|---|---|---|---|---|---|---|
| SakThai Context 1.5B Merged V2 (este) | 1,54B | Pesos completos | No disponible | 1,4 % | 48,0 % | Apache 2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adapter LoRA | No disponible | 65,6 % | 90,6 % | Apache 2.0 (según familia) |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | No disponible | 86,5 % | 86,0 % | Apache 2.0 (según familia) |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | No disponible | 47,6 % | 84,4 % | Apache 2.0 (según familia) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | Pesos completos | 32.768 (modelo base) | No disponible | No disponible | Apache 2.0 |

## Limitaciones y advertencias

- Modelo marcado como DEPRECATED por el propio autor: sustituido por la familia v8/v8.1 con comprobación de fugas de datos.
- Rendimiento de tool calling muy bajo en evaluaciones externas: 1,4 % AST en BFCL v3 y 6,0 % strict en sakthai-bench-v2.
- Riesgo elevado de alucinación y de argumentos incorrectos en llamadas a herramientas.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- La ventana de contexto no está especificada para este ajuste; no debe asumirse mayor que la del modelo base.
- Licencia Apache 2.0: uso comercial permitido, sin restricciones adicionales documentadas.
- No apto para producción en tool calling ni como agente autónomo.
- No se documentan sesgos específicos, pero el modelo hereda los del base Qwen2.5-1.5B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo recomendado 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo recomendado 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Adapter 1.5B recomendado: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Leaderboard Space: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset cycle-suite-v1: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
