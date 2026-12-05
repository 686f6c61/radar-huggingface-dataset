# markldn/Qwen4-35B-A3B-Q8-Strata

## Resumen

Qwen4-35B-A3B-Q8-Strata es una redistribución del modelo Qwen4-35B-A3B del equipo Qwen, publicada por el usuario markldn en formato GGUF cuantizado a Q8_0 y reorganizada específicamente para el motor de inferencia Strata sobre GPUs AMD RDNA4. No se trata de un modelo nuevo ni de un fine-tune, sino de un empaquetado de pesos con los tensores reordenados para que Strata encuentre los nombres que espera, junto con un pack de decodificación especulativa DFlash2 y herramientas de conversión.

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35.037.607.040 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (la designación A3B). Incorpora mecanismos de atención híbrida con proyecciones de hyper-connection y un bloque MTP (multi-token prediction) que el conversor elimina para adaptarse al motor. El contexto máximo anunciado es de 1.048.576 tokens, y el repositorio ocupa 38,5 GB en total.

La relevancia de este paquete es operativa: demuestra que un modelo de 35B en Q8_0 puede ejecutarse en una sola tarjeta AMD Radeon AI PRO R9700 de 32 GB con decodificación especulativa, alcanzando entre 75 y 90 tokens por segundo en decodificación y manteniendo coherencia en prompts de hasta 837.000 tokens. Es un artefacto muy específico para un stack concreto (Strata, ROCm 7.2.4, gfx1201) y no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atención híbrida y hyper-connections; bloque MTP eliminado en este empaquetado |
| Parametros totales | 35.037.607.040 |
| Parametros activos | aproximadamente 3.000 millones (designación A3B) |
| Longitud de contexto | hasta 1.048.576 tokens |
| Tipos de cuantizacion | Q8_0 (pesos principales); pack Strata con dense weights en BF16 y re-cuantización de proyecciones a Q8_0 en carga; KV cache recomendada en int8; drafter en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (el pack del drafter DFlash2 tiene licencia indeterminada) |
| Formato de pesos | GGUF re-maquetado (no compatible con llama.cpp); pack Strata propietario |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35.000 millones de parámetros totales y unos 3.000 millones activos por token. La arquitectura incluye proyecciones de hyper-connection (`hc_attn_down_inject`, `hc_ffn_down_inject`), una atención con cabezas de query y gate separadas (`attn_qkv_gate`), y componentes de tipo SSM (`ssm_beta_alpha`), lo que sugiere un diseño híbrido entre atención clásica y capas de espacio de estados. El bloque MTP (`blk.40`) que trae el modelo original se descarta en este empaquetado, dejando `block_count` en 40.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, más allá de lo que declare la model card del modelo base. El proceso de conversión documentado no altera los valores de los pesos: solo divide tensores en rangos de filas (`hc_*_down` primeras 256 filas, `hc_*_inject` últimas 4; `attn_qkv` primeras 8192 filas, `attn_gate` últimas 4096; `ssm_beta` y `ssm_alpha` de 32 filas cada uno) y renombra el pre-tokenizer de `qwen4` a `qwen35`. Sin embargo, el resultado no es bit-exacto en ejecución: el empaquetador redondea 303 tensores densos pequeños (0,65 GiB) de Q8_0 a BF16 con un error máximo de 0,0078, el motor re-cuantiza las proyecciones de hyper-connection a Q8_0 al cargar en RDNA4, y la KV cache recomendada es int8.

La innovación operativa del paquete es la integración del drafter DFlash2 para decodificación especulativa (spec 6, `--draft-conf 0.5`), que eleva la decodificación de unos 55 tok/s sin drafter a 75-90 tok/s, con picos de 112 tok/s en código.

## Capacidades

- Generación de texto conversacional y de formato largo, con ventana de contexto de hasta 1.048.576 tokens.
- Razonamiento multi-paso y modo thinking (desactivable en la configuración de inferencia).
- Generación de código, con rendimiento de decodificación especialmente alto en ese dominio (picos de 112 tok/s).
- Procesamiento de documentos muy largos: el test de "palabra clave en documento largo" supera los 33K, 143K, 172K, 576K y 837K tokens de prompt.
- Soporte de múltiples slots concurrentes (hasta cuatro en la configuración medida), con agregación de throughput.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Visión y audio: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentación técnica extensa: con 1.048.576 tokens de contexto, el modelo puede ingerir manuales completos o bases de código y responder preguntas sobre ellos sin trocear, manteniendo coherencia hasta al menos 837.000 tokens según las pruebas del autor.
- Generación de código en estación de trabajo local: sobre una R9700 de 32 GB, el paquete alcanza 75-90 tok/s con drafter y picos de 112 en código, lo que lo hace viable para autocompletado y generación asistida en un equipo de desarrollo con hardware AMD.
- Servicio multi-usuario en un solo nodo: los cuatro slots concurrentes de 262.144 tokens combinados ofrecen unos 131 tok/s de wall-clock (155 sumados) sin drafters, suficiente para un pequeño equipo interno.
- Análisis de contratos y expedientes legales: la ventana de contexto permite cargar un expediente completo y hacer preguntas cruzadas entre secciones sin recuperación previa.
- Investigación sobre inferencia en AMD: el paquete y su documentación (`docs/QWEN4_35B_A3B.md`) sirven como referencia reproducible para medir decodificación especulativa y atención de prompt largo en ROCm y RDNA4.
- Evaluación comparativa de motores: al incluir los mismos pesos que el GGUF de unsloth, permite contrastar Strata frente a llama.cpp en la misma máquina (17,5-19,5 tok/s frente a 55-90 tok/s en las mediciones del autor).
- Auditoría y reproducción de cuantizaciones: el conversor `tools/qwen4_to_flashnext_gguf.py` incluido permite reconstruir y verificar el reordenamiento de tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de throughput en una Radeon AI PRO R9700 (32 GB, gfx1201), 123 GB de RAM y ROCm 7.2.4, con temperatura 0.7, thinking desactivado y respuestas de 400-600 tokens:

| Configuracion | Decodificacion | Prefill |
|---|---|---|
| llama.cpp b12977 (ROCm), Q8_0, 2 GPUs | 17,5-19,5 tok/s | 2,1K tok/s |
| Strata, una R9700, sin drafter | unos 55 tok/s | 3,1-3,3K tok/s |
| Strata + DFlash2 (spec 6, `--draft-conf 0.5`) | 75-90 tok/s, pico de 112 en codigo | 3,6K tok/s hasta 143K; 2,3K tok/s a 837K |

El test de recuperación de palabra clave en documento largo se superó a 33K, 143K, 172K, 576K y 837K tokens de prompt; el caso de 837K tardó 363 segundos. Cuatro slots concurrentes de 262.144 tokens dieron unos 131 tok/s de wall-clock (155 sumados) con los drafters de slot desactivados; dos slots con drafters activos dieron 121 tok/s. No se ha ejecutado comparación de perplejidad ni de KL frente a una referencia.

## Requisitos de hardware

- VRAM estimada: el GGUF principal ocupa 37 GB y el pack Strata 0,8 GB, más 405 MB del drafter; en la práctica cabe en una GPU de 32 GB porque el motor distribuye parte del estado fuera de VRAM, pero el margen es estrecho.
- GPU recomendadas: Radeon AI PRO R9700 (32 GB, gfx1201) es la única verificada. No se probó en otras tarjetas.
- GPU de consumo: no hay datos de funcionamiento en RDNA4 de consumo ni en GPUs NVIDIA; el paquete está construido para `gfx1201` con ROCm.
- Despliegue: exclusivamente el motor Strata, rama `qwen4-35b-a3b-port`, compilada con `-DSTRATA_GEOMETRY=q4_lite` y ejecutada con `STRATA_HIP_WMMA=0`. llama.cpp no puede cargar el GGUF re-maquetado porque espera los nombres de tensor originales.
- Requisito adicional: el segundo shard del GGUF original (`Qwen4-35B-A3B-Q8_0-00002-of-00002.gguf`, 21,8 GB) debe descargarse de unsloth y pasarse con `--ple-gguf`; contiene la tabla de embeddings n-gram.
- Memoria de sistema: 123 GB de RAM en la máquina de referencia.
- Latencia y throughput: ver la tabla de benchmarks; prefill de 3,6K tok/s hasta 143K tokens y 2,3K tok/s a 837K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q8-Strata (este) | 35B totales, ~3B activos | 1.048.576 | 75-90 tok/s decodificacion (R9700 + DFlash2) | Apache-2.0 (drafter indeterminado) | Solo Strata en RDNA4 |
| Qwen4-35B-A3B-GGUF (unsloth) | 35B totales, ~3B activos | 1.048.576 | 17,5-19,5 tok/s en llama.cpp con 2 GPUs | Apache-2.0 | llama.cpp y derivados |
| Qwen4-35B-A3B (modelo base) | 35B totales, ~3B activos | 1.048.576 | no disponible | Apache-2.0 | Pesos originales en safetensors |

La comparación relevante no es de calidad del modelo, que es idéntica en los tres casos, sino de motor y empaquetado: este repositorio solo aporta valor si se dispone de hardware RDNA4 y se acepta la dependencia de una rama específica de Strata.

## Limitaciones y advertencias

- El paquete solo funciona con Strata (rama `qwen4-35b-a3b-port`); llama.cpp y otros motores no pueden cargarlo por los nombres de tensor reorganizados.
- Problema conocido sin causa raíz identificada: la atención de prompt con matrix cores produce logits no finitos para prompts de más de unos 63 tokens con este layout de cabezas (16 cabezas de query sobre 2 de K/V). Hay que ejecutar con `STRATA_HIP_WMMA=0`.
- No es bit-exacto respecto al modelo original: redondeo de 303 tensores densos a BF16, re-cuantización de hyper-connections a Q8_0 e KV cache en int8. No se ha medido perplejidad ni divergencia KL frente a una referencia.
- El pack del drafter DFlash2 se deriva de `RadixArk/Qwen4-35B-A3B-Dflash2`, cuyo repositorio no declara licencia; los términos quedan indeterminados y conviene consultar a sus autores antes de usarlo más allá del uso personal.
- Solo se ha verificado en una Radeon AI PRO R9700 con ROCm 7.2.4 y gfx1201; el comportamiento en otras GPUs AMD o en NVIDIA es desconocido.
- Falta un shard del GGUF (21,8 GB) que hay que descargar por separado de unsloth; sin él el modelo no arranca.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; aplican los del modelo base Qwen4-35B-A3B.
- Idiomas soportados: no disponible.
- Uso comercial: la licencia Apache-2.0 cubre el GGUF y el pack, pero no aclara la situación del drafter.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/markldn/Qwen4-35B-A3B-Q8-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Strata (rama del port): https://github.com/markldn/Strata/tree/qwen4-35b-a3b-port
- Documentación del port: `docs/QWEN4_35B_A3B.md` en la rama `qwen4-35b-a3b-port` del repositorio Strata
