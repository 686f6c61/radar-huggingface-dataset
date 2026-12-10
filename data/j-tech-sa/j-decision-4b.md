# J-Tech-sa/J-Decision-4B

## Resumen

J-Decision-4B es un modelo de decisión bilingüe (inglés y árabe) desarrollado por J-Tech, construido mediante un fine-tuning LoRA de 42 capas sobre `google/gemma-4-E4B-it`. Su propósito no es la generación de texto libre, sino la clasificación de decisiones en una sola pasada con cuantificación de incertidumbre: incorpora calibración de temperatura, predicción conformal (conjuntos LAC a alpha = 0,10) y detección de out-of-distribution mediante `pca_residual` de 64 dimensiones. Está pensado para despliegues "soberanos" en el borde (edge), sin egress WAN, con un objetivo de VRAM de proceso de 3.123 MiB en `Q4_0` sobre Vulkan1, dentro de un SLA de 8 GB.

El modelo se distribuye con artefactos de calibración emparejados por cuantización (`artifacts-v1/q4_0/`, `q8_0/`, `f16/`), de modo que los umbrales conformales y OOD permanecen numéricamente consistentes con el checkpoint GGUF elegido. El modo por defecto (`--cot-mode off`) produce 0 tokens de salida y latencias P50 de 30-62 ms en CUDA y ~42 ms en Vulkan1, lo que lo sitúa como un componente de gating de decisiones de baja latencia más que como un chatbot.

La relevancia actual radica en su enfoque de "decisión con garantías": frente a modelos generativos que delegan la fiabilidad en el prompting, J-Decision-4B empaqueta umbrales de riesgo sellados (SAC@5%, maxError = 0,05) y un gate de riesgo configurable (`DecisionRiskGate`, `minAllowConfidence` por defecto 0,85). La licencia Apache-2.0 y la ausencia de dependencias copyleft facilitan su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base `google/gemma-4-E4B-it`) con adaptadores LoRA de 42 capas |
| Parámetros totales | 7.463.013.674 (safetensors del repo; el nombre comercial "4B" no coincide con el recuento real) |
| Parámetros activos | no disponible |
| Longitud de contexto | 4.096 tokens (valor de `-c` en el ejemplo de despliegue de la model card) |
| Tipos de cuantización | `Q4_0`, `Q8_0`, `F16` (GGUF); LoRA en F16 y PEFT en BF16 |
| Idiomas soportados | Inglés (en) y árabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA), GGUF (`Q4_0`, `Q8_0`, `F16`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y aplica un fine-tuning LoRA completo sobre las 42 capas del backbone, según declara el autor. El adaptador sin fusionar se publica como `j-decision-e4b-rlcd-f16.gguf` junto con `hf_lora/` (508 tensores F16, PEFT en BF16), y también se ofrecen checkpoints GGUF fusionados en tres precisiones. La innovación técnica no reside en el backbone sino en la capa de decisión: cada cuantización lleva asociados artefactos JSON de calibración de temperatura (`calibrator.json`), predicción conformal (`conformal.json`, conjuntos LAC con alpha = 0,10) e índice OOD (`ood-index.json`, `pca_residual` de 64 dimensiones con umbrales tau globales y por idioma, p. ej. 8,316 global / 7,744 EN / 7,815 AR en `Q4_0`).

El autor menciona un corpus de previsualización `j-decisionbank-preview-10k-apache2.jsonl` con 10.000 filas (5.000 EN + 5.000 AR), sin filas de MASSIVE y sin solapamiento léxico con 21.012 ítems de evaluación. No se especifica el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO. Existe un conjunto de artefactos experimentales opt-in para razonamiento en cadena (CoT) solo en inglés (`experimental-cot-en-1024`, `cotMaxTokens=1024`, ajustado sobre 243 ítems), que debe desplegarse con `--parallel 1`.

## Capacidades

- Clasificación de decisiones en una sola pasada mediante logits, con 0 tokens de salida en modo por defecto (`--cot-mode off`).
- Cuantificación de incertidumbre: calibración de temperatura y conjuntos de predicción conformal con cobertura garantizada a alpha = 0,10.
- Detección de out-of-distribution mediante `pca_residual` de 64 dimensiones con umbrales separados por idioma.
- Etiquetas booleanas con negación/matiz (`"type": "noul"`, alias `"type": "boolean"`), útil para decisiones sí/no con nuance.
- Bilingüe inglés-árabe, con precisión declarada del 93,14% AR-EN y 92,86% AR en `Q4_0`, y 94,00% AR-EN / 93,71% AR en `Q8_0` y `F16`.
- Gate de riesgo configurable (`DecisionRiskGate`) con umbral mínimo de confianza y reglas TAAC (`gcc_and_global`).
- Modo CoT experimental (solo inglés) para razonamiento multi-paso, opt-in.
- Servidor compatible con endpoints (`endpoints_compatible`) y despliegue vía `llama.cpp` / `llama-server-decisions`.

## Casos de uso

- Triaje de solicitudes en atención al cliente: el modelo clasifica en una sola pasada si una petición debe escalarse, responderse o rechazarse, usando el gate de riesgo para derivar los casos de baja confianza a un humano. La latencia de 30-62 ms permite integrarlo en el flujo de enrutamiento sin añadir espera perceptible.
- Moderación de contenido bilingüe EN/AR: con etiquetas booleanas con matiz y detección OOD, puede marcar contenido fuera de distribución para revisión manual, evitando falsos negativos en dominios no vistos.
- Automatización de cumplimiento normativo en la región GCC: las reglas TAAC (`gcc_and_global`) y el despliegue sin egress WAN permiten ejecutar decisiones de cumplimiento en infraestructura local, sin enviar datos a la nube.
- Enrutamiento de tickets en sistemas de soporte: la clasificación de un solo token de salida y el umbral conformal permiten asignar colas de forma determinista y auditable, con métricas de cobertura medibles.
- Control de calidad en pipelines de datos: el índice OOD `pca_residual` sirve para filtrar muestras anómalas antes de entrenar otros modelos, con umbrales calibrados por idioma.
- Asistentes de voz o IVR en árabe e inglés: la baja huella de VRAM (3.123 MiB en `Q4_0` Vulkan1) permite desplegarlo en hardware de borde dentro de un SLA de 8 GB, tomando decisiones de intención en tiempo real.
- Verificación de elegibilidad en formularios: la salida `noul` (sí/no con matiz) encaja en flujos donde la respuesta admite negación o condiciones, con confianza cuantificada para auditoría.

## Benchmarks y rendimiento

Los datos disponibles son métricas internas de precisión declaradas por el autor, no benchmarks estándar (MMLU, HumanEval, GSM8K) comparables con otros modelos:

| Checkpoint | Precisión AR-EN | Precisión AR | VRAM proceso (CUDA) | VRAM proceso (Vulkan1) |
|---|---|---|---|---|
| `Q4_0` | 93,14% | 92,86% | 3.446 MiB | 3.123 MiB |
| `Q8_0` | 94,00% | 93,71% | 5.476 MiB | no disponible |
| `F16` | 94,00% | 93,71% | 9.602 MiB | no disponible |

Latencia P50 declarada: ~30-62 ms en CUDA (`sm_120`) y ~42 ms en Vulkan1 en modo decisión. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3.123 MiB de proceso (3.462 MiB de dispositivo) en `Q4_0` sobre Vulkan1; 3.446-3.466 MiB de proceso (3.771-3.791 MiB de dispositivo) en `Q4_0` sobre CUDA `sm_120`; 5.476 MiB en `Q8_0`; 9.602 MiB en `F16` (todos en CUDA).
- GPU recomendadas: tarjetas discretas con Vulkan1 (incluidas estaciones híbridas Intel/NVIDIA, apuntando con `--device Vulkan1` a la VRAM discreta) y GPUs CUDA Ampere/Blackwell (`sm_120`). En hosts con problemas de captura de grafos CUDA, el autor recomienda `GGML_CUDA_DISABLE_GRAPHS=1`.
- Cabe en GPU de consumo: sí, en `Q4_0` (3,1-3,5 GB de VRAM de proceso) y en `Q8_0` (5,5 GB); `F16` requiere ~9,6 GB y queda fuera de tarjetas de 8 GB.
- Opciones de despliegue: `llama-server-decisions` (binario precompilado con firma Cosign para `cpu`, `vulkan` o `cuda`), `llama.cpp` / `llama-cpp`, y el servidor `@j-tech-sa/decision-cli serve` como capa de decisión sobre el backend llama.
- Latencia y throughput: P50 de ~30-62 ms en CUDA y ~42 ms en Vulkan1 en modo decisión; el modo CoT experimental debe ejecutarse con `--parallel 1`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| J-Decision-4B | 7.463.013.674 (safetensors) | 4.096 | Clasificación de decisión con calibración conformal y OOD | Apache-2.0 | Hugging Face + GitHub |
| `google/gemma-4-E4B-it` (base) | no disponible | no disponible | Generación de texto instructiva | Apache-2.0 (según model card del autor) | Hugging Face |
| Alternativas de clasificación calibrada de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos de decisión calibrada en la información proporcionada, por lo que la comparativa cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- El nombre "4B" no coincide con los 7.463.013.674 parámetros del safetensors; conviene dimensionar el hardware según el recuento real y el checkpoint GGUF elegido.
- El modelo está diseñado para clasificación de decisión, no para generación de texto libre; usarlo como chatbot general produciría resultados pobres.
- Solo soporta inglés y árabe; no hay evidencia de calidad en otros idiomas.
- Los artefactos de calibración y OOD deben emparejarse exactamente con la cuantización del checkpoint; mezclar `artifacts-v1/q4_0/` con un GGUF `Q8_0` invalida los umbrales conformales.
- El modo CoT es experimental, solo en inglés, y requiere `--parallel 1`; no debe asumirse su estabilidad en producción.
- El umbral por defecto `minAllowConfidence = 0.85` no garantiza por sí solo las cotas SAC@5%; para ello debe pasarse `--min-allow-confidence 0.98` (0.90 en `Q8_0`/`F16`).
- Riesgo de alucinación en la etiqueta de decisión cuando la entrada cae en la cola de la distribución; el índice OOD mitiga pero no elimina este riesgo.
- No se han publicado evaluaciones de sesgo demográfico ni de robustez adversarial en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor no detalla obligaciones de atribución adicionales ni garantías; verificar la model card completa antes de producción.
- El recuento de descargas (400) y de likes (0) sugiere una adopción aún limitada, con menor madurez de ecosistema que modelos establecidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/J-Tech-sa/J-Decision-4B
- Repositorio y releases del servidor: https://github.com/J-Tech-sa/J-Decision/releases/tag/v1.0.0
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Paquete CLI de decisión: `@j-tech-sa/decision-cli` (npm)
- Dataset de previsualización: `dataset-preview/j-decisionbank-preview-10k-apache2.jsonl` (incluido en el repo del modelo)
