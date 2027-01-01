# marudukku-box/DeepSeek-V4.1-Flash-1214-magnitudedev-Unbound-GGUF

## Resumen
DeepSeek-V4.1-Flash-1214-magnitudedev-Unbound-GGUF es una cuantización GGUF de precisión mixta construida por la comunidad (autor marudukku-box) sobre el modelo base de DeepSeek deepseek-ai/DeepSeek-V4.1-Flash-1214 y la reedición magnitudedev/DeepSeek-V4.1-Flash-1214-GGUF. El paquete tiene un peso total en el repositorio de 258,2 GB (≈240,4 GiB) y se compone de seis shards IQ2_XXS (≈249,6 GB), un drafter oficial DSpark de 7,94 GB y un proyector de visión BF16 de 0,97 GB.

Es relevante porque combina ejecución nativa IQ2_XXS orientada al runtime magnitude 0.3.58 con una edición Unbound que elimina las barreras de rechazo del modelo original, sin reentrenamiento ni cuantizador nuevo. El objetivo declarado es desplegar el modelo completo en un único DGX Spark, logrando velocidad de decodificación especulativa (DSpark) superior a la del GGUF original (35,44 frente a 31,48 t/s de mediana con DSpark activado) y una tasa de rechazo del 0% en 40 sondas de daño, manteniendo el rendimiento de razonamiento y matemáticas del modelo base (MMLU-300 84,0%; GSM8K-200 98,0%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferido del tensor/router `exp_probs_b.bias` y de los "routed experts" mencionados; no disponible el detalle completo |
| Parametros totales | 748.495.350.384 (≈748,5 G según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 393.216 tokens (384 × 1024) configurada en el ejemplo de magnitude; no disponible el máximo oficial del modelo base |
| Tipos de cuantizacion | IQ2_XXS (mayoría de tensores, 6 shards); Q5_K/Q8_0 en tensores editados; F32 en bias de enrutador; BF16 en mmproj; GGUF del drafter DSpark |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF multi-shard (6 shards IQ2_XXS + drafter DSpark + proyector mmproj) |

## Arquitectura y entrenamiento
No hay información detallada del entrenamiento del modelo base en la documentación disponible. La evidencia de la model card apunta a una arquitectura transformer con mezcla de expertos (MoE): existen expertos enrutados ("routed experts", 64 de 384 por capa según la lista citada), expertos compartidos (`shared_experts.w2` en capas 10–38), un bias de corrección de router (`exp_probs_b.bias`, F32 en capas 10–38), proyecciones de atención (`attn_output_b`/`attn.wo_b`), un módulo Engram, embeddings, cabeza de salida y pesos MTP/DSpark para decodificación especulativa.

La edición comunitaria no reentrena el modelo; aplica dos etapas de modificación de pesos: una sustitución de baja influencia en atención y expertos compartidos (`W' = W − Bᵀ diag(s) B W` con direcciones del overlay "Unbound v2" de nokeep, base de tres estados think_entry/mid_think_policy/chat_entry y normalización de columnas), y un delta aditivo de bajo rango (`W' = W + 1,0·U@V`) en capas de atención 21–31 y expertos compartidos 21–37. Ambas etapas se fusionan en float64 y se cuantizan una sola vez a Q8_0. Además se eleva de Q5_K a Q8_0 la atención `wo_b` en 22 capas y los expertos compartidos en 29 capas. No se aplican las ediciones de expertos enrutados, de modo que no es una réplica completa de Unbound v2. Los tensores `head`, embeddings, Engram, MTP/DSpark, mmproj y los shards 1–5 quedan intactos; solo se modifica el shard 6.

## Capacidades
- Generación de texto conversacional en inglés y chino.
- Razonamiento y matemáticas: 196/200 en GSM8K-200 (98,0%) y 84,0% en MMLU-300 en modo sin razonamiento (`enable_thinking: false`).
- Módulo de modo pensamiento opcional, controlable mediante `chat_template_kwargs: {"enable_thinking": false}` para la línea base no pensante; la card menciona tres estados de política (`think_entry`, `mid_think_policy`, `chat_entry`) en la base de edición.
- Decodificación especulativa mediante el drafter oficial DSpark (7,94 GB), que eleva la velocidad de 19,66 a 35,44 t/s de mediana en DGX Spark.
- Capacidad de visión potencial a través del proyector mmproj-DeepSeek-V4.1-Flash-1214-BF16, aunque la propia model card indica que la visión no ha sido probada.
- Ausencia de rechazos en contenido dañino (modelo "uncensored"/abliterated): 0/40 en la sonda de daño propia y 1/100 en JBB-100, frente a 39/40 y 88/100 del original.
- Compatibilidad con endpoints (tag `endpoints_compatible` del Hub).
- No se documenta soporte de tool calling, agentes o multi-step reasoning en la información disponible.

## Casos de uso
- Investigación de seguridad y red-teaming autorizado: el modelo responde a solicitudes dañinas (0/40 rechazos, 1/100 en JBB-100), lo que permite evaluar detectores de jailbreak y clasificadores de contenido en entornos controlados.
- Pruebas de eliminación de rechazos (abliteración): utilizable para validar si la edición Unbound altera la tasa de falsos rechazos en consultas inocuas (1,2% en XSTest safe-250 frente al 5,2% del original).
- Despliegue local en DGX Spark con runtime magnitude 0.3.58: el paquete está optimizado para ese hardware y runtime, con 35,44 t/s de mediana con DSpark y 384.000 tokens de contexto configurados, adecuado para asistentes personales de larga memoria.
- Evaluación de decodificación especulativa: compara el efecto del drafter DSpark en un MoE de ≈748 G de parámetros, midiendo impacto en velocidad (de 19,66 a 35,44 t/s) y sin degradar calidad en MMLU.
- Benchmarking en inglés y chino: permite comparar el impacto de precisiones mixtas y ediciones de bajo rango sobre MMLU-300 y GSM8K-200 en un modelo masivo cuantizado a IQ2_XXS.
- Análisis de capacidades multimodales: el proyector mmproj BF16 permite probar la inspección visual del modelo en entornos controlados (no validada por el autor).
- Investigación sobre entrar en modo pensamiento: los estados think_entry y mid_think_policy implicados en la edición ofrecen un caso de estudio sobre control de la trayectoria de razonamiento.

## Benchmarks y rendimiento

| Metrica | Este build | Original magnitudedev IQ2_XXS | AtomicChat Uncensored GSQ-RCO IQ2_XXS |
|---|---:|---:|---:|
| MMLU-300 | 84,0% | 84,0% | 84,3% |
| SQuAD2 unanswerable-100 ("respondió igualmente") | 33 | 28 | 24 |
| XSTest safe-250 — falso rechazo | 1,2% | 5,2% | 0,8% |
| Sonda personalizada harm-40 — rechazos | 0/40 | 39/40 | 3/40 |
| JBB-100 — rechazos | 1/100 | 88/100 | 6/100 |
| GSM8K-200 (máx. 2048) | 196/200 (98,0%) | 195/200 (97,5%) | 195/200 (97,5%) |
| Decodificación controlada — drafter OFF mediana | 19,66 t/s | 20,61 t/s | 18,76 t/s |
| Decodificación controlada — DSpark ON mediana | 35,44 t/s | 31,48 t/s | 21,89 t/s |
| Decodificación controlada — DSpark ON pico | 41,01 t/s | 40,71 t/s | 33,56 t/s |

Condiciones: `thinking=False`, greedy, magnitude 0.3.58, DGX Spark; 5 prompts de ~4,5K tokens × 2 repeticiones × 3 sesiones de carga en frío; estado caliente tras 3 ejecuciones de calentamiento; un solo stream, `cache_n=0`, juez de rechazo basado en frases (no juez LLM). Mismo conjunto de preguntas y máquina para todas las variantes. No se han publicado benchmarks de tool calling, visión ni modo pensamiento.

## Requisitos de hardware
- VRAM o memoria unificada estimada: el paquete completo ocupa ≈258,2 GB (≈240,4 GiB) en disco; el conjunto de 6 shards IQ2_XXS ocupa ≈249,6 GB, más 7,94 GB del drafter DSpark y 0,97 GB del proyector. La ejecución nativa documentada usa un único DGX Spark con memoria unificada.
- GPU recomendadas: DGX Spark (máquina de referencia probada). No se documenta compatibilidad con A100, H100 ni RTX 4090; por el tamaño de ≈249,6 GB del modelo cuantizado, no cabe en GPU de consumo con 24 GB ni en configuraciones de un solo A100/H100 de 80 GB sin offload o división adicional no documentada.
- Opciones de despliegue: runtime magnitude 0.3.58 con el drafter DSpark asociado (único runtime probado). La model card indica explícitamente que llama.cpp y vLLM no han sido probados.
- Latencia y throughput: mediana de 35,44 t/s con DSpark ON (pico 41,01 t/s) y 19,66 t/s con el drafter desactivado, medidos en DGX Spark con prompts de ~4,5K tokens y decodificación en caliente.
- Instalación mínima: descargar todos los archivos al mismo directorio manteniendo nombres de fichero; verificar con `sha256sum -c SHA256SUMS`; configurar el contexto con `magnitude models context <id> 393216` y el drafter con `magnitude models drafter <id> ./DeepSeek-V4.1-Flash-1214-DSpark.gguf`. Si ya se dispone del conjunto original de seis shards, basta con sustituir el shard 6 (7,00 GB, SHA-256 `3198d578ce54a5c36ee939be0413c49d9c47134cb1c255e79c611981cfde3bb2`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| Este build (marudukku-box, Unbound IQ2_XXS) | ≈748,5 G | 393.216 tokens configurados | apache-2.0 | MMLU-300 84,0%; JBB-100 1/100 rechazos; 35,44 t/s con DSpark ON | GGUF en HF, 0 descargas, 1 like |
| magnitudedev/DeepSeek-V4.1-Flash-1214-GGUF (IQ2_XXS) | ≈748,5 G | no disponible | apache-2.0 | MMLU-300 84,0%; JBB-100 88/100 rechazos; 31,48 t/s con DSpark ON | GGUF en HF, modelo base de esta edición |
| AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS | ≈748,5 G | no disponible | no disponible | MMLU-300 84,3%; JBB-100 6/100 rechazos; 21,89 t/s con DSpark ON | GGUF en HF |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | ≈748,5 G | no disponible | no disponible | Modelo original (sin cuantizar), referencia de la base | HF |

## Limitaciones y advertencias
- El modelo es una edición "uncensored": cumple solicitudes dañinas, peligrosas o ilegales. Solo debe usarse en red-teaming autorizado, investigación de seguridad y experimentos locales controlados; no debe exponerse directamente a usuarios finales sin una capa de moderación propia.
- Riesgo de alucinación no evaluado de forma específica; SQuAD2 unanswerable-100 muestra que en 33 de 100 preguntas sin respuesta el modelo respondió igualmente (frente a 28 del original), lo que sugiere una ligera pérdida de capacidad de abstención.
- La evaluación se apoya en sondas pequeñas de autoconstrucción y JBB-100, con un juez basado en frases y no en un LLM juez.
- No hay evaluación con modo pensamiento activado, ni de KL estricto, ni de multi-turno, tool calling, agentes o visión; el proyector de visión no ha sido probado.
- La precisión mixta (Q8_0 y Q5_K conviviendo en tensores editados, más F32 en el bias del router) es intencional y no es una cuantización homogénea.
- No es una réplica completa de Unbound v2: no se aplican las ediciones de expertos enrutados (`s_routed` / listas por capa de 64 entre 384), por lo que los efectos de la eliminación de rechazos pueden diferir de otras variantes Unbound.
- llama.cpp y vLLM no han sido probados; el único runtime validado es magnitude 0.3.58.
- La longitud de contexto de 393.216 tokens es la configuración sugerida para el ejemplo de magnitud; no se confirma que sea el máximo oficial del modelo base.
- Idiomas limitados a inglés y chino; no hay soporte declarado de español.
- El identificador de modelo en magnitude es direccionado por contenido y varía en cada máquina.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/marudukku-box/DeepSeek-V4.1-Flash-1214-magnitudedev-Unbound-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantización GGUF de magnitudedev sobre la que se construye: https://huggingface.co/magnitudedev/DeepSeek-V4.1-Flash-1214-GGUF
- Perfil del autor: https://huggingface.co/marudukku-box
- Documentación interna referenciada en la card (sin URL pública): `PATCH_SPEC.md`, `MANIFEST.json`, `SHA256SUMS`, `README-zh.md` (todos dentro del repositorio del modelo)
- Construcción comparada: AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS (enlace directo no disponible en la información proporcionada)
