# hipfire-models/qwen4-35b-a3b

## Resumen

`hipfire-models/qwen4-35b-a3b` es una cuantizacion experimental en formato HFQ (hipfire) del modelo base `Qwen/Qwen4-35B-A3B`, un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador. El artefacto lo publica el proyecto hipfire, orientado a ejecutar modelos cuantizados sobre GPUs AMD con arquitectura RDNA (objetivos `gfx1201` y `gfx1151`), y no es un modelo entrenado desde cero sino una reconstruccion cuantizada del checkpoint oficial de Qwen.

La relevancia practica esta en el peso: el fichero principal ocupa 42,37 GB (39,46 GiB) frente a los 128,4 GB del repositorio completo, una reduccion de aproximadamente tres veces que permite cargar un modelo de 35B en GPUs de consumo de gama alta o en APUs con memoria unificada como Strix Halo. Incluye ademas una cabeza MTP nativa y un borrador DFlash2 de 396,9 MB para decodificacion especulativa, ambos embebidos en el fichero monolitico.

La model card advierte de que se trata de un build experimental, con calidad medida unicamente mediante divergencia KL frente al profesor BF16 en dos corpus (code24 y WikiText-2), no mediante benchmarks de tarea. No hay datos publicados de MMLU, HumanEval ni similares en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con cabeza MTP y mecanismo PLE n-gram; detalles de atencion no disponibles |
| Parametros totales | 35B (segun el identificador del modelo base `Qwen4-35B-A3B`) |
| Parametros activos | 3B (segun el identificador del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | HFQ: MQ4-XTS (default), MQ4-XTS-RTN-SYM; dentro del fichero: MQ4G256V2, MQ4G128V2, MQ6G256V2, Q8F16, BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | HFQ (`.mq4-xts`, `.mq4v2.hfq`), libreria `hipfire` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con capas MoE: la model card menciona 40 capas (0-39) con 20.480 matrices de expertos enrutados, mas una capa MTP con 512 matrices de expertos adicionales. El trunk incluye proyecciones de atencion y GDN (probablemente gated delta network), mixers de hyper-connection y normas. Tambien incorpora 128 shards PLE n-gram en filas Q8 (21,76 GB) y una cabeza MTP nativa de 31 tensores `mtp.*` tomada de la revision upstream `c93e56b8` ("Update MTP weights"). La torre de vision no esta incluida: el artefacto es solo texto.

No hay entrenamiento nuevo por parte de hipfire. Lo que se documenta es el proceso de cuantizacion: GPTQ simetrico con Hessianas ponderadas por el cuadrado de la probabilidad del router (p²), capturadas sobre 262.144 tokens de `calibration_datav5` de bartowski en 512 ventanas de 512 tokens, con ventanas pares como conjunto de resolucion e impares reservados. Cada experto recibe un fold AWQ sobre el estado oculto enrutado, una resolucion GPTQ por Hessiana y hasta tres rondas de reajuste de escalas. Se resolvieron 20.090 matrices; 390 quedaron en RTN simetrico por tener menos de 128 tokens de calibracion. El conjunto de registros tiene 10.240 entradas (10.045 medidas, 195 en fallback RTN). El trunk usa MQ6G256V2, `embed_tokens` y filas PLE usan Q8F16, y `lm_head` usa MQ6G256V2. El build se reproduce byte a byte con `hipfire-quantize --qwen4-flash-next` sobre `Qwen/Qwen4-35B-A3B@c93e56b8`.

## Capacidades

- Generacion de texto en modalidad solo texto (sin vision, audio ni entrada multimodal).
- Razonamiento y generacion de codigo: el modelo base es de proposito general, aunque no hay evaluaciones de tarea en la informacion disponible.
- Decodificacion especulativa mediante cabeza MTP nativa y borrador DFlash2 declarado por el fichero principal.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en GPU AMD RDNA: el fichero MQ4-XTS de 42,37 GB encaja en GPUs como Radeon AI PRO R9700 (`gfx1201`) y en APUs Strix Halo (`gfx1151`) con memoria unificada, permitiendo ejecutar un MoE de 35B con 3B activos sin depender de CUDA.
- Servicio de generacion de texto en estaciones de trabajo con una sola GPU: al activar solo 3B parametros por token, el coste por token es bajo comparado con un denso de 35B, adecuado para asistentes internos de documentacion o resumen.
- Evaluacion de cuantizacion y reproducibilidad: el repositorio incluye referencias KLD y un procedimiento de verificacion (`kld/VERIFY.md`) que permite a investigadores medir la deriva del cuantizado frente al profesor BF16 en code24 y WikiText-2.
- Prototipado de decodificacion especulativa: el borrador DFlash2 embebido permite probar pipelines de spec decoding con MTP en hardware AMD sin construir cabezas auxiliares.
- Investigacion sobre cuantizacion GPTQ de MoE: la receta documentada (Hessianas ponderadas por p², fold AWQ por experto, refit de escalas) sirve como referencia reproducible para cuantizar otros MoE.
- Despliegue en entornos con restricciones de memoria: la reduccion de 128,4 GB a 42,37 GB hace viable cargar el modelo en nodos con 48 GB de VRAM o en APUs con 64-128 GB de memoria compartida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta divergencia KL frente al profesor BF16 (`Qwen/Qwen4-35B-A3B@c06f0c19`, logits F32, Top-256) en dos corpus:

| GPU | Ruta | code24 KLD | code24 top-1 | WikiText-2 KLD | WikiText-2 top-1 |
|---|---|---:|---:|---:|---:|
| gfx1201 (Radeon AI PRO R9700) | prompt | 0,047700 | 0,9358 | 0,084405 | 0,8807 |
| gfx1201 | decode | 0,043375 | 0,9386 | 0,071988 | 0,8902 |
| gfx1151 (Strix Halo) | prompt | 0,040564 | 0,9397 | 0,062923 | 0,8992 |
| gfx1151 | decode | 0,039552 | 0,9408 | 0,062713 | 0,8969 |

La propia model card advierte de que KLD es una criba diagnostica, no una medida de precision en tareas, y de que las dos GPUs usan kernels distintos de expertos y trunk, por lo que las filas no son directamente comparables. Los valores se reprodujeron de forma identica en dos procesos por arquitectura. Las cifras de velocidad se midieron el 11 y 12 de diciembre de 2026 con hipfire `beta` `1233e562e2`, pero el texto disponible se corta antes de mostrar los numeros.

## Requisitos de hardware

- VRAM estimada: 42,37 GB (39,46 GiB) para el fichero MQ4-XTS default; 42,74 GB (39,80 GiB) para la variante RTN-SYM; 396,9 MB adicionales para el borrador DFlash2.
- GPU objetivo declaradas: `gfx1201` (Radeon AI PRO R9700) y `gfx1151` (Strix Halo). No hay soporte documentado para CUDA en esta ficha.
- Cabe en consumer GPU de gama alta con 48 GB o mas de VRAM, y en APUs con memoria unificada amplia; no cabe en GPUs de 24 GB sin cuantizacion adicional no documentada.
- Despliegue: runtime `hipfire` (comandos `hipfire pull qwen4:35b-a3b` y `hipfire run qwen4:35b-a3b "hello" --stats`). Requiere un build igual o posterior al commit `a392714c71` (beta, 2026-12-12); builds anteriores cargan el fichero pero pagan aproximadamente 2,3 veces el tiempo de prefill con MTP activado.
- Toolchain de referencia: ROCm con HIP 7.16.26385 y AMD clang 24.0.0git.
- Latencia y throughput: no disponibles en el texto de la model card proporcionado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (MoE de ~35B con ~3B activos) ni resultados de tarea que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Artefacto experimental: la propia model card lo etiqueta como `experimental` y solo aporta KLD frente al profesor, no evaluaciones de tarea.
- Solo texto: la torre de vision no esta incluida en ninguno de los ficheros.
- Dependencia fuerte del runtime: requiere hipfire beta en un commit concreto; versiones anteriores degradan el prefill con MTP aproximadamente 2,3 veces.
- Hardware restringido: los kernels estan orientados a `gfx1201` y `gfx1151`; no hay evidencia de funcionamiento en CUDA ni en otras arquitecturas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser una cuantizacion de 4 bits con KLD de hasta 0,084 en WikiText-2, cabe esperar cierta deriva frente al BF16 en generaciones largas.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingue.
- Licencia Apache-2.0: permisiva para uso comercial, pero el modelo base y los pesos derivados deben cumplir tambien las condiciones de `Qwen/Qwen4-35B-A3B`.
- 390 matrices de expertos y 195 registros quedaron en RTN por falta de tokens de calibracion, lo que puede introducir mayor error en esas rutas.
- El repositorio ocupa 128,4 GB aunque el fichero util sea de 42,37 GB; conviene descargar solo el fichero necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hipfire-models/qwen4-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio hipfire (referenciado en la model card): warpfront/hipfire, rama `beta`, commits `a392714c71`, `0e0f955fbb`, `4d29ebd33f80bddcd8e231a1e63d7d2494514a0f` y `1233e562e2`
- Documentacion de la receta GPTQ: `docs/QWEN4-GPTQ3.md` en el repositorio hipfire
- Verificacion KLD: `kld/VERIFY.md` en el repositorio del modelo
- Procedencia: `qwen4-35b-a3b.mq4-xts.provenance.json` en el repositorio del modelo
