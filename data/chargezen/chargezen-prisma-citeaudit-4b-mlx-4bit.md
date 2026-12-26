# Chargezen/Chargezen-PRISMA-CiteAudit-4B-MLX-4bit

## Resumen
Chargezen-PRISMA-CiteAudit-4B-MLX-4bit es un modelo de generacion de texto derivado de Qwen/Qwen3.5-4B, post-entrenado mediante LoRA para auditar citas cientificas en revisiones sistematicas y devolver resultados estructurados en JSON. Lo desarrolla Chargezen y esta pre-cuantizado a 4 bits (group_size = 64) en el formato nativo MLX de Apple, pensado para ejecutarse de forma local y offline en equipos con Apple Silicon. El modelo fusiona los pesos del Qwen/Qwen3.5-4B con el adaptador Chargezen/Chargezen-PRISMA-CiteAudit-4B-LoRA, evitando la fusion dinamica de adaptadores en cada invocacion.

El problema que resuelve es el de los investigadores y revisores que necesitan verificar si las afirmaciones de un manuscrito estan respaldadas por los abstracts citados sin subir texto no publicado a la nube ni agotar la memoria unificada del Mac. La evaluacion publicada en la model card reporta un 76,67 % de exactitud conjunta (clase de auditoria, accion PRISMA y validez GRIM) con 100,00 % de JSON valido sobre el conjunto de prueba de PrismaCiteAuditBench-2027 (n = 60), frente al 5,00 % del Qwen/Qwen3.5-4B sin adaptar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag qwen3_5); adaptador LoRA fusionado y cuantizado en MLX |
| Parametros totales | no disponible (el repo pesa 2,4 GB; el tag indica 4B en el nombre del modelo) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (group_size = 64) en formato MLX; el modelo base de origen esta en 8 bits MLX (mlx-community/Qwen3.5-4B-MLX-8bit) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B y aplica un adaptador LoRA (Chargezen/Chargezen-PRISMA-CiteAudit-4B-LoRA) entrenado para emitir auditorias de citas en JSON con los campos `audit_class`, `prisma_action`, `grim_stat_valid` y `evidence_gap`. La fusion se realizo desde mlx-community/Qwen3.5-4B-MLX-8bit con el adaptador en bfloat16 dequantizado y posterior cuantizacion a 4 bits con `--q-bits 4 --q-group-size 64`, conservando la convencion nativa de RMSNorm de MLX (+1,0) para no alterar la fidelidad numerica. Se menciona un hook deterministico `[COMPUTED_PRISMA_AND_GRIM_FACTS]` que aporta hechos calculados a la entrada del modelo.

Los datos de entrenamiento provienen de tres corpus: SciFact (CC-BY-4.0, 559 filas), PeerReview-Bench (CC-BY-4.0, 207 filas) y PubMedQA (MIT, 1080 filas), emparejados en prompts `[MANUSCRIPT_CLAIM]` / `[CITED_ABSTRACT]` y agrupados por `doc_id` o `paper_id`. No se indica el numero total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades
- Generacion de texto y evaluacion estructurada de citas cientificas: clasifica la relacion entre una afirmacion del manuscrito y el abstract citado.
- Salida en JSON validada por esquema con los campos `audit_class`, `prisma_action`, `grim_stat_valid` y `evidence_gap`.
- Auditoria de cribado PRISMA (acciones de revision sistematica) y deteccion de discrepancias GRIM en escalas discretas enteras o Likert con N <= 100.
- Deteccion de sobreafirmaciones translacionales (preclinico a clinico) si el par afirmacion-abstract lo permite.
- Funciona offline en Apple Silicon con la libreria mlx-lm.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible segun la informacion proporcionada.

## Casos de uso
- Auditoria de bibliografias de manuscritos clinicos en revision: ejecutar el modelo localmente sobre cada par afirmacion-abstract para obtener un JSON con la clase de auditoria y la accion PRISMA recomendada, sin salida a la nube.
- Cribado sistematico PRISMA a gran escala: procesar cientos de candidatos por lotes en un MacBook, aprovechando la cuantizacion 4 bits para reducir el uso de memoria unificada junto a gestores de referencias.
- Revision de subvenciones bajo embargo: comprobar que las afirmaciones de una propuesta estan respaldadas por sus referencias antes del envio, manteniendo el texto confidencial en el portatil.
- Deteccion de discrepancias estadisticas GRIM: senalar como aviso posibles inconsistencias en escalas discretas con muestras pequenas (N <= 100) para que el revisor humano las verifique con el articulo completo.
- Control de sobreafirmaciones translacionales: marcar abstracts preclinicos citados como evidencia clinica en apartados de discusion o conclusiones.
- Integracion en un preprocesador editorial: llamar al modelo desde un script local para generar un informe JSON por referencia antes de la revision humana.
- Formacion y desarrollo: servir como ejemplo reproducible de fusion de LoRA y cuantizacion a 4 bits para modelos Qwen3.5 en el ecosistema MLX.

## Benchmarks y rendimiento
Los resultados publicados en la model card corresponden a un conjunto de prueba disjunto de n = 60, con temperatura 0,0:

| Brazo de ablacion | JSON valido | Exactitud conjunta (clase + accion + GRIM) | Mejora frente al brazo A (IC bootstrap 95 %) | p de McNemar exacto |
|---|---:|---:|---:|---:|
| Brazo A: Qwen/Qwen3.5-4B sin adaptar (afirmacion + abstract, sin hook) | 100,00 % | 5,00 % | — | — |
| Brazo B: Qwen/Qwen3.5-4B sin adaptar + hook `[COMPUTED_PRISMA_AND_GRIM_FACTS]` | 100,00 % | 8,33 % | +3,33 pp | — |
| Brazo C: Chargezen-PRISMA-CiteAudit-4B LoRA + hook | 100,00 % | 76,67 % | +71,67 pp [60,00 %; 81,67 %] | 2,274e-13 |

El salto del brazo B al brazo C (efecto del post-entrenamiento LoRA sobre el hook determinista) es de +68,33 pp (IC 95 %: [+55,00 %; +80,00 %], p = 9,095e-13). No hay marcadores como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: no disponible de forma explicita. El repo ocupa 2,4 GB en formato MLX 4 bits, con lo que cabe con holgura en equipos Apple Silicon de 8 GB o mas (estimacion orientativa, no confirmada por el autor).
- Hardware recomendado: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con la libreria mlx-lm. No esta orientado a GPU NVIDIA CUDA en este formato.
- GPU de consumo: si cabe en Apple Silicon de consumo (Macs y MacBooks con memoria unificada); no se indica compatibilidad con RTX 4090 ni GPU discretas en el repo MLX.
- Despliegue: `python -m mlx_lm generate --model Chargezen/Chargezen-PRISMA-CiteAudit-4B-MLX-4bit`; existe variante GGUF en Chargezen/Chargezen-PRISMA-CiteAudit-4B-GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles; la model card solo indica velocidades interactivas en Apple Silicon con mlx_lm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Chargezen-PRISMA-CiteAudit-4B-MLX-4bit | no disponible (tag 4B) | no disponible | 76,67 % exactitud conjunta, 100 % JSON valido (n = 60) | apache-2.0 | MLX 4 bits |
| Qwen/Qwen3.5-4B (base sin adaptar) | no disponible (tag 4B) | no disponible | 5,00 % exactitud conjunta | no disponible en la informacion | safetensors |
| Chargezen-PRISMA-CiteAudit-4B-LoRA | adaptador sobre Qwen3.5-4B | no disponible | entrenado para la misma tarea de auditoria | no disponible | LoRA |
| Chargezen-PRISMA-CiteAudit-4B-GGUF | no disponible | no disponible | misma familia post-entrenada | no disponible | GGUF |

No hay otros modelos comparables de auditoria de citas en la informacion proporcionada; la comparativa se limita a variantes de la misma familia.

## Limitaciones y advertencias
- Solo soporta ingles; no se indica cobertura de otros idiomas.
- Los avisos GRIM de Brown y Heathers (2017) solo aplican a escalas discretas enteras o Likert con N <= 100; las discrepancias estadisticas o translacionales son avisos que requieren confirmacion humana contra el articulo completo.
- El modelo es un cribador a nivel de abstract, no una verificacion de texto completo, y puede producir clasificaciones erroneas o alucinar evidencias no presentes en el abstract.
- La evaluacion se realizo con n = 60 y temperatura 0,0 con el hook determinista `[COMPUTED_PRISMA_AND_GRIM_FACTS]`; sin el hook el rendimiento de la familia es sensiblemente menor.
- No se documentan sesgos del modelo, requisitos legales adicionales ni testing en produccion mas alla de la citada evaluacion.
- El formato MLX esta restringido a Apple Silicon; para otros entornos hay que usar la variante GGUF u otra distribucion.
- Uso comercial: licencia apache-2.0 declarada, pero los corpus fuente tienen sus propias atribuciones (SciFact y PeerReview-Bench CC-BY-4.0, PubMedQA MIT) que deben respetarse.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-PRISMA-CiteAudit-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaptador LoRA: https://huggingface.co/Chargezen/Chargezen-PRISMA-CiteAudit-4B-LoRA
- Variante GGUF: https://huggingface.co/Chargezen/Chargezen-PRISMA-CiteAudit-4B-GGUF
- Modelo relacionado (ONNX): https://huggingface.co/Chargezen/Chargezen-EvidenceSpan-12M-ONNX
- Dataset de evaluacion: https://huggingface.co/datasets/Chargezen/PrismaCiteAuditBench-2027
- Dataset SciFact: https://huggingface.co/datasets/allenai/scifact
- Dataset PeerReview-Bench: https://huggingface.co/datasets/prometheus-eval/peerreview-bench
- Dataset PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA
- Blog tecnico: https://chargezen.com/blog/prisma-screener-misquoted-citation-grim-macbook-mlx
- Pagina Bellwether: https://chargezen.com/bellwether
