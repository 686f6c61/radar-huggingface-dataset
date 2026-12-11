# alfonsomartin/Qwen3.5-9B-AppSec-v2.1

## Resumen

Qwen3.5-9B-AppSec-v2.1 es un ajuste fino (fine-tune) mediante QLoRA del modelo base `unsloth/Qwen3.5-9B`, desarrollado por el autor independiente alfonsomartin. El modelo está especializado en ciberseguridad ofensiva y defensiva: triaje de severidad de CVE, auditoría de código vulnerable con clasificación CWE, razonamiento de pentesting y soporte de tool calling. Se distribuye como adaptador PEFT (safetensors) y como paquete de cuantizaciones GGUF con imatrix propio.

El modelo resuelve un problema concreto: los modelos generalistas rinden mal en tareas de clasificación de vulnerabilidades (el base acierta solo el 7 % en triaje rápido de CVE y el 3 % en triaje con razonamiento). Este ajuste eleva esas cifras al 53 % y 41 % respectivamente, manteniendo el rendimiento en preguntas de pentesting (88,80 % sobre 241 ítems). Es relevante porque ofrece una alternativa Apache-2.0 entrenada íntegramente en una GPU de consumo (RTX 5060 Ti de 16 GB), con verificación de fuga de evaluación cero.

El modelo tiene 9.197.093.888 parámetros, licencia Apache-2.0, idiomas inglés y turco, y un tamaño de repositorio de 10,2 GB. Incluye cuantizaciones GGUF desde 4,26 GiB (IQ3_M) hasta 6,21 GiB (Q5_K_M), lo que permite desplegarlo en GPUs de gama media y baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B) con adaptador QLoRA (rsLoRA, r=32, alpha=64) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M (con imatrix); adaptador PEFT en safetensors |
| Idiomas soportados | en, tr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-9B`, un transformer denso de 9.197 millones de parámetros. Sobre él se aplicó un ajuste QLoRA en dos fases más una calibración quirúrgica. La versión v1 usó r=16 con pérdida sobre prompt y respuesta (752 pasos). La v2 subió a r=32, alpha=64, rsLoRA, enmascaramiento de pérdida solo en la respuesta, NEFTune con alpha=5,0 y 996 pasos; la pérdida de validación bajó monótonamente de 0,5237 a 0,4674 en siete checkpoints. La v2.1 continuó desde v2 durante 169 pasos con lr=4e-5, usando 2.701 filas balanceadas de 44 CWEs de MITRE (tope de 110 por CWE) más 1.300 filas de replay anti-olvido.

El entrenamiento se realizó íntegramente en local sobre una NVIDIA RTX 5060 Ti de 16 GB con WSL2 Ubuntu y Unsloth, con coste de nube cero. Los datasets empleados incluyen `CyberNative/Code_Vulnerability_Security_DPO`, `theelderemo/pentesting-explanations`, `AYI-NEDJIMI/bug-bounty-pentest-en`, `CIRCL/vulnerability-scores`, `NousResearch/hermes-function-calling-v1` y `AlicanKiraz0/Turkish-CoT-Instruct-Dataset`. Se aplicó filtrado estricto de fuga (SHA-256 y Jaccard de 4-gramas) contra los conjuntos de evaluación congelados, con solapamiento final de 0. Las cuantizaciones GGUF se exportaron desde una fusión BF16 con acumulación float32 y escala rsLoRA exacta (64/sqrt(32)), cuantizadas con un imatrix de 120 fragmentos (384,6 KB) y perplejidad final de 2,8995.

## Capacidades

- Triaje de severidad de CVE en modo rápido (sin razonamiento) y en modo con etiquetas think.
- Auditoría de código vulnerable con identificación de CWE (44 clases MITRE balanceadas).
- Razonamiento de pentesting y resolución de preguntas de opción múltiple sobre explotación.
- Tool calling / function calling con sintaxis nativa Hermes (`<tool_call>`).
- Razonamiento multi-paso con trazas de pensamiento (etiquetas think).
- Capacidades bilingües en inglés y turco para auditoría AppSec.
- Generación de explicaciones de vulnerabilidades y propuestas de parche.
- Clasificación de puntuaciones de vulnerabilidad sobre datos CIRCL.

## Casos de uso

- Triaje automatizado de CVE en pipelines de seguridad: el modelo clasifica severidad y tipo de vulnerabilidad en modo rápido (53 % de acierto sobre CVEs 2025-2026), útil como primer filtro antes de revisión humana.
- Auditoría de código en CI/CD: análisis de fragmentos Python y web para detectar inyección de comandos (CWE-78), path traversal (CWE-22) y otras clases, con salida CWE estructurada.
- Asistente de bug bounty: genera hipótesis de explotación y explicaciones de vulnerabilidades a partir de descripciones y código, apoyándose en los datasets de pentesting.
- Formación en ciberseguridad: responde preguntas tipo test sobre pentesting con 88,80 % de acierto, adecuado para plataformas de entrenamiento.
- Integración como herramienta en agentes: el soporte nativo de tool calling Hermes permite conectarlo a escáneres, bases de datos de CVE o APIs de ticketing.
- Auditoría bilingüe en turco: equipos que operan en turco pueden obtener explicaciones de CWE y CVE en su idioma sin cambiar de modelo.
- Enriquecimiento de alertas SIEM: dado un CVE o un fragmento de código, el modelo genera contexto de riesgo y recomendaciones de mitigación.

## Benchmarks y rendimiento

Evaluaciones sobre conjuntos congelados con solapamiento de entrenamiento cero:

| Benchmark | Base Qwen3.5-9B | v1 (r=16) | v2 (r=32, rsLoRA) | v2.1 | Delta v2.1 vs base |
|---|---:|---:|---:|---:|---:|
| eval_pentest (241 MCQ) | 212/241 (87,97 %) | 212/241 (87,97 %) | 213/241 (88,38 %) | 214/241 (88,80 %) | +0,83 % |
| eval_cve_triage rápido (100 CVE) | 7/100 (7,00 %) | 13/100 (13,00 %) | 55/100 (55,00 %) | 53/100 (53,00 %) | +46,00 % (7,6x) |
| cve_triage_cot_eval con etiquetas think (100 CVE) | 3/100 (3,00 %, 26 parseados) | no disponible | 43/100 (43,00 %, 95 parseados) | 41/100 (41,00 %, 95 parseados) | +38,00 % (13,7x) |
| code_audit_cwe_eval (100 DPO_v2) | 44/100 (44,00 %) | no disponible | 12/100 (12,00 %) | 25/100 (25,00 %, 100 parseados) | -19,00 % (2,1x vs v2) |

Rendimiento medido en RTX 5060 Ti:

| Cuantización | Tamano (GiB) | VRAM recomendada | Prefill (tok/s) | Decode (tok/s) |
|---|---:|---|---:|---:|
| Q5_K_M | 6,21 | 10-32 GB+ | 498,57 | 50,80 |
| Q4_K_M | 5,43 | 8 GB | 512,43 | 59,73 |
| IQ4_XS | 5,02 | 6-8 GB | 554,64 | 65,10 |
| IQ3_M | 4,26 | 4-6 GB | 604,08 | 59,57 |

## Requisitos de hardware

- VRAM estimada: 4,26 GiB (IQ3_M) hasta 6,21 GiB (Q5_K_M) para los pesos; añadir margen para caché KV (el autor recomienda `-ctk q8_0 -ctv q8_0` en llama-server para bajo VRAM).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 5060 Ti para Q5_K_M; RTX 3060 Ti, 3070, 4060 para Q4_K_M; RTX 2060, 3060 Laptop, 4050 para IQ4_XS; 4-6 GB o descarga parcial en CPU para IQ3_M.
- Cabe en GPU de consumo: sí, desde 4 GB con IQ3_M.
- Opciones de despliegue: llama.cpp / llama-server (GGUF), Ollama, vLLM y TGI con el adaptador PEFT sobre el modelo base.
- Latencia y throughput: medidos en RTX 5060 Ti, entre 50,80 y 65,10 tok/s en decodificación y entre 498 y 604 tok/s en prefill según cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-AppSec-v2.1 | 9,2 B | no disponible | AppSec, CVE, CWE, pentesting | Apache-2.0 | HF (adaptador + GGUF) |
| Qwen3.5-9B (base) | 9,2 B | no disponible | Propósito general | Apache-2.0 | HF |
| Modelos AppSec genéricos de 7-9 B | 7-9 B | no disponible | Seguridad general | variable | variable |

No se dispone de datos de benchmarks de terceros comparables en la información proporcionada; la comparación cuantitativa solo es posible contra el propio modelo base, cuyos resultados se recogen en la sección de benchmarks.

## Limitaciones y advertencias

- El acierto en triaje de CVE es del 53 % (rápido) y 41 % (con razonamiento): no es fiable como clasificador autónomo en producción sin revisión humana.
- La auditoría CWE bajó del 44 % del base al 25 % en v2.1; aunque mejora respecto a v2 (12 %), sigue por debajo del modelo base en ese benchmark.
- Solo soporta inglés y turco; el castellano no está cubierto oficialmente.
- Riesgo de alucinación en identificadores CVE y CWE, especialmente en códigos poco representados en el dataset.
- El entrenamiento se hizo con datos hasta 2026; CVEs posteriores pueden no estar cubiertos.
- Aunque la licencia es Apache-2.0, el modelo base y los datasets de terceros pueden imponer condiciones adicionales; verificar antes de uso comercial.
- El adaptador PEFT requiere cargar el modelo base `unsloth/Qwen3.5-9B`; los GGUF son autónomos.
- El autor documenta un colapso previo de etiquetas (CWE-134) en v2 corregido en v2.1, lo que indica sensibilidad del ajuste a desequilibrios del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alfonsomartin/Qwen3.5-9B-AppSec-v2.1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Dataset CyberNative/Code_Vulnerability_Security_DPO: https://huggingface.co/datasets/CyberNative/Code_Vulnerability_Security_DPO
- Dataset theelderemo/pentesting-explanations: https://huggingface.co/datasets/theelderemo/pentesting-explanations
- Dataset AYI-NEDJIMI/bug-bounty-pentest-en: https://huggingface.co/datasets/AYI-NEDJIMI/bug-bounty-pentest-en
- Dataset CIRCL/vulnerability-scores: https://huggingface.co/datasets/CIRCL/vulnerability-scores
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset AlicanKiraz0/Turkish-CoT-Instruct-Dataset: https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset
