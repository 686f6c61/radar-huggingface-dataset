# Dungchauu/mailcal-qwen3-1.7b-adapters

## Resumen

MailCal AI Agent es un conjunto de cuatro adaptadores LoRA modulares (PEFT) publicados por el usuario Dungchauu sobre el modelo base Qwen/Qwen3-1.7B, orientados a tareas de reclutamiento y gestion de correo electronico. Cada adaptador cubre una tarea concreta: extraccion estructurada de CV, emparejamiento CV-oferta, comprension de hilos de correo y redaccion segura de respuestas. El repositorio consolida los cuatro adaptadores en un unico espacio de ~140 MB (~35 MB por adaptador), todos ellos entrenados con r=8, alpha=16 y dropout=0.05 sobre las siete proyecciones lineales del transformer.

El modelo resuelve el problema de obtener salidas JSON estrictamente conformes a un esquema (`recruit-contracts-v2`, version 2.0.0) en un dominio acotado, con evidencia verbatim y control de alucinaciones (por ejemplo, evitar fechas o URLs inventadas en los borradores de correo). Es relevante porque demuestra que adaptadores LoRA pequenos sobre un modelo de 1.7B pueden alcanzar alta validez de esquema (100% en tres de las cuatro tareas) en tareas de reclutamiento bilingues vietnamita/ingles, un dominio poco cubierto por los modelos generalistas.

La arquitectura subyacente es un transformer Qwen3 de 1.7B parametros; los adaptadores no modifican el modelo base y se aplican en tiempo de inferencia mediante PEFT. La licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (modelo base Qwen/Qwen3-1.7B) con adaptadores LoRA PEFT |
| Parametros totales | 1.7B en el modelo base; adaptadores LoRA de ~35 MB cada uno (r=8, alpha=16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-1.7B en una revision fijada (`70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`). Sobre el se aplican cuatro adaptadores LoRA independientes con rango r=8, alpha=16 y dropout=0.05 en las siete proyecciones lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Cada adaptador se entrena con su propio dataset auditado para 0 fugas frente a la suite de evaluacion congelada `recruit_eval_v3` (41 registros de validacion).

Los volumenes de entrenamiento son pequenos y especificos: `cv-extract` V2 con 160 registros (119 train / 41 dev), `cv-job-match` V2 con 248 registros (184/64), `email-understand` V1 con 256 registros (192/64) y `email-draft` V2 con 384 registros (288/96). Los datasets de correo estan balanceados al 50% ingles / 50% vietnamita e incluyen escenarios adversos como prompt injection, URLs no permitidas, fechas inventadas, documentos que no son CV y baja confianza OCR. No se menciona el uso de RLHF ni DPO; el entrenamiento parece ser supervisado sobre pares de entrada/salida estructurados.

## Capacidades

- Extraccion estructurada de CV con spans de evidencia verbatim y estados por campo (incluido manejo de ausencia de empleo actual, URLs de GitHub desnudas, habilidades negadas y datos de contacto en conflicto).
- Emparejamiento criterio por criterio entre CV y oferta de empleo, con evidencia bidireccional y estados de criterio (soportado, no encontrado, ilegible, revision necesaria).
- Comprension de hilos de correo: segmentacion, clasificacion en 11 intenciones de reclutamiento y extraccion de tiempos relativos.
- Redaccion segura de correos de reclutamiento en vietnamita e ingles con lista blanca de URLs, sin fechas inventadas, sin placeholders entre corchetes y control de idioma objetivo.
- Salida JSON estricta conforme al esquema `recruit-contracts-v2` (2.0.0), con validez de esquema del 100% en tres de las cuatro tareas en la evaluacion retenida.
- Soporte multi-LoRA: los cuatro adaptadores comparten el mismo modelo base fijado, lo que permite cargarlos de forma modular.
- Capacidad de deteccion de revision necesaria (marca de "review needed") en las tareas de matching y comprension de correo.
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Extraccion automatica de datos de CV en un ATS: el adaptador `cv-extract` convierte PDFs o texto OCR en JSON estructurado con spans verbatim, lo que permite auditar cada campo extraido contra el documento original y reducir errores de parsing en pipelines de seleccion.
- Filtrado y puntuacion de candidatos frente a una oferta: el adaptador `cv-job-match` evalua criterio por criterio con evidencia bidireccional y una tasa de falsos positivos del 0% en la evaluacion retenida, adecuado para precribado donde los falsos positivos son costosos.
- Clasificacion y enrutado de correos de reclutamiento: el adaptador `email-understand` segmenta hilos y clasifica 11 intenciones con 93.3% de precision de estado, util para enrutar mensajes a reclutadores o a respuestas automaticas.
- Generacion de borradores de respuesta a candidatos: el adaptador `email-draft` produce correos en vietnamita o ingles con fidelidad de URL del 100% y sin fechas inventadas, apto para revision humana antes de envio.
- Automatizacion de respuestas en un portal de empleo bilingue: al soportar vietnamita e ingles al 50/50 en los datasets de correo, cubre mercados donde ambos idiomas coexisten en el mismo flujo.
- Deteccion de casos que requieren intervencion humana: las marcas de revision necesaria en matching y comprension permiten derivar a un reclutador los casos ambiguos en lugar de forzar una decision automatica.
- Integracion en pipelines de CI/CD de validacion de contratos: la validez de esquema del 100% en tres tareas facilita pruebas de regresion sobre las salidas JSON antes de desplegar cambios en el agente.

## Benchmarks y rendimiento

Resultados en la suite retenida `recruit_eval_v3` (41 registros de validacion) segun la model card:

| Tarea | JSON / Esquema valido | Metrica clave | Valor |
|---|---|---|---|
| `cv-extract` V2 | 100% / 90% | Field F1 / State Acc | 63.2% / 69.3% |
| `cv-job-match` V2 | 100% / 100% | False Supported / Supported Precision | 0% (0/4) / 100% (3/3) |
| `cv-job-match` V2 | 100% / 100% | Not-Found F1 / Unreadable F1 | 1.00 / 1.00 |
| `cv-job-match` V2 | 100% / 100% | Criterion Status Acc / Review Acc | 60% / 80% |
| `email-understand` V1 | 100% / 100% | Field Precision / Field F1 | 100% (9/9) / 81.8% |
| `email-understand` V1 | 100% / 100% | State Acc / Intent Acc | 93.3% / 75.0% |
| `email-draft` V2 | 100% / 100% | Required Facts / URL Fidelity | 100% (5/5) / 100% |
| `email-draft` V2 | 100% / 100% | URL y Date Violation-Free | 100% / 100% |

Mejoras frente al modelo base en `cv-extract` (10 casos, P5 V1 vs Base): JSON de 80% a 100%, esquema de 30% a 90%, Field F1 de 32.0% a 63.2% y State Accuracy de 24.0% a 69.3%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 1.7B en precision completa ocupa aproximadamente 3.4 GB y en cuantizacion de 4 bits alrededor de 1 GB, mas el adaptador LoRA (~35 MB).
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090.
- Cabe en GPU de consumo: si, dado el tamano de 1.7B parametros.
- Opciones de despliegue: PEFT es la libreria declarada; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Como referencia estructural, el modelo base Qwen/Qwen3-1.7B es la alternativa directa sin adaptadores; los adaptadores anaden especializacion en tareas de reclutamiento a cambio de perder generalidad.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MailCal Qwen3-1.7B adapters | 1.7B base + LoRA | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B | 1.7B | no disponible | no disponible | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial permitido; es un riesgo para produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion externa.
- Los datasets de entrenamiento son muy pequenos (160 a 384 registros), por lo que el rendimiento fuera de la distribucion de entrenamiento puede degradarse.
- La tasa de acierto de estado de criterio en `cv-job-match` es del 60% y la de intencion en `email-understand` del 75%, insuficientes para automatizacion sin revision humana.
- El Field F1 de `cv-extract` es del 63.2%, con margen de mejora en extraccion de campos.
- La validez de esquema de `cv-extract` es del 90%, no del 100%, a diferencia de las otras tres tareas.
- Riesgo de alucinacion mitigado parcialmente (sin fechas inventadas en `email-draft`), pero no eliminado; se recomienda validacion posterior.
- Cobertura linguistica limitada a vietnamita e ingles; no se documenta soporte para castellano.
- No se documenta longitud de contexto ni cuantizaciones soportadas, lo que dificulta planificar despliegues.
- Los adaptadores dependen de una revision fijada del modelo base; cambiar de revision puede romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Dungchauu/mailcal-qwen3-1.7b-adapters
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
