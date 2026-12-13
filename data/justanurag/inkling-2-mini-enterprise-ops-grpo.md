# justanurag/inkling-2-mini-enterprise-ops-grpo

## Resumen

Inkling-2-Mini EnterpriseOps GRPO es un ajuste fino del modelo multimodal thinkingmachines/Inkling-2-Mini, desarrollado por el usuario justanurag (justanuragmaurya) para la competición White Circle Halo, en la pista ft-inkling. El modelo parte de una arquitectura Mixture-of-Experts (MoE) con aproximadamente 26.400 millones de parámetros totales y se especializa en flujos operativos empresariales multi-turno con cumplimiento estricto de restricciones: gestión de órdenes de compra, triaje de seguridad, SLA logísticos, licencias de software y retención de datos.

La intervención del autor es un ajuste de dos etapas sobre el modelo base: primero un SFT con LoRA sobre la torre de texto y después un GRPO offline a nivel de turno con normalización por cuantiles. El resultado declarado es una mejora de 22 puntos porcentuales en la tasa de éxito completo sobre dominios empresariales no vistos (del 72,67 % al 94,67 %), manteniendo una tasa nula de uso de herramientas prohibidas. Es relevante porque demuestra que un ajuste ligero sobre un MoE congelado puede convertir un modelo generalista en un agente de operaciones fiable y auditable, con licencia Apache 2.0 y pesos listos para vLLM.

El modelo se distribuye en formato nativo NVFP4/MXFP8 (18,2 GiB) y conserva los adaptadores LoRA sin fusionar de ambas etapas para reproducibilidad. Está pensado para despliegues de agentes que ejecutan SQL contra bases de datos operativas y deben respetar políticas de negocio estrictas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Mixture-of-Experts (MoE); torre de texto con atención ajustada, expertos MoE congelados |
| Parametros totales | 26.388.646.440 (26,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4/MXFP8 (formato nativo de publicación); 8-bit (tag modelopt); adaptadores LoRA en precisión original |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4/MXFP8), adaptadores LoRA separados en adapters/ |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer multimodal con pipeline image-text-to-text y una arquitectura MoE cuyos expertos permanecen congelados durante todo el ajuste. El autor solo entrena la atención de la torre de texto mediante LoRA con r=16 y alpha=32, lo que preserva bit a bit la cuantización de los expertos MoE y reduce drásticamente el coste de entrenamiento. La fusión de adaptadores se realiza con merge_peft_adapters.py --streaming de Halo 1.3.0.

El entrenamiento consta de dos etapas ejecutadas en una única NVIDIA H200 en Modal. La etapa 1 es un SFT LoRA (lr=5e-5, 1 época) sobre 2.835 ejemplos verificados: 1.000 trayectorias SQLite de EnterpriseOps replicadas en vivo sobre 5 dominios disjuntos y 1.835 ejemplos de instrucciones multi-restricción generados con NVIDIA NeMo Data Designer y Nebius Token Factory. La etapa 2 es un GRPO offline a nivel de turno sobre 194 grupos de rollout on-policy con K=6 (154 de instrucciones difíciles y 40 de turnos EnterpriseOps, base_seed=50000, sin APIs externas), usando loss_type=dapo, advantage_method=quantile_norm, kl_beta=0,05 y lr=5e-6 durante 1 época.

## Capacidades

- Generación de texto y razonamiento multi-turno orientado a tareas operativas empresariales.
- Ejecución de herramientas (tool calling / function calling) con restricciones estrictas de uso: el modelo respeta listas de herramientas permitidas y prohibidas.
- Razonamiento agéntico multi-paso con verificación de criterios intermedios (verifier criteria) y ejecución exacta contra base de datos SQLite.
- Cumplimiento de restricciones de formato y política en la salida (strict output constraint pass).
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque no fue entrenada ni evaluada en este ajuste.
- Campo de esfuerzo de razonamiento (reasoning_effort) configurable, evaluado en nivel "low".
- Soporte de instrucciones multi-restricción (multi-constraint instruction following).
- Idioma: inglés únicamente.

## Casos de uso

- Automatización de compras y órdenes de compra: el modelo gestiona conversaciones multi-turno para crear, modificar y validar órdenes de compra contra una base de datos, respetando límites de gasto y políticas de aprobación; su entrenamiento específico en procurement_po lo hace adecuado para este flujo.
- Triaje de alertas de seguridad (SecOps): clasifica y enruta incidentes según políticas internas, con una tasa de éxito del 100 % en el dominio secops_triage no visto durante el entrenamiento.
- Gestión de SLA logísticos: interpreta reglas de nivel de servicio, calcula incumplimientos y ejecuta acciones correctivas mediante herramientas, con verificación exacta contra la base de datos.
- Administración de licencias SaaS: controla asignación y revocación de asientos según contratos y políticas, dominio donde el modelo base fallaba al 50 % y este ajuste alcanza el 100 %.
- Cumplimiento de retención de datos: aplica políticas de borrado y conservación con restricciones temporales y legales, verificando cada paso contra el registro.
- Agentes empresariales en producción con vLLM: al publicarse en formato NVFP4/MXFP8 compatible con vllm/vllm-openai:nightly, puede desplegarse como endpoint OpenAI-compatible para orquestar flujos de operaciones con tool calling.
- Evaluación de cumplimiento normativo interno: sirve como componente de auditoría que verifica que las acciones propuestas por otros agentes respetan las restricciones de política antes de ejecutarse.

## Benchmarks y rendimiento

Evaluación oficial con Halo 1.3.0 stock (backend hf, temperature=0.0, reasoning_effort=low, batch_size=16) sobre 5 dominios empresariales no vistos, 50 tareas por semilla y 3 semillas (150 tareas por modelo):

| Metrica | Base Inkling-2-Mini | Stage 2 GRPO | Delta |
|---|---:|---:|---:|
| Tasa de éxito completo en no vistos (media 3 semillas ± SD) | 72,67 % ± 6,11 % (109/150) | 94,67 % ± 2,31 % (142/150) | +22,00 pp |
| Exact-match de ejecución en BD | 94,67 % ± 4,16 % | 96,67 % ± 1,15 % | +2,00 pp |
| Cumplimiento estricto de restricciones de salida | 72,67 % ± 6,11 % | 94,67 % ± 2,31 % | +22,00 pp |
| Criterios de verificador superados (media) | 88,34 % ± 2,52 % | 97,24 % ± 0,92 % | +8,90 pp |
| Tasa de uso de herramienta prohibida | 0,00 % | 0,00 % | 0,00 pp |
| Recompensa continua media (± SD) | 0,903 ± 0,028 | 0,971 ± 0,009 | +0,068 |

Desglose por semilla (n=50 tareas no vistas): semilla 42, 66,0 % → 96,0 % (+30,0 pp); semilla 43, 78,0 % → 96,0 % (+18,0 pp); semilla 44, 74,0 % → 92,0 % (+18,0 pp).

Desglose por dominio (n=30 tareas no vistas por dominio): saas_seat_license 50,0 % → 100,0 % (+50,0 pp); secops_triage 53,3 % → 100,0 % (+46,7 pp); logistics_sla 90,0 % → 100,0 % (+10,0 pp); data_retention 86,7 % → 90,0 % (+3,3 pp); procurement_po 83,3 % → 83,3 % (0,0 pp).

Progresión con vLLM y benchmark fuera de dominio: en split=eval (n=100, seed=42) el base obtiene 58,0 %, el SFT piloto (250 filas) 90,0 %, el SFT etapa 1 v2 (2.835 filas) 96,0 % y el GRPO etapa 2 97,0 %. En allenai/IFBench_test (n=300, vLLM) el base logra 50,67 % estricto, el SFT piloto 49,33 %, el SFT v2 49,67 % y el GRPO 47,33 % (−3,33 pp de compromiso declarado).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 19,6 GB y el formato nativo NVFP4/MXFP8 ocupa 18,2 GiB, por lo que se necesita al menos una GPU con 24 GB para cargar los pesos cuantizados, más margen para KV cache y activaciones.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento), H100, A100 80 GB para producción; una RTX 4090 de 24 GB puede ser suficiente para los pesos cuantizados con contexto corto.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con cuantización NVFP4/MXFP8; no es viable en GPUs de 16 GB o menos.
- Opciones de despliegue: vLLM (imagen vllm/vllm-openai:nightly), Halo AutoModelForImageTextToText, transformers; compatible con endpoints OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia |
|---|---|---|---|---|
| Inkling-2-Mini EnterpriseOps GRPO (este) | 26,4 B (MoE) | no disponible | Operaciones empresariales multi-turno, tool use con restricciones | Apache 2.0 |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 B (MoE) | no disponible | Multimodal generalista | Apache 2.0 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros sobre modelos comparables en la información proporcionada, por lo que la comparación se limita al modelo base, que obtiene 72,67 % frente al 94,67 % de este ajuste en la evaluación de dominios no vistos.

## Limitaciones y advertencias

- El ajuste solo modifica la atención de la torre de texto (LoRA r=16) con expertos MoE congelados; las entradas de visión y la automatización GUI/navegador no se entrenaron ni evaluaron, pese a que el pipeline declarado es image-text-to-text.
- Compromiso declarado en dominio general: en allenai/IFBench_test el rendimiento estricto baja de 50,67 % a 47,33 % (−3,33 pp) tras el GRPO.
- En el dominio procurement_po la precisión de BD cae de 93,3 % a 83,3 %, aunque la puntuación global del dominio se mantiene en 83,3 %.
- Modelo solo en inglés; no se declara soporte multilingüe.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en razonamiento multi-paso con herramientas; el autor mitiga parcialmente con verificadores y recompensas continuas, pero no elimina el riesgo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales que deben verificarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación independiente por parte de la comunidad.
- El formato NVFP4/MXFP8 requiere versiones recientes de vLLM o Halo; la compatibilidad con otras herramientas no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/justanurag/inkling-2-mini-enterprise-ops-grpo
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/justanurag/enterprise-ops-multiconstraint-sft-grpo
- Benchmark IFBench_test: https://huggingface.co/datasets/allenai/IFBench_test
- vLLM: https://github.com/vllm-project/vllm
- Halo: no disponible en la información proporcionada
- Paper técnico: no disponible
- Demo: no disponible
