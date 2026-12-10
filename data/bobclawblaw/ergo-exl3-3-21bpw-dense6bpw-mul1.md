# BobClawblaw/Ergo-EXL3-3.21bpw-dense6bpw-mul1

## Resumen

Ergo-EXL3-3.21bpw-dense6bpw-mul1 es una cuantización de precisión mixta del modelo base Amazon-FMR/Ergo-bf16, un transformer disperso de tipo mixture-of-experts (MoE) con 1,1 billones de parámetros totales y 55 mil millones activos por token. La cuantización la publica el usuario BobClawblaw y emplea el formato EXL3 con codebook `mul1`, calibrado mediante información de Hessiana, con una asignación por capas que reserva 6,0 bits por peso (bpw) para las proyecciones densas y una media de 3,2143 bpw para los expertos enrutados. El objetivo declarado es reducir el peso en disco de los 2,06 TiB del checkpoint BF16 original a 431,54 GiB, de forma que el modelo completo quepa en un único Mac Studio con 512 GB de memoria unificada (Apple M5 Ultra).

La relevancia de esta ficha no reside en el modelo base, sino en la ingeniería de compresión: el autor reporta una divergencia KL global de 0,01447 frente al modelo de referencia BF16, un 1,87x inferior a la cuantización MXFP4 oficial de Amazon (0,0270), con una perplejidad de 5,5755 frente a 5,5436 del gold (+0,575%). Todo ello manteniendo el contexto nativo de 1M tokens y con receta de despliegue específica para Metal 4 y el motor TensorFold.

Se trata de un artefacto muy especializado: no es un modelo entrenado desde cero ni un ajuste fino, sino un checkpoint cuantizado pensado para servir en hardware Apple Silicon de gama altísima. Su licencia deriva del modelo base (amazon-ergo-open-weight-license) y el repositorio tiene, en el momento de redactar, cero descargas y cero likes, lo que refleja su carácter experimental y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (256 expertos enrutados + 1 experto compartido, 64 capas) |
| Parametros totales | 229.392.465.664 (~229,4 mil millones según safetensors; la model card declara 1,1T totales / 55B activos) |
| Parametros activos | 55 mil millones (según model card) |
| Longitud de contexto | 1.048.576 tokens (1M); receta verificada a 131.072 tokens |
| Tipos de cuantizacion | EXL3 `mul1`: 3,2143 bpw medios en expertos enrutados, 6,0 bpw en densas; embeddings en FP32, output en BF16 (Q8/64 en carga), routers y normas en FP32 |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (license: other) |
| Formato de pesos | safetensors (65 shards, 431,54 GiB) |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo-bf16 es un transformer MoE de 64 capas con 256 expertos enrutados más un experto compartido, 1,1 billones de parámetros totales y 55 mil millones activos, con atención global en determinadas capas y contexto nativo de 1M tokens. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; la model card de esta cuantización no los detalla.

La innovación técnica de este checkpoint es la cuantización EXL3 calibrada con Hessiana y con asignación de bits por capa. Las 64 proyecciones de atención (`wqkv`, `wo`), el MLP denso de la capa 0 y los 63 expertos compartidos se cuantizan a 6,0 bpw. Los expertos enrutados reciben una media de 3,2143 bpw con tres niveles: 3,5/4,0 bpw en 14 capas medias sensibles (L11, L15-L24, L27-L28, L31), 3,0/3,5 bpw en 12 capas tempranas y de atención global, y 3,0 bpw en las 37 capas restantes. Los routers, las normas, las escalas residuales esféricas y los embeddings se mantienen en FP32 sin tocar. El autor reporta que el resultado pesa 431,54 GiB y cabe en 445,2 de los 450,6 GiB cableados de un M5 Ultra con 0 pageouts, usando decodificación especulativa con el drafter Ergo-dspark.

## Capacidades

- Generación de texto y razonamiento lógico: la receta verificada supera 10/10 pruebas de lógica tanto con modo Thinking Off como Thinking On.
- Modo de razonamiento extendido (Thinking On): genera cadenas de razonamiento largas (hasta 50.176 tokens de salida en la verificación) sin fugas de etiquetas think.
- Salida estructurada: 18/18 casos obedecen el esquema solicitado y 12/12 coinciden entre generación con drafter y generación plana; un regex inválido devuelve error 400.
- Tool calling / function calling: 5/5 llamadas correctas en la verificación del autor.
- Decodificación especulativa: paridad exacta 4/4 con el drafter Ergo-dspark, con 1,38x de aceleración (28,6 frente a 20,8 tok/s).
- Contexto largo: ventana nativa de 1M tokens, con reanudación de caché de prompt que reduce el TTFT de 12,897 s en frío a 0,387 s con 4,6K tokens cacheados.
- Capacidades multilingües: no disponible (los idiomas no se documentan en la información proporcionada).

## Casos de uso

- Asistente de razonamiento de contexto largo en estación de trabajo local: con 1M tokens de ventana y reanudación de caché de prompt en 0,387 s, permite analizar corpus documentales extensos (contratos, informes, repositorios completos) sin salir del equipo, manteniendo la privacidad de los datos.
- Automatización de agentes con tool calling: el modelo acierta 5/5 llamadas en la verificación y soporta salida estructurada validada, por lo que puede orquestar pipelines multi-paso que invocan APIs, consultas a bases de datos o ejecución de comandos con validación de esquema.
- Generación de código asistida en local: al conservar el contexto de 1M tokens y el modo Thinking On, es adecuado para tareas de refactorización sobre repositorios grandes y para revisión de parches con razonamiento explícito, sin depender de servicios en la nube.
- Evaluación y auditoría de modelos en investigación: al ser una cuantización con métricas de divergencia KL, acuerdo top-1/top-5 y perplejidad publicadas frente al gold BF16, sirve como referencia para estudiar el impacto de la compresión de precisión mixta en modelos MoE de gran escala.
- Prototipado de inferencia en Apple Silicon: la receta para un único M5 Ultra con Metal 4 y TensorFold permite validar cargas de trabajo de 1M de contexto en hardware de sobremesa, útil para equipos que quieren reproducir resultados sin clústeres de GPU.
- Servicio de razonamiento batch con throughput moderado: a 26,6-29,7 tok/s (pico 36,2) y prefill de 636-798 tok/s, encaja en tareas de generación de informes, resúmenes o clasificación compleja donde la latencia no es crítica pero sí la calidad y la confidencialidad.

## Benchmarks y rendimiento

Datos publicados por el autor en `eval_report.json`, evaluados en FP64 sobre 65.472 tokens estrictamente disjuntos y el vocabulario completo de 262.144 tokens:

| Metrica | MXFP4 oficial (Amazon-FMR/Ergo) | Este modelo (EXL3 3,21 bpw) | EXL3 4,0 bpw (2x Mac) |
|---|---:|---:|---:|
| Huella en disco | 583,1 GiB | 431,54 GiB | 553 GiB |
| Cabe en 1x Mac de 512 GB | No | Sí (445,2/450,6 GiB, 0 pageouts) | No |
| KL global (forward) | 0,0270 | 0,01447 | 0,00811 |
| Acuerdo top-1 | 95,87% | 95,38% | 96,45% |
| Acuerdo top-5 | no disponible | 99,950% | 99,979% |
| Perplejidad (gold 5,5436) | no disponible | 5,5755 (+0,575%) | 5,5549 (+0,206%) |

Rendimiento medido en 1x M5 Ultra de 512 GB con TensorFold, KV INT8 y caché de prompt de 4 GiB:

| Prueba | Resultado |
|---|---|
| Lógica Thinking Off (max_tokens=4096) | 10/10 a 26,6 tok/s |
| Lógica Thinking On (max_tokens=50176) | 10/10 a 29,7 tok/s (pico 36,2) |
| Salida estructurada | 18/18 válidas, 12/12 drafted == plain |
| Tool calling | 5/5 |
| Paridad especulativa (Ergo-dspark) | 4/4 exactas, 1,38x (28,6 vs 20,8 tok/s) |
| Prefill en frío | 636,3 tok/s (2,6K), 798,0 (11,0K), 765,9 (43,2K), 676,7 (87,7K) |
| Reanudación de caché (4,6K tok) | 0,387 s TTFT frente a 12,897 s en frío |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint completo ocupa 431,54 GiB en disco y requiere 445,2 GiB cableados en la configuración verificada (con drafter, KV INT8 a 131K y 4 GiB de caché de prompt).
- GPU recomendadas: Apple M5 Ultra con 512 GB de memoria unificada y Metal 4 es el único hardware para el que se documenta receta. No hay datos para A100, H100 ni RTX 4090; el tamaño del checkpoint lo hace inviable en GPUs de 80 GB sin descarga parcial o cuantizaciones adicionales no publicadas.
- Cabe en GPU de consumo: no. El modelo completo no cabe en ninguna GPU consumer; la variante de 4,0 bpw (553 GiB) tampoco cabe en un solo Mac de 512 GB y requiere 2x M5 Ultra.
- Opciones de despliegue: motor TensorFold (rama `ergo-metal-showcase`), con variables `TF_ERGO_KV_QUANT=i8` y `TF_ERGO_DENSE_QUANT=q8_64`, drafter `Amazon-FMR/Ergo-dspark` y wrapper de lanzamiento del repositorio `ergo-exl3-m5-ultra`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 26,6-29,7 tok/s de generación (pico 36,2), 636-798 tok/s de prefill y 0,387 s de TTFT con caché caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Huella | KL vs gold | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ergo-EXL3-3.21bpw-dense6bpw-mul1 (este) | ~229,4B (safetensors) / 1,1T declarados | 1M | 431,54 GiB | 0,01447 | amazon-ergo-open-weight-license | Hugging Face, 0 descargas |
| Amazon-FMR/Ergo (MXFP4 oficial) | 1,1T totales / 55B activos | 1M | 583,1 GiB | 0,0270 | amazon-ergo-open-weight-license | Hugging Face |
| Amazon-FMR/Ergo-bf16 (gold) | 1,1T totales / 55B activos | 1M | 2,06 TiB | 0 (referencia) | amazon-ergo-open-weight-license | Hugging Face |
| BobClawblaw/Ergo-EXL3-4.0bpw-mcg | 1,1T totales / 55B activos | 1M | 553 GiB | 0,00811 | amazon-ergo-open-weight-license | Hugging Face, requiere 2x M5 Ultra |

No se dispone de comparación con modelos de otros fabricantes de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: perplejidad +0,575% y acuerdo top-1 del 95,38% frente al 95,87% del MXFP4 oficial, con divergencia KL no nula (0,01447).
- El repositorio registra 0 descargas y 0 likes; no hay validación independiente de las métricas del autor.
- El despliegue está atado a un stack muy concreto (TensorFold, Metal 4, Apple M5 Ultra de 512 GB) y no se documenta soporte para ecosistemas estándar como vLLM o llama.cpp.
- El tamaño del checkpoint (431,54 GiB) impide su uso en GPUs convencionales; cualquier despliegue fuera de Apple Silicon exigiría cuantizaciones adicionales no publicadas.
- La licencia amazon-ergo-open-weight-license es de tipo "other" y no se detallan en la información disponible las restricciones exactas para uso comercial; es imprescindible revisar el archivo LICENSE.md antes de producción.
- No se documentan los idiomas soportados ni sesgos conocidos del modelo base.
- Riesgo de alucinación inherente al modelo base; las pruebas de lógica y tool calling del autor no garantizan corrección factual en dominios abiertos.
- El contexto verificado en la receta es de 131.072 tokens, no de 1M; el uso a la ventana completa requiere configuración adicional no validada en las pruebas publicadas.
- El rendimiento de 26,6-36,2 tok/s limita su uso en aplicaciones interactivas de baja latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Ergo-EXL3-3.21bpw-dense6bpw-mul1
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Drafter especulativo: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Cuantización hermana 4,0 bpw: https://huggingface.co/BobClawblaw/Ergo-EXL3-4.0bpw-mcg
- Receta para 1x M5 Ultra: https://github.com/BobClawblaw/ergo-exl3-m5-ultra
- Receta para 2x M5 Ultra: https://github.com/BobClawblaw/ergo-exl3-2x-m5-ultra
- Motor TensorFold (rama ergo-metal-showcase): https://github.com/BobClawblaw/TensorFold/tree/ergo-metal-showcase
- Informe de evaluación: eval_report.json (incluido en el repositorio del modelo)
