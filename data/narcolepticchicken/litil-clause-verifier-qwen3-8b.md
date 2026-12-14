# narcolepticchicken/litil-clause-verifier-qwen3-8b

## Resumen

Litil Clause Verifier es un adaptador LoRA PEFT de rango 80 que post-entrena el modelo base Qwen/Qwen3-8B para auditar términos contractuales de proveedores de software e IA. Lo desarrolla el equipo liderado por narcolepticchicken en el marco de la competición White Circle Halo (pista de post-entrenamiento `ft-hf`, Halo 1.3.0). El adaptador se aplica sobre las 252 proyecciones lineales del transformer de Qwen3-8B y ocupa 0,4 GB en el repositorio.

El modelo resuelve un problema muy concreto: dada una caja de contexto con documentos numerados por línea y digests SHA-256, junto con un escenario de consulta de un comprador, extrae promesas contractuales y cláusulas gobernantes con citas literales exactas (sin elipsis) y emite un veredicto formal que después se valida con un solver Z3 (`QF_LIA`) y un enumerador de estados finitos en Python. Las cinco categorías cubiertas son retención y entrenamiento de datos, derechos de salida y propiedad intelectual, renovación y cambios de plazo, SLA y responsabilidad, y trackers de consentimiento previo en web.

Su relevancia radica en que combina generación de lenguaje con verificación formal: el adaptador no solo produce texto, sino predicados Z3 que un solver puede comprobar de forma determinista. Según la model card, el post-entrenamiento eleva la precisión de veredicto verificada por Z3 en dominios no vistos de 0,0513 a 0,5385 (multiplicador de 10,49x) frente al Qwen3-8B base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA de rango 80 sobre 252 proyecciones lineales |
| Parametros totales | 8B en el modelo base; el adaptador LoRA ocupa 0,4 GB en BF16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en BF16; el base admite las cuantizaciones de Qwen3-8B) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-8B (revisión `b968826d9c46dd6066d109eabc6255188de91218`) mediante PEFT, con rango 80 sobre 252 proyecciones lineales del transformer. El entrenamiento se realizó con la herramienta Halo 1.3.0 (commit base `71fadc48426797d70e9f69a90944587dd86d839a`) en la pista `ft-hf` de la competición White Circle Halo. La receta combina SFT de dos etapas con citas exactas (exact-quote SFT) y un contraste Offline DAPO emparejado 1 a 1 por longitud. El dataset de entrenamiento y evaluación es `narcolepticchicken/litil-clause-verifier-data`.

La innovación técnica clave es el bucle de verificación formal: el modelo emite citas literales y un veredicto estructurado, y un script Python (`ft_hf_entry/carveout/policy_verifier.py`) con un enumerador de estados finitos y un solver Z3 `QF_LIA` comprueba tanto las citas como el veredicto formal. La evaluación se ejecutó en una NVIDIA H200 con `temperature=0.6`, `max_tokens=2048` y `--require-z3` para re-verificación local con Z3, sobre tres semillas (42, 43, 44). No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Extracción de cláusulas contractuales con citas literales carácter por carácter, sin truncamientos con elipsis.
- Emisión de predicados Z3 `QF_LIA` verificables por un solver externo.
- Auditoría de términos de proveedores en cinco categorías de cumplimiento: retención y entrenamiento de datos, derechos de salida y propiedad intelectual, renovación y cambios de plazo, SLA y responsabilidad, y trackers de consentimiento previo.
- Razonamiento multi-documento con caja de contexto numerada por líneas y digests SHA-256 por documento.
- Generación de texto conversacional (pipeline text-generation).
- Capacidad de seguimiento de instrucciones estructuradas para producir salidas parseables y verificables.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido más allá del formato de veredicto estructurado.

## Casos de uso

- Auditoría de contratos de proveedores SaaS: el modelo recibe el texto del contrato numerado por líneas y un escenario de comprador, y devuelve las cláusulas relevantes citadas literalmente junto con un veredicto formal que un solver Z3 puede validar antes de escalar a revisión legal.
- Revisión de políticas de retención y entrenamiento de datos: permite comprobar si un proveedor declara usar datos del cliente para entrenar modelos, con cita exacta de la cláusula y veredicto verificable, lo que reduce el riesgo de interpretaciones erróneas.
- Control de trackers y consentimiento previo en webs de proveedores: el adaptador audita si la página declara trackers antes del consentimiento, categoría en la que la model card reporta una mejora de 0,0000 a 0,6400 en precisión OOD.
- Verificación de cláusulas de renovación automática y cambios de plazo: útil para equipos de procurement que necesitan detectar renovaciones silenciosas, con una precisión OOD reportada de 0,6667 en esa categoría.
- Análisis de SLA y responsabilidad: extracción de límites de responsabilidad y compromisos de nivel de servicio con citas literales, adecuado para flujos de aprobación que exigen trazabilidad documental.
- Integración en pipelines de cumplimiento automatizado: al producir salidas estructuradas y verificables con Z3, el adaptador se puede encadenar con un solver y un sistema de reglas para bloquear o aprobar proveedores sin intervención humana en la primera pasada.
- Evaluación comparativa de múltiples documentos con precedencia: el split `eval_boxes` de validación no visto reporta 0,8667 de precisión de veredicto con grounding, lo que lo hace apto para resolver conflictos entre documentos de un mismo proveedor.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente). Evaluación en 1x NVIDIA H200, semillas 42, 43 y 44, `temperature=0.6`, `max_tokens=2048`, con re-verificación Z3 local.

| Split y metrica (media de 3 semillas) | Qwen3 8B base | Litil Clause Verifier |
|---|---:|---:|
| `real_world_blind` OOD verdict accuracy (117 items, 27 proveedores no vistos) | 0.0513 | 0.5385 |
| `real_world_blind` OOD grounded pass rate | 0.0057 | 0.5328 |
| `real_world_blind` OOD span grounding y acuerdo Z3 | 0.1538 | 0.8746 |
| `real_world_blind` OOD Z3 executed agreement rate | 0.0000 | 1.0000 |
| `real_world_blind` OOD false unknown rate (menor es mejor) | 1.0000 | 0.1922 |
| `real_world_blind` OOD risk-flag positive predictive value | 0.0000 | 0.7608 |
| `real_world_blind` `renewal_and_term_changes` (27 items) | 0.0370 | 0.6667 |
| `real_world_blind` `website_pre_consent_trackers` (25 items) | 0.0000 | 0.6400 |
| `real_world_blind` `sla_and_liability` (21 items) | 0.0952 | 0.6349 |
| `real_world_blind` `output_and_ip_rights` (25 items) | 0.1200 | 0.3733 |
| `real_world_blind` `data_retention_and_training` (19 items) | 0.0000 | 0.3333 |
| `val` no visto: verdict accuracy / grounded pass rate (60 items) | 0.2556 / 0.1111 | 0.8667 / 0.8667 |
| `val` no visto: span grounding / clean-twin specificity | 0.3500 / 1.0000 | 0.9889 / 1.0000 |
| `dev` no visto: verdict accuracy / grounded pass rate (60 items) | 0.2611 / 0.0944 | 0.8889 / 0.8889 |
| No regresión de capacidad general en 20 prompts (`T=0.0`) | 0.9000 (18/20) | 0.9000 (18/20) |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB en BF16; el modelo base Qwen3-8B requiere memoria adicional según la cuantización elegida.
- VRAM estimada para el modelo base: aproximadamente 16 GB en BF16 (8B parámetros), alrededor de 8-10 GB en cuantización de 8 bits y 5-6 GB en 4 bits; el adaptador añade una fracción pequeña.
- GPU recomendadas: NVIDIA H200 o H100 para la evaluación completa con re-verificación Z3; A100 40 GB o 80 GB para inferencia en BF16 con holgura.
- Cabe en GPU de consumo (RTX 4090 de 24 GB) si se cuantiza el modelo base a 8 o 4 bits; en BF16 completo también cabe en 24 GB, aunque con margen ajustado para lotes grandes.
- Despliegue: vLLM con soporte LoRA (`--enable-lora --max-lora-rank 80`), o `transformers` + `peft` cargando el adaptador sobre Qwen3-8B.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparación natural es contra el propio Qwen3-8B base, incluida en la tabla de benchmarks anterior, donde el adaptador mejora de forma sustancial en las tareas de auditoría contractual verificada por Z3 sin degradar la capacidad general (18/20 en ambos casos).

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Litil Clause Verifier (Qwen3 8B) | 8B + LoRA r80 | no disponible | apache-2.0 | Auditoría contractual con verificación Z3 |
| Qwen/Qwen3-8B (base) | 8B | no disponible | apache-2.0 | Modelo generalista |
| Alternativas de auditoría legal con verificación formal | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador está entrenado y evaluado únicamente en inglés (`en`); no se documenta soporte multilingüe.
- La precisión OOD en dominios no vistos es de 0,5385, lo que significa que aproximadamente la mitad de los veredictos en dominios nuevos no son correctos; no es apto para decisiones legales autónomas sin revisión humana.
- La categoría `data_retention_and_training` es la más débil (0,3333 en OOD) y `output_and_ip_rights` queda en 0,3733; conviene tratarlas con cautela adicional.
- El modelo puede alucinar citas o predicados Z3 si no se aplica la re-verificación con el solver; la model card asume explícitamente `--require-z3` en la evaluación.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3-8B tiene sus propios términos que deben respetarse.
- El repositorio tiene 6 descargas y 0 likes en el momento de la consulta; es un artefacto de competición con validación externa limitada.
- Requiere el pipeline de verificación (`policy_verifier.py` con enumerador de estados finitos y Z3) para aprovechar su salida formal; sin ese componente, el valor del adaptador se reduce a la extracción de citas.
- No se documentan sesgos específicos ni evaluación de robustez frente a texto contractual adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/narcolepticchicken/litil-clause-verifier-qwen3-8b
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/narcolepticchicken/litil-clause-verifier-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Writeup técnico: https://narcolepticchicken-litil-halo-writeups.static.hf.space/ft-hf.html
- Aplicación en vivo: https://carveout.lovable.app
- Herramienta Halo: https://github.com/whitecircle/halo
