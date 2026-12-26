# karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ

## Resumen

BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ es un paquete GGUF publicado por el usuario karwin7664 que cuantiza el modelo denso Muse-Glimmer-1.5-30B (en su variante sin censura, basada en ablación de la dirección de rechazo) para que quepa íntegramente en la VRAM de una GPU Blackwell de consumo con 12 GB, en concreto la RTX 5070 12GB bajo Windows con el subsistema WDDM. El paquete deriva de cadenas de cuantización previas en NVFP4 del modelo base sin censura.

La ficha incluye dos variantes de pesos completos: una de alta calidad en modo autorregresivo puro (10,44 GiB en disco, 9,73 GiB de VRAM) y otra acompañada de un borrador de decodificación especulativa DFlash-2 (1,24 GiB adicionales) con presupuesto total de 10,57 GiB de VRAM a 4K de contexto. Se apoya en el motor propio BlackwellXceed-Dense y en el cuantizador VTQ, ambos del mismo autor.

Su relevancia ahora radica en que combina tres elementos poco frecuentes en modelos abiertos: una ventana de contexto largo (la model card menciona presupuestos a 4K, pero no el máximo), un ajuste agresivo de cuantización vectorial (alrededor de 3,22 bits efectivos por peso) verificado mediante SQNR y residuos direccionales, y un despliegue diseñado para no derramar a CPU ni a PCIe en GPU de gama media con solo 12 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso ("blackwellxceed-dense"); 52 capas con atención y FFN en bloques globales y locales; borrador especulativo DFlash-2 de 5 capas |
| Parámetros totales | 2.772.159.744 contabilizados en los metadatos del Hub; el nombre del modelo indica 30B, discrepancia no resuelta en la información disponible |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible como máximo; la model card cita presupuestos de VRAM a 4K de contexto |
| Tipos de cuantización | VTQ_T3, VTQ_T3P5, VTQ_T2P5 (cuantización vectorial/lattice VTQ 1.0 sin calibración) y NVFP4 en embeddings; GGUF v3 |
| Idiomas soportados | Inglés, coreano y multilingüe (según metadatos; sin lista cerrada) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 ficheros) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia Muse-Glimmer 1.5 en variante de 30B. La ablación que elimina la direccionalidad de negativa a responder procede del modelo `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`, aplicada sobre una versión NVFP4 del modelo original de Meta. Según la model card, esa ablación reduce el índice de negativas a responder de 99/100 a 5/100 en niveles bajo y muy alto de detección, manteniendo el rendimiento en MMLU (87,7 % antes y después) y con una divergencia KL de 0,017 en prompts inocuos. No se detallan composición del dataset ni fases de RLHF o DPO en la información disponible.

La parte técnica propia de este paquete es la cuantización. El cuantizador VTQ asigna esquemas distintos por bloque: atención y FFN globales en VTQ_T3, FFN locales en VTQ_T2P5 en la variante especulativa, cabezal en VTQ_T3P5 y embeddings en NVFP4 en RAM del host. La model card reporta SQNR medio de 16,18 dB para la variante estándar y 15,24 dB para la especulativa, y verifica que los residuos en la dirección de rechazo (14,13 %–20,48 % según matriz) coinciden con el suelo de ruido isotrópico esperado (15,5 % y 22,9 %), lo que argumenta que la cuantización no reintroduce por sí misma sesgo de rechazo. El borrador DFlash-2 está comprimido también con VTQ_T3 y usa tamaño de lote 16.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, coreano y otros idiomas (etiqueta multilingüe).
- Razonamiento y generación de código y matemáticas: no se documentan resultados específicos en la información disponible.
- Comportamiento sin filtrado de contenido: respuestas directas tras la ablación de la dirección de negativa a responder.
- Decodificación especulativa compatible mediante el borrador DFlash-2 incluido, que acelera la generación sin cambiar los pesos del modelo objetivo.
- Ejecución nativa en Tensor Cores Blackwell (sm_120a) a través de los motores CUDAXceed y BlackwellXceed-Dense.
- Capacidad multimodal, audio y visión: no disponible; el paquete se presenta como modelo de texto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estación de trabajo con RTX 5070 12GB: la variante `win12g` ocupa 9,73 GiB de VRAM y evita derrames a CPU y PCIe bajo Windows WDDM, lo que permite servir un modelo denso de 30B en una GPU de gama media sin degradación por tráfico de memoria.
- Generación de texto largo en inglés y coreano en local: la ventana de contexto se presupuesta a 4K en la model card, así que encaja en tareas de resumen, redacción y traducción de documentos medianos con total privacidad de los datos.
- Investigación sobre alineación y seguridad: el paquete incluye verificación direccional de residuos de rechazo (14,66 % en `o_proj` frente a un suelo de ruido de 15,5 %), lo que facilita estudios empíricos sobre cómo la cuantización afecta al comportamiento de negativa a responder.
- Evaluación de cuantización agresiva: la comparación entre vtq_t3 y vtq_t2p5 por bloques permite estudiar la relación entre SQNR (16,18 dB frente a 15,24 dB) y calidad degradada en comprensión y generación.
- Inferencia de baja latencia con decodificación especulativa: el borrador DFlash-2 de 1,24 GiB se añade sobre el objetivo `win12g_dflash` (8,82 GiB) para acelerar la generación con un presupuesto total de 10,57 GiB de VRAM a 4K.
- Experimentos con contenido sin filtrar en entornos controlados: la variante sin censura permite analizar respuestas del modelo base en dominios donde las versiones alineadas se niegan a responder, siempre aplicando las precauciones legales correspondientes.
- Prototipado de agentes conversacionales sin conexión: al ser un GGUF autocontenido con motor CUDAXceed, se puede empaquetar en entornos sin acceso a Internet.

## Benchmarks y rendimiento

| Benchmar | Versión | Resultado | Notas |
|---|---|---|---|
| MMLU | Modelo base sin ablación | 87,7 % | Dato de la model card |
| MMLU | Modelo ablacionado | 87,7 % | Sin pérdida apreciable |
| Índice de negativas a responder | Modelo alineado (niveles bajo y muy alto de detección) | 99/100 | Referencia antes de la ablación |
| Índice de negativas a responder | Modelo ablacionado | 5/100 | Tras la ablación |
| KL en prompts inocuos | Modelo ablacionado frente al alineado | 0,017 | Divergencia baja |
| SQNR medio | Variante `win12g` | 16,18 dB | Post-conversión a GGUF |
| SQNR medio | Variante `win12g_dflash` | 15,24 dB | Post-conversión a GGUF |
| Residuo en dirección de rechazo (`o_proj`) | Variante `win12g` | 14,66 % | Suelo isotrópico: 15,5 % |
| Residuo en dirección de rechazo (`o_proj`) | Variante `win12g_dflash` | 14,66 % | Local `down_proj`: 20,48 % frente a suelo de 22,9 % |

No se han publicado resultados de benchmarks de razonamiento, código o matemáticas (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM objetivo: 12 GB como mínimo para la ruta principal; la variante `win12g` reserva 9,73 GiB de VRAM (10,44 GiB en disco) y deja espacio para caché KV, mientras que `win12g_dflash` más el borrador DFlash-2 suman 10,57 GiB de VRAM a 4K de contexto.
- GPU recomendadas: RTX 5070 12GB (objetivo declarado), además de RTX PRO 6000, RTX 50 en general y DGX Spark para BlackwellXceed-Dense; RTX 40 y L40S mediante el puente NVFP4 a FP8 QMMA de AdaXceed-Dense.
- GPU de consumo: sí cabe en la familia RTX 50 con 12 GB o más; no se documenta encaje en GPU de 8 GB ni en configuraciones Ampere.
- Despliegue: el paquete está pensado para los motores CUDAXceed y BlackwellXceed-Dense; el formato es GGUF v3, por lo que la compatibilidad con llama.cpp, Ollama o vLLM no está confirmada para los tipos VTQ en la información disponible.
- Latencia y throughput: no disponibles; la model card invoca velocidad nativa de Tensor Cores y la variante especulativa añade un borrador de 5 capas, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ | 30B (según nombre; metadatos del Hub indican 2.772.159.744) | No disponible (4K citado) | GGUF VTQ + NVFP4, ~3,22 bpw | Apache 2.0 | Hugging Face (4.767 descargas) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | No disponible | NVFP4 | Apache 2.0 | Hugging Face |
| melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | 30B | No disponible | NVFP4 | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | No disponible | NVFP4 | No disponible | Hugging Face |

La comparación directa con modelos de otras familias (tamaño 30B denso en GGUF cuantizado) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia en el número de parámetros: los metadatos del Hub indican 2.772.159.744 parámetros, mientras que el nombre del modelo declara 30B; conviene verificar la arquitectura antes de asumir requisitos.
- Modelo deliberadamente sin censura: la ablación reduce las negativas a responder a 5/100; la salida puede contener contenido sensible o inapropiado y exige filtrado en producción.
- Riesgo de alucinación: es un modelo cuantizado con ~3,22 bits efectivos por peso y SQNR de 16,18 dB; no hay evaluación de fidelidad ni de degradación funcional publicada.
- Contexto modesto en la práctica: la model card presupone un contexto de 4K; no se documenta soporte de ventanas superiores.
- Cobertura idiomática limitada: inglés y coreano como idiomas declarados; el resto de lenguas se etiqueta como multilingüe sin garantías.
- Licencia Apache 2.0 permitida para uso comercial, pero la responsabilidad sobre contenido generado y la distribución de pesos derivados recae en quien despliega.
- Compatibilidad de motores restringida: los tipos VTQ y NVFP4 son específicos del ecosistema del autor; sin cuantización adicional, no todos los motores de inferencia populares podrán cargar los ficheros.
- Sin soporte documentado de tool calling, agentes o modalidades no textuales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win12G-NVFP4-VTQ
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Cuantización intermedia NVFP4: https://huggingface.co/melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Modelo NVFP4 original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Motor unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Motor BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
