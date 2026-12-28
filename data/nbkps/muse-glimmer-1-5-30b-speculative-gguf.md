# nbKPS/Muse-Glimmer-1.5-30B-Speculative-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Speculative-GGUF (publicado bajo el título técnico Muse-Glimmer-1.5-30B-DFlash2-FITQ2-GGUF) es un repositorio de cuantizaciones GGUF en formato propietario FITQ2 del borrador (drafter) DFlash-2 de 5 capas de la familia Muse-Glimmer-1.5-30B. Lo publica el usuario nbKPS y se construye con la herramienta `kith-incubator` en Rust puro a partir de los pesos originales de `meta-models/Muse-Glimmer-1.5-30B-assistant`, sin fine-tuning ni ablación, y con el objetivo original `meta-models/Muse-Glimmer-1.5-30B` como verificador.

El repositorio no contiene el modelo generativo principal, sino los pesos auxiliares de decodificación especulativa DFlash-2 que aceleran la inferencia del modelo objetivo y reducen su huella de VRAM. Es relevante porque desciende el coste del borrador en decodificación especulativa de 3,86 GiB a 1,00–1,15 GiB en 48 slots concurrentes, permitiendo dedicar entre 2,71 y 2,86 GiB adicionales a la KV cache del modelo principal, con ganancias medidas de entre el 4,8 % y el 19,6 % en tokens por segundo frente a la versión MXFP4 oficial.

Según los metadatos del Hub, los pesos completos del archivo principal suman 876.723.616 parámetros y el repo ocupa 3,1 GB. Es una artefacto de nicho: solo funciona con el motor Annul, no con llama.cpp, y está pensado para despliegues con el modelo objetivo Muse-Glimmer-1.5-30B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador especulativo DFlash-2 de 5 capas (attention, tap fusion, convoluciones causales dinámicas y MLP) sobre el modelo base Muse-Glimmer-1.5-30B-assistant |
| Parametros totales | 876.723.616 (pesos completos segun metadatos del Hub) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | Ventana deslizante del borrador configurable; el autor recomienda `--dflash-swa-window 2048` (y advierte que 512 degrada a partir de ~32.000 tokens) |
| Tipos de cuantizacion | FITQ2 en dos variantes: 3,12 bpw (`3.5-bit` en attention/fusion/conv y `3-bit` en K/V y MLP) y 2,63 bpw (`3-bit` en attention/fusion/conv y `2.5-bit` en MLP) |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | Apache-2.0, sujeta ademas a la politica de uso upstream USAGE_POLICY.md de Meta |
| Formato de pesos | GGUF con extensiones propietarias FTQ2 (no compatible con GGUF estandar de llama.cpp) |

## Arquitectura y entrenamiento

El repositorio contiene cuantizaciones FITQ2 del modelo borrador DFlash-2 (`meta-models/Muse-Glimmer-1.5-30B-assistant`), una red de 5 capas que actua como drafter en decodificacion especulativa. El borrador combina attention, tap fusion, convoluciones causales dinamicas y bloques MLP; las cuantizaciones aplican precisiones distintas por componente: la variante 3,12 bpw usa 3,5 bits en attention, fusion y convoluciones y 3 bits en K/V y MLP (41 matrices), y la variante 2,63 bpw baja MLP a 2,5 bits. No hay entrenamiento adicional: la cuantizacion se realiza directamente sobre los pesos originales de Meta con `kith-incubator` en Rust puro, sin PyTorch, y el propio autor subraya que es "pure stock, zero fine-tuning, zero ablation".

La verificacion de tokens candidatos la realiza el modelo objetivo sin modificar `Muse-Glimmer-1.5-30B`: verificacion greedy exacta a temperatura 0 y muestreo de rechazo mediante Coupled Gumbel-Max a temperatura mayor que 0. En tiempo de carga, el motor Annul lee solo los 4,58 MiB de normas 1D y parametros base de convolucion del directorio assistant y omite el slab de pesos MXFP4 de 1,52 GiB. El rendimiento reportado depende de combinar el borrador con KV cache cuantizada a 4 bits (`--dflash-kv-quant tq4`) y arbol de verificacion en GPU de 32 nodos (`--verify-bucket 32 --coupled-gumbel`).

## Capacidades

- Generacion de texto en ingles con decodificacion especulativa: el artefacto acelera la generacion del modelo objetivo Muse-Glimmer-1.5-30B, no genera texto por si mismo.
- Verificacion exacta con el modelo objetivo a temperatura 0 y verificacion probabilistica con Coupled Gumbel-Max a temperatura mayor que 0.
- Soporte de concurrencia: hasta 48 slots simultaneos con KV cuantizada a 4 bits y ventana deslizante configurable.
- Soporte de JSON y tool calling heredado del modelo objetivo; el autor reporta un pico de 195,64 tok/s en salida JSON de herramientas con la variante 3,12 bpw.
- Compatibilidad con tareas de codigo y planificacion JSON, segun las pruebas HTTP del autor (Rust sin locks, razonamiento sobre memoria GPU, plan de despliegue JSON, refactorizacion Python asincrona).
- No dispone de capabilities propias de vision, audio ni multilingues; las hereda de las limitaciones del modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion para Muse-Glimmer-1.5-30B: el borrador reduce el coste del modelo objetivo usando verificacion exacta a temperatura 0 y Coupled Gumbel-Max a temperatura mayor que 0, con ganancias medidas de hasta un 19,6 % en single-stream y un 12,6 % con 4 usuarios.
- Servidores con 48 slots concurrentes en una GPU de 12 GB: la variante 2,63 bpw ocupa 1,00 GiB para el borrador y permite combinarla con `Muse-Glimmer-1.5-30B-FITQ2-2.74bpw.gguf` (8,90 GiB) en unos 9,72 GiB totales.
- Generacion de salidas JSON y tool calling de baja latencia: el pico de 195,64 tok/s en salida JSON de herramientas permite usar el modelo en pipelines de agentes con respuestas estructuradas.
- Edicion de codigo asistida: la prueba de edicion de codigo con la variante 2,63 bpw alcanza 110,60 tok/s, adecuado para completado de codigo interactivo con verificacion del modelo objetivo.
- Despliegues de agentes multi-paso que requieren ventana larga: con `--dflash-swa-window 2048` el borrador mantiene calidad hasta ~32.000 tokens, util para cadenas de razonamiento con tool calls repetidos.
- Recuperacion de VRAM para KV cache en servidores con poca memoria: al liberar entre 2,71 y 2,86 GiB del borrador, el modelo principal puede mantener contextos mas largos o mas usuarios concurrentes sin ampliar la GPU.
- Experimentacion con cuantizacion extrema: la escala FITQ2 de 2,5 a 3,5 bits permite evaluar el impacto de la precision por componente en la tasa de aceptacion de la decodificacion especulativa.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos todos en AMD Radeon AI PRO R9700 32 GB, con el objetivo `Muse-Glimmer-1.5-30B-FITQ2-3.03bpw.gguf`, KV TurboQuant a 4 bits y verificacion en arbol de 32 nodos:

| Configuracion de borrador | Single-stream (t=0.0) | 4 usuarios (t=0.0) | Media HTTP 4 prompts | Pico JSON de herramientas | Huella 48 slots |
|---|---:|---:|---:|---:|---:|
| MXFP4 DFlash-2 oficial + KV FP16 (ventana 2048) | 61,95 tok/s (2,69/step) | 241,61 tok/s | 93,11 tok/s | 185,91 tok/s | 3,86 GiB |
| FITQ2 3,12 bpw + KV 4 bits (ventana 512) | 74,12 tok/s (+19,6 %, 3,03/step) | 272,16 tok/s (+12,6 %) | 97,54 tok/s (+4,8 %) | 195,64 tok/s | 1,15 GiB (-2,71 GiB) |
| FITQ2 2,63 bpw + KV 4 bits (ventana 512) | 68,24 tok/s (+10,2 %, 2,82/step) | 260,99 tok/s (+8,0 %) | 102,11 tok/s (+9,7 %) | no disponible | 1,00 GiB (-2,86 GiB) |

No se han publicado resultados de benchmarks genericos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: 991 MiB (variante 3,12 bpw) y 836 MiB (variante 2,63 bpw); con KV cuantizada a 4 bits y 48 slots, 1,15 GiB y 1,00 GiB respectivamente con ventana 512, o 1,57 GiB y 1,42 GiB con ventana 2048 (valores calculados por el autor a partir de los tamanos de buffer de Annul, no medidos).
- El borrador se combina con el modelo objetivo Muse-Glimmer con 30B de parametros; el autor indica que la pareja `FITQ2-2.63bpw` + `Muse-Glimmer-1.5-30B-FITQ2-2.74bpw.gguf` cabe en una GPU de 12 GB (unos 9,72 GiB de pesos combinados).
- GPU medida por el autor: AMD Radeon AI PRO R9700 32 GB.
- Compatibilidad con GPU de consumo general: no disponible; no se publican mediciones en RTX 4090 ni similares.
- Motor de ejecucion: exclusivamente Annul (`annul_muse_serve`, commit c3d4946 o posterior). llama.cpp no carga estos overlays FTQ2.
- Throughput medido: 74,12 tok/s single-stream y 272,16 tok/s con 4 usuarios con la variante 3,12 bpw; 68,24 y 260,99 tok/s con la 2,63 bpw.
- En tiempo de carga, Annul lee solo 4,58 MiB de parametros auxiliares del directorio assistant y omite el slab MXFP4 de 1,52 GiB.

## Comparativa con modelos similares

| Aspecto | DFlash-2 FITQ2 3,12 bpw (este repo) | DFlash-2 FITQ2 2,63 bpw (este repo) | DFlash-2 MXFP4 oficial |
|---|---|---|---|
| Huella 48 slots (ventana 512) | 1,15 GiB | 1,00 GiB | 3,86 GiB |
| Single-stream (t=0.0) | 74,12 tok/s | 68,24 tok/s | 61,95 tok/s |
| Tasa de aceptacion | 3,03 tok/step | 2,82 tok/step | 2,69/step |
| 4 usuarios concurrentes | 272,16 tok/s | 260,99 tok/s | 241,61 tok/s |
| Media HTTP 4 prompts | 97,54 tok/s | 102,11 tok/s | 93,11 tok/s |
| Compatibilidad de runtime | Solo Annul | Solo Annul | Probablemente Annul (oficial del autor) |
| Licencia | Apache-2.0 + politica de uso de Meta | Apache-2.0 + politica de uso de Meta | no disponible |

No se han identificado modelos borradores equivalentes con datos publicados en la informacion disponible como para ampliar esta comparativa.

## Limitaciones y advertencias

- El artefacto no es un modelo generativo independiente: solo funciona como borrador para `meta-models/Muse-Glimmer-1.5-30B` y no puede usarse con otros modelos.
- No es compatible con llama.cpp ni con GGUF estandar; requiere el motor Annul en la version indicada. Cualquier otra pila de inferencia falla al cargarlo.
- La ventana de 512 tokens con 48 slots solo se recomienda hasta aproximadamente 32.000 tokens de contexto; en el caso "Loomed" del propio autor degrada a partir de ahi y recomienda `--dflash-swa-window 2048`.
- Las cifras de memoria con ventana 2048 (1,57 GiB y 1,42 GiB) son calculos del autor, no mediciones.
- Todos los benchmarks provienen de una unica configuracion de hardware (AMD Radeon AI PRO R9700 32 GB) y una ventana de medicion concreta; no hay datos en otras GPU ni con otros modelos objetivo distintos de `Muse-Glimmer-1.5-30B-FITQ2-3.03bpw.gguf`.
- Solo soporta ingles segun los metadatos; la calidad multilingue no esta documentada.
- Licencia Apache-2.0 con `USAGE_POLICY.md` adicional de Meta; en produccion conviene revisar las restricciones de uso de la politica upstream antes de desplegar.
- La decodificacion especulativa probabilistica (Coupled Gumbel-Max) a temperatura mayor que 0 no es identica distribucionalmente a la inferencia sin borrador salvo en el modo de verificacion exacta del autor; el propio autor describe la verificacion como exacta para greedy y mediante muestreo de rechazo para temperatura mayor que 0.
- No hay datos de sesgos ni de tasas de alucinacion reportados por el autor; estos dependen del modelo objetivo.
- La cuantizacion FITQ2 a 2,5 bits en MLP reduce la tasa de aceptacion (2,82 frente a 3,03 tok/step) y puede afectar a la calidad de las propuestas en entradas con carga alta de MLP.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-Speculative-GGUF
- Modelo base objetivo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Cuantizacion FITQ2 del modelo objetivo: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-FITQ2-GGUF
- Modelo Loomed con sidecar: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF
- Motor Annul: https://github.com/Kith-Precision-Services/annul
- Herramienta kith-incubator: https://github.com/Kith-Precision-Services/kith-incubator
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
