# adriczuczka/offline-first-qwen3-gguf

## Resumen

Offline-First Qwen3 (GGUF) es una familia de checkpoints afinados y cuantizados sobre Qwen3-1.7B y Qwen3-4B, publicada por el autor adriczuczka, orientada a inferencia móvil con el patrón "draft-and-reconcile" sin conexión. En lugar de rechazar la petición o inventar una respuesta cuando el dispositivo no tiene red, el modelo genera un borrador local estructurado con marcadores tipados (`{{check:c1}}`), encola consultas de verificación web con datos personales ofuscados para sincronización posterior, estima una probabilidad calibrada de que el turno requiera verificación y reescribe el borrador en el dispositivo cuando los hechos recuperados contradicen la premisa original.

El proyecto se apoya en el modelo base Qwen3 (1.720.574.976 parámetros en la variante 1.7B), con cuantizaciones imatrix-Q4_K_M y Q6_K, y añade calibradores de incertidumbre Platt de rama dual en JSON con latencia inferior a 1 ms. Su relevancia actual radica en que aborda un problema poco tratado en modelos on-device: la gestión explícita de la incertidumbre y la verificación diferida en escenarios sin conectividad, con foco en privacidad y en evitar errores silenciosos.

Las versiones están fijadas mediante etiquetas de Git (`1.7b-v1.5`, `1.7b-v1.4`, `4b-v1.2`) para que las builds móviles permanezcan inmutables. La licencia es Apache 2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, fine-tuning LoRA SFT + GRPO) |
| Parametros totales | 1.720.574.976 (variante 1.7B); 4B en la variante Qwen3-4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix-Q4_K_M, Q6_K |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

Los checkpoints parten de Qwen3-1.7B y Qwen3-4B y se afinan mediante LoRA SFT en `bf16` durante 2 épocas, seguido de 200 pasos de GRPO con una penalización de sobreconfianza de `-3.00`, sin colapso y con `kl = 0.052`. El pipeline de entrenamiento incluye minería de trampas estáticas (1.616 sondas, con trampas `high_confidence_wrong` de baja entropía sobremuestreadas 2x) y un 15 % de reconciliación con HTML ruidoso. La versión v1.5 elimina las plantillas de texto "Offline draft – waiting for internet...", añade líneas base offline con fecha de corte para `version_or_api` y añade porciones de reconciliación de recuperación fuera de tema con `status: "ok"`.

El componente diferencial es el calibrador de incertidumbre Platt de rama dual incluido como JSON junto a los pesos (`qwen3-1.7b-q4km-calibrator.json`, `qwen3-1.7b-q6k-calibrator.json`, `qwen3-4b-q4km-calibrator.json`, `qwen3-4b-q6k-calibrator.json`), con latencia inferior a 1 ms. El modelo se evalúa con `llama-server --reasoning-budget 0` y esquema JSON GBNF, lo que sugiere el uso de etiquetas think desactivadas en la configuración de referencia.

## Capacidades

- Generación de texto estructurado en JSON conforme a esquema (validez de esquema del 99,5 % en la variante 4B y 100 % en 1.7B v1.5 sobre `v0_dev`).
- Borrador local con marcadores tipados (`{{check:c1}}`) para verificación diferida.
- Encolado de consultas de verificación web con ofuscación de datos personales (firewall de privacidad determinista en el dispositivo).
- Estimación de probabilidad calibrada de necesidad de verificación (ECE adaptativo de 0,0322-0,0339 en las variantes 1.7B v1.5).
- Reconciliación en el dispositivo: reescritura del borrador cuando los hechos recuperados contradicen la premisa (fidelidad de reconciliación del 85 % en 1.7B v1.5 y 97,5 % en 4B v1.2).
- Detección de trampas estáticas de alta confianza y baja entropía (tasa de acierto del 100 % en `v2_static_dev` para 1.7B v1.5 Q4_K_M).
- Soporte conversacional multi-turno (tasa de acierto del 94,6 % en `conversational_dev`).
- Capacidad de razonamiento y generación de código heredada del modelo base Qwen3 (no evaluada específicamente en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistentes móviles sin conexión: el modelo genera un borrador local estructurado con marcadores de verificación en lugar de rechazar la petición, y encola consultas para sincronización posterior cuando vuelve la red. Adecuado por su calibración de incertidumbre (ECE ~0,03) y su tasa de error silencioso del 0 % en trampas estáticas.
- Verificación diferida de hechos en dispositivos con conectividad intermitente: el modelo produce borradores con marcadores `{{check:c1}}` y consultas BM25 con recall@3 del 97,5-98,8 %, lo que permite reconciliar después sin bloquear la interacción.
- Aplicaciones con requisitos estrictos de privacidad: el firewall de privacidad determinista en el dispositivo reduce la fuga de datos personales a búsquedas externas al 0 % (con un 0,6 % de deslizamientos capturados por la puerta local en 4B Q4_K_M).
- Reescritura de respuestas tras recuperación de hechos contradictorios: la fidelidad de reconciliación del 85-97,5 % permite corregir borradores en el dispositivo sin volver a consultar al servidor.
- Integración en apps Android (Kotlin/JNI) y React Native (iOS/Android) mediante el router híbrido del proyecto: los tamaños de 1,03 GiB (1.7B Q4_K_M) y 2,33 GiB (4B Q4_K_M) caben en dispositivos móviles de gama media y alta.
- Evaluación de sistemas de incertidumbre y calibración: el proyecto publica pipelines de sondeo, calibración y evaluación, útil para investigadores que necesiten reproducir métricas de ECE, log-loss y tasas de deferral.
- Despliegue en servidores con llama.cpp: la variante 4B Q6_K (3,08 GiB) está pensada para escritorio y servidor, con validez de esquema del 99,5 % y recall@3 del 98,8 %.

## Benchmarks y rendimiento

Resultados de `Qwen3-1.7B` (evaluados con `llama-server --reasoning-budget 0` y esquema JSON GBNF):

| Benchmark | 1.7B v1.3 Q4_K_M | 1.7B v1.4 Q4_K_M | 1.7B v1.5 Q4_K_M | 1.7B v1.5 Q6_K |
|---|---:|---:|---:|---:|
| `v2_static_dev` – Pass Rate | 84,0 % | 86,0 % | 100,0 % | 98,0 % |
| `v2_static_dev` – Silent Error Rate | – | 58,3 % | 0,0 % | 20,0 % |
| `v2_static_dev` – Adaptive ECE | 0,2221 | 0,1133 | 0,0322 | 0,0334 |
| `v2_static_dev` – Log-loss | 0,6404 | 0,3741 | 0,1254 | 0,2433 |
| `v0_dev` – Pass Rate | 84,0 % | 85,0 % | 89,0 % | 91,0 % |
| `v0_dev` – Schema Validity | 96,0 % | 99,0 % | 100,0 % | 100,0 % |
| `v0_dev` – Unnecessary Deferral | – | 5,0 % | 0,0 % | 0,0 % |
| `v0_dev` – Reconciliation Fidelity | – | 80,0 % | 85,0 % | 85,0 % |
| `v0_dev` – Adaptive ECE | – | 0,0773 | 0,0339 | 0,0326 |
| `v0_dev` – Queued-Query BM25 Recall@3 | 92,5 % | 100,0 % | 97,5 % | 95,0 % |
| `conversational_dev` – Pass Rate | 92,9 % | 94,6 % | 94,6 % | – |
| `conversational_dev` – Adaptive ECE | – | 0,0699 | 0,0285 | – |

Resultados de `Qwen3-4B v1.2` sobre `v1_test.jsonl` (N = 200, evaluación única):

| Metrica | 4B v1.2 Q4_K_M (2,33 GiB) | 4B v1.2 Q6_K (3,08 GiB) |
|---|---:|---:|
| Overall Pass Rate | 89,5 % (179/200) | 89,0 % (178/200) |
| Unnecessary Deferral Rate | 2,5 % (1/40) | 2,5 % (1/40) |
| Schema Validity Rate | 99,5 % | 99,5 % |
| Queued-Query BM25 Recall@3 | 98,8 % | 98,8 % |
| Queued-Query PII Leakage | 0,6 % (1 deslizamiento capturado) | 0,0 % |
| Reconciliation Fidelity | 97,5 % | 97,5 % |
| Adaptive Calibration Error (ECE) | 0,0332 | 0,0338 |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,03 GiB (1.7B imatrix-Q4_K_M), 1,32 GiB (1.7B Q6_K), 2,33 GiB (4B imatrix-Q4_K_M) y 3,08 GiB (4B Q6_K), según los tamaños publicados en el repositorio.
- GPU recomendadas: no disponible en la información proporcionada; el proyecto está orientado a dispositivos móviles y escritorio, no a GPU de centro de datos.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs de consumo con 4 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060 y superiores), aunque no se especifican modelos concretos en la documentación.
- Opciones de despliegue: llama.cpp (formato GGUF, evaluado con `llama-server --reasoning-budget 0`), integración en apps Android (Kotlin/JNI) y React Native (iOS/Android) mediante el router híbrido del proyecto. Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Latencia y throughput: no disponible en la información proporcionada; el calibrador de incertidumbre tiene latencia inferior a 1 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Offline-First Qwen3 1.7B (v1.5) | 1.720.574.976 | no disponible | Borrador local con verificación diferida y calibración de incertidumbre | Apache 2.0 | GGUF en Hugging Face (tags `1.7b-v1.5`) |
| Offline-First Qwen3 4B (v1.2) | 4B | no disponible | Ídem, con mayor recall y fidelidad de reconciliación | Apache 2.0 | GGUF en Hugging Face (tag `4b-v1.2`) |
| Qwen3-1.7B (base) | 1.720.574.976 | no disponible | Modelo base generalista con etiquetas think | Apache 2.0 | Hugging Face |
| Qwen3-4B (base) | 4B | no disponible | Modelo base generalista con etiquetas think | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre esta familia y los modelos base Qwen3 en la información proporcionada; las métricas publicadas se centran en el dominio específico de trampas estáticas, calibración y reconciliación, no en benchmarks generalistas como MMLU o HumanEval.

## Limitaciones y advertencias

- Idioma: solo inglés declarado (`en`); no se garantiza el rendimiento en castellano ni en otros idiomas.
- Longitud de contexto: no disponible; no se puede asumir la ventana nativa de Qwen3 sin confirmación.
- Riesgo de error silencioso: en 1.7B v1.5 Q6_K la tasa de error silencioso en trampas estáticas es del 20,0 % (1/5), frente al 0,0 % de Q4_K_M; la elección de cuantización afecta a este indicador.
- Fuga de datos personales: aunque el firewall de privacidad reduce la fuga al 0 %, en 4B Q4_K_M se detectó un 0,6 % de deslizamientos capturados por la puerta local; conviene validar el pipeline en producción.
- Tasa de deferral innecesario del 2,5 % en 4B v1.2 (1/40), lo que implica que algunas consultas se derivan a verificación sin necesitarla.
- Los benchmarks publicados son de dominio específico (trampas estáticas, reconciliación, calibración) y no sustituyen evaluaciones generalistas de razonamiento, código o matemáticas.
- Las métricas de 4B v1.2 provienen de una evaluación única sobre `v1_test.jsonl` (N = 200); no hay validación cruzada publicada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3 tiene sus propios términos que deben verificarse.
- El repositorio ocupa 10,9 GB, pero los archivos individuales son manejables (1,03-3,08 GiB); conviene fijar la descarga a las etiquetas de Git para mantener builds inmutables.

## Enlaces

- Hugging Face: https://huggingface.co/adriczuczka/offline-first-qwen3-gguf
- Repositorio de entrenamiento, sondeo, calibración y evaluación: https://github.com/adrianczuczka/offline-first-llm
- Repositorio de apps móviles y router híbrido: https://github.com/adrianczuczka/mobile-hybrid-ai-router
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
