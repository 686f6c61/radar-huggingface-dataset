# fajardc/Inkling-2-Mini-Prime-GSQ-RCO-GGUF

## Resumen

Inkling-2-Mini-Prime-GSQ-RCO-GGUF es una cuantización GGUF del modelo nokeepai/Inkling-2-Mini-Prime v1.1, publicada por el usuario fajardc. El modelo base es un mixture-of-experts con arquitectura de capas repetidas (looped transformer) desarrollado por Thinking Machines Lab, con 26.070 millones de parámetros totales y 3.400 millones activos por token, capaz de procesar texto e imágenes con una ventana de contexto de hasta 1.048.576 tokens. La variante Prime es un adaptador LoRA entrenado con aprendizaje por refuerzo sobre tareas inofensivas para reducir el pensamiento excesivo, favorecer la escritura de código y completar tareas de varios pasos.

Esta ficha describe la cuantización GGUF, no el modelo original. El archivo resultante ocupa 11,60 GB con 3,56 bits por peso, aplicando la asignación de tipos por tensor de la release IQ3_S de ISTA-DASLab y refinando los códigos enteros de cada tensor con GSQ (Gumbel-Softmax Quantization) contra las activaciones reales del modelo. El resultado es un archivo que reduce la divergencia KL media frente al modelo original entre un 28 % y un 38 % en comparación con una cuantización estándar de la misma asignación.

Es relevante porque demuestra que una cuantización de precisión mixta puede acercarse a la distribución del modelo original con herramientas de llama.cpp y hardware de consumo, y porque el modelo base combina contexto de un millón de tokens, visión y decodificación especulativa en un tamaño que cabe en una GPU de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop`: transformer MoE con 24 capas, las 12 centrales repetidas tres veces, 128 expertos con 8 activos |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | 3,4 B |
| Longitud de contexto | hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | IQ3_S mixto (3,56 bpw): IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, Q2_0, IQ4_NL, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16 (embedding) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del archivo | 11,60 GB (10,80 GiB) |
| Repositorio | 11,6 GB |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `inkling2_loop`, una variante de transformer con mixture-of-experts en la que las 12 capas centrales de las 24 totales se ejecutan tres veces, de ahí el nombre "looped". Cada capa enruta cada token a 8 de sus 128 expertos. El adaptador Prime se entrenó con aprendizaje por refuerzo sobre tareas inofensivas únicamente, con 20 pasos adicionales en la versión 1.1 orientados a evitar bucles de generación. Según la model card, Prime no elimina la censura: rechaza con una frecuencia similar al modelo original.

La cuantización sigue un procedimiento en varias fases documentado por el autor. Primero se convierte el checkpoint fusionado con `convert_hf_to_gguf.py` en dos variantes: BF16 con las escalas NVFP4 de cada experto plegadas en sus pesos, y `--outtype auto` manteniendo los expertos en NVFP4 como referencia de evaluación. Después se calcula una importance matrix con `llama-imatrix` sobre 740 fragmentos de 512 tokens, se cuantiza con `llama-quantize` aplicando la asignación de tipos por tensor de ISTA-DASLab, y finalmente se calculan las matrices hessianas H = XᵀX / n de cada matriz cuantizada sobre 768 fragmentos (393.216 tokens), con un hessiano separado por experto enrutado. Sobre esas hessianas, GSQ refina los códigos enteros de cada tensor dentro de su tipo asignado. La cabeza de salida se elevó a Q8_0 (174 MB más que en la release de ISTA) y el embedding de tokens se mantiene en BF16.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento con modo de pensamiento (thinking mode) y capacidad de reducir el pensamiento excesivo gracias al adaptador Prime.
- Generación de código: el adaptador Prime está entrenado para escribir código en lugar de solo describirlo.
- Ejecución de tareas de varios pasos hasta su finalización.
- Procesamiento de imágenes (image-text-to-text), siempre que se cargue el proyector de visión `mmproj-Inkling-2-Mini-BF16.gguf` junto al modelo.
- Decodificación especulativa mediante el modelo borrador DSpark (`dspark-Inkling-2-Mini-Q8_0.gguf`), con tasas de aceptación del 55 % en código, 43 % en chat y 68 % en resúmenes.
- Soporte de plantilla de chat propia del checkpoint, compatible con el motor de plantillas de llama.cpp.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Asistencia de código en local: el adaptador Prime prioriza escribir código y completar tareas multi-paso, y la cuantización de 11,6 GB permite ejecutarlo en una sola GPU de consumo con decodificación especulativa para acelerar la generación.
- Análisis de documentos largos: con 1M tokens de contexto se pueden procesar informes, expedientes o bases de código completas en una sola pasada sin fragmentación.
- Procesamiento de imágenes con descripción textual: cargando el proyector de visión se pueden construir pipelines de captioning, extracción de información de capturas o análisis de diagramas.
- Resúmenes de documentación técnica: la tasa de aceptación del 68 % del modelo borrador en tareas de resumen sugiere buen rendimiento en generación extractiva y abstractiva sobre textos largos.
- Prototipado de agentes multi-paso: la combinación de razonamiento con thinking mode y finalización de tareas encaja en flujos de agente que requieren planificación y ejecución.
- Despliegue en estaciones de trabajo con una RTX 3090 o similar: el tamaño del archivo y las pruebas del autor (108-129 tokens/s con decodificación especulativa en una RTX 3090) lo hacen viable para uso individual sin clúster.
- Evaluación comparativa de técnicas de cuantización: el archivo sirve como referencia reproducible de GSQ frente a `llama-quantize` estándar sobre la misma asignación de tipos.

## Benchmarks y rendimiento

Calidad de la cuantización medida como divergencia KL media, tasa de mismo top-1 y ratio de perplejidad frente al modelo original, sobre 64 fragmentos de 512 tokens por dominio:

| Metrica | WikiText-2 test | Codigo C++ | Open-Platypus (held-out) |
|---|---|---|---|
| `llama-quantize`, asignacion ISTA | 0,0581 · 89,96 % · 1,036 | 0,0240 · 96,40 % · 1,013 | 0,0217 · 95,79 % · 1,014 |
| Este archivo (GSQ-RCO) | 0,0383 · 91,89 % · 1,018 | 0,0173 · 97,18 % · 1,010 | 0,0134 · 96,58 % · 1,008 |
| Cambio de KLD media | −34 % | −28 % | −38 % |

Referencia: la release IQ3_S de ISTA del modelo original, medida igual contra el original, da 0,0419, 0,0185 y 0,0130; el mismo procedimiento aplicado al modelo original da 0,0365, 0,0173 y 0,0135.

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,6 GB para los pesos, más overhead de contexto KV; con contexto largo la demanda de VRAM crece de forma significativa.
- GPU recomendadas: RTX 3090 (24 GB), RTX 4090 (24 GB), A100, H100 para contextos de 1M tokens.
- Cabe en GPU de consumo de 24 GB: el autor lo probó en una RTX 3090 junto a una RTX 3070 Ti.
- Despliegue: llama.cpp (formato nativo GGUF); compatible con endpoints según los tags del repositorio.
- Decodificación especulativa: cargar `dspark-Inkling-2-Mini-Q8_0.gguf` junto al modelo; en prueba del autor en una RTX 3090 dio 108-129 tokens/s de decodificación.
- Visión: requiere cargar `mmproj-Inkling-2-Mini-BF16.gguf` de forma adicional.
- Latencia y throughput: 108-129 tokens/s de decodificación con decodificación especulativa en RTX 3090 según la model card; sin datos de throughput en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (Inkling-2-Mini-Prime GSQ-RCO IQ3_S) | 26,07 B totales / 3,4 B activos | 1M | IQ3_S mixto, 3,56 bpw | apache-2.0 | GGUF, 11,6 GB |
| ISTA-DASLab Inkling-2-Mini GSQ-RCO IQ3_S | 26,4 B totales / 3,4 B activos | 1M | IQ3_S mixto | apache-2.0 | GGUF |
| nokeepai/Inkling-2-Mini-Prime (original) | 26,07 B totales / 3,4 B activos | 1M | BF16 / NVFP4 | apache-2.0 | safetensors |

No se dispone de datos de benchmarks de capacidad para comparar el rendimiento funcional con otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Cuantización no oficial: es un trabajo personal de un usuario, no una release de Thinking Machines Lab, nokeep ni ISTA Austria.
- Idiomas: solo inglés según la model card; el rendimiento en castellano no está documentado.
- Visión no incluida en el archivo: requiere el proyector `mmproj-Inkling-2-Mini-BF16.gguf` de ISTA-DASLab.
- El adaptador Prime no elimina la censura: rechaza con una frecuencia similar al modelo original.
- Riesgo de alucinación inherente al modelo base, no evaluado específicamente en esta cuantización.
- La pérdida de calidad de la cuantización es medible (KLD de 0,0383 en WikiText-2 frente al original) y puede afectar a tareas sensibles a la precisión numérica.
- Contexto de 1M tokens viable solo con VRAM suficiente; en GPU de consumo el contexto práctico será mucho menor.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del adaptador Prime por separado.
- El autor advierte que el archivo se generó en hardware doméstico, sin validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fajardc/Inkling-2-Mini-Prime-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Release IQ3_S de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper GSQ (referencia): arxiv:2604.18556
- Paper RCO (referencia): arxiv:2605.00649
