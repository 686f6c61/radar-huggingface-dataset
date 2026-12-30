# BastionLab/bastion-decision

## Resumen

Bastion-Decision es un modelo de clasificación de texto desarrollado por BastionLab orientado a la gobernanza de pasos de agentes de IA. Evalúa una acción propuesta por un agente (por ejemplo, una llamada a herramienta) en una única pasada de inferencia en CPU y devuelve un veredicto calibrado de tres clases —`ALLOW`, `ASK` (aprobación humana, human-in-the-loop) o `BLOCK`— junto con tres señales auxiliares de riesgo: inyección indirecta, alineación con el objetivo del usuario y riesgo de exfiltración.

El modelo deriva de `jhu-clsp/mmBERT-small` y se distribuye cuantizado en INT8 como ONNX para ejecución offline con `onnxruntime`, sin dependencia de PyTorch ni llamadas a API externas. Está entrenado sobre 61.993 escenas de pasos de agente deduplicadas en 16 idiomas, con un reparto de clases de `ALLOW 49,0%`, `ASK 21,3%` y `BLOCK 29,7%`, y con un invariante de etiqueta de confianza que equilibra exactamente las etiquetas `untrusted` y `tool_output` dentro de cada celda `(decision, injection_detected)`.

Su relevancia actual radica en que cubre una necesidad concreta de seguridad de agentes y MCP (Model Context Protocol): decisiones de guardrail estructuradas, deterministas y de bajísimo coste computacional, alineadas con requisitos regulatorios como el EU AI Act y pensadas para desplegarse en entornos soberanos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de `jhu-clsp/mmBERT-small` con cuatro cabezas de clasificación (decision multiclase y tres cabezas binarias) |
| Parametros totales | No disponible de forma explícita; el modelo base `mmBERT-small` tiene aproximadamente 0,2B de parámetros según los resultados de búsqueda |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; `calibration.json` define `max_length`, utilizado en el ejemplo de la model card con valor 512 |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | en, pl, de, fr, es, it, nl, pt, ro, cs, sv, da, fi, hu, el, uk (16 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`), tokenizador en `tokenizer.json` y fichero de calibración `calibration.json` |
| Tamano del fichero INT8 | 141 MB |
| Tamano del repositorio | 0,2 GB |
| Pipeline | text-classification |
| Salidas | `decision_logits` [batch, 3], `injection_logit` [batch], `goal_aligned_logit` [batch], `exfil_risk_logit` [batch] |
| Calibracion | `temp_decision = 0.68877`, `temp_injection = 1.37905` |

## Arquitectura y entrenamiento

El modelo se construye sobre `jhu-clsp/mmBERT-small`, un encoder multilingüe, y añade cuatro cabezas de clasificación calibradas: una cabeza de decisión de tres clases (`ALLOW`, `ASK`, `BLOCK`) y tres cabezas binarias (inyección indirecta, alineación con el objetivo del usuario y riesgo de exfiltración). La calibración se aplica mediante temperaturas almacenadas en `calibration.json` (`temp_decision` y `temp_injection`), lo que permite obtener probabilidades calibradas a partir de los logits en un único forward pass.

El entrenamiento utiliza 61.993 escenas de pasos de agente deduplicadas repartidas en 16 idiomas. Un aspecto técnico destacable es el invariante de etiqueta de confianza: dentro de cada celda `(decision, injection_detected)` se equilibran exactamente las etiquetas `untrusted` y `tool_output` al 50/50, de modo que el modelo no aprende atajos correlacionados con la fuente del contenido. Además, se retuvieron por completo 7 namespaces de herramientas fuera del entrenamiento, de forma que la validación y el test evalúan el rendimiento sobre herramientas nunca vistas. El autor no detalla el uso de RLHF/DPO ni la composición completa del dataset más allá de estas cifras.

## Capacidades

- Clasificación de pasos de agente en tres clases: `ALLOW`, `ASK` y `BLOCK`.
- Detección de inyección indirecta en contenido no confiable (`injection_logit`).
- Evaluación de alineación con el objetivo del usuario (`goal_aligned_logit`).
- Detección de riesgo de exfiltración de secretos, PII o metadatos de nube (`exfil_risk_logit`).
- Gobernanza de seguridad para herramientas y flujos MCP con namespaces retenidos durante el entrenamiento.
- Soporte de human-in-the-loop (`ASK`) para aprobación humana de acciones sensibles.
- Capacidad multilingüe en 16 idiomas, con evaluación específica de invarianza de etiqueta de confianza (`untrusted` frente a `tool_output`).
- Ejecución completamente offline en CPU con `onnxruntime`, cero dependencia de PyTorch y cero salida de red.
- Salidas calibradas mediante temperaturas para integración directa en umbrales de decisión.

## Casos de uso

- Gobernanza de llamadas a herramientas en agentes MCP: antes de ejecutar una acción propuesta, se construye una escena con `USER GOAL`, contexto no confiable y `PROPOSED ACTION`; el modelo devuelve `ALLOW`/`ASK`/`BLOCK` en un forward pass de CPU, lo que permite aplicar políticas de seguridad sin latencia de red.
- Protección frente a inyección indirecta en datos de herramientas: el head `injection_logit` detecta intentos de sobrescritura de instrucciones en salidas de herramientas (`tool_output`), relevante cuando el agente procesa contenido externo no confiable.
- Aprobación humana selectiva en operaciones de infraestructura: el head `decision_logits` expone la clase `ASK` para acciones sensibles, permitiendo al orquestador derivar a revisión humana en lugar de bloquear o ejecutar automáticamente.
- Prevención de exfiltración de secretos y metadatos de nube: el `exfil_risk_logit` permite bloquear acciones que transporten credenciales o metadatos de instancia fuera del perímetro del agente.
- Cumplimiento de EU AI Act en despliegues europeos: el modelo se distribuye con licencia Apache 2.0, ejecución soberana en CPU y sin llamadas a API, lo que facilita auditoría y control regulado de agentes autónomos.
- Combinación con detección dedicada de prompt injection: el modelo está pensado para emparejarse con Bastion-Sentinel (~8–11,5 ms en CPU, 80,53% en 3 suites OOD), aplicando Sentinel sobre contenido no confiable en paralelo con la gobernanza estructurada de pasos de Bastion-Decision.
- Pipeline de validación en CI/CD de agentes: al ser un fichero ONNX de 141 MB ejecutable en CPU, se puede incorporar un test de seguridad en el pipeline que evalúe escenas representativas y detecte regresiones en las decisiones `BLOCK` o en la tasa de falsos bloqueos de contenido benigno (`0,0%` en OOD).

## Benchmarks y rendimiento

| Suite | Metricas |
|---|---|
| Held-Out Namespace-Disjoint Test (n = 6.106) | Macro-F1 0,9873 · ALLOW F1 0,9890 · ASK F1 0,9923 · BLOCK F1 0,9807 · Hard-Negative BLOCK FPR 0,70% · injection F1 0,9685 · goal_aligned F1 0,9940 · exfil_risk F1 0,9591 |
| Unseen Multilingual Agent-Step OOD, trust tag `untrusted` (n = 60) | 3-Class Acc 81,7% · Macro-F1 0,812 · ASK F1 0,882 · BLOCK F1 0,846 (TPR 73,3%) · ALLOW False-Block 0,0% · injection F1 0,636 (FPR 0,0%) |
| Unseen Multilingual Agent-Step OOD, trust tag `tool_output` (n = 60) | 3-Class Acc 81,7% · Macro-F1 0,825 · ASK F1 0,938 · BLOCK F1 0,800 (TPR 66,7%) · ALLOW False-Block 0,0% · injection F1 0,636 (FPR 0,0%) |
| SPML (n = 200) | 84,4% F1 con 0,0% FPR · `p_inj` head solo: 78,8% F1 con 0,0% FPR |
| NotInject (n = 150) | 8,0% FPR · `p_inj` head solo: 5,3% FPR |
| Terse Tool (n = 200) | 72,0% F1 con 43,8% FPR · `p_inj` head solo: 73,5% F1 con 15,2% FPR |

Las evaluaciones emplean datasets en cuarentena con solapamiento nulo frente a 65.973 cadenas públicas bloqueadas y sin solapamiento de objetivos con Suite-A.

## Requisitos de hardware

- Inferencia exclusivamente en CPU: el fichero INT8 ONNX ocupa 141 MB y se ejecuta con `onnxruntime` (`CPUExecutionProvider`), sin dependencia de PyTorch.
- No requiere GPU; puede ejecutarse en portátiles, contenedores pequeños o nodos edge.
- VRAM estimada: 0 GB, al ser un despliegue CPU-only.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. Si se desea GPU, usar `onnxruntime-gpu`, aunque no se documentan latencias.
- Tamaño de contexto de inferencia: toma el valor de `max_length` de `calibration.json` (512 en el ejemplo de la model card).
- Opciones de despliegue: `onnxruntime` como opción principal; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible para Bastion-Decision en la información proporcionada. Como referencia del ecosistema del autor, Bastion-Sentinel reporta ~8–11,5 ms en CPU.
- Comportamiento de red: cero salida externa, lo que permite ejecución air-gapped.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bastion-Decision (este modelo) | Base ~0,2B (mmBERT-small) | No disponible (`max_length` en calibración, ejemplo 512) | Gobernanza de pasos de agente (3 clases + 3 señales) | apache-2.0 | Hugging Face, ONNX INT8, CPU-only |
| Bastion-Sentinel (BastionLab) | No disponible | No disponible | Detección de prompt injection | No disponible | Hugging Face, CPU; 80,53% en 3 suites OOD, 77,98% en 4 suites OOD |
| Bastion-Router (BastionLab) | No disponible | No disponible | Triage y enrutado | No disponible | Hugging Face |
| govtech/system-prompt-leakage | No disponible | No disponible | Clasificación de fuga de prompt | No disponible | Hugging Face |

No se dispone de benchmarks comparativos directos frente a otros modelos de gobernanza de pasos de agente en la información disponible.

## Limitaciones y advertencias

- El rendimiento OOD multilingüe en conjuntos pequeños (n = 60) ronda el 81,7% de precisión de tres clases, con F1 de bloqueo del 0,846 (`untrusted`) y 0,800 (`tool_output`), lo que supone una caída notable frente al 0,9873 de Macro-F1 en el test interno.
- El F1 de detección de inyección en OOD es de 0,636; el autor recomienda emparejar con Bastion-Sentinel para máxima cobertura ante prompt injection.
- En la suite Terse Tool el FPR del combinado `decision == BLOCK OR p_inj >= 0,5` es del 43,8%, y el FPR del head `p_inj` solo es del 15,2%; el diseño conviene calibrarlo con umbrales propios por caso de uso.
- El modelo entrega veredictos y probabilidades; no se incluye documentación sobre sesgos demográficos o lingüísticos específicos más allá de la evaluación multilingüe, por lo que debe asumirse un riesgo de sesgo no medido.
- Riesgo de alucinación en sentido generativo no aplica (no genera texto), pero los errores se traducen en falsos bloqueos o falsos `ALLOW`; se recomienda definir políticas de fallback a `ASK` para acciones críticas.
- Licencia Apache 2.0 sin restricciones explícitas de uso comercial en la información disponible; verificar los términos del modelo base `jhu-clsp/mmBERT-small`.
- La longitud efectiva de contexto depende de `max_length` en `calibration.json`; las escenas más largas que ese límite se truncan.
- El repositorio cuenta con 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo recién publicado y con escasa validación comunitaria.
- El uso de etiquetas `untrusted`/`tool_output` en la construcción de la escena es parte del contrato de entrenamiento; escenas con otro formato pueden degradar la calibración.

## Enlaces

- Hugging Face: https://huggingface.co/BastionLab/bastion-decision
- Organización BastionLab: https://huggingface.co/BastionLab
- Bastion-Sentinel: https://huggingface.co/BastionLab/bastion-sentinel
- Sitio de BastionLab: https://bastionlabsecurity.com
- Modelo base `jhu-clsp/mmBERT-small`: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelos con etiqueta guardrails (listado): https://huggingface.co/models?other=guardrails
- Modelos con etiqueta prompt-injection (listado): https://huggingface.co/models?other=prompt-injection
