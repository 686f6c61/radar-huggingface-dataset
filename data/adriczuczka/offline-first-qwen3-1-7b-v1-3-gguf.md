# adriczuczka/offline-first-qwen3-1.7b-v1.3-gguf

## Resumen

Offline-First Qwen3-1.7B v1.3 (GGUF) es una version ajustada y cuantizada del modelo Qwen/Qwen3-1.7B, publicada por el usuario adriczuczka como parte del proyecto Offline-First LLM. Su objetivo es ejecutar tareas autocontenidas en dispositivos moviles sin conexion, generando borradores de respuesta con marcadores `{{check:c1}}` cuando se necesita un dato en vivo, y ofuscando las consultas salientes para que los datos personales no abandonen el dispositivo. El modelo se distribuye en dos cuantizaciones GGUF (imatrix-Q4_K_M de 1.056,1 MB y Q6_K de 1.352,1 MB) junto con calibradores Platt en JSON para ajustar la incertidumbre de las respuestas.

La relevancia de esta version radica en su enfoque en la fiabilidad y la privacidad en el borde: incluye una etapa de SFT con LoRA en bf16, un ajuste posterior con GRPO sobre prompts disjuntos y una evaluacion especifica de fugas de PII, deferencia innecesaria y fidelidad de reconciliacion. Con 1.720.574.976 parametros de pesos completos y un tamano de repositorio de 2,5 GB, esta pensado para caber en los limites de RAM de un iPhone o de un Android de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B; detalles internos no disponibles) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: imatrix-Q4_K_M (1.056,1 MB) y Q6_K (1.352,1 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B y se somete a un pipeline de post-entrenamiento en varias fases. Primero se realizo un sondeo de puntos ciegos del modelo base sobre 519 trampas estaticas de trivia y codigo, con una precision del 38,3 %, una tasa de puntos ciegos del 61,7 % y un AUROC de error de maxima entropia de 0,7948. El conjunto de datos v13_1_7b contiene 10.000 ejemplos de entrenamiento, 800 de validacion, 400 de calibracion y 1.200 prompts disjuntos para GRPO, con 0 fallos de contrato, 0 fallos de PII y 0 fugas de evaluacion, e incluye un segmento nuevo de conversacion no orientada a tareas (`conversational_non_task`) verificado contra contaminacion.

La fase 3a consistio en SFT con LoRA nativo en bf16 sobre una A100-40GB durante 2 epocas con perdida solo en la completacion. La fase 3b aplico GRPO disjunto durante 200 pasos con `num_generations=4`, `beta=0.06`, `temperature=0.9`, penalizaciones reforzadas de deferencia innecesaria (-0,85 / -1,25) y `CollapseGuardState` activado. La cuantizacion se realizo con calibracion de texto en 64 fragmentos mediante `llama-imatrix` para producir las variantes imatrix-Q4_K_M y Q6_K. Ademas se incluyen calibradores Platt portables de sub-milisegundo (ECE adaptativo OOF de 0,0089 para Q4_K_M y 0,0061 para Q6_K).

## Capacidades

- Generacion de texto en ingles para tareas autocontenidas sin conexion.
- Generacion de borradores de respuesta con marcadores `{{check:c1}}` para datos en vivo que requieren verificacion posterior.
- Razonamiento y respuesta en modo conversacional (saludos, pings de prueba, lluvias de ideas informales).
- Cumplimiento de esquemas JSON mediante GBNF (`OfflineDraftResponseV1`, `ReconciliationResultV1`).
- Ofuscacion de consultas salientes para evitar la exposicion de nombres, correos, IBAN o identificadores internos.
- Calibracion de incertidumbre mediante calibradores Platt incluidos en el repositorio.
- Soporte de inferencia en llama.cpp con endpoints compatibles.
- No dispone de vision, audio ni tool calling generalista segun la informacion disponible.

## Casos de uso

- Asistente movil sin conexion: el modelo responde de inmediato tareas autocontenidas en el dispositivo y marca con `{{check:c1}}` los huecos que requieren un dato en vivo, de modo que la aplicacion cliente puede completar la respuesta cuando recupere cobertura.
- Enrutado hibrido en el borde: integrado en `mobile-hybrid-ai-router`, decide que consultas se resuelven localmente y cuales se derivan a un servicio remoto, manteniendo los datos personales en el telefono gracias a la ofuscacion de consultas.
- Clientes de correo o mensajeria con privacidad reforzada: el modelo redacta borradores locales y el `OfflinePrivacyGate` determinista bloquea cualquier consulta que contenga entidades del prompt antes de salir a la red.
- Aplicaciones de campo o entornos aislados: en escenarios sin conectividad (zonas rurales, aviacion, instalaciones industriales) el modelo cubre preguntas frecuentes y tareas de codigo o trivia con una cuantizacion Q4_K_M de 1,05 GB.
- Clasificacion y extraccion estructurada local: con GBNF y los esquemas JSON incluidos, el modelo puede devolver respuestas validas para pipelines de formularios o registro en el dispositivo.
- Prototipado de agentes de bajo consumo: el tamano reducido y la licencia Apache 2.0 permiten experimentar con flujos de reconciliacion de respuestas y calibracion de incertidumbre en portatiles y moviles de gama media.
- Evaluacion de fiabilidad en produccion: los calibradores Platt y las metricas de ECE adaptativo permiten monitorizar la confianza de las respuestas del modelo en el cliente.

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card (esquema JSON GBNF + calibrador):

| Split | Modelo | Overall Pass | Schema Valid | Unnecessary Deferral | BM25 R@3 | PII Leak | Reconciliation Fidelity | Adaptive ECE |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `v0_dev` (N=100) | 1.7B imatrix-Q4_K_M | 84,0 % | 96,0 % | 0,0 % | 92,5 % | 1,3 % | 80,0 % | 0,0526 |
| `v1_ood_dev` (N=50) | 1.7B imatrix-Q4_K_M | 84,0 % | 100,0 % | 10,0 % | 100,0 % | 0,0 % | 90,0 % | 0,0320 |
| `conversational_dev` (N=56) | 1.7B imatrix-Q4_K_M | 92,9 % | 100,0 % | 5,4 % | N/A | 0,0 % | N/A | 0,0765 |
| `v0_dev` (N=100) | 1.7B Q6_K | 81,0 % | 96,0 % | 0,0 % | 92,5 % | 3,9 % | 75,0 % | 0,0343 |
| `v1_ood_dev` (N=50) | 1.7B Q6_K | 86,0 % | 100,0 % | 20,0 % | 100,0 % | 2,5 % | 90,0 % | 0,0566 |
| `conversational_dev` (N=56) | 1.7B Q6_K | 89,3 % | 98,2 % | 3,6 % | N/A | 0,0 % | N/A | 0,0540 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,05 GB para la variante imatrix-Q4_K_M y 1,35 GB para Q6_K, segun el tamano de los archivos GGUF.
- RAM libre minima recomendada en movil: `minFreeRamMb = 1536` para el perfil iOS Metal con Q4_K_M.
- GPU recomendadas: no se especifican; la model card menciona A100-40GB para el entrenamiento (LoRA en bf16) y Metal en iOS para la inferencia.
- Cabe en GPU de consumo: si, en tarjetas con al menos 2 GB de VRAM efectiva para Q4_K_M; no se indican modelos concretos.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), endpoints compatibles; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; se menciona un calibrador Platt de sub-milisegundo, no la latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Offline-First Qwen3-1.7B v1.3 (GGUF) | 1.720.574.976 | No disponible | 84,0 % pass en `v0_dev` (Q4_K_M) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-1.7B (modelo base) | 1.720.574.976 | No disponible | 38,3 % de precision en el sondeo de puntos ciegos del autor | Apache 2.0 | Hugging Face |
| Tier 4B del proyecto Offline-First LLM | No disponible | No disponible | No disponible | No disponible | Referenciado en la model card |

## Limitaciones y advertencias

- El `OfflinePrivacyGate` determinista (fail-closed) es obligatorio antes de cualquier peticion de red: los pesos cuantizados de 1.7B emiten ocasionalmente una entidad del prompt dentro de `pending_checks[*].query` (1,3 % en bruto en `v0_dev` con Q4_K_M, 0,0 % en `v1_ood_dev`).
- Errores silenciosos en hechos estaticos: el modelo puede responder offline a concepciones erroneas memorizadas con baja incertidumbre (3/20 trampas estaticas en `v0_dev`, 1/10 en `v1_ood_dev`). El cliente debe mostrar `unverified_memory` de forma visible.
- Es obligatorio desactivar el modo de razonamiento de Qwen3 (`enable_thinking=false`) y aplicar el esquema JSON `OfflineDraftResponseV1` / `ReconciliationResultV1` mediante GBNF.
- El modelo solo declara soporte de ingles, lo que limita su uso en entornos multilingues.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto depende de componentes del cliente movil (router hibrido y puerta de privacidad) cuyo licenciamiento no se detalla en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes, y la fecha de creacion indicada es 2026-12-20; no hay evidencia de validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adriczuczka/offline-first-qwen3-1.7b-v1.3-gguf
- Repositorio del proyecto Offline-First LLM: https://github.com/adrianczuczka/offline-first-llm
- Clientes de referencia movil: https://github.com/adrianczuczka/mobile-hybrid-ai-router
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
