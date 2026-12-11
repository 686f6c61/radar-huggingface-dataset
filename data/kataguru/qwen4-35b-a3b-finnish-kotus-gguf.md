# kataguru/Qwen4-35B-A3B-Finnish-Kotus-GGUF

## Resumen

Kataguru Qwen4-35B-A3B Finnish-Kotus es una cuantizacion GGUF de precision mixta del modelo Qwen4-35B-A3B de Alibaba, adaptada al fines y a dominios de automatizacion industrial por el investigador independiente Jari Katajisto (Kataguru Research). El modelo parte de una arquitectura MoE (mixture of experts) de tipo vision-language con atencion dispersa, un cabezal de decodificacion especulativa MTP (multi-token prediction) en la capa 40 y una tabla PLE (per-layer embedding) de n-gramas en la capa 1. El repositorio publica cuatro perfiles APEX de cuantizacion (16GB, Small, Medium y Good) pensados para distintos niveles de VRAM, junto con proyecciones de vision `mmproj` en `f16` y `Q8_0`.

La propuesta del autor combina tres elementos: ajuste fino supervisado (SFT) sobre 384 expertos finlandeses disjuntos de las capas 6 a 35, un proceso de "descensura selectiva" (Protective-SOMA) que preserva los rechazos ante dano grave, y una matriz de importancia bilingue (ingles, fines y codigo) para guiar la cuantizacion. El resultado es un modelo orientado a generacion de codigo industrial (PLC, CNC, IEC 61131-3), conversacion multilingue y tareas de vision, con un foco declarado en la calidad del fines.

El modelo es relevante por su enfoque poco habitual: cuantizacion extrema por capas para encajar un MoE de 56.376 millones de parametros totales en GPUs de consumo (16 GB), manteniendo el cabezal MTP para acelerar la decodificacion y preservando la fidelidad de los tensores de vision. La licencia Apache-2.0 facilita su uso comercial, aunque la calidad del fines se degrada notablemente en el perfil de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (ViT), atencion dispersa, PLE de n-gramas en capa 1 y cabezal MTP en capa 40 |
| Parametros totales | 56.376.690.560 (dato del repo safetensors) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | Hasta 128K con KV `q4_0` y MTP en el perfil 16GB; 32K en perfiles Small/Medium/Good segun telemetria |
| Tipos de cuantizacion | APEX mixta: `IQ2_S`/`IQ3_XXS`/`Q4_K` (16GB), `IQ3_S` (Small), `IQ4_XS`/`Q4_K`/`Q6_K` (Medium), hasta `Q6_K` (Good); `mmproj` en `f16` y `Q8_0`; PLE en `IQ4_NL` |
| Idiomas soportados | Ingles, fines, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con `mmproj` separado para vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con capacidades de vision (pipeline `image-text-to-text`). Sobre esa base, Kataguru aplica varias modificaciones: (1) SFT quirurgico sobre 384 expertos de las capas 6 a 35 especializados en fines y dominio Kotus, con anclajes de razonamiento en ingles y sin colisiones con los circuitos protegidos (`0 / 2.444`); (2) un proceso de "descensura selectiva" (Protective-SOMA, capas 8 a 33) que elimina rechazos en dominios no sensibles pero preserva los rechazos ante dano grave; y (3) una matriz de importancia bilingue (EN + FI + Codigo) de 100 chunks con `--nextn --process-output` para guiar la cuantizacion.

La cuantizacion APEX es de precision mixta y esta disenada por perfil de hardware. El perfil 16GB comprime los expertos `ffn_gate/up` a `IQ2_S` (2,5 bits) y `ffn_down` a `IQ3_XXS`, lo que permite cargar los 256 expertos enrutados (32,2B de pesos de experto) en 16 GB de VRAM, a costa de una calidad notoriamente inferior en fines libre. Los perfiles superiores suben a `IQ4_XS`/`Q4_K` y `Q6_K`. Se preservan intactos los 333 tensores del ViT de vision, la tabla PLE (en `IQ4_NL`, ejecutada en CPU via mmap) y el cabezal MTP de la capa 40. El `chat_template.jinja` se mantiene identico al upstream (SHA-256 verificado).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, fines y otros idiomas.
- Razonamiento y codigo, con enfasis en codigo industrial: PLC, CNC e IEC 61131-3.
- Vision: entrada de imagen y texto (`image-text-to-text`) mediante los proyectores `mmproj`.
- Decodificacion especulativa integrada via cabezal MTP, con aceleracion declarada de 1,60x a 1,66x.
- Soporte de tool calling y function calling (heredado del modelo base Qwen4).
- Capacidades de agente y razonamiento multi-paso (segun el modelo base).
- Modo de razonamiento con etiquetas think (heredado del modelo base).
- "Descensura selectiva": menor tasa de rechazos en dominios no sensibles, manteniendo rechazos ante dano grave.
- Multilingue con foco reforzado en fines.

## Casos de uso

- Generacion de codigo PLC e IEC 61131-3: el modelo puede producir logica de control estructurada y fragmentos de automatizacion industrial, aprovechando el SFT especifico en estos dominios y su capacidad de codigo.
- Asistencia en programacion CNC: interpretacion de instrucciones y generacion de programas de mecanizado, con soporte de vision para leer capturas o esquemas.
- Atencion al cliente en fines: conversaciones multi-turno con contexto largo (hasta 128K en el perfil 16GB) y calidad de fines aceptable en los perfiles Medium y Good.
- Analisis de documentacion tecnica con imagenes: extraccion de datos de diagramas, esquemas o capturas mediante el pipeline image-text-to-text.
- Despliegue local en estaciones de trabajo con GPU de consumo: los perfiles 16GB y Small permiten ejecutar un MoE de 56B en tarjetas de 16 GB (RTX 5070 Ti, 5060 Ti 16 GB, 4080) con llama.cpp, LM Studio u Ollama.
- Agentes de automatizacion con tool calling: integracion en pipelines que requieren llamadas a funciones y razonamiento multi-paso, con la aceleracion MTP para reducir latencia.
- Prototipado de asistentes tecnicos bilingues (EN/FI) en entornos industriales, con la ventaja de la licencia Apache-2.0 para uso comercial.

## Benchmarks y rendimiento

| Benchmark | APEX-16GB | APEX-Small | APEX-Medium | APEX-Good | Referencia |
|---|---|---|---|---|---|
| Kotus-Unseen-200 (off) | 64,50% | 66,00% | 68,50% | 67,00% | 53,00% (predecesor Step 1A v1.3) |
| HumanEval+ | no disponible | no disponible | no disponible | no disponible | 82,32% (companion REAP-192) |
| FI-Coder-Exec-20 | no disponible | no disponible | no disponible | no disponible | 65,0% (companion REAP-192) |
| Sigma_15 | no disponible | no disponible | no disponible | no disponible | 71,02% (companion NVFP4) |

Los datos de HumanEval+, FI-Coder-Exec-20 y Sigma_15 corresponden a modelos companion (REAP-192 y NVFP4), no a este repositorio. No se han publicado resultados de benchmarks propios de los perfiles APEX en la informacion disponible, salvo la metrica Kotus-Unseen-200.

## Requisitos de hardware

- VRAM estimada: 13,75-15,26 GiB (APEX-16GB, 32K-128K con KV `q4_0` y MTP); 16,53-25,18 GiB (Small/Medium/Good a 32K con MTP).
- Huella en disco: 23,49 GiB (16GB), 26,37 GiB (Small), 30,09 GiB (Medium), 34,46 GiB (Good), mas 586-858 MiB de `mmproj`.
- GPUs verificadas: NVIDIA RTX 5090 (32 GB, hasta 500 W) con llama.cpp b13029-cuda12.8, FlashAttention ON y `--spec-type draft-mtp`.
- GPUs de consumo compatibles: RTX 5070 Ti, RTX 5060 Ti 16 GB, RTX 4080 (perfil 16GB); perfiles superiores requieren mas de 16 GB.
- Despliegue: llama.cpp (b13029+), LM Studio u Ollama, con flags `-ot per_layer_token_embd=CPU --load-mode mmap --lazy-mode on`.
- Rendimiento: 310-316 tok/s en RTX 5090 con MTP; aceleracion de 1,60x-1,66x frente a decodificacion sin MTP.
- La tabla PLE se ejecuta en CPU via mmap (`0 GiB` de VRAM), lo que alivia la presion de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kataguru Qwen4-35B-A3B Finnish-Kotus (este) | 56,4B totales / ~3B activos | hasta 128K (16GB) | Apache-2.0 | GGUF en HF | Fines + codigo industrial + vision + MTP |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / ~3B activos | no disponible | Apache-2.0 | BF16 en HF | Sin adaptacion al fines ni codigo industrial |
| kataguru/Qwen4-27B-A3B-Finnish-Kotus-REAP192 | ~27B (podado) | no disponible | Apache-2.0 | GGUF en HF | Companion para 12 GB, HumanEval+ 82,32% |
| kataguru/Qwen4-35B-A3B-Finnish-Kotus-NVFP4 | 56,4B totales | no disponible | Apache-2.0 | NVFP4 (SGLang) | Companion Blackwell, Sigma_15 71,02% |

## Limitaciones y advertencias

- El perfil APEX-16GB usa cuantizacion `IQ2_S` (2,5 bits) en los expertos, lo que degrada notablemente la fluidez, gramatica y calidad de codigo en fines; el autor recomienda Medium o Small para calidad fines completa.
- El proceso de "descensura selectiva" reduce rechazos en dominios no sensibles; aunque preserva rechazos ante dano grave, puede producir respuestas que en el modelo base serian rechazadas. Requiere evaluacion de seguridad en produccion.
- Riesgo de alucinacion inherente a modelos de 3B activos y a la cuantizacion agresiva; no se han publicado evaluaciones de fidelidad factual.
- Los benchmarks propios publicados se limitan a Kotus-Unseen-200; no hay datos de MMLU, GSM8K ni HumanEval para estos perfiles APEX.
- El contexto de 128K solo esta verificado en el perfil 16GB con KV `q4_0`; los perfiles superiores se verificaron a 32K.
- La calidad multilingue fuera de ingles y fines no esta evaluada.
- Aunque la licencia es Apache-2.0, conviene revisar los terminos del modelo base Qwen4-35B-A3B y de los datasets de ajuste fino.
- El modelo depende de versiones concretas de llama.cpp (b13029+) y de flags especificos; configuraciones distintas pueden alterar el rendimiento y la estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-Finnish-Kotus-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Companion REAP-192: https://huggingface.co/kataguru/Qwen4-27B-A3B-Finnish-Kotus-REAP192-GGUF
- Companion NVFP4: https://huggingface.co/kataguru/Qwen4-35B-A3B-Finnish-Kotus-NVFP4
- Predecesor Protective-ATLAS: https://huggingface.co/kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-GGUF
- Paper I (Zenodo, concepto): https://doi.org/10.5281/zenodo.24850888
- Paper I (v1.1.0): https://doi.org/10.5281/zenodo.24964375
- Paper II (Zenodo, concepto): https://doi.org/10.5281/zenodo.24967282
- Paper II (v1.0.1): https://doi.org/10.5281/zenodo.24967532
- ORCID del autor: https://orcid.org/0009-0009-4148-9571
