# Chargezen/Chargezen-ProtocolGuard-Bio-4B-MLX-4bit

## Resumen
Chargezen-ProtocolGuard-Bio-4B-MLX-4bit es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-4B, desarrollado por Chargezen, destinado a la auditoria y revision de protocolos de laboratorio húmedo (wet-lab). Resuelve la necesidad de quimicos analiticos e investigadores en biologia de auditar protocolos CRISPR, ELISA y control de calidad de lotes (batch QC) de forma offline en portatiles Mac, sin comprometer la confidencialidad de formulaciones y objetivos no publicados.

El modelo deriva de la fusion en bfloat16 de Qwen/Qwen3.5-4B con un adaptador LoRA (ProtocolGuard-Bio-4B-LoRA) y se exporta como checkpoint MLX 4-bit (group_size = 64) listo para ejecucion nativa en Apple Silicon. Esta pensado como apoyo a la decision de calidad en I+D, cubriendo verificacion de diluciones volumetricas, conversiones RCF, trazabilidad de reactivos y observaciones cGMP, sin sustituir la aprobacion formal de QA/RA bajo 21 CFR Part 211 o ICH Q2/Q7.

Su relevancia reside en la combinacion de cuantizacion 4-bit para Apple Silicon, el ajuste especifico al dominio regulatorio de laboratorio y una evaluacion publicada sobre un benchmark de protocolos disjuntos de grupo (AssayProtocolBench-2027, n = 60).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-4B; etiqueta qwen3_5) |
| Parametros totales | no disponible (recuento de parametros no verificado en la informacion; tamano de repo 2.4 GB) |
| Parametros activos | no aplica (no se indica arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit con group_size = 64 (safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato nativo de MLX; footprint de 2.20 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B, sobre el que se aplica un adaptador LoRA de dominio (ProtocolGuard-Bio-4B-LoRA). Posteriormente se realiza una fusion de des-cuantizacion en bfloat16 con `mlx_lm fuse --dequantize` y se exporta a 4-bit (group_size = 64) en MLX antes de una posible conversion a GGUF. Este orden preserva la convencion de normalizacion nativa de MLX (RMSNorm) en las 15 proyecciones lineales adaptadas, lo que segun la model card mantiene la precision en la generacion de remediaciones JSON en modo greedy.

No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset (mas alla de la referencia al benchmark AssayProtocolBench-2027) ni si se emplearon tecnicas de RLHF o DPO. La especializacion se orienta a formatos JSON para auditorias de protocolos, verificacion de formulas C1*V1==C2*V2, conversiones RCF, trazabilidad y observaciones FDA 483.

## Capacidades
- Generacion de texto y conversacion orientada a tareas de laboratorio húmedo.
- Generacion estructurada en JSON con validez de esquema del 100% (a temp = 0.0) segun la model card.
- Auditoria de protocolos de laboratorio: CRISPR, ELISA y batch QC.
- Verificacion aritmetica de diluciones volumetricas (C1*V1 == C2*V2) y conversiones RCF.
- Revision de trazabilidad de reactivos y observaciones cGMP.
- Comprobacion de preparacion pre-auditoria FDA 483.
- Diseñado para ejecucion offline en Apple Silicon con MLX, preservando confidencialidad.
- Soporte multi-turno y formato conversacional (pipeline text-generation).
- No se declara soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso
- Auditoria offline de protocolos CRISPR/ELISA: ejecutar el modelo localmente en un MacBook para revisar pasos, volumenes y condiciones antes de consumir reactivos, gracias a su ejecucion en MLX sin conexion.
- Validacion de diluciones y conversiones RCF: pedir al modelo que verifique formulas C1*V1==C2*V2 y conversiones de centrifugado, devolviendo un JSON estructurado con hallazgos, aprovechando la validez de esquema del 100%.
- Revision de trazabilidad de reactivos: introducir lotes, caducidades y proveedores para detectar inconsistencias antes de iniciar un ensayo.
- Preparacion pre-auditoria FDA 483: generar un informe de brechas y observaciones cGMP que sirva como insumo para QA/RA antes de la revision formal.
- Control de calidad de lotes (batch QC): auditar listas de verificacion y parametros de lote para flag de desviaciones mediante salida JSON consumible por scripts.
- Integracion con herramientas ELN y de citometria de flujo: invocar `mlx_lm.generate` localmente y enlazar la salida JSON con registros electronicos de laboratorio sin exponer formulaciones.
- Datos no publicados de I+D: auditar protocolos con informacion sensible en entornos sin nube, protegido por la ejecucion local en 2.20 GB de disco.

## Benchmarks y rendimiento
Datos reportados por la model card sobre `AssayProtocolBench-2027` (n = 60 protocolos disjuntos de grupo, evaluacion Arm C):

| Metrica | Valor |
|---|---|
| Exact multi-field accuracy (post-train, Arm C) | 98.33% |
| Exact multi-field accuracy (Qwen/Qwen3.5-4B sin adaptar) | 31.67% |
| Base + hook (referencia citada) | 65.00% |
| JSON schema validity (temp = 0.0) | 100.00% |
| Significancia (McNemar exacto vs base) | p = 1.819e-12 |

No se han publicado resultados adicionales de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM/unified memory estimada: 2.20 GB de footprint en disco para el checkpoint 4-bit; la model card indica ejecucion dentro de 2.20 GB de memoria unificada Metal en Apple Silicon.
- GPUs recomendadas: Apple Silicon con al menos 16 GB de memoria unificada (requisito indicado en la model card); no se declara soporte CUDA.
- Compatibilidad con GPU de consumo: pensado para portatiles Apple Silicon (Mac); no hay informacion sobre otras GPU de consumo.
- Opciones de despliegue: `mlx_lm` (libreria nativa) mediante `mlx_lm.generate`; tambien existe una variante GGUF sibling (Chargezen-ProtocolGuard-Bio-4B-GGUF) y un Space en el navegador (WASM).
- Latencia y throughput: no disponible (no se aportan cifras).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-ProtocolGuard-Bio-4B-MLX-4bit | no disponible (base 4B segun nombre) | no disponible | Auditoria wet-lab / FDA 483 | apache-2.0 | MLX, Apple Silicon |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | Generacion general | apache-2.0 (segun base) | Multi-formato |
| Chargezen-ProtocolGuard-Bio-4B-GGUF | misma familia | no disponible | Auditoria wet-lab / FDA 483 | apache-2.0 | GGUF |
| Chargezen-ProtocolGuard-Bio-4B-LoRA | misma familia (adaptador) | no disponible | Auditoria wet-lab / FDA 483 | apache-2.0 | LoRA |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo es una herramienta de apoyo a la decision en I+D; no sustituye la aprobacion formal de QA/RA bajo 21 CFR Part 211 ni ICH Q2/Q7.
- Idioma limitado a ingles segun la metadata; puede degradarse en castellano u otros idiomas.
- No se documenta la longitud de contexto, por lo que debe evitarse asumir ventanas largas.
- Riesgo de alucinacion inherente a modelos de 4B; las salidas JSON estructuradas reducen, pero no eliminan, informes incorrectos.
- La cuantizacion 4-bit puede introducir perdida de precision frente al modelo bfloat16 fusionado, aunque la model card reporta 98.33% en su benchmark interno.
- Los resultados reportados provienen de un conjunto reducido (n = 60) y de un benchmark propio; extrapolar a otros dominios o protocolos no validados no esta respaldado.
- Verificar siempre el cumplimiento regulatorio conpersonal cualificado antes de cualquier uso en produccion o en entornos GxP.

## Enlaces
- Hugging Face: https://huggingface.co/Chargezen/Chargezen-ProtocolGuard-Bio-4B-MLX-4bit
- Variante LoRA: https://huggingface.co/Chargezen/Chargezen-ProtocolGuard-Bio-4B-LoRA
- Variante GGUF: https://huggingface.co/Chargezen/Chargezen-ProtocolGuard-Bio-4B-GGUF
- Space (navegador WASM): https://huggingface.co/spaces/Chargezen/WetLab-Assay-Reproducibility-and-FDA483-Auditor
- Blog tecnico: https://chargezen.com/blog/wet-lab-protocol-reproducibility-fda-483-macbook-mlx
- Workspace: https://chargezen.com/one
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
