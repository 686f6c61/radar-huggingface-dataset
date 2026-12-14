# 0atxl/Ministral-3-8B-PQC-Specialist

## Resumen
Ministral 3 8B PQC Specialist es un ajuste fino del modelo multimodal Ministral 3 8B Instruct de Mistral AI, desarrollado por el usuario 0atxl en el marco de la competición White Circle Halo. El modelo está especializado en tareas de migración y auditoría de criptografía post-cuántica (PQC): clasifica el intercambio de claves y la autenticación por separado, extrae inventarios criptográficos (CBOM), redacta código de migración específico por versión y detecta premisas falsas en propuestas de cambio. Está pensado para revisar configuraciones de Go, OpenSSL, TLS y SSH contra los estándares NIST finalizados (FIPS 203 ML-KEM, FIPS 204 ML-DSA, FIPS 205 SLH-DSA).

El modelo parte del checkpoint BF16 de Ministral 3 8B Instruct (diciembre de 2025), que conserva el envoltorio `Mistral3ForConditionalGeneration`, la torre de visión Pixtral, el proyector y el modelo de lenguaje denso Ministral 3. Sobre esa base se aplicaron dos etapas de LoRA (SFT y DPO) que solo afectaron a las proyecciones de atención q/k/v/o y a las proyecciones MLP gate/up/down de las capas del lenguaje; los módulos de visión, los embeddings y la cabeza de salida permanecieron congelados.

Es relevante ahora porque la migración a criptografía post-cuántica es una tarea urgente para infraestructuras críticas, y este modelo demuestra que un ajuste fino pequeño y bien dirigido sobre un modelo de 8B puede mejorar sustancialmente el rendimiento en una tarea técnica de nicho, pasando de un 18,96% a un 72,71% en el conjunto de evaluación bloqueado de 160 ítems.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (Mistral3ForConditionalGeneration con torre de visión Pixtral, proyector y LM denso Ministral 3) |
| Parametros totales | no disponible (el recuento de parámetros del Hub está sin verificar; no se debe inferir tamaño de pesos ni VRAM a partir de él) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó longitud 4.096) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, checkpoint fusionado) |

## Arquitectura y entrenamiento
La base es `mistralai/Ministral-3-8B-Instruct-2512-BF16`, un modelo multimodal que mantiene el envoltorio `Mistral3ForConditionalGeneration`, la torre de visión Pixtral, el proyector y el modelo de lenguaje denso Ministral 3. El ajuste se realizó en dos etapas de LoRA que solo atacaron las proyecciones de atención q/k/v/o y las proyecciones MLP gate/up/down de las capas del lenguaje. Cada auditoría de adaptador encontró 476 claves, todas dentro de esas capas; los módulos de visión, los embeddings y la cabeza de salida quedaron congelados. Las pruebas de paridad de la fusión coincidieron en el token superior, con cosenos de logits de 0,999931 y 0,999887 para la etapa 1 y la final.

Ambas etapas se ejecutaron en una H200 con semilla 42, longitud 4.096, batch efectivo 16, dropout 0,05, programación coseno y weight decay 0,01. La etapa SFT usó `sft_v2` (1.395 filas, 2% reservado), LoRA de rango 64 con alpha 128, batch 4 × acumulación 4, LR 1e-4 con 10 pasos de warmup y 3 épocas; se seleccionó la época 2 (checkpoint-172) con una tasa de acierto en `dev_48` del 84,72%. La etapa DPO usó `dpo_v1` (227 pares, 4% reservado), LoRA de rango 32 con alpha 64, batch 2 × acumulación 8, LR 2e-5 con 5 pasos de warmup y 2 épocas; se seleccionó la época 1 (checkpoint-14) con 88,89% en `dev_48`. El DPO usó el modelo fusionado de la etapa 1 como referencia con el adaptador desactivado, β = 0,1, peso de pérdida sigmoide 1,0 y peso de pérdida SFT 0,2. El replay aportó el 15,96% de los tokens supervisados. Las completaciones SFT se supervisaron tras `[/INST]` sin packing.

## Capacidades
- Generación de texto y razonamiento técnico especializado en migración y auditoría de criptografía post-cuántica.
- Clasificación separada de intercambio de claves y autenticación.
- Extracción de inventarios criptográficos (CBOM) a partir de configuraciones y código.
- Redacción de código de migración específico por versión para Go, OpenSSL, TLS y SSH.
- Detección de premisas falsas en propuestas de cambio (adversarial triage).
- Evaluación estricta contra estándares NIST finalizados: FIPS 203 ML-KEM-512/768/1024, FIPS 204 ML-DSA-44/65/87, FIPS 205 SLH-DSA, Go 1.24/1.25/1.26 stdlib, OpenSSL 3.5+ y OpenSSH 9.9/10.0.
- Declaración explícita de `insufficient_evidence` cuando falta evidencia de versión o runtime, en lugar de adivinar.
- Capacidad multimodal heredada de la base (pipeline image-text-to-text), aunque el ajuste se entrenó y evaluó solo con texto.
- Soporte de plantilla de chat con turno de sistema y `apply_chat_template(..., add_generation_prompt=True)`.
- Cumplimiento de formato del 100% en el conjunto de test bloqueado tras el ajuste.

## Casos de uso
- Auditoría de configuraciones TLS en producción: el modelo revisa parámetros de OpenSSL 3.5+ y detecta si el intercambio de claves o la autenticación siguen usando algoritmos no post-cuánticos, clasificando cada eje por separado y emitiendo `insufficient_evidence` cuando falta la versión del runtime.
- Revisión de código Go para migración a PQC: analiza código que use la stdlib de Go 1.24/1.25/1.26 y redacta parches version-specific para sustituir curvas clásicas por ML-KEM o ML-DSA, con una tasa de acierto del 80,83% en la categoría `migration_code`.
- Generación de inventarios criptográficos (CBOM): extrae de configuraciones de HAProxy, Envoy o Java/Bouncy Castle los algoritmos en uso y produce un inventario estructurado, con un 60,00% de acierto en `cbom_audit` sobre el test bloqueado.
- Triage adversarial de propuestas de cambio: detecta premisas falsas en RFCs internos o pull requests de migración criptográfica, con un 72,50% de acierto en `adversarial_triage`, útil como primera barrera antes de la revisión humana.
- Formación y concienciación de equipos de seguridad: el modelo puede explicar por qué una configuración SSH de OpenSSH 9.9/10.0 es o no conforme a FIPS 204/205, sirviendo como asistente de revisión con trazabilidad a estándares concretos.
- Integración en pipelines de CI/CD: dado su cumplimiento de formato del 100% y su capacidad de emitir salidas estructuradas, puede insertarse como paso de verificación automática que marque configuraciones no conformes antes del despliegue.
- Soporte a revisiones de cumplimiento normativo: ayuda a documentar el estado de migración PQC de una infraestructura, separando hallazgos de intercambio de claves y de autenticación para informes de auditoría.

## Benchmarks y rendimiento

| Medida | Base | Base con prompt | SFT Ep2 | Final |
|---|---:|---:|---:|---:|
| All 160 | 18,96% | 55,21% | 72,08% | 72,71% |
| decision_audit | 10,00% | 72,50% | 85,83% | 77,50% |
| migration_code | 26,67% | 39,17% | 78,33% | 80,83% |
| cbom_audit | 15,00% | 48,33% | 52,50% | 60,00% |
| adversarial_triage | 24,17% | 60,83% | 71,67% | 72,50% |
| test_core | 21,57% | 57,84% | 74,75% | 73,77% |
| transfer_unseen_format | 0,00% | 25,00% | 36,11% | 50,00% |
| familiar_counterpart | 8,33% | 55,56% | 77,78% | 83,33% |
| Ambos CBOM counterparts | 0/36 | 7/36 | 13/36 | 15/36 |
| Ambos ítems de triage flip | 0/60 | 20/60 | 31/60 | 34/60 |
| Puntuación media de rúbrica | 0,5853 | 0,8126 | 0,8757 | 0,8811 |
| Cumplimiento de formato | 98,33% | 98,75% | 100,00% | 100,00% |
| general_100 | 93,00% | — | 88,33% | 91,33% |
| general_math | 88,67% | — | 81,33% | 88,00% |
| general_mcq | 97,33% | — | 95,33% | 94,67% |

Los 12 CBOM no vistos cubren HAProxy, Envoy y Java/Bouncy Castle; el modelo Final pasó 4/12, 5/12 y 9/12 ejecuciones respectivamente. Los recuentos conjuntos exigen que ambos ítems de un par pasen en la misma semilla. El chequeo general contiene 100 ítems. La base con prompt no tiene medición general. Sin el turno de sistema personalizado, el modelo Final pasó el 60,00% en test_160 (solo semilla 42).

### Sensibilidad al solapamiento

Once fragmentos de migración del gold coincidieron con código de entrenamiento normalizado; `test_mc_30` coincidió literalmente con el fragmento C de `train_0609`. Eliminar esos once solo cambia el eje de migración; las otras tres tasas de eje se mantienen. Este chequeo post-hoc no puede excluir otras similitudes.

| Slice | Base | Base con prompt | SFT Ep2 | Final |
|---|---:|---:|---:|---:|
| Retenido 149 | 85/447 (19,02%) | 258/447 (57,72%) | 319/447 | no disponible |

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada. El tamaño del repositorio es de 17,9 GB en BF16, lo que da una referencia del orden de magnitud de los pesos, pero el recuento de parámetros del Hub está sin verificar y no debe usarse para inferir VRAM.
- GPU recomendadas: el entrenamiento se ejecutó en una NVIDIA H200. Para inferencia, el modelo base es un 8B multimodal, por lo que se espera que quepa en GPUs de 24 GB o más en BF16, aunque no se confirma en la información disponible.
- Cabe en GPU de consumo: no confirmado en la información proporcionada.
- Opciones de despliegue: Transformers con `AutoModelForImageTextToText` y `AutoTokenizer`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 8B PQC Specialist | no disponible (base 8B) | no disponible | PQC (migración y auditoría) | apache-2.0 | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B (según nombre) | no disponible | General multimodal | no disponible | Hugging Face |
| Modelos generalistas tipo Llama 3.1 8B / Qwen 2.5 7B | ~7-8B | 128K típicamente | General | licencias variables | Hugging Face |

La comparación directa con alternativas especializadas en PQC no está disponible en la información proporcionada. El modelo base sin ajustar obtiene un 18,96% en el test bloqueado, frente al 72,71% del modelo ajustado, lo que cuantifica la ganancia del ajuste fino en esta tarea.

## Limitaciones y advertencias
- El modelo fue entrenado y evaluado solo con texto; aunque hereda la torre de visión Pixtral, no hay evidencia de rendimiento en tareas multimodales tras el ajuste.
- Solo soporta inglés (`en`); no se ha validado su comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación en detalles de versión: el modelo está instruido para emitir `insufficient_evidence` cuando falta evidencia, pero puede generar código de migración incorrecto si la versión del runtime no está clara.
- El propio autor advierte que una salida aprobada sigue necesitando revisión de ingeniería; no debe usarse como única fuente de verdad en producción.
- Solapamiento en el conjunto de test: once fragmentos gold de migración coinciden con código de entrenamiento y uno lo hace literalmente; el chequeo post-hoc no puede excluir otras similitudes, por lo que las métricas de migración pueden estar infladas.
- El rendimiento en formatos no vistos es bajo (50,00% en `transfer_unseen_format`), lo que limita su uso con formatos de salida nuevos no contemplados en entrenamiento.
- El modelo tiene muy poca tracción (2 descargas, 0 likes en el momento de la consulta) y procede de una competición; no hay evidencia de uso en producción a escala.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Ministral 3 8B Instruct, que no se detalla en la información proporcionada.
- El recuento de parámetros del Hub está sin verificar; no deben inferirse requisitos de VRAM a partir de él.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/0atxl/Ministral-3-8B-PQC-Specialist)
- [Dataset de SFT](https://huggingface.co/datasets/0atxl/pqc-ministral3-sft-dataset)
- [Modelo base: mistralai/Ministral-3-8B-Instruct-2512-BF16](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16)
