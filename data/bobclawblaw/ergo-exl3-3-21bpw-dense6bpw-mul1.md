# BobClawblaw/Ergo-EXL3-3.21bpw-dense6bpw-mul1

## Resumen

Ergo-EXL3-3.21bpw-dense6bpw-mul1 es una cuantización mixta de precisión del modelo base Amazon-FMR/Ergo-bf16, un transformer MoE de 1,1 billones de parámetros totales y 55.000 millones activos, con 64 capas, 256 expertos enrutados más un experto compartido y una ventana de contexto de 1 millón de tokens. La cuantización la publica el usuario BobClawblaw y emplea el formato EXL3 con codebook `mul1`, calibrado con Hessian, asignando 6,0 bits por peso (bpw) a las capas densas y una media de 3,2143 bpw a los expertos enrutados del MoE.

El objetivo declarado es reducir el peso en disco de los 2,06 TiB del modelo en bf16 a 431,54 GiB repartidos en 65 shards, de modo que quepa en un único Apple M5 Ultra Mac Studio de 512 GB con Metal 4, usando el motor TensorFold y el drafter especulativo Ergo-dspark. Según la model card, la cuantización logra una divergencia KL de 0,01447 frente al modelo oro, 1,87 veces menor que la cuantización oficial MXFP4 de Amazon (0,0270), y una perplejidad de 5,5755 frente a 5,5436 del modelo sin cuantizar (+0,575 %). Es relevante porque demuestra que un MoE de más de un billón de parámetros puede servirse en hardware de consumo profesional con pérdida de calidad muy contenida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (64 capas, 256 expertos enrutados + 1 experto compartido) |
| Parametros totales | 229.392.465.664 (~229,4 mil millones según metadatos del Hub; la model card declara 1,1T totales / 55B activos) |
| Parametros activos | 55.000 millones (según model card) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3 `mul1` mixta: 6,0 bpw en densas, 3,2143 bpw de media en expertos enrutados (3,0 / 3,5 / 4,0 bpw por capa); embeddings en FP32, output en BF16 (cuantizable a Q8/64 en carga), routers y normas en FP32 |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors (EXL3), 65 shards, 431,54 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos con 64 capas, 256 expertos enrutados por capa más un experto compartido, y una ventana de contexto de 1 millón de tokens. La cuantización respeta una frontera de precisión explícita: todas las proyecciones de atención (`wqkv`, `wo`), el MLP denso de la capa 0 y los 63 expertos compartidos se mantienen a 6,0 bpw en EXL3 `mul1`; los expertos enrutados de las 63 capas MoE se reparten en 3,5/4,0 bpw para 14 capas sensibles (L11, L15-L24, L27-L28, L31), 3,0/3,5 bpw para 12 capas tempranas y de atención global, y 3,0 bpw para las 37 restantes. Los embeddings (`tok_embeddings.weight`) y las normas permanecen en FP32, los routers MoE (`gate_kernel`, `router_bias`) y las escalas de normalización por experto no se tocan, y la cabeza de salida (`output.weight`) queda en BF16, con opción de cuantizarse a Q8/64 en carga.

La calibración se realizó con Hessian sobre 65.472 tokens estrictamente disjuntos del conjunto de evaluación, medidos en FP64 sobre el vocabulario completo de 262.144 tokens. No se dispone de información sobre el dataset de entrenamiento original del modelo base, el número de tokens vistos, ni si hubo RLHF o DPO. La innovación técnica de esta ficha es la asignación de bits por capa guiada por sensibilidad y el soporte de decodificación especulativa mediante el drafter Ergo-dspark (6,48 GB en BF16, 2,94 GiB en Q4/64 al cargar), que aporta un 1,38x de velocidad según la model card.

## Capacidades

- Generación de texto y razonamiento lógico: la model card reporta 10/10 en pruebas de lógica con modo Thinking Off y 10/10 con Thinking On.
- Modo de razonamiento extendido (etiquetas think) con hasta 50.176 tokens de salida en las pruebas de Thinking On.
- Salida estructurada: 18/18 de obediencia y 12/12 de paridad entre decodificación especulativa y plana; rechazo con código 400 ante regex inválidas.
- Tool calling / function calling: 5/5 correctas en las pruebas del autor.
- Decodificación especulativa con Ergo-dspark: 4/4 de paridad exacta y 1,38x de aceleración (28,6 frente a 20,8 tok/s).
- Contexto largo de hasta 1M tokens con caché de prompt de 4 GiB y reanudación de caché caliente (0,387 s de TTFT con 4.608 de 4.647 tokens cacheados).
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Razonamiento lógico y resolución de problemas en local: el modelo mantiene 10/10 en pruebas de lógica tanto en modo Thinking Off como Thinking On, por lo que es adecuado para asistencia técnica o análisis que requiera cadenas de razonamiento largas sin depender de la nube.
- Atención al cliente con contexto largo: la ventana de 1M tokens y la caché de prompt de 4 GiB permiten mantener conversaciones multi-turno con historiales extensos y reanudar sesiones con 0,387 s de TTFT, lo que reduce la latencia percibida en chats de soporte.
- Generación de código con tool calling: las pruebas de tool calling (5/5) y de salida estructurada (18/18) lo hacen apto para integrarse en pipelines que requieran llamadas a funciones y respuestas en JSON validado.
- Procesamiento de documentos extensos: con 1M de contexto y un prefill de 676,7 tok/s a 87,7K tokens, puede analizar contratos, informes o bases de código completas en una sola pasada.
- Inferencia soberana en un único equipo: al caber en un M5 Ultra de 512 GB con 445,2 GiB cableados y cero pageouts, permite desplegar un modelo de más de un billón de parámetros sin clúster ni GPU de datacenter.
- Prototipado de agentes multi-paso: el modo Thinking On con hasta 50.176 tokens de salida y el soporte de tool calling permiten construir agentes que planifiquen, llamen a herramientas y verifiquen resultados en local.
- Evaluación comparativa de cuantizaciones: la model card publica métricas de KL, perplejidad y acuerdo top-1/top-5 frente al modelo oro y frente a MXFP4, útil para investigar el impacto de la cuantización en MoE de gran escala.

## Benchmarks y rendimiento

| Metrica | Amazon MXFP4 (oficial) | Ergo-EXL3-3.21bpw (este modelo) | Ergo-EXL3-4.0bpw-mcg (2x Mac) |
|---|---:|---:|---:|
| Huella en disco | 583,1 GiB | 431,54 GiB (65 shards) | 553 GiB |
| Cabe en 1x 512 GB Mac | No | Si (445,2 / 450,6 GiB cableados, 0 pageouts) | No |
| KL forward global | 0,0270 | 0,01447 (1,87x menor que MXFP4) | 0,00811 |
| Acuerdo top-1 | 95,87 % | 95,38 % | 96,45 % |
| Acuerdo top-5 | no disponible | 99,950 % | 99,979 % |
| Perplejidad (oro 5,5436) | no disponible | 5,5755 (+0,575 %) | 5,5549 (+0,206 %) |

Rendimiento medido en 1x 512 GB M5 Ultra con TensorFold, KV INT8, dense Q8/64 y Ergo-dspark:

| Prueba | Resultado |
|---|---|
| Lógica Thinking Off (max_tokens=4096) | 10/10 @ 26,6 tok/s |
| Lógica Thinking On (max_tokens=50176) | 10/10 @ 29,7 tok/s (pico 36,2 tok/s) |
| Salida estructurada | 18/18 obediencia, 12/12 paridad drafted == plain |
| Tool calling | 5/5 |
| Paridad especulativa | 4/4 exacta, 28,6 vs 20,8 tok/s (1,38x) |
| Prefill en frío (cached=0) | 2,6K: 636,3; 11,0K: 798,0; 43,2K: 765,9; 87,7K: 676,7 tok/s |
| Reanudación de caché caliente (4,6K tok) | 0,387 s TTFT frente a 12,897 s en frío |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada: 431,54 GiB de pesos en disco; 445,2 GiB cableados en ejecución con KV INT8 a 131K de contexto, caché de prompt de 4 GiB y drafter Ergo-dspark Q4/64.
- GPU recomendada: Apple M5 Ultra con 512 GB de memoria unificada y Metal 4 (único hardware validado en la model card).
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090, 5090, etc.) por el tamaño de 431,54 GiB; requiere un Mac Studio de 512 GB o un sistema con al menos ~450 GiB de memoria.
- Opciones de despliegue: motor TensorFold (rama `ergo-metal-showcase`) con `tensorfold-native`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: 26,6-29,7 tok/s en generación (pico 36,2 tok/s), prefill de 636-798 tok/s según longitud y 0,387 s de TTFT con caché caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL / perplejidad) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-EXL3-3.21bpw-dense6bpw-mul1 | 1,1T totales / 55B activos | 1M | KL 0,01447; perplejidad 5,5755 | amazon-ergo-open-weight-license | Hugging Face, 431,54 GiB |
| Amazon-FMR/Ergo (MXFP4 oficial) | 1,1T totales / 55B activos | 1M | KL 0,0270 | amazon-ergo-open-weight-license | Hugging Face, 583,1 GiB |
| Ergo-EXL3-4.0bpw-mcg | 1,1T totales / 55B activos | 1M | KL 0,00811; perplejidad 5,5549 | amazon-ergo-open-weight-license | Hugging Face, 553 GiB (requiere 2x M5 Ultra) |
| Amazon-FMR/Ergo-bf16 (base) | 1,1T totales / 55B activos | 1M | Referencia (perplejidad 5,5436) | amazon-ergo-open-weight-license | Hugging Face, 2,06 TiB |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni el comportamiento multilingüe; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinación inherente a modelos de lenguaje; las pruebas del autor (10/10 en lógica, 5/5 en tool calling) son internas y de muestra pequeña, no benchmarks públicos.
- La licencia `amazon-ergo-open-weight-license` es de tipo "other"; deben revisarse sus términos antes de cualquier uso comercial.
- Solo está validado en Apple Silicon con Metal 4 y el motor TensorFold; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Requiere hardware de ~450 GiB de memoria unificada; no es desplegable en GPUs de consumo ni en servidores convencionales sin memoria suficiente.
- El repo ocupa 463,4 GB y la descarga de 65 shards es costosa en tiempo y almacenamiento.
- La model card declara 1,1T parámetros totales mientras los metadatos del Hub indican 229,4 mil millones; esta discrepancia debe verificarse antes de planificar el despliegue.
- El rendimiento reportado (26,6-29,7 tok/s) corresponde a una configuración concreta (KV INT8, dense Q8/64, drafter especulativo, caché de 4 GiB); otras configuraciones pueden degradar velocidad o precisión.
- La cuantización introduce una pérdida medible: +0,575 % de perplejidad y 95,38 % de acuerdo top-1 frente al modelo oro.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Ergo-EXL3-3.21bpw-dense6bpw-mul1
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Drafter especulativo: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Receta para 1x M5 Ultra: https://github.com/BobClawblaw/ergo-exl3-m5-ultra
- Receta para 2x M5 Ultra: https://github.com/BobClawblaw/ergo-exl3-2x-m5-ultra
- Pesos de la variante 4.0 bpw: https://huggingface.co/BobClawblaw/Ergo-EXL3-4.0bpw-mcg
- Motor TensorFold (rama Metal 4): https://github.com/BobClawblaw/TensorFold/tree/ergo-metal-showcase
- Informe de evaluación: https://huggingface.co/BobClawblaw/Ergo-EXL3-3.21bpw-dense6bpw-mul1/blob/main/eval_report.json
