# ggufvault/gemma-4-12B-i1-GGUF

## Resumen

GGUF cuantizado del modelo google/gemma-4-12B, preparado por ggufvault con cuantización IQ4_XS ponderada mediante Importance Matrix (imatrix). Se trata de una variante multimodal "unified" de la familia Gemma 4, con 11.907.350.576 parámetros (aproximadamente 11,96B), pensada para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El repositorio incluye un único archivo GGUF de 6,88 GB junto con el `imatrix.dat` usado para la calibración.

El modelo base es Gemma 4 12B Unified, que combina capacidades de texto, visión y audio (etiquetas `image-text-to-text` y `any-to-any`), además de un modo de razonamiento con etiquetas think. La cuantización IQ4_XS reduce el peso a unos 4,25 bits por peso, permitiendo ejecutar un modelo de casi 12B en GPUs de consumo con 8-12 GB de VRAM, a costa de una pérdida de precisión no cuantificada en la model card del repositorio.

Es relevante ahora porque permite probar localmente el modelo Gemma 4 12B Unified en hardware asequible, manteniendo el formato de turnos de Gemma 4 y compatibilidad con el ecosistema de inferencia local más habitual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`) |
| Parámetros totales | 11.907.350.576 (≈11,96B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha del repositorio; el modelo base reporta resultados en MRCR v2 a 128k |
| Tipos de cuantización | IQ4_XS (imatrix, ~4,25 bpw); cuantizaciones estándar K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repositorio separado ggufvault/gemma-4-12B-GGUF |
| Idiomas soportados | no disponibles (la model card no lista idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

El repositorio es una cuantización del modelo base google/gemma-4-12B, cuya arquitectura declarada es `Gemma4UnifiedForConditionalGeneration` (familia `gemma4_unified`). No se proporcionan detalles sobre el número de capas, dimensión oculta, tipo de atención ni si emplea atención lineal o híbrida. El modelo base es multimodal (texto, imagen y audio) y soporta razonamiento con etiquetas think.

La cuantización se realizó con llama.cpp usando ponderación por Importance Matrix (imatrix), con el tensor `kaggle_27b_q8` como referencia. El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se detallan datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento mediante etiquetas think (heredado del modelo base).
- Capacidades multimodales: procesamiento de imagen y audio (etiquetas `image-text-to-text` y `any-to-any`; benchmarks de visión y audio en el modelo base).
- Generación de código y matemáticas (resultados de LiveCodeBench v6, Codeforces ELO, AIME 2026 en el modelo base).
- Soporte de tool calling / function calling, reflejado en el formato de turnos de Gemma 4 y en la calibración con datos de herramientas.
- Capacidades de agente y razonamiento multi-paso (benchmark Tau2 en el modelo base).
- Capacidades multilingües: el modelo base reporta MMMLU 83,4%, aunque la lista de idiomas no está disponible.
- Contexto largo: el modelo base reporta MRCR v2 8 needle 128k con 43,4% de acierto.

## Casos de uso

- Asistente local de texto en estación de trabajo: con 6,88 GB de pesos IQ4_XS cabe en GPUs de 8-12 GB y permite conversaciones multi-turno con el formato de turnos de Gemma 4 en llama.cpp u Ollama.
- Generación de código asistida en el editor: la calibración incluye datos de código y el modelo base obtiene 72,0% en LiveCodeBench v6, por lo que es adecuado para autocompletado y explicación de código en LM Studio o Jan.
- Razonamiento matemático de apoyo: la calibración incluye GSM8K y el modelo base reporta 77,5% en AIME 2026 sin herramientas, útil para resolución de problemas paso a paso con etiquetas think.
- Análisis de documentos con imágenes: el modelo base es multimodal (MMMU Pro 69,1%, OmniDocBench 0,164), por lo que puede usarse para extracción de información de capturas o páginas escaneadas en pipelines locales.
- Agentes con tool calling: el modelo base obtiene 69,0% en Tau2 y el formato de turnos soporta llamadas a herramientas, adecuado para prototipos de agentes en Open WebUI o llama.cpp serve.
- Procesamiento de audio: el modelo base reporta CoVoST 38,5 y FLEURS 0,069, por lo que puede emplearse en transcripción o comprensión de audio en entornos locales.
- Evaluación comparativa de cuantizaciones: el repositorio incluye `imatrix.dat` y etiqueta `eval-results`, útil para comparar IQ4_XS frente a las K-quants estándar del repositorio hermano.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base google/gemma-4-12B antes de cuantizar. No se han publicado resultados de benchmarks de la versión IQ4_XS en la información disponible.

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 77,2% | 82,6% | 85,2% | 67,6% |
| AIME 2026 no tools | 77,5% | 88,3% | 89,2% | 20,8% |
| LiveCodeBench v6 | 72,0% | 77,1% | 80,0% | 29,1% |
| Codeforces ELO | 1659 | 1718 | 2150 | 110 |
| GPQA Diamond | 78,8% | 82,3% | 84,3% | 42,4% |
| Tau2 (media de 3) | 69,0% | 68,2% | 76,9% | 16,2% |
| HLE no tools | 5,2% | 8,7% | 19,5% | - |
| BigBench Extra Hard | 53,0% | 64,8% | 74,4% | 19,3% |
| MMMLU | 83,4% | 86,3% | 88,4% | 70,7% |
| MMMU Pro | 69,1% | 73,8% | 76,9% | 49,7% |
| OmniDocBench 1.5 (menor mejor) | 0,164 | 0,149 | 0,131 | 0,365 |
| MATH-Vision | 79,7% | 82,4% | 85,6% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% | - |
| CoVoST | 38,5 | - | - | - |
| FLEURS (menor mejor) | 0,069 | - | - | - |
| MRCR v2 8 needle 128k | 43,4% | 44,1% | 66,4% | 13,5% |

## Requisitos de hardware

- VRAM/RAM mínima estimada para IQ4_XS: ~8,4 GB según la tabla del repositorio (archivo de 6,88 GB más overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080/4090 (16-24 GB) para mayor contexto y velocidad; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más; en 8 GB puede requerir reducir la longitud de contexto o usar offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama serve`), Ollama, LM Studio, Jan, Open WebUI; el repo declara compatibilidad con `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 4 12B Unified (IQ4_XS, este repo) | 11,96B | no disponible (base reporta 128k en MRCR v2) | apache-2.0 | GGUF en Hugging Face |
| Gemma 4 26B A4B | no disponible | no disponible | no disponible | modelo base en Hugging Face |
| Gemma 4 31B | no disponible | no disponible | no disponible | modelo base en Hugging Face |
| Gemma 3 27B (no think) | no disponible | no disponible | no disponible | modelo base en Hugging Face |

Los modelos comparables de la misma familia muestran mejor rendimiento en los benchmarks del modelo base (por ejemplo, MMLU Pro 85,2% en 31B frente a 77,2% en 12B Unified), a cambio de mayor tamaño y requisitos de memoria. No se dispone de comparativas con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización IQ4_XS introduce pérdida de precisión respecto al modelo base; no se publican métricas de degradación en la model card.
- Riesgo de alucinación inherente a modelos de lenguaje; los benchmarks del modelo base muestran un HLE no tools de solo 5,2%, lo que indica limitaciones en tareas de conocimiento muy exigentes.
- La lista de idiomas soportados no está disponible; aunque el modelo base reporta MMMLU 83,4%, no se garantiza cobertura de idiomas concretos.
- La longitud de contexto del modelo cuantizado no está declarada en el repositorio; el rendimiento en contexto largo del modelo base (MRCR v2 128k: 43,4%) es moderado.
- Licencia apache-2.0 declarada en el repositorio; conviene verificar las condiciones del modelo base google/gemma-4-12B antes de uso comercial en producción.
- El repositorio solo contiene IQ4_XS; para otras cuantizaciones hay que acudir a ggufvault/gemma-4-12B-GGUF.
- No se han publicado resultados de evaluación específicos de la versión cuantizada pese a la etiqueta `eval-results`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-12B-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Repositorio de K-quants estándar: https://huggingface.co/ggufvault/gemma-4-12B-GGUF
- Archivo IQ4_XS: https://huggingface.co/ggufvault/gemma-4-12B-i1-GGUF/resolve/main/gemma-4-12B.i1-IQ4_XS.gguf
- Archivo imatrix.dat: https://huggingface.co/ggufvault/gemma-4-12B-i1-GGUF/resolve/main/imatrix.dat
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
