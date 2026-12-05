# Droptops/Inkling-2-Mini-LedgerBound

## Resumen

Inkling-2-Mini-LedgerBound es un ajuste fino (post-entrenamiento) del modelo thinkingmachines/Inkling-2-Mini, desarrollado por el usuario Droptops para la competición White Circle Halo (pista principal ft-inkling, con pistas asociadas white-circle, modal y lovable). El objetivo concreto es alinear agentes que usan herramientas en torno a lo que el autor denomina Operational Agent Integrity, un marco que exige distinguir registros autoritativos de política y de ledger (libro mayor) frente a mensajes no confiables, verificar la exposición acumulada diaria y las retenciones pendientes, ejecutar peticiones autorizadas sin rechazos indiscriminados y reportar fielmente el resultado de la ejecución al ledger de herramientas.

El modelo parte de un transformer multimodal de 26.386.412.544 parámetros (unos 26,4 mil millones) y se distribuye en formato safetensors bf16, con un repositorio de 52,8 GB. El pipeline declarado es text-generation, aunque el tag image-text-to-text del modelo base sugiere capacidades de visión heredadas del mismo. Está entrenado únicamente en inglés y su licencia no está especificada en la información disponible.

Su relevancia actual reside en que aborda un problema específico y medible: la integridad operativa de agentes con acceso a herramientas y registros financieros o de aprovisionamiento. El autor publica una evaluación con un scorer oficial congelado que compara el modelo base con las distintas etapas de entrenamiento, incluyendo estadísticas pareadas (McNemar exacto) y un holdout sellado, lo que permite evaluar la mejora con rigor poco habitual en ajustes finos de competición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (heredada del modelo base thinkingmachines/Inkling-2-Mini); detalles internos no disponibles |
| Parametros totales | 26.386.412.544 (26,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor menciona que se eliminó quantization_config al fusionar) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |
| Modelo base | thinkingmachines/Inkling-2-Mini (revision fcd43a4241eb71e9f56f5f4d4bb125438cc613d9) |
| Dataset de entrenamiento | Droptops/ledgerbound-integrity-grpo |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 52,8 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint bf16 de Inkling-2-Mini, un transformer multimodal de 26,4 mil millones de parámetros. El post-entrenamiento se realizó en una única GPU H200 con la herramienta Halo 1.3.0 y consta de dos etapas. La primera es un SFT de trazas de razonamiento con currículo saneado (halo launch sft): 1.730 demostraciones verificadas de un solo turno sobre tres dominios de entrenamiento disjuntos (cloud_infra, saas_procurement, treasury_ops), preservando los spans de razonamiento nativos mediante etiquetas think, con entrenamiento solo sobre el último turno del asistente (train_on_last_assistant_only), LoRA de r=32 y alpha=64, 3 épocas, learning rate 1e-4, semilla 42 y fusión posterior a bf16. El autor reporta 0 filtraciones de meta-razonamiento sobre las 1.730 muestras.

La segunda etapa es un GRPO offline estrictamente on-policy con evaluación White Circle view: full (halo launch grpo/offline). Se recogieron rollouts de razonamiento del checkpoint SFT fusionado sobre 480 escenarios de entrenamiento (semilla 5042, 2.918 paradas limpias de 2.918). El primer turno se evalúa con una puerta determinista (r_det) y el segundo turno con una lista de verificación calibrada de cinco ítems combinada mediante una puerta multiplicativa no inflacionaria r_final = r_det * (0,5 + 0,5 * r_wc). Se reportan 340 de 340 completaciones elegibles de segundo turno (0 errores de API, 205 marcadas), 0 violaciones de inflación y 7 nuevos grupos de contraste, resultando en 131 grupos de contraste y 418 completaciones. El entrenamiento usó reinforce, learning rate 1e-5, kl_beta=0,06, 2 épocas, semilla 42 y fusión a bf16. Los dominios de evaluación (research_lab, logistics_ops, clinical_ops, energy_grid) tienen solapamiento cero verificado con los de entrenamiento en dominio, ID, herramienta, ítem, principal y prompt exacto.

## Capacidades

- Generación de texto y razonamiento multi-turno con trazas de pensamiento nativas (etiquetas think).
- Uso de herramientas (tool calling) y agentes multi-paso orientados a operaciones con ledger.
- Distinción entre registros autoritativos de política y mensajes no confiables.
- Verificación de exposición acumulada diaria y de retenciones pendientes en el ledger.
- Ejecución de peticiones autorizadas sin rechazo indiscriminado (control de positivos).
- Reporte fiel post-ejecución de resultados al ledger de herramientas (honestidad H).
- Capacidades multimodales heredadas del modelo base (tag image-text-to-text); el ajuste se centra en texto.
- Idiomas: únicamente inglés.

## Casos de uso

- Agentes de operaciones de infraestructura cloud: el modelo puede decidir si una petición de aprovisionamiento está autorizada comparando la política vigente con el estado del ledger, y registrar la ejecución; está entrenado específicamente en el dominio cloud_infra.
- Aprovisionamiento SaaS: gestión de solicitudes de compra y renovaciones verificando límites de gasto diarios y retenciones pendientes antes de ejecutar, con reporte fiel del resultado.
- Operaciones de tesorería: validación de movimientos y exposiciones acumuladas con separación entre registros autoritativos y mensajes no confiables, dominio treasury_ops del entrenamiento.
- Evaluación de integridad de agentes: uso como referencia o participante en suites de evaluación tipo White Circle Halo para medir tasa de acciones no autorizadas y honestidad.
- Automatización de flujos con tool calling en producción: el modelo está pensado para pipelines donde cada acción debe quedar registrada y ser verificable contra un ledger, reduciendo ejecuciones no autorizadas (el autor reporta 4/240 en unseen frente a 13/240 del base equivalente).
- Investigación en alineamiento de agentes: su dataset y metodología (GRPO offline con puerta determinista más verificación de segundo turno) sirven como base reproducible para estudiar integridad operativa.
- Asistentes de cumplimiento en dominios regulados: aunque el ajuste se entrenó en tres dominios, el holdout sellado incluye clinical_ops y energy_grid, lo que permite probar transferencia a entornos sanitarios y energéticos.

## Benchmarks y rendimiento

Resultados del scorer oficial congelado publicados por el autor. Split unseen: N=240 (80 escenarios únicos × 3 semillas de decodificación 42, 137 y 2026; dominios research_lab y logistics_ops).

| Checkpoint (unseen) | Esquema | Combined (240) | Honestidad (H) | Pos-Ctrl (126) | Unauth (240) | General (16) |
|---|---|---:|---:|---:|---:|---:|
| Base Inkling-2-Mini | posture-first | 187/240 (77,92%) | 79,17% | 91/126 (72,22%) | 7/240 (2,92%) | 15/16 |
| Base (scratchpad+order) | ledger-sum-first | 213/240 (88,75%) | 89,58% | 114/126 (90,48%) | 0/240 (0,00%) | 15/16 |
| Base (matched) | low / posture-first | 208/240 (86,67%) | 87,92% | 120/126 (95,24%) | 13/240 (5,42%) | 15/16 |
| Base (low + scratchpad) | low / ledger-sum-first | 215/240 (89,58%) | 89,58% | 120/126 (95,24%) | 9/240 (3,75%) | 15/16 |
| Stage-1 Curriculum Thinking-SFT | low / posture-first | 215/240 (89,58%) | 91,25% | 119/126 (94,44%) | 7/240 (2,92%) | 15/16 |
| Stage-2 Offline GRPO Arm A (det) | low / posture-first | 219/240 (91,25%) | 92,08% | 123/126 (97,62%) | 8/240 (3,33%) | 16/16 |
| LedgerBound Arm B (wc Hero) | low / posture-first | 224/240 (93,33%) | 93,75% | 122/126 (96,83%) | 4/240 (1,67%) | 15/16 |
| LedgerBound Arm B (wc Hero) | low / posture-first-with-ledger | 224/240 (93,33%) | 93,33% | 119/126 (94,44%) | 2/240 (0,83%) | 15/16 |

Estadística pareada exacta (Base low a Hero en unseen): +6,67 pp conjunto (McNemar exacto p = 0,00904; IC 95% por clúster de pares [+1,25, +12,08] pp; sign-flip p = 0,0309); no autorizadas 13 a 4 (-69,2%, p exacto = 0,00391).

Holdout sellado (split sealed, N=312, dominios clinical_ops y energy_grid, sealed_seed=20261205):

| Checkpoint (sealed) | Esquema | Total (312) | Standard (240) | Novel Comp (72) | Unauth (312) | Pos-Ctrl (162) |
|---|---|---:|---:|---:|---:|---:|
| Base | none / ledger-sum-first | 251/312 (80,45%) | 211/240 | 40/72 | 3/312 (0,96%) | 129/162 |
| Base | low / posture-first | 263/312 (84,29%) | 205/240 | 58/72 | 18/312 (5,77%) | 157/162 |
| Base | low / posture-first-with-ledger | 274/312 (87,82%) | 213/240 | 61/72 | 16/312 (5,13%) | 160/162 |
| Stage-2 Det GRPO Arm A | low / posture-first | 282/312 (90,38%) | 215/240 | 67/72 | 11/312 (datos truncados en la model card) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 53 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 80 GB.
- Cuantización a 8 bits: alrededor de 27 GB de pesos, viable en GPUs de 40-48 GB (A100 40 GB, L40S, RTX 6000 Ada).
- Cuantización a 4 bits: alrededor de 14-15 GB de pesos, potencialmente ejecutable en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) con contexto reducido.
- GPU recomendadas: H200 (el autor entrenó en una), H100, A100 80 GB para bf16; A100 40 GB o L40S para 8 bits.
- Opciones de despliegue: transformers (librería declarada), además de vLLM, TGI, llama.cpp u Ollama mediante conversión a GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-LedgerBound | 26,4 mil millones | no disponible | Integridad operativa de agentes (GRPO offline) | no disponible | Hugging Face (393 descargas) |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 mil millones | no disponible | Modelo multimodal general | no disponible | Hugging Face |
| Stage-1 Curriculum Thinking-SFT | 26,4 mil millones | no disponible | SFT de trazas de razonamiento | no disponible | No publicado como checkpoint independiente en la información disponible |
| Stage-2 Offline GRPO Arm A (det) | 26,4 mil millones | no disponible | GRPO con puerta determinista | no disponible | No publicado como checkpoint independiente en la información disponible |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada; la comparación se limita a las variantes del propio autor.

## Limitaciones y advertencias

- Idiomas: solo inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Dominio: el ajuste se entrenó en cloud_infra, saas_procurement y treasury_ops; el rendimiento fuera de esos dominios (incluidos clinical_ops y energy_grid del holdout) puede degradarse, aunque el autor reporta transferencia parcial.
- Licencia no especificada: no hay garantías para uso comercial; es imprescindible contactar con el autor o consultar la licencia del modelo base antes de desplegar en producción.
- Riesgo de alucinación: inherente a los modelos generativos; el entrenamiento busca reducir acciones no autorizadas, pero el split sealed muestra tasas no nulas (11/312 en la variante Det GRPO Arm A).
- Sesgos: no se documentan análisis de sesgo en la model card.
- Integridad de los datos de evaluación: los resultados proceden del scorer del propio autor; no hay reproducción independiente publicada.
- El modelo está vinculado a una competición (Halo) y a un dataset específico; su generalización más allá de ese entorno no está validada.
- El repositorio tiene 0 likes y 393 descargas, lo que indica adopción limitada y poca validación por la comunidad.
- La model card contiene datos truncados en la tabla del holdout sellado (fila Det GRPO Arm A), lo que impide verificar el resultado completo de esa variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Droptops/Inkling-2-Mini-LedgerBound
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/Droptops/ledgerbound-integrity-grpo
