# cc1244578151/my-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF

## Resumen

El modelo `cc1244578151/my-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF` es una cuantizacion GGUF derivada del modelo base `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF`, que a su vez parte de la familia Qwen4 en su variante 35B con arquitectura de mezcla de expertos (MoE) y 3B de parametros activos. El autor del repositorio, `cc1244578151`, ha aplicado una tecnica de "abliteration" (eliminacion selectiva del comportamiento de rechazo) combinada con un transplante quirurgico de tensores sobre las capas residuales intermedias, manteniendo el resto de pesos byte-identicos al modelo upstream.

La innovacion principal reside en el proceso GSQ-RCO (Mixed-Precision Quantization + Rank-2 Residual Correction), que permite generar builds de bajo consumo de VRAM: una variante IQ3_XXS de 14,03 GB que cabe en GPUs de 16 GB y una IQ2_S de 11,88 GB para GPUs de 12 GB. Solo se modifican 78 tensores de las capas 8 a 33 (escritores residuales), dejando intactos 833 de los 911 tensores totales, incluida la capa MTP (Multi-Token Prediction) de borrador en Q4_K.

El modelo es relevante porque ofrece una opcion sin censura, cuantizada en precision mixta y optimizada para hardware de consumo, con licencia Apache 2.0. Soporta ingles y chino, e incluye decodificacion especulativa mediante la capa MTP con una tasa de aceptacion reportada del 44,6% / 44,5%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con capa MTP de decodificacion especulativa |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo) |
| Parametros activos | 3B (aproximado, segun nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (14,03 GB), IQ2_S (11,88 GB); capa MTP en Q4_K |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B de parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano. Incluye una capa MTP (Multi-Token Prediction) de 30 tensores en Q4_K que actua como borrador para decodificacion especulativa, con una tasa de aceptacion reportada de 44,6% / 44,5% usando `--spec-type draft-mtp`.

Sobre esa base, el autor aplica abliteration selectiva: se proyectan 78 tensores escritores residuales (26 capas, L8-L33, tres escritores por capa) desde BF16 sin perdida usando una receta Rank-2 denominada "P3", y se recodifican a tipos GGML RCO exactos por tensor. Los 833 tensores restantes (incluidos los pesos GSQ upstream fuera de L8-L33, el `token_embd` en BF16 y la capa MTP) permanecen byte-identicos, verificado mediante auditoria BLAKE2B sin errores. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y conversacion multi-turno (hereda las capacidades del Qwen4 base).
- Comportamiento sin censura (abliterated), con rechazo reducido ante peticiones que el modelo original declinaria.
- Decodificacion especulativa mediante capa MTP integrada, con tasa de aceptacion cercana al 45%.
- Compatibilidad con llama.cpp y el ecosistema GGUF.
- Capacidades de tool calling, function calling y agentes: no confirmadas en la informacion disponible (probablemente heredadas del base, pero no verificadas).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Despliegue en GPUs de consumo de 12 GB: la variante IQ2_S (11,88 GB) permite ejecutar un MoE de 35B en tarjetas como RTX 3060 de 12 GB o RTX 4070, algo inviable con el modelo en BF16.
- Despliegue en GPUs de 16 GB: la variante IQ3_XXS (14,03 GB) ofrece mayor fidelidad de cuantizacion en tarjetas como RTX 4060 Ti 16 GB, RTX 4080 o A4000.
- Investigacion sobre abliteration: util como referencia para estudiar el efecto de modificar solo 78 tensores residuales (L8-L33) frente a intervenciones mas amplias, con auditoria BLAKE2B del resto de pesos.
- Generacion de texto sin restricciones en entornos de investigacion: para estudios sobre sesgos, seguridad y comportamiento de modelos sin alineamiento de rechazo.
- Prototipado local con llama.cpp: la integracion GGUF y la capa MTP permiten acelerar la generacion en estaciones de trabajo sin GPUs de datacenter.
- Evaluacion comparativa de cuantizaciones: las dos variantes (IQ3_XXS e IQ2_S) permiten medir el impacto de la precision en calidad y velocidad sobre el mismo esqueleto de pesos.
- Aplicaciones en chino e ingles: traduccion, resumen y generacion en ambos idiomas en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento reportados son la tasa de aceptacion de la capa MTP (44,6% / 44,5% con `--spec-type draft-mtp`) y los tamanos de las cuantizaciones (14,03 GB e 11,88 GB on-GPU).

## Requisitos de hardware

- VRAM estimada: 14,03 GB para IQ3_XXS (objetivo GPUs de 16 GB) y 11,88 GB para IQ2_S (objetivo GPUs de 12 GB). Margen adicional necesario para el contexto KV.
- GPUs recomendadas: RTX 4060 Ti 16 GB, RTX 4080, RTX 4090, A4000 para IQ3_XXS; RTX 3060 12 GB, RTX 4070 para IQ2_S.
- Cabe en GPU de consumo: si, en ambas variantes segun el tamano de VRAM indicado.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); compatible con frontends basados en llama.cpp como Ollama o LM Studio (no confirmado explicitamente en la model card).
- Latencia y throughput: no disponibles; la decodificacion especulativa con MTP puede incrementar el throughput respecto a generacion autoregresiva estandar, pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (abliterated GSQ-RCO) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF (IQ3_XXS, IQ2_S) | Abliterated, MTP, bajo VRAM |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Sin abliteration, misma base GSQ-RCO |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF (4-bit+) | Variante abliterated de mayor precision (referenciada en la model card) |
| SC117/Qwen4-35B-A3B-abliterated-Strata | 35B totales / 3B activos | no disponible | Apache 2.0 | Strata v1.2 | Otra variante abliterated (referenciada en la model card) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo ha sido reducido deliberadamente, lo que implica menor seguridad ante contenido danino, sesgado o ilegal. No apto para produccion orientada al publico sin filtros externos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Longitud de contexto no documentada en la informacion disponible.
- Cuantizaciones agresivas (IQ2_S especialmente) pueden degradar la calidad respecto al BF16 original; no se aportan metricas de perplejidad o calidad por variante.
- La receta de abliteration modifica solo 78 tensores (L8-L33); el efecto real sobre el comportamiento de rechazo no esta cuantificado en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo en aplicaciones sensibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/cc1244578151/my-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante UD-GGUF (4-bit+): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF/blob/main/README.zh-CN.md
- Paper referenciado (arxiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arxiv:2605.00649): https://arxiv.org/abs/2605.00649
