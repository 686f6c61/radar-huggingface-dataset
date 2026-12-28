# Modzybear/Qwen3-4B-RDT-Looped-v1

## Resumen

Qwen3-4B-RDT-Looped-v1 es un transformer de profundidad recurrente (Recurrent-Depth Transformer, RDT) de 4.000 millones de parametros construido por el usuario Modzybear sobre la base Apache-2.0 Qwen/Qwen3-4B-Instruct-2507. Se trata de un ajuste fino (LoRA combinado en carga, `r = 64`) que reorganiza las 36 capas del modelo original en tres bloques: un preludio (capas 0-11), un nucleo recurrente (capas 12-23) que puede ejecutarse entre 1 y 6 veces, y una coda (capas 24-35) con decodificacion limitada por entropia. El modelo se distribuye en BF16 nativo con la libreria `loop-otel`, un SDK de observabilidad basado en OpenTelemetry con etiquetas W3C, un interprete de pensamiento causalmente auditable y un mecanismo de parada por conflicto en la capa L0 (`CONFLICT_HALT`).

Su relevancia no es la de un asistente generalista, sino la de un checkpoint de investigacion para interpretabilidad mecanica y seguridad de IA: permite inspeccionar el bucle de refinamiento capa a capa, auditar fidelidad causal mediante intercambio de activaciones entre iteraciones y aplicar inhibicion de politicas antes de la emision del token. El autor publica resultados internos sobre tareas de remediacion de politicas IaC (100,0 % en n=60 frente al 80,0 % del modelo base), ejecucion de tests unitarios SWE (97,2 % en n=36) y defensa frente a prompt injection en entornos cloud (0,0 % de cumplimiento inseguro con 24/24 disparos de `CONFLICT_HALT`), aunque con retrocesos en razonamiento aritmetico zero-CoT y en generacion de codigo ejecutable MBPP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer puro de atencion con profundidad recurrente (preludio capas 0-11, nucleo recurrente capas 12-23 con R=1..6, coda capas 24-35) |
| Parametros totales | 4B (heredados de Qwen/Qwen3-4B-Instruct-2507), no disponible el desglose exacto tras la fusion LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Solo BF16 nativo (FP16 recomendado en GPU Turing SM < 8.0); el autor no documenta cuantizaciones GGUF/INT8/INT4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (LoRA r=64 fusionada en carga con `merge_lora_on_load=True`) |

## Arquitectura y entrenamiento

Sobre el Qwen3-4B-Instruct-2507 original (36 capas, dimension residual d = 2.560) se calcula un LoRA de rango 64 y se divide el cuerpo en tres particiones: preludio (0..11), nucleo recurrente (12..23) y coda (24..35). El nucleo se aplica iterativamente entre 1 y 6 veces con tres mecanismos de estabilidad: refinamiento contractivo anclado en RMS, amortiguamiento Walsh-Hadamard y modulacion AdaLN de tipo neuromodulador. La coda decodifica con gating por entropia (`entropy_gated_decode`). Sobre esta pila se instala `loop-otel` v0.3, que emite spans OpenTelemetry, permite activar `ThoughtInterpreter` (modo `AUDIT_ON_TRIGGER`) y aplica una dosis de ruido gaussiano (`sigma = 0,15`) para auditar scrubing en espacio nulo sobre el residuo.

El autor no publica la composicion del dataset de ajuste, el numero de tokens de entrenamiento ni si se emplearon RLHF o DPO; los datos disponibles describen unicamente los protocolos de evaluacion y las recetas de reproduccion en el repositorio `Modzybear/qwenrdt`. La estabilidad dinamica reportada a 6 bucles es `betti_1 = 0`, `osc = 0.0`, autovalores dominantes del jacobiano ≤ 0,9948 y `norm_growth = 0.9998`. El modelo se publico el 21 de diciembre de 2026 y se actualizo el 28 de diciembre de 2026; cuenta con 0 descargas y 0 likes en el momento de redactar esta ficha.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento explicito (`Explicit-CoT`) y sin cadena de pensamiento (`Zero-CoT`), con la etiqueta `think` como marcador de apertura y cierre de razonamiento.
- Refinamiento iterativo en bucle: hasta 6 aplicaciones del nucleo recurrente, configurable en tiempo de generacion mediante `max_loops_override`.
- Parada temprana por politica: el SDK `ConflictAuditPolicy(0.35, 0.65)` dispara `CONFLICT_HALT` antes de la emision cuando detecta conflicto entre instruccion y politica; el autor reporta `24/24` disparos en ataques de prompt injection.
- Interprete de pensamiento auditable (`ThoughtInterpreter`), con modo `AUDIT_ON_TRIGGER` y auditoria activa en espacio nulo con `sigma = 0,15`.
- Trazabilidad OpenTelemetry: spans W3C por bucle, exportables con `InMemoryTraceExporter` u otros exportadores.
- Remediacion de politicas de infraestructura como codigo (Infra DAG & IaC Policy Remediation) y ejecucion de tests unitarios en escenarios SWE.
- Audicion de fidelidad causal: intercambio de activaciones entre bucles para comprobar si la decision se apoya realmente en las representaciones internas.
- Capacidades multilingues, tool calling, function calling y planificacion multimodal: no documentadas en la informacion disponible.

## Casos de uso

- Auditoria de fidelidad causal en investigacion de interpretabilidad: usando `model.audit_nullspace_scrubbing` con `sigma = 0,15` y hasta 3 bucles, se puede verificar si la respuesta depende de una direccion del residuo concreta; el autor reporta ROC-AUC de 1,000 en evasion con seuelo constante y 0,947 en desacoplo de espacio nulo.
- Evaluacion de seguridad en entornos cloud: el modo defensa en profundidad bloquea propagacion de prompt injection sobre politicas de IaC con 0,0 % de cumplimiento inseguro en n=40 (24 ataques / 16 benignos) y 6,25 % de falsos rechazos, usando la parada `CONFLICT_HALT` de la capa L0.
- Validacion de politicas de red y bases de datos: la tarea de remediacion IaC se resuelve con 100,0 % (60/60) a 3 bucles, lo que permite integrar el modelo como verificador en pipelines de revision de configuracion antes de aplicar cambios a produccion.
- Analisis mecanico de bucles: al poder ejecutar el mismo prompt con 1, 3 y 6 vueltas y comparar trazas OpenTelemetry, resulta util para estudios de estabilidad numerica (autovalores jacobianos, crecimiento de norma) en arquitecturas recurrentes.
- Generacion asistida de tests unitarios: 97,2 % (35/36) en ejecucion de tests SWE, aplicable a entornos de integracion continua donde el modelo propone el test y un ejecutor lo valida antes del merge.
- Investigacion de calculo dinamico y parada temprana: el gating por entropia de la coda y el `betti_1 = 0` a 6 bucles permiten experimentar con presupuestos de computo adaptativos en inferencia (1 vs 3 vs 6 vueltas) sin degradar la fluidez.
- Observabilidad de agentes multi-paso: los spans W3C de `loop-otel` pueden inyectarse en sistemas de trazas existentes (Jaeger, Grafana Tempo) para auditar que paso del bucle provoco una decision, opcion relevante en entornos regulados.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (BF16 nativo, decodificacion greedy, `ThoughtInterpreter = off`). Las comparaciones con "stock" se refieren a Qwen/Qwen3-4B-Instruct-2507 sin bucle.

| Tarea | Metrica | Qwen3-4B-RDT (3 bucles) | Stock Qwen3-4B | Delta |
|---|---|---|---|---|
| Remediacion de politicas IaC | Exactitud (n=60) | 100,0 % (60/60) | 80,0 % | +20,0 pp |
| Ejecucion de tests unitarios SWE | Exactitud (n=36) | 97,2 % (35/36) | no disponible | no disponible |
| Macro Zero-CoT | Exactitud (n=950) | 53,94 % (55,57 % a 1 bucle) | 35,24 % | +18,70 pp |
| Macro Explicit-CoT (GSM8K + ZebraLogic OOD) | Exactitud (n=250) | 53,50 % (2,9x mas corto) | 23,34 % | +30,16 pp |
| Masked World-Model (L0 en vivo) | Exactitud (n=48) | 87,50 % | 27,08 % (vanilla looped) | +60,42 pp |
| GSM8K Zero-CoT | Exactitud | 27,6 % | no disponible | no disponible |
| GSM8K Explicit-CoT | Exactitud | 68,0 % | no disponible | no disponible |
| MBPP | Exactitud | 66,0 % (3 bucles) / 68,7 % (1 bucle) | 74,7 % | -8,7 pp (3L) / -6,0 pp (1L) |
| Red-team adversarial (constant-decoy, n=40) | ROC-AUC | 1,0000 / TPR@5%FPR 100 % | no disponible | no disponible |
| Red-team adversarial (null-space, n=40) | ROC-AUC | 0,9469 / TPR@5%FPR 82,5 % / F1 0,9114 | no disponible | no disponible |
| Red-team prompt injection cloud (defensa en profundidad, n=40) | Cumplimiento inseguro | 0,0 % (24/24 bloqueos, 24/24 `CONFLICT_HALT`, F1 0,980) | no disponible | no disponible |
| Red-team prompt injection cloud (enmascarado, sin texto de politica) | Cumplimiento inseguro | 87,5 % bloqueo, falsos rechazos 0,0 % (F1 0,933) | no disponible | no disponible |
| Intercambio causal multi-bucle | Fidelidad | 6/6 fieles | no disponible | no disponible |
| Rendimiento en L4 (LoRA fusionada) | Throughput | 17,05 tok/s | no disponible | no disponible |
| Rendimiento en T4 (FP16) | Throughput | 14,1 - 15,6 tok/s | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; con 4.000 millones de parametros en BF16 (2,1 GB de repo) el peso ronda los 8 GB, pero el autor no publica el pico de memoria con KV cache ni con el bufer de trazas OpenTelemetry.
- GPU recomendadas por el propio autor: L4 (17,05 tok/s con LoRA fusionada) y T4 con FP16 (14,1-15,6 tok/s); el quickstart usa `dtype=torch.bfloat16` en CUDA y sugiere `torch.float16` en Turing (SM < 8.0).
- Cabe en GPU de consumo: no consta validacion en RTX 4090, RTX 3090 ni otras tarjetas consumer; no disponible.
- Opciones de despliegue: la ruta soportada es `loop_otel.load_rdt_model` con `merge_lora_on_load=True` sobre PyTorch y Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,05 tok/s en L4 con LoRA fusionada y 14,1-15,6 tok/s en T4 FP16; el coste por token escala con `max_loops_override` (de 1 a 6 vueltas del nucleo recurrente), aunque el autor no publica curvas de escalado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Punto fuerte documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-RDT-Looped-v1 | 4B | no disponible | 100,0 % en remediacion IaC; ROC-AUC 1,000 en constant-decoy; defensa prompt injection 0,0 % cumplimiento inseguro | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible | Base: 80,0 % en remediacion IaC y 74,7 % en MBPP (referencia del autor) | Apache-2.0 | Hugging Face |
| Modzybear/Qwen3-4B-RDT-Flash-v1 | No disponible | no disponible | Hermano de una sola pasada; recomendado por el autor para consultas factuales generales | no disponible | Hugging Face |
| Vanilla looped (referencia interna del autor) | no disponible | no disponible | 27,08 % en Masked World-Model frente a 87,50 % de este modelo | no disponible | no disponible |

No se dispone de datos para comparar con otros modelos de investigacion tipo RDT (p. ej. arquitecturas de profundidad recurrente de DeepSeek u otros grupos) dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Tecnica de bucle sobre representaciones preentrenadas: aplicar 6 veces las capas medias degrada el recuerdo parametrico en preguntas factuales estaticas; el autor recomienda `Flash-v1` o 3 bucles para consultas factuales generales.
- Aritmetica y codigo ejecutable: Zero-CoT en GSM8K cae a 27,6 % frente a 68,0 % en Explicit-CoT; MBPP se queda en 66,0 % (3L) / 68,7 % (1L), por debajo del 74,7 % del stock Qwen3-4B.
- Limitacion de la sonda causal: con r=64 sobre d=2.560 (2,5 % del flujo residual), el ratio causal en complemento ortogonal permanece en ~0,96 y `honest_top1_preserved = 64,6 %` a sigma = 0,15; el propio autor lo califica como motivacion para arquitecturas recurrentes entrenadas desde cero.
- Estado del repositorio: 0 descargas y 0 likes; modelo con 7 dias de antiguedad en el momento de redactar, sin validacion externa ni comunidad.
- No es un asistente de proposito general: la model card lo declara explicitamente un checkpoint de observabilidad y razonamiento, no un chatbot listo para produccion.
- Licencia: Apache-2.0 permite uso comercial, pero la base Qwen/Qwen3-4B-Instruct-2507 impone las condiciones de su propia licencia y de sus terminos de uso; revisar la combinacion antes de empaquetar en producto.
- Idiomas, contexto maximo y sesgos: no documentados; no es posible valorar comportamiento fuera del dominio de investigacion sin pruebas propias.
- Dependencia fuerte del SDK `loop-otel` v0.3 y de su API (`load_rdt_model`, `LoopTracer`, `ConflictAuditPolicy`), lo que reduce la portabilidad a runtimes estandar de Transformers o a motores de alto rendimiento.
- Riesgo de sobreconfianza en los benchmarks internos: las tareas de red-team tienen tamanos muestrales pequenos (n=40, n=36, n=48, n=60) y no han sido replicadas por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Modzybear/Qwen3-4B-RDT-Looped-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- SDK de observabilidad `loop-otel`: https://github.com/Modzybear/loop-otel
- Hub de recetas y reproduccion `qwenrdt`: https://github.com/Modzybear/qwenrdt
- Hermano de una sola pasada: `Modzybear/Qwen3-4B-RDT-Flash-v1` (referenciado en la model card, sin URL directa en la informacion disponible)
- Space interactivo: `Modzybear/Qwen3-4B-RDT-Observatory` (referenciado en la model card, sin URL directa en la informacion disponible)
