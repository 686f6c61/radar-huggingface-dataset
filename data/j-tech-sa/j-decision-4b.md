# J-Tech-sa/J-Decision-4B

## Resumen

J-Decision-4B es un modelo de decisión bilingüe (inglés y árabe) desarrollado por J-Tech-sa, obtenido mediante un ajuste fino LoRA sobre `google/gemma-4-E4B-it`. No es un modelo conversacional al uso: está diseñado específicamente para clasificación de decisiones con una sola pasada de logits, acompañado de artefactos de calibración de temperatura, predicción conformal y detección de valores atípicos (OOD) mediante `pca_residual`. Su objetivo es ofrecer veredictos binarios o de matiz ("sí"/"no") con garantías de calibración estadística, algo poco habitual en modelos de este tamaño.

El modelo se distribuye con un conjunto de artefactos por cuantización (`calibrator.json`, `conformal.json`, `ood-index.json`) que deben emparejarse exactamente con el checkpoint GGUF correspondiente para mantener la coherencia numérica de umbrales y cuantiles. El repositorio incluye tres GGUF fusionados (`Q4_0`, `Q8_0`, `F16`), un adaptador LoRA sin fusionar en F16 y safetensors, y un corpus de previsualización de 10.000 filas (5.000 EN + 5.000 AR) bajo Apache-2.0.

La propuesta de valor es el despliegue en el borde ("edge") sin salida a WAN: el checkpoint `Q4_0` ocupa unos 3.123 MiB de VRAM de proceso (3.462 MiB de dispositivo) en Vulkan1 y 3.446–3.466 MiB (3.771–3.791 MiB de dispositivo) en CUDA `sm_120`, dentro de un SLA de 8 GB. En modo decisión (`--cot-mode off`) genera cero tokens de salida, con latencias P50 de 30–62 ms en CUDA y ~42 ms en Vulkan1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base `google/gemma-4-E4B-it`), ajuste fino LoRA en 42/42 capas |
| Parametros totales | 7.463.013.674 (según safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de lanzamiento con `-c 4096`; no se documenta el máximo del modelo base) |
| Tipos de cuantizacion | Q4_0, Q8_0, F16 (GGUF); LoRA F16 y PEFT BF16 en safetensors |
| Idiomas soportados | Inglés (en) y árabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_0, Q8_0, F16), safetensors (LoRA F16 y PEFT BF16) |
| Modelo base | google/gemma-4-E4B-it |
| Modo de decisión | Clasificación de logits en una pasada, `--cot-mode off` por defecto, 0 tokens de salida |
| Artefactos | Calibrador de temperatura, predicción conformal (LAC, alpha=0.10), índice OOD `pca_residual` de 64 dimensiones |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y aplica un ajuste fino LoRA completo sobre las 42 capas del transformer. El resultado se distribuye tanto como adaptador sin fusionar (`j-decision-e4b-rlcd-f16.gguf` + `hf_lora/`, con 508 tensores F16 y PEFT BF16) como en tres checkpoints GGUF fusionados. La innovación principal no está en la arquitectura del transformer sino en la capa de decisión que lo envuelve: calibración de temperatura por cuantización, conjuntos de predicción conformal LAC con `alpha = 0.10` y un índice OOD basado en `pca_residual` de 64 dimensiones con umbrales tau por idioma (por ejemplo, 8.316 global / 7.744 EN / 7.815 AR para Q4_0).

El entrenamiento se apoya en un corpus bilingüe denominado J-DecisionBank, del que se publica una previsualización de 10.000 filas (5.000 EN + 5.000 AR) bajo Apache-2.0, sin filas del dataset MASSIVE y sin solapamiento léxico con los 21.012 elementos de evaluación. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO. El sistema incluye un `DecisionRiskGate` con `minAllowConfidence` por defecto de 0.85 y la posibilidad de activar `--min-allow-confidence 0.98` (0.90 en Q8_0/F16) para imponer cotas de riesgo `SAC@5%` (`maxError = 0.05`) en tiempo de ejecución. También existe un modo CoT experimental solo en inglés (`cotMaxTokens=1024`, ajustado sobre 243 elementos sin alcanzar el tope) que debe desplegarse con `--parallel 1`.

## Capacidades

- Clasificación de decisiones binarias y con matiz ("sí"/"no") mediante una pasada de logits, sin generación de texto.
- Predicción conformal con garantías de cobertura estadística (conjuntos LAC a `alpha = 0.10`).
- Cuantificación de incertidumbre y detección de valores atípicos OOD mediante `pca_residual` de 64 dimensiones.
- Calibración de temperatura específica por cuantización (Q4_0, Q8_0, F16).
- Bilingüe inglés-árabe, con umbrales OOD separados por idioma.
- Soporte de etiquetas booleanas con negación/matiz (`"type": "noul"` en los esquemas JSON, con `"type": "boolean"` como alias).
- Modo CoT experimental solo en inglés (System-2, hasta 1024 tokens) como opción de activación explícita.
- Integración con `llama-server-decisions` (backend llama.cpp) y un servidor de decisión propio (`@j-tech-sa/decision-cli`).
- Cliente Python (`j_decision`) con `JDecisionClient` y `CotPolicy`.
- Puerta de riesgo (`DecisionRiskGate`) configurable con umbrales de confianza mínima.
- Reglas TAAC (`--taac-rules gcc_and_global`) para cumplimiento normativo regional.

## Casos de uso

- Verificación de facturas de proveedor: el modelo evalúa contexto estructurado (referencias de IVA enmascaradas, importes, aprobaciones de centro de coste) y emite un veredicto calibrado sobre si la factura cumple las comprobaciones previas, con detección OOD si el contexto se sale de la distribución de entrenamiento.
- Cumplimiento de protección de datos (PDPL): clasificación de si un flujo de datos cumple las reglas configuradas mediante `--taac-rules gcc_and_global`, con garantías conformales de que la tasa de error no supera el 5% al activar `--min-allow-confidence 0.98`.
- Enrutamiento de decisiones en el borde sin conectividad: al ocupar unos 3,1 GB de VRAM en Q4_0 y no requerir salida WAN, puede desplegarse en estaciones de trabajo con GPU discreta para clasificar casos localmente sin enviar datos a la nube.
- Triaje de solicitudes en atención al cliente: clasificación binaria de si una petición requiere escalado humano o puede resolverse automáticamente, usando la incertidumbre calibrada para derivar los casos dudosos a revisión.
- Moderación de contenido bilingüe EN/AR: decisión sí/no sobre si un texto cumple las políticas, con umbrales OOD específicos por idioma para detectar entradas fuera de dominio.
- Validación documental en pipelines de back office: integración del servidor de decisión en flujos automatizados que necesitan un veredicto rápido (30–62 ms P50) con cota de riesgo explícita, por ejemplo en reconciliación contable o verificación de identidad enmascarada.
- Filtrado previo en sistemas RAG o agentes: uso como clasificador de admisibilidad que decide si una consulta o documento debe procesarse, descartando entradas OOD antes de invocar modelos mayores.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son tasas de acierto por cuantización sobre el conjunto de evaluación bilingüe:

| Checkpoint | AR-EN | AR | VRAM proceso (CUDA) | VRAM dispositivo (CUDA) | VRAM proceso (Vulkan1) |
|---|---|---|---|---|---|
| Q4_0 | 93,14% | 92,86% | 3.446 MiB | 3.771–3.791 MiB | 3.123 MiB (3.462 MiB dispositivo) |
| Q8_0 | 94,00% | 93,71% | 5.476 MiB | no disponible | no disponible |
| F16 | 94,00% | 93,71% | 9.602 MiB | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3.123 MiB de proceso en Q4_0 (Vulkan1), 3.446–3.466 MiB en CUDA `sm_120`; 5.476 MiB en Q8_0; 9.602 MiB en F16 (valores de proceso en CUDA).
- SLA de referencia: 8 GB (≤ 7.702 MiB) de VRAM de cliente en el borde.
- GPU recomendadas: GPU discreta con soporte Vulkan1 (en estaciones híbridas Intel/NVIDIA, usar `--device Vulkan1` para evitar la memoria compartida integrada); CUDA `sm_120` (Blackwell) verificado. En Ampere/Blackwell con problemas de captura de grafos, definir `GGML_CUDA_DISABLE_GRAPHS=1`.
- Cabe en GPU de consumo: sí, el checkpoint Q4_0 cabe holgadamente en tarjetas de 8 GB; Q8_0 requiere al menos 6 GB libres y F16 unos 10 GB.
- Opciones de despliegue: `llama-server-decisions` (backend llama.cpp con `-ngl 99`), servidor `@j-tech-sa/decision-cli` vía `npx`, cliente Python `j_decision`. Compatible con endpoints.
- Latencia: P50 de 30–62 ms en CUDA y ~42 ms en Vulkan1 en modo decisión (`--cot-mode off`, 0 tokens de salida). No se documenta throughput para el modo CoT experimental.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| J-Decision-4B | 7,46 mil millones (repo safetensors) | 4096 (usado en ejemplo) | EN, AR | Apache-2.0 | Clasificación de decisiones calibrada con conformal y OOD |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | Apache-2.0 (según model card) | Modelo base conversacional instruction-tuned |
| Alternativas de clasificación calibrada de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de benchmarks comparativos frente a otros clasificadores calibrados, por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- El modelo está especializado en clasificación de decisiones; no debe emplearse como generador de texto libre ni como asistente conversacional general.
- Solo soporta inglés y árabe; el rendimiento en otros idiomas no está documentado y probablemente caiga fuera de distribución.
- Los artefactos de calibración, conformal y OOD deben emparejarse exactamente con su cuantización; mezclar artefactos de Q4_0 con Q8_0 o F16 invalida las garantías estadísticas.
- El modo CoT experimental es solo en inglés, está limitado a 1024 tokens y requiere `--parallel 1`; no está pensado para producción multiusuario.
- Las cotas de riesgo `SAC@5%` solo se garantizan si se ajusta `--min-allow-confidence` al valor sellado (0.98 en Q4_0, 0.90 en Q8_0/F16); con el valor por defecto de 0.85 no se aplican.
- Riesgo de alucinación en el modo CoT experimental y en contextos ambiguos; el sistema depende de la puerta de riesgo y de la detección OOD para mitigarlo.
- No se documentan sesgos conocidos, composición completa del dataset de entrenamiento ni proceso de alineación (RLHF/DPO), lo que limita la evaluación de riesgos.
- La licencia Apache-2.0 permite uso comercial, pero la model card menciona verificación "Gate J" de dependencias sin copyleft; conviene auditar las dependencias del servidor `@j-tech-sa/decision-cli` antes de un despliegue comercial.
- El número de parámetros del repo safetensors (7,46 mil millones) no coincide con la denominación "4B" del nombre del modelo; conviene verificar el tamaño real antes de dimensionar hardware.

## Enlaces

- Hugging Face: https://huggingface.co/J-Tech-sa/J-Decision-4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
