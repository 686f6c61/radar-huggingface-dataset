# Chargezen/Chargezen-PRISMA-CiteAudit-4B-LoRA

## Resumen
Chargezen-PRISMA-CiteAudit-4B-LoRA es un adaptador LoRA (rango 24) desarrollado por Chargezen sobre el modelo base Qwen/Qwen3.5-4B, entrenado para auditar citas cientificas en manuscritos y detectar sobreafirmaciones, incongruencias entre afirmacion y abstract citado, y senales de inconsistencia estadistica (test GRIM de Brown y Heathers, 2017) dentro del flujo de revision sistematica PRISMA. Resuelve un problema concreto: los modelos de 4B no adaptados aceptan con fluidez citas plausibles aunque el abstract referenciado reporte resultados nulos (p = 0,24), experimentos en ratones en lugar de pacientes hospitalizados o medias aritmeticas imposibles para el tamano de muestra declarado.

Tecnicamente es un adaptador PEFT entrenado solo sobre 2 capas superiores del Transformer (alpha 48,0, 120 iteraciones sobre 480 dialogos de entrenamiento con particionado por grupos) que se combina con un hook determinista `[COMPUTED_PRISMA_AND_GRIM_FACTS]` que precalcula los hechos estadisticos. Segun la model card, la precision conjunta en el conjunto de test reservado (n = 60) pasa del 5,00 % (base sin hook) al 76,67 % con el LoRA, con McNemar exacto p = 2,274e-13. Su relevancia actual radica en que permite desplegar un triaje automatizado de pre-envio de manuscritos en hardware local (Apple Silicon con mlx_lm o PyTorch/PEFT) sin enviar borradores no publicados a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un Transformer Qwen/Qwen3.5-4B; rango 24, alpha 48,0, aplicado a 2 capas superiores |
| Parametros totales | No disponible (el adaptador es de rango 24; se desconoce el numero exacto de parametros entrenables del adaptador) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B; no se especifica en la informacion dada) |
| Tipos de cuantizacion | Peso del adaptador en bfloat16 sin perdida; el repositorio menciona una exportacion fusa 4-bit en MLX y GGUF |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors: `adapter_model.safetensors` (layout PEFT) y `mlx/adapters.safetensors` (layout mlx_lm) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre las dos ultimas capas del Transformer de Qwen/Qwen3.5-4B mediante LoRA de rango 24 (`alpha = 48,0`). El entrenamiento se ejecuto durante 120 iteraciones sobre 480 dialogos de entrenamiento particionados por grupos (`doc_id`, `paper_id`) para evitar fuga entre train y test, en una Apple M5 Pro con un pico de memoria Metal de 27,48 GB y una duracion de 10,70 minutos. La adaptacion se condiciona en una cadena `[COMPUTED_PRISMA_AND_GRIM_FACTS]` generada por un parser determinista que implementa el test GRIM de Brown y Heathers (2017), granularidad porcentual y comprobaciones de diseno de estudio.

El dataset de entrenamiento (Chargezen/PrismaCiteAuditBench-2027) se construye a partir de tres corpus: SciFact (CC-BY-4.0, 559 filas; pares de afirmacion cientifica y abstract emparejados como prompts `[MANUSCRIPT_CLAIM]` / `[CITED_ABSTRACT]` con controles de sobreafirmacion translational de preclinico a clinico), PeerReview-Bench (CC-BY-4.0, 207 filas; anotaciones expertas con redaccion determinista de PII y auditorias GRIM de muestra pequena) y PubMedQA (MIT, 1.080 filas). La model card no indica si hubo RLHF o DPO; describe el proceso como post-entrenamiento supervisado sobre dialogos de auditoria y no menciona decodificacion especulativa ni attention linear.

## Capacidades
- Generacion de texto estructurado en JSON con validacion de esquema (100,00 % de esquema valido en las tres ramas del ablation).
- Auditoria de citas: evaluacion de la congruencia entre una afirmacion de manuscrito y el abstract citado.
- Deteccion de contradicciones estilo SciFact, citas de resultados nulos malinterpretados y sobreafirmaciones preclinico-clinicas.
- Comprobacion de acciones PRISMA mediante codigos de accion especificos.
- Verificacion estadistica determinista: test GRIM, granularidad porcentual y plausibilidad de medias aritmeticas frente a tamano de muestra.
- Generacion de notas de tipo `evidence_gap` para revision humana.
- Compatible con tool-calling / function-calling: no disponible; no se documenta en la model card.
- Capacidades de agentes y razonamiento multi-paso: no disponibles de forma explicita; el modelo emite una decision clasificatoria unica por cita con notas de evidencia.
- Multilingue: solo ingles.

## Casos de uso
- Triaje pre-envio de manuscritos: usar el modelo para auditar cada afirmacion con cita de un borrador antes de someterlo, obteniendo una clase, un codigo de accion PRISMA y notas de evidencia_gap para que el IP revise.
- Revision sistematica en fase de screening: aplicar Chargezen-PRISMA-CiteAudit-4B-LoRA a los registros donde el screening automatico ha retenido citas para validar si la afirmacion del revisor corresponde al abstract fuente.
- Deteccion de GRIM: dado un resumen que reporta media y N, el hook determinista precalcula la compatibilidad GRIM y el adaptador convierte ese hecho en una alerta estructurada.
- Auditoria local de datos sensibles: desplegar el adaptador en Apple Silicon con `mlx_lm` para que los manuscritos no publicados no salgan del equipo investigador.
- Analisis de sobreafirmacion translational: identificar afirmaciones que extrapolan resultados de modelos murinos a pacientes clinicos sin evidencia de ensayos en humanos.
- Control de calidad editorial: integrar el modelo en un pipeline de revision de revistas para priorizar citas dudosas antes de la revision por pares.
- Construccion de datasets etiquetados: usar el adaptador para preetiquetar pares (afirmacion, abstract) con codigos de accion y despues validar con expertos humanos.

## Benchmarks y rendimiento

Ablation de tres ramas sobre un conjunto de test disjunto (n = 60, `temp = 0.0`):

| Rama | Esquema JSON valido | Precision conjunta (clase + accion + GRIM) | Lift vs. rama A (IC 95 % bootstrap) | McNemar exacto p |
|---|---:|---:|---:|---:|
| Rama A: Qwen/Qwen3.5-4B sin adaptar (claim + abstract, sin hook) | 100,00 % | 5,00 % | -- | -- |
| Rama B: Qwen/Qwen3.5-4B sin adaptar + `[COMPUTED_PRISMA_AND_GRIM_FACTS]` | 100,00 % | 8,33 % | +3,33 pp | -- |
| Rama C: Chargezen-PRISMA-CiteAudit-4B LoRA + `[COMPUTED_PRISMA_AND_GRIM_FACTS]` | 100,00 % | 76,67 % | +71,67 pp ([+60,00 %, +81,67 %]) | 2,274e-13 |

- Lift de la rama B frente a la C: +68,33 pp (IC 95 %: [+55,00 %, +80,00 %]), McNemar exacto p = 9,095e-13.
- No se reportan resultados en MMLU, HumanEval, GSM8K ni en otros benchmarks generales.

## Requisitos de hardware
- VRAM aproximada para inferencia: no disponible de forma exacta; el modelo base Qwen/Qwen3.5-4B en bfloat16 ocupa aproximadamente 8 GB de pesos y el adaptador LoRA anade una fraccion pequena (rango 24 sobre 2 capas), aunque no se da una cifra oficial en la informacion.
- Hardware de entrenamiento documentado: Apple M5 Pro, pico de memoria Metal de 27,48 GB, 10,70 minutos para 120 iteraciones sobre 480 dialogos.
- GPU recomendadas: no disponibles en la model card; por tamano, una GPU consumer con 12-16 GB puede cargar el base en bfloat16 y el adaptador.
- Cabe en GPU consumer: previsiblemente si en GPUs de 12 GB o superiores; no se documenta una lista oficial de modelos verificados.
- Despliegue: PyTorch + PEFT (`PeftModel.from_pretrained`) y `mlx_lm` en Apple Silicon; el repo menciona exportaciones alternativas GGUF y MLX 4-bit en repositorios distintos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-PRISMA-CiteAudit-4B-LoRA | Adaptador LoRA (r = 24) sobre 4B | No disponible | 76,67 % precision conjunta en test n = 60 | Apache 2.0 | Hugging Face (PEFT + MLX) |
| Qwen/Qwen3.5-4B sin adaptar | ~4B | No disponible | 5,00 % sin hook; 8,33 % con hook | Apache 2.0 (heredada) | Hugging Face |
| Modelo 12M ONNX de Chargezen (EvidenceSpan) | ~12M | No disponible | Clasificador de span de evidencia; resultado no comparable al de audit | No disponible | Hugging Face |

No se dispone de otros adaptadores de auditoria de citas comparables en la informacion proporcionada.

## Limitaciones y advertencias
- La auditoria se realiza a nivel de abstract: no inspecciona tablas de regresion a texto completo ni covariables de pacientes.
- El test GRIM solo aplica a escalas enteras o multi-item discretas con N <= 100; fuera de ese dominio no debe usarse como verificacion.
- El modelo esta pensado como puerta de triaje automatico antes del envio y de PRISMA; produce notas `evidence_gap` para revision humana y no sustituye la revision estadistica de texto completo.
- Idiomas: solo ingles; no se ha validado en castellano ni en otros idiomas.
- Sesgos conocidos: no se documentan; el autor menciona controles de sobreafirmacion translational en el entrenamiento, pero no se publican medidas de sesgo.
- Riesgo de alucinacion: la rama A (sin adaptar) tiende a validar citas plausibles (5 % de precision), lo que indica el riesgo que el adaptador reduce pero no elimina; conviene mantener el hook determinista siempre activo.
- Licencia: Apache 2.0 permite uso comercial, pero los corpora fuente tienen licencias propias (SciFact y PeerReview-Bench CC-BY-4.0, PubMedQA MIT) que deben respetarse al redistribuir derivados.
- Conjunto de evaluacion pequeno (n = 60); los intervalos bootstrap son anchos (±10 pp aproximadamente), por lo que conviene validar con datos propios antes de produccion.
- El repositorio del adaptador no incluye pesos del modelo base; es necesario descargar Qwen/Qwen3.5-4B por separado.

## Enlaces
- Repositorio del adaptador: https://huggingface.co/Chargezen/Chargezen-PRISMA-CiteAudit-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de evaluacion: https://huggingface.co/datasets/Chargezen/PrismaCiteAuditBench-2027
- SciFact: https://huggingface.co/datasets/allenai/scifact
- PeerReview-Bench: https://huggingface.co/datasets/prometheus-eval/peerreview-bench
- PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA
- Clasificador ONNX complementario: https://huggingface.co/Chargezen/Chargezen-EvidenceSpan-12M-ONNX
- Space asociado: https://huggingface.co/spaces/Chargezen/PRISMA-Screener-and-GRIM-Citation-Auditor
- Exportacion MLX 4-bit: https://huggingface.co/Chargezen/Chargezen-PRISMA-CiteAudit-4B-MLX-4bit (ruta truncada en la model card)
