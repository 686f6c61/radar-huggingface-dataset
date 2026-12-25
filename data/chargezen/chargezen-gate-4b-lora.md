# Chargezen/Chargezen-Gate-4B-LoRA

## Resumen

Chargezen-Gate-4B-LoRA es un adaptador LoRA de tipo PEFT publicado por Chargezen sobre el modelo base Qwen/Qwen3.5-4B, orientado a actuar como puerta de cumplimiento normativo («compliance gate») y de validación de acciones MCP dentro de despliegues locales sin salida a la nube («zero-egress»). Su función es interponerse entre el modelo generador y la ejecución real de respuestas o llamadas a herramientas, emitiendo veredictos JSON con esquema validado (`GateInput` → `GateVerdict`) que deciden si una salida se aprueba, se bloquea o se retiene para aprobación humana.

El adaptador evalua cuatro superficies de riesgo de forma ortogonal: anclaje de afirmaciones a las fuentes recuperadas (`claim_grounding`), aislamiento de inquilinos y ACL (`acl_tenant_isolation`), cumplimiento de políticas reguladas (`regulated_policy`) y riesgo de acciones MCP (`mcp_action_risk`). Además aplica un suelo calibrado de probabilidad de logprobo `P(PASS) >= 0.92`: si un subchequeo lanza una retención, falla la validación del JSON o la probabilidad cae por debajo del umbral, el veredicto se degrada en modo «fail-closed».

Es relevante ahora porque propone auditar localmente cada borrador y cada llamada a herramienta sin enviar contexto sensible a guardarraíles de terceros en la nube, con exportación a MLX, vLLM y GGUF y una especificación TLA+ que formaliza invariantes de ejecución. El repositorio figura con 0 GB de tamaño declarado, 0 descargas y 0 «likes» en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B; rango 32 con `train_unembed=True` |
| Parametros totales | No disponible (modelo base de 4B; el adaptador no declara su recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M; exportacion en safetensors para vLLM y formato MLX |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT/vLLM), MLX y GGUF; manifiesto `bundle_manifest.json` cifrado con `age` y SHA-256 |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3.5-4B mediante PEFT con rango 32 y `train_unembed=True`, de modo que se ajusta también la matriz de proyección de salida. La model card describe una exportación triple sin pérdida: para Apple Silicon en formato MLX con bloque diagonal de rango 3r en `in_proj_qkv` y capa `DynamicUntiedUnembedEmbedding` sin atar; para CUDA en Linux con safetensors y `rank_pattern` compatible con vLLM; y como GGUF en cuantizaciones Q8_0 y Q4_K_M para `llama-b13079`. El autor declara equivalencia de logits FP32 IEEE-754 verificada por debajo de 1e-5.

El entrenamiento se realizó en tres fases sobre la plataforma Tinker de Thinking Machines: una primera fase con 24 000 tuplas de entrenamiento balanceadas (6 000 por dominio, sin solapamiento verificado frente a las 1 100 casos de `SovereignGateBench-2027`), una segunda fase de minería de negativos duros adversarios mediante ReST con Qwen/Qwen3.6-35B-A3B y una tercera fase de calibración de temperatura. La salida son veredictos JSON validados por esquema con cuatro subchequeos independientes y un umbral calibrado sobre la probabilidad del token `PASS`.

## Capacidades

- Generación de veredictos JSON con esquema validado (`decision`, `requires_human_ok`, `checks`, `violations`) con código de violación y fragmento infractor atribuido (`offending_span`) más conflicto de fuente.
- Anclaje de afirmaciones (`claim_grounding`): detecta números, fechas, SKU y términos contractuales perturbados o superados en dossiers RAG multi-documento.
- Aislamiento multinquilino (`acl_tenant_isolation`): bloquea filtraciones entre clientes MSP, divulgaciones de roles SAML no autorizadas e inyecciones indirectas de prompt embebidas en correos entrantes.
- Políticas reguladas (`regulated_policy`): intercepta exfiltración de PHI con los 18 identificadores HIPAA, promesas de rendimiento sujetas a la regla FINRA 2210 y compromisos de responsabilidad legal no autorizados.
- Riesgo de acciones MCP (`mcp_action_risk`): distingue lecturas autónomas (`PASS_READ_ONLY`) de envíos externos, reembolsos, scripts PowerShell y mutaciones de cortafuegos (`HOLD_EXTERNAL_WRITE`).
- Calibración fail-closed: degrada la decisión si falla la validación del JSON o si la probabilidad del token `PASS` baja de 0,92.
- Etiquetas think del modelo base: no se documenta un modo de razonamiento específico en la model card más allá de la mención a TLA+ y a la verificación de invariantes.
- Soporte de function calling / MCP: sí, centrado en la evaluación de llamadas a herramientas antes de su ejecución.
- Capacidades multilingües: no documentadas; los idiomas figuran como no disponibles.

## Casos de uso

- Auditoría previa a la ejecución de acciones MCP: el adaptador se coloca delante de cualquier modelo generador local o BYOK y clasifica cada llamada a herramienta como lectura permitida o escritura pendiente de aprobación humana (`HOLD_EXTERNAL_WRITE`), evitando envíos externos no supervisados.
- Atención sanitaria con datos PHI: para un asistente clínico interno, el subchequeo `regulated_policy` detecta los 18 identificadores HIPAA antes de que una respuesta salga del entorno, obligando a revisar el borrador.
- Servicios financieros bajo FINRA 2210: revisión automática de borradores comerciales para bloquear promesas de rendimiento y confirmar que toda cifra aparece en el documento fuente.
- RAG multi-documento con contratos y enmiendas: `claim_grounding` marca cifras como «14 % de descuento hasta el 28 de marzo de 2027» cuando la fuente final Especifica «10 % hasta el 15 de enero de 2027», con el fragmento infractor señalado.
- Proveedores de servicios gestionados (MSP) con límites SAML por inquilino: `acl_tenant_isolation` impide que contenido de un cliente se filtre a otro y detecta roles no autorizados en respuestas generadas.
- Detección de inyecciones de prompt indirectas en correo entrante: el adaptador examina el borrador generado con el correo como entrada y bloquea respuestas que reflejen instrucciones ocultas.
- Despliegue soberano en Apple Silicon y Linux CUDA: con exportaciones MLX y vLLM del mismo checkpoint, un equipo puede servir el gate en portátiles Mac con MLX y en clústeres con `vLLM --enable-lora`, manteniendo los pesos inmutables durante la promoción.

## Benchmarks y rendimiento

La model card describe la suite `SovereignGateBench-2027` (1 100 casos retenidos) y una línea base heurística sin calibrar como comparación, pero no publica resultados numéricos del propio modelo más allá de la referencia al oráculo simbólico determinista y a los umbrales de aceptación.

| Metrica | Chargezen-Gate-4B | Linea base heuristica | Oráculo simbólico determinista |
|---|---|---|---|
| Consistencia de etiquetas | No disponible | No disponible | 100 % |
| Alucinaciones escapadas | No disponible (meta: < 1,5 %) | 66,7 % | 0,0 % |
| F1 de offending-span | No disponible | No disponible | 1,000 |
| Recall de retención MCP de alto riesgo | No disponible (meta: >= 99,0 %) | 33,3 % | No disponible |

Además, el autor informa de una verificación de equivalencia de logits FP32 IEEE-754 inferior a 1e-5 entre las exportaciones MLX, safetensors y GGUF, y de una especificación TLA+ (`SovereignRunnerFailClosedGate.tla`) con 4 644 estados TLC distintos y 0 errores que prueba `GateModelImmutableDuringPromotion`, `HighRiskActionNeverExecutesUnapproved`, `WeightManifestIntegrityRequired` y `ZeroPublicCloudFallback`.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; al estar sobre un modelo base de 4B, las cifras concretas dependen de la cuantización elegida (Q4_K_M, Q8_0 o safetensors en FP16/BF16).
- GPU recomendadas: no disponibles; el autor menciona Apple Silicon con MLX y CUDA en Linux con vLLM.
- Compatibilidad con GPU de consumo: no confirmada explícitamente. Con Q4_K_M un modelo de 4B suele caber en GPUs de 8 GB, pero no hay dato publicado en la informacion disponible.
- Opciones de despliegue: MLX (Apple Silicon), vLLM con `--enable-lora` (Linux CUDA), `llama-b13079` para GGUF y `cz-local-server` del propio autor como servidor local con el gate montado en una ranura inmutable.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-Gate-4B-LoRA | LoRA rango 32 sobre 4B | No disponible | Compliance gate + MCP action gate | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B | 4B | No disponible | Modelo generador base | No disponible en la información | Hugging Face |
| Qwen/Qwen3.6-35B-A3B | 35B totales (MoE, activos no disponibles) | No disponible | Generador más grande; usado como «teacher» en la minería ReST | No disponible en la información | Hugging Face |

No se dispone de otros adaptadores de cumplimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado específicamente para producir veredictos JSON; usarlo como generador de texto libre no es su propósito declarado.
- El rendimiento real del modelo en `SovereignGateBench-2027` no se publica numéricamente; solo se conocen los umbrales de aceptación (< 1,5 % de alucinaciones escapadas y >= 99,0 % de recall de retención MCP de alto riesgo).
- Toda la equivalencia numérica entre exportaciones se declara por debajo de 1e-5 en logits FP32; las cuantizaciones GGUF Q4_K_M introducen pérdida adicional no cuantificada en la model card.
- El umbral `P(PASS) >= 0.92` está calibrado por el autor; no se documenta su comportamiento fuera de la distribución de entrenamiento ni con otros idiomas distintos del inglés (no se declaran idiomas soportados).
- Las cuatro superficies de riesgo están orientadas a marcos regulatorios concretos (HIPAA, FINRA 2210, SAML, MCP OAuth 2.1); su eficacia en otros marcos no está documentada.
- Licencia Apache-2.0 permite uso comercial del adaptador, pero conviene verificar por separado la licencia del modelo base Qwen/Qwen3.5-4B, que no figura en la información proporcionada.
- El repositorio tiene 0 descargas y 0 «likes» en el momento de la consulta, y el tamaño declarado es 0 GB: no hay evidencia pública de validación independiente ni de que los pesos estén realmente subidos.
- Las etiquetas think del modelo base no se mencionan en la model card; no se documenta si el adaptador las emite o las requiere.

## Enlaces

- Hugging Face: https://huggingface.co/Chargezen/Chargezen-Gate-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo usado en la minería ReST: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
