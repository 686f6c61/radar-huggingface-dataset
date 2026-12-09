# Cheva123/Jamjuri-Preview-9B

## Resumen

Jamjuri Preview 9B es el primer modelo ajustado (fine-tuned) publicado por Cheva Labs, derivado del modelo base Qwen3.5-9B mediante tres LoRA expertos y posterior fusion (merge). Se distribuye unicamente como artefacto GGUF Q8_0 (`JamjuriLLM-9B-Q8_0.gguf`) para inferencia local con llama.cpp, con un tamano de repositorio de 9,8 GB y 9.197.093.888 parametros reales segun safetensors. Su enfoque declarado es la asistencia local "Thai-first" para pymes tailandesas: comunicacion laboral en tailandes, redaccion de documentos de negocio, RAG, tool calling y automatizacion basica de flujos.

El modelo se presenta explicitamente como una vista previa experimental de investigacion, no como un producto listo para produccion. La model card advierte contra su uso en decisiones financieras, legales, medicas o cualquier flujo irreversible sin revision humana. Esta orientado a los idiomas tailandes (th) e ingles (en), con licencia Apache 2.0 heredada del modelo base.

Su relevancia actual es doble: por un lado, documenta publicamente el proceso de adaptacion de un modelo Qwen de 9B a un dominio linguistico y de negocio concreto (SME tailandesas); por otro, publica una instantanea de benchmarks seleccionada por el propio autor, con mejoras marginales frente al Qwen base en 5 de 7 pruebas sin-thinking, aunque sin suficientes garantias metodologicas para reclamar superioridad general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (unico artefacto publicado) |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors solo como referencia de parametros |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer de aproximadamente 9,2 mil millones de parametros. El post-entrenamiento consistio en tres LoRA "expertos" seguidos de una fusion (merge) en los pesos base, segun la model card. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla si se aplicaron tecnicas como decodificacion especulativa o atencion lineal.

La innovacion principal es metodologica y de dominio: adaptar un modelo generalista a flujos de trabajo de pymes tailandesas (comunicacion, documentos, RAG, tool use) preservando capacidades generales de razonamiento, matematicas y codigo. La model card indica que el modelo conserva las etiquetas think del base para modo de razonamiento, aunque los benchmarks publicados se centran en evaluaciones "no-thinking" salvo la prueba tau-cubed Retail.

## Capacidades

- Generacion de texto y comunicacion laboral en tailandes e ingles.
- Redaccion de documentos y textos de negocio.
- RAG (Retrieval-Augmented Generation): uso de contexto recuperado para responder.
- Tool calling / function calling, con evaluacion en BFCL V4 (simple_python).
- Soporte de agentes y razonamiento multi-paso, con modo thinking y evaluacion en tau-cubed Retail.
- Razonamiento general, matematicas (GSM8K) y codigo (HumanEval+, MBPP+).
- Seguimiento de instrucciones estricto (IFEval strict).
- Capacidades multilingues limitadas a tailandes e ingles.
- Automatizacion basica de flujos de trabajo.

## Casos de uso

- Prototipado de asistentes de atencion al cliente en tailandes: el modelo puede mantener conversaciones multi-turno y redactar respuestas en registro laboral, adecuado para experimentar con pymes tailandesas antes de invertir en un modelo en produccion.
- Redaccion de documentos de negocio: borradores de correos, propuestas y comunicaciones internas en tailandes, con revision humana obligatoria dado el caracter experimental.
- Experimentos de RAG: integracion en pipelines de recuperacion para responder preguntas sobre documentacion interna de una empresa, aprovechando su ajuste declarado en RAG.
- Pruebas de tool calling: validacion de esquemas de function calling en entornos de investigacion, con resultados cercanos al base en BFCL V4 (93% frente a 94%).
- Evaluacion comparativa de fine-tunes: uso como referencia en estudios de adaptacion linguistica de modelos Qwen de 9B, dado que publica instantaneas de benchmarks.
- Automatizacion de flujos simples en local: tareas de clasificacion o generacion de texto con llama.cpp en hardware modesto, sin dependencia de servicios en la nube.
- Investigacion academica sobre adaptacion a idiomas de bajos recursos: el caso tailandes sirve para estudiar transferencia linguistica desde un base predominantemente ingles/chino.

## Benchmarks y rendimiento

Instantanea seleccionada por el autor (subconjunto de evaluacion, no suite completa):

| Benchmark | Qwen Q8 | Jamjuri Q8 | Diferencia |
|---|---:|---:|---:|
| BFCL V4 — simple_python | 94,00% | 93,00% | -1,00 pp |
| IFEval — strict | 83,36% | 84,10% | +0,74 pp |
| Thai Eval — Belebele fallback | 75,00% | 80,78% | +5,78 pp |
| GSM8K — strict | 83,40% | 84,84% | +1,44 pp |
| MMLU-Pro — 700-sample gate | 72,57% | 73,29% | +0,71 pp |
| HumanEval+ — pass@1 | 82,90% | 84,80% | +1,90 pp |
| MBPP+ — pass@1 | 65,90% | 64,30% | -1,60 pp |

Resultado tau-cubed Retail (modo thinking): 114/114 simulaciones terminales completadas en ambos modelos. Recompensa media en registros con recompensa: 15,91% para Qwen (7/44) y 24,07% para Jamjuri (13/54). El autor advierte que las rutas de juez externo no fueron identicas y que hubo errores de infraestructura, por lo que el dato es solo evidencia direccional.

## Requisitos de hardware

- VRAM estimada para Q8_0: aproximadamente 10-11 GB solo para pesos (9,2B parametros a ~8,5 bits efectivos), mas overhead de contexto KV cache.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q8_0 con contexto moderado; A100 40/80 GB y H100 para mayor contexto o lotes.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con contexto limitado; en 12 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), servidores compatibles con endpoints (la model card indica compatibilidad con endpoints).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Jamjuri Preview 9B | 9,2B | no disponible | Apache 2.0 | GGUF Q8_0 | Fine-tune de Qwen3.5-9B para tailandes/SME |
| Qwen3.5-9B (base) | ~9B | no disponible | Apache 2.0 | Multiples formatos | Modelo base, referencia de benchmarks |
| Otros fine-tunes tailandeses de 7-9B | variable | variable | variable | variable | No disponible comparativa concreta en la informacion proporcionada |

## Limitaciones y advertencias

- Vista previa experimental: el autor prohibe explicitamente su uso en produccion o en operaciones de negocio reales.
- Riesgo de alucinacion: la model card advierte de salidas incompletas, incorrectas, inconsistentes o inseguras.
- No apto para decisiones financieras, contabilidad, asesoria legal, diagnostico medico, compras autonomas ni soporte al cliente sin revision humana.
- Benchmarks seleccionados por el proveedor: subconjunto no exhaustivo, no valido como ranking universal; el resultado de tau-cubed no es una comparacion controlada.
- Idiomas limitados a tailandes e ingles; el rendimiento en castellano no esta evaluado.
- Solo se publica GGUF Q8_0; no hay cuantizaciones menores (Q4, Q5) ni pesos safetensors completos en el repositorio.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con ventanas largas.
- Posibles sesgos heredados del modelo base y del dataset de ajuste, no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cheva123/Jamjuri-Preview-9B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Ficha de la serie Jamjuri 9B: https://huggingface.co/Cheva123/Jamjuri-9B
- Coleccion Jamjuri 9B: https://huggingface.co/collections/Cheva123/jamjuri-9b-series-6ab37890956d1ce09a3919f7
