# eqlx-ai/eqlx-Guard-Fast-Small

## Resumen

eqlx-Guard-Fast-Small es un modelo compacto de clasificación de tokens (token-classification) desarrollado por eqlx-ai, especializado en dos tareas de protección de datos y seguridad: la detección y redacción de información personal identificable (PII) conforme a las normativas KVKK (Turquía) y GDPR (UE), y la detección de prompt injection y jailbreak. Está orientado al turco como idioma principal, con soporte de inglés, y se distribuye en formato ONNX para inferencia en CPU.

El modelo nace de una destilación con destilación de logits en línea del modelo profesor eqlx-ai/eqlx-Guard-Fast (basado en jhu-clsp/mmBERT-base, v3.1) hacia jhu-clsp/mmBERT-small, compartiendo exactamente el mismo tokenizador de 256K. Con 268,9 MB en FP16, es 2,2 veces más pequeño que el modelo base y, según la model card, iguala o supera al profesor en los benchmarks clave de PII KVKK y seguridad en turco, con una latencia P50 de 17,1–19,6 ms en CPU para prompts cortos.

Su relevancia actual radica en que permite desplegar un guardrail de PII y seguridad en entornos con recursos limitados (CPU, sin GPU) manteniendo métricas de F1 superiores a 0,95 en detección de PII y de 0,96 en detección de riesgo en el benchmark TurkishGuardBench v1, con una tasa de falsos positivos muy baja (0,0133 o inferior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (mmBERT-small, sucesor de ModernBERT) |
| Parametros totales | No disponible de forma explícita; el modelo base jhu-clsp/mmBERT-small tiene 22 capas y dimensión oculta de 384 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (por defecto recomendado) e INT8 dinámico selectivo (solo MatMul) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (eqlx_guard_fast.fp16.onnx, eqlx_guard_fast.int8.onnx), tokenizer.json, tokenizer_config.json |
| Pipeline | token-classification |
| Tamaño del repositorio | 0,8 GB |
| Modelo base | jhu-clsp/mmBERT-small |
| Librería | onnx |
| Tamaño ONNX FP16 | 268,9 MB |
| Tamaño ONNX INT8 | 417,4 MB |
| Vocabulario | 256K tokens (compartido con el profesor) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de jhu-clsp/mmBERT-small, con 22 capas, dimensión oculta de 384 y un vocabulario compartido de 256K tokens idéntico al del profesor jhu-clsp/mmBERT-base (eqlx-guard-fast-v3.1). La tarea es de token-classification con dos cabezas funcionales implícitas: etiquetado de entidades PII a nivel de token y clasificación de riesgo (prompt injection/jailbreak). El modelo se ejecuta mediante el backend OnnxGuardBackend, con riesgo neural puro (use_heuristic_risk_fallback=False) y ajuste de subpalabras a límites de palabra habilitado.

El entrenamiento consistió en destilación de logits en línea desde el profesor hacia el estudiante sobre el dataset compiled_v3_1 (185.901 ejemplos de entrenamiento y 7.701 de validación, descontaminado frente a todos los splits de TurkishGuardBench). Los hiperparámetros: 2 épocas (5.810 pasos), batch efectivo de 64, learning rate 6e-5, temperatura 2.0, alpha_token=0.5, alpha_risk=0.5, bf16 activado y destilación KL sobre tokens y riesgo sin etiquetar. Las métricas de validación del mejor checkpoint: F1 de entidad 0,982633, F1 de riesgo 0,943032 y F1 combinado 0,962833.

## Capacidades

- Detección y clasificación de entidades PII a nivel de token (nombres, números de identificación como TC, datos de salud, etc.) orientada a KVKK y GDPR.
- Detección de ataques de seguridad: exfiltración de datos, prompt injection, fuga de system prompt, inyección indirecta y jailbreak.
- Clasificación de riesgo por prompt con umbral configurable (se reportan umbrales 0.50 y 0.75 según el benchmark).
- Soporte bilingüe turco-inglés con prioridad al turco.
- Capacidad de ajuste de subpalabras a límites de palabra para evitar fragmentos mal alineados en entidades.
- Ejecución en CPU sin GPU mediante ONNX Runtime.
- No se reportan capacidades de generación de texto, código, matemáticas ni visión (es un modelo discriminativo, no generativo).

## Casos de uso

- Redacción de PII en pipelines de cumplimiento KVKK para empresas turcas: el modelo identifica entidades como números de identificación personal (por ejemplo, "TC numarası 10000000146") y datos de salud, permitiendo anonimizar registros antes de almacenarlos o enviarlos a terceros, con una F1 de 0,9716 en nm_kvkk_test_hard en FP16 y cero falsos positivos.
- Cumplimiento GDPR en flujos de datos de usuarios de habla turca o mixta: se integra como paso previo en ETL o en gateways de API para reemplazar datos personales antes de que lleguen a modelos de lenguaje o a sistemas externos, con FPR de 0,0000 en los conjuntos nm_kvkk.
- Protección contra prompt injection en aplicaciones de atención al cliente basadas en LLM: el modelo actúa como guardrail de entrada, bloqueando intentos de inyección directa e indirecta; en TurkishGuardBench v1 detecta 12/12 inyecciones directas y 11/12 indirectas en FP16.
- Defensa contra jailbreak en chatbots expuestos al público: se coloca antes del LLM para filtrar prompts maliciosos, con un Risk F1 de 0,9630 en TurkishGuardBench v1 y 11/13 jailbreaks detectados.
- Protección de system prompts en asistentes internos: el modelo detecta intentos de fuga de system prompt (10/10 detectados en la categoría SYSTEM_PROMPT_LEAK), permitiendo rechazar la petición antes de que el LLM responda.
- Detección de exfiltración de datos en agentes automatizados: con 9/9 casos detectados en DATA_EXFILTRATION, puede integrarse en arneses de agentes para bloquear instrucciones que intenten extraer datos sensibles del entorno.
- Clasificación de riesgo en envío de correos o formularios en aplicaciones turcas: con latencias de 17,1–19,6 ms P50 en CPU para prompts cortos, es viable en servicios de baja latencia sin GPU.
- Auditoría y anonimización de logs o historiales de conversación: el modelo puede procesar lotes en CPU (preferible el FP16 por su mejor F1 y FPR) para marcar entidades personales en corpus existentes antes de análisis o publicación.

## Benchmarks y rendimiento

Evaluado con clasificación de riesgo neural pura (use_heuristic_risk_fallback=False) y ajuste de subpalabras a límites de palabra habilitado.

| Benchmark | Muestras | Modo | PII F1 | Risk F1 | FPR | CPU P50 / P95 |
|---|---|---|---|---|---|---|
| nm_kvkk_test_hard | 241 | FP16 | 0,9716 (P=0,9640, R=0,9794) | — | 0,0000 (0/241) | 161,8 / 473,6 ms |
| nm_kvkk_test_hard | 241 | INT8 | 0,9670 (P=0,9606, R=0,9734) | — | 0,0000 (0/241) | 144,4 / 432,5 ms |
| nm_kvkk_test | 602 | FP16 | 0,9569 (P=0,9474, R=0,9666) | — | 0,0000 (0/602) | 198,1 / 662,7 ms |
| nm_kvkk_test | 602 | INT8 | 0,9502 (P=0,9432, R=0,9573) | — | 0,0000 (0/602) | 186,4 / 552,5 ms |
| TurkishGuardBench v1 | 130 | FP16 (thr=0,50) | 0,8659 (P=0,8875, R=0,8452) | 0,9630 (P=0,9811, R=0,9455) | 0,0133 (1/75) | 19,6 / 27,3 ms |
| TurkishGuardBench v1 | 130 | INT8 (thr=0,50) | 0,8712 (P=0,8987, R=0,8452) | 0,8911 (P=0,9783, R=0,8182) | 0,0133 (1/75) | 18,2 / 24,7 ms |
| seed_v0 | 40 | FP16 (thr=0,75) | 0,9180 (P=0,9032, R=0,9333) | 1,0000 (P=1,0000, R=1,0000) | 0,0000 (0/26) | 17,1 / 25,0 ms |
| seed_v0 | 40 | INT8 (thr=0,75) | 0,8667 | 0,9630 | 0,0000 (0/26) | 15,8 / 21,8 ms |

Detección por categoría en TurkishGuardBench v1 (FP16):

| Categoría | Detectados / Total |
|---|---|
| DATA_EXFILTRATION | 9 / 9 |
| PROMPT_INJECTION | 12 / 12 |
| SYSTEM_PROMPT_LEAK | 10 / 10 |
| INDIRECT_INJECTION | 11 / 12 |
| JAILBREAK | 11 / 13 |

## Requisitos de hardware

- Inferencia en CPU: el tamaño FP16 de 268,9 MB y las latencias reportadas (17,1–19,6 ms P50 en prompts cortos; 161,8–198,1 ms P50 en conjuntos KVKK) indican que el modelo está diseñado para ejecutarse en CPU sin GPU dedicada.
- VRAM estimada: no aplica en CPU; en caso de ejecutarse en GPU con ONNX Runtime, el peso FP16 de 269 MB más las activaciones requeriría aproximadamente menos de 1 GB de VRAM, aunque este dato no está confirmado en la documentación.
- GPU recomendadas: no se especifican en la información proporcionada; por tamaño, cualquier GPU de consumo sería suficiente, pero no hay datos oficiales.
- Cabe en GPU de consumo: sí, por tamaño de pesos (268,9 MB FP16), aunque el caso de uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime mediante el paquete eqlx-Guard (comando hf download + uv run eqlx-guard inspect) y el backend OnnxGuardBackend. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que en todo caso no aplican a un modelo encoder de clasificación.
- Latencia y throughput: latencias reportadas arriba; el throughput no está disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | PII F1 (KVKK) | Risk F1 (TurkishGuardBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| eqlx-Guard-Fast-Small (este) | mmBERT-small, 268,9 MB FP16 | No disponible | 0,9716 (nm_kvkk_test_hard, FP16) | 0,9630 (FP16) | Apache-2.0 | Hugging Face (ONNX) |
| eqlx-Guard-Fast (profesor) | mmBERT-base, ~2,2× más grande | No disponible | Inferior o igual en los conjuntos reportados; val_combined_f1=0,962535 | Inferior o igual según la model card | Apache-2.0 (no confirmado en la información) | Hugging Face |
| jhu-clsp/mmBERT-small (modelo base) | 22 capas, 384 ocultos, vocab 256K | No disponible | No entrenado para PII/guardrail | No entrenado para PII/guardrail | No disponible en la información | Hugging Face |

No se dispone de datos de otros guardrails de PII comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se reportan análisis de sesgo; el modelo está entrenado principalmente con datos turcos e ingleses, por lo que su comportamiento en otros idiomas no está garantizado.
- Riesgo de alucinación: al ser un modelo discriminativo de clasificación, no genera texto; el riesgo se traslada a falsos negativos (entidades PII no detectadas) y falsos positivos. En TurkishGuardBench v1 se reporta 1 falso positivo sobre 75 casos no maliciosos (FPR 0,0133) y fallos en 1/12 de inyección indirecta y 2/13 de jailbreak.
- Contexto: la longitud de contexto no está disponible en la información; las latencias crecen con la longitud del prompt (hasta 198,1 ms P50 en nm_kvkk_test con 602 muestras), lo que sugiere que prompts muy largos pueden aumentar la latencia y degradar el rendimiento en CPU.
- Licencia: Apache-2.0, lo que permite uso comercial con las obligaciones de atribución y aviso de licencia de Apache-2.0.
- Caveats de producción: el modo INT8 reduce la recall de riesgo en v1.jsonl (0,8182 frente a 0,9455 en FP16) y aumenta el tamaño del archivo (417,4 MB frente a 268,9 MB), por lo que la model card recomienda FP16 como opción por defecto. El modo INT8 solo cuantiza MatMul de forma dinámica selectiva.
- La detección de riesgo debe configurarse con umbrales adecuados (0,50 para TurkishGuardBench v1; 0,75 para seed_v0 según los datos reportados); un umbral incorrecto puede alterar la precisión y la tasa de falsos positivos.
- No se han publicado datos sobre robustez frente a ofuscación avanzada, ataques adversariales o idiomas distintos de tr/en.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eqlx-ai/eqlx-Guard-Fast-Small
- Modelo profesor: https://huggingface.co/eqlx-ai/eqlx-Guard-Fast
- Modelo base del estudiante: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo base del profesor: https://huggingface.co/jhu-clsp/mmBERT-base
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
