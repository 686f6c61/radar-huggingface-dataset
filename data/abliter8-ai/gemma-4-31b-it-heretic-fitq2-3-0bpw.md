# abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw

## Resumen

Gemma-4-31B-it-Heretic-FITQ2-3.0bpw es un checkpoint cuantizado experimental de 3,0 bits por peso (bpw) derivado de pitcany/gemma-4-31B-it-heretic, una variante "abliterada" (con rechazos suprimidos) de Gemma-4-31B-it de Google. Lo publica abliter8-ai en Hugging Face y usa el formato propietario FITQ2 en el layout de shards de ExLlamaV3, con un decodificador de tensores empaquetados que requiere una extensión CUDA compilada y un parche específico sobre ExLlamaV3 y GPTQModel.

El objetivo es reducir el peso de un modelo de aproximadamente 31.000 millones de parámetros a unos 13,0 GiB de shards (3,5720 bits por parámetro fuente contando tensores auxiliares), para poder ejecutarlo en GPUs de consumo o en configuraciones duales de 16 GB. No es un modelo nuevo: es una conversión de precisión mixta (tabla de embeddings de 8 bits, proyección de salida FITQ2 a 6 bits y capas del transformer a 3,0 bpw) calibrada con 256 filas de 2.048 tokens mediante medición local de sensibilidad.

Su relevancia es práctica: documenta métricas reales de degradación (PPL de 65,75 frente a 60,24 en BF16, KLD media de 0,3694), tamaños medibles y resultados de verificación en vivo en GPUs concretas, algo poco habitual en cuantizaciones agresivas de 3 bits. No obstante, la model card advierte de que la ruta de referencia en Python es extremadamente lenta y que la conversión no está validada para visión, rechazos ni decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, checkpoint derivado de google/gemma-4-31B-it); detalles internos no disponibles |
| Parametros totales | 6.976.634.092 (según metadatos del Hub); el nombre del modelo y la receta apuntan a una base de 31B, dato no confirmado en la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ2 3,0 bpw en capas transformer; embeddings en tabla de filas de 8 bits; proyección de salida FITQ2 a 6 bits; layout de shards ExLlamaV3 |
| Idiomas soportados | no disponibles; la evaluación de deriva usa texto en inglés, chino y francés |
| Licencia | no disponible |
| Formato de pesos | safetensors con tensores FITQ2 empaquetados y layout de shards ExLlamaV3 (13,005 GiB de shards; repo de 14,1 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Gemma 4 en variante instruct (it), según la referencia a google/gemma-4-31B-it fijada en el commit 842da3794eaa0b77d5f08bae87a17459d91ff475 para la configuración del procesador de imagen. El modelo base pitcany/gemma-4-31B-it-heretic es una versión "abliterada", es decir, con el comportamiento de rechazo modificado. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, más allá de la herencia de la familia Gemma 4.

La innovación principal es el esquema FITQ2. La conversión agrupa proyecciones relacionadas, mide sensibilidad local y evalúa dos niveles de ruido con forma hessiana; la calibración usó 256 filas de 2.048 tokens de un corpus mixto incluido. Los pesos empaquetados se decodifican con un decodificador de tensores FITQ que en la ruta de referencia expande los pesos durante la inferencia, por lo que el tamaño de fichero no predice la memoria en ejecución. Para funcionar con rendimiento utilizable se necesita compilar la extensión CUDA de FITQ2 y aplicar el parche patch_exllamav3_fitq2.py a ExLlamaV3 en el commit 4a6d9e2255f475bad2dee41a3e07c7e6783f3733, junto con tpurtell/GPTQModel en el commit 6370734015e59803378b6cbbda566aac8a7694af. También se documenta un arreglo de chunking del lm_head FITQ2 de forma [3840, 262144], que reduce la asignación máxima de más de 15,47 GiB (OOM) a 2,81 GiB asignados y 2,93 GiB reservados.

## Capacidades

- Generación de texto y seguimiento de instrucciones heredados del modelo instruct Gemma 4; la evaluación IFEval+Tool obtiene 6/10 (checkpoint de 12B a 2,5 bpw) y 7/10 (a 3,5 bpw).
- Razonamiento matemático y de conocimiento en la matriz de verificación: MATH-500 con 2/10 a 2,5 bpw y 4/10 a 3,5 bpw; MMLU-Pro con 4/10 y 7/10; LiveCodeBench v6 con 0/10 y 4/10.
- Soporte de tool calling e instrucciones estructuradas, medido en la columna IFEval+Tool.
- Capacidad de visión: la configuración del procesador de imagen se toma de google/gemma-4-31B-it, pero la model card indica explícitamente que las mediciones realizadas no miden precisión de visión.
- Multilingüismo parcial confirmado en la evaluación de deriva (inglés, chino y francés); cobertura de idiomas no documentada.
- Comportamiento de rechazo modificado ("heretic"), orientado a reducir negativas; sin evaluación de rechazo en este checkpoint.
- No se documenta modo de razonamiento con etiquetas think, audio ni decodificación especulativa verificada.

## Casos de uso

- Inferencia local en GPU de consumo: con 13,005 GiB de shards, el modelo encaja en tarjetas de 16 GB como RTX 5060 Ti o RTX 5070 Ti, siempre que se compile la extensión CUDA de FITQ2; en la referencia de 12B a 3,5 bpw se midieron 61,3 tok/s de decodificación en una RTX 5070 Ti (896 GB/s), y a 2,5 bpw 33,8 tok/s en una RTX 5060 Ti (448 GB/s).
- Servidores de bajo presupuesto con memoria ajustada: el recorte a 3,0 bpw permite desplegar un modelo de la familia 31B en una única GPU de 16 GB donde BF16 no cabría (el intento de BF16 de 12B repartido entre dos GPUs de 16 GB consumió 12,92 + 12,83 GiB y falló en apply_rotary_pos_emb).
- Evaluación de cuantizaciones agresivas: el checkpoint publica PPL (65,7550 frente a 60,2356 de referencia) y KLD (0,3694 de media, 0,057699 de mediana) sobre 9.008 tokens en inglés, chino y francés, lo que sirve para medir la deriva antes de adoptar 3 bits.
- Experimentación en asistentes conversacionales sin filtros de rechazo: al derivar de una variante "heretic", es adecuado para investigar el efecto de la abliteración sobre la seguridad, siempre que se acepten los riesgos derivados.
- Prototipado de pipelines con tool calling e instrucciones: los datos de IFEval+Tool permiten fijar expectativas realistas (6-7 sobre 10) antes de integrar el modelo en agentes.
- Investigación sobre formatos de cuantización: el repositorio sirve como referencia reproducible de FITQ2 + ExLlamaV3, con patch, side_smoke.py y script de comprobación (patch_exllamav3_fitq2.py --repo-dir "$EXL3_DIR" --check).
- No recomendado para tareas visuales: aunque se carga la configuración del procesador de imagen, no hay validación de precisión de visión.

## Benchmarks y rendimiento

Los datos publicados son de deriva de texto (held-out, 9.008 tokens teacher-forced en inglés, chino y francés, 27 filas), no de recuperación de benchmarks:

| Metrica | Referencia BF16 | Checkpoint empaquetado |
|---|---|---|
| Perplejidad (PPL) | 60,23556 | 65,75504 |
| KL mediana | — | 0,057699 |
| KL media | — | 0,369354 |

Métricas de la familia FITQ2 evaluada en la misma model card (12B, GPUs de 16 GB):

| Checkpoint / carril | Hardware | 4x10 global | LCB v6 | MATH-500 | MMLU-Pro | IFEval+Tool | Decode prosa (pp512/pp2048) | e2e_ttft (pp512) |
|---|---|---|---|---|---|---|---|---|
| 12B 2.5bpw-BASALT (13,96 GB) | RTX 5060 Ti 16 GB (448 GB/s) | 30,0% (12/40) | 0/10 | 2/10 | 4/10 | 6/10 | 33,8 / err=2 tok/s | 262 ms |
| 12B 3.5bpw-BASALT (13,96 GB) | RTX 5070 Ti 16 GB (896 GB/s) | 55,0% (22/40) | 4/10 | 4/10 | 7/10 | 7/10 | 61,3 / 59,3 tok/s | 150 ms |
| 12B 4.5bpw (ExL3 Ref) | Dual 16 GB PCIe (sin FITQ_SO) | timeout (300 s) | — | — | — | — | 0,077 tok/s sin caché | 38,7 s |
| 31B-Heretic 3.0bpw (ExL3 Ref) | Dual 16 GB PCIe (sin FITQ_SO) | OOM en forward | — | — | — | — | carga 13,00 GiB de shards y falla en forward | — |

No se han publicado resultados de benchmarks del checkpoint de 31B con la extensión CUDA compilada; las cifras anteriores corresponden a la familia FITQ2 y a referencias de 12B.

## Requisitos de hardware

- VRAM de almacenamiento: 13,005 GiB de shards (13.963.513.226 B de payload; 2,9997 bpw de texto y 3,5720 bpw totales con tensores auxiliares).
- VRAM en ejecución: depende del decodificador. Con la extensión CUDA compilada de FITQ2 los pesos se decodifican de forma compacta; con la ruta de referencia en Python, los pesos se expanden durante la inferencia y el tamaño de fichero no sirve como predicción. El chunking del lm_head reduce el pico de más de 15,47 GiB a 2,81 GiB asignados.
- GPU: el carril de 12B a 3,5 bpw rinde 61,3 tok/s en una RTX 5070 Ti 16 GB (896 GB/s) y a 2,5 bpw 33,8 tok/s en una RTX 5060 Ti 16 GB (448 GB/s); las diferencias de velocidad se atribuyen al ancho de banda de memoria. El carril de 31B a 3,0 bpw en doble GPU de 16 GB por PCIe, sin extensión compilada, provocó OOM en forward.
- GPU de consumo: sí cabe en tarjetas de 16 GB (RTX 4060 Ti, 4070 Ti Super, 5060 Ti, 5070 Ti) con la extensión compilada y margen para el contexto; en 24 GB (RTX 4090) con mayor holgura para contexto y trabajo adicional.
- Opciones de despliegue: ExLlamaV3 (con el parche sobre el commit 4a6d9e2255f475bad2dee41a3e07c7e6783f3733) y tpurtell/GPTQModel (commit 6370734015e59803378b6cbbda566aac8a7694af). No se menciona soporte para llama.cpp, Ollama ni TGI; la ruta de referencia en Python es aproximadamente 0,077 tok/s sin caché y 0,44-0,45 tok/s con caché parcial FP16, con timeouts de 300 s.
- Latencia: e2e_ttft de 262 ms (pp512) y 150 ms en los carriles de 12B medidos; el intento de referencia en doble GPU tardó más de 300 s por tarea antes de agotar tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (Gemma-4-31B-it-Heretic-FITQ2-3.0bpw) | 6.976.634.092 según el Hub; 31B por nombre y receta | no disponible | FITQ2 3,0 bpw, 13,005 GiB | PPL 65,7550; KLD media 0,3694; 31B sin benchmarks válidos (OOM en referencia) | no disponible | Hugging Face, 26 descargas, 0 likes |
| Gemma-4-31B-it (Google, BF16) | 31B (raíz de la que deriva la configuración de imagen) | no disponible | BF16 | no disponible en la información | no disponible | Hugging Face (google/gemma-4-31B-it) |
| pitcany/gemma-4-31B-it-heretic (base BF16) | 31B | no disponible | BF16 | PPL de referencia 60,23556 | no disponible | Hugging Face |
| Gemma-4-12B 3.5bpw-BASALT (familia FITQ2) | 12B | no disponible | 3,5 bpw BASALT, 13,96 GB | 55,0% (22/40) en 4x10; 61,3 tok/s en RTX 5070 Ti | no disponible | Misma familia, mismas métricas |

La familia de 31B a 3,0 bpw no tiene, en la información disponible, resultados de precisión en benchmarks comparables: la referencia en doble GPU de 16 GB falló por OOM. Las cifras que sí existen corresponden a los carriles de 12B y a mediciones de deriva de texto.

## Limitaciones y advertencias

- Licencia no disponible: no hay información de licencia en los metadatos del modelo, por lo que no se puede confirmar el uso comercial. La licencia del modelo raíz Gemma 4 y de la variante "heretic" no viene indicada.
- Deriva de cuantización moderada: la PPL sube de 60,24 a 65,76 y la KLD media es de 0,3694, lo que indica degradación apreciable en 3 bits.
- Rendimiento real dependiente de extensión CUDA: sin la extensión FITQ2 compilada, la ruta de referencia en Python cae a ~0,077 tok/s sin caché, con timeouts; el lm_head FITQ2 de forma [3840, 262144] provoca OOM sin chunking.
- Fragilidad del despliegue: requiere los commits exactos de ExLlamaV3 y GPTQModel y un parche; no hay soporte documentado en llama.cpp, Ollama o TGI.
- Comportamiento de rechazo modificado: la base es una variante "heretic" orientada a reducir negativas; no se evaluó el rechazo con la extensión compilada, lo que implica riesgo de contenido inapropiado en producción.
- Visión sin validar: se carga la configuración del procesador de imagen de Gemma-4-31B-it, pero la model card indica explícitamente que las mediciones no miden precisión de visión.
- Contexto no disponible: no se declara longitud de contexto, decisiva para uso real.
- Fechas y datos recientes: el checkpoint se creó el 24 de diciembre de 2026 y se actualizó el 25 de diciembre de 2026, con solo 26 descargas y 0 likes, lo que reduce la evidencia de calidad en producción.
- Otras limitaciones: sesgos conocidos no documentados; riesgo de alucinación no medido de forma específica; cobertura multilingüe solo verificada en inglés, chino y francés; el intento de BF16 repartido en dos GPUs de 16 GB falló por mismatch de dispositivo en RoPE, por lo que no hay comparación directa estable.

## Enlaces

- Modelo: https://huggingface.co/abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw
- Modelo base: https://huggingface.co/pitcany/gemma-4-31B-it-heretic
- Fuente citada (commit de pitcany): https://huggingface.co/pitcany/gemma-4-31B-it-heretic/tree/5d0f13cde1dd11c55e8ca7cacf1365f25742da96
- Modelo de referencia: https://huggingface.co/google/gemma-4-31B-it (configuración de imagen en el commit 842da3794eaa0b77d5f08bae87a17459d91ff475)
- Informe de evaluación de la familia FITQ2: https://artifacts.abliter8.ai/reports/fitq2-gemma4-family.html
- Visión general de FITQ2: https://artifacts.abliter8.ai/reports/fitq2-suite-overview.html
- Dependencia ExLlamaV3 (commit 4a6d9e2255f475bad2dee41a3e07c7e6783f3733): no disponible (URL no incluida en la información proporcionada)
- Dependencia tpurtell/GPTQModel (commit 6370734015e59803378b6cbbda566aac8a7694af): no disponible (URL no incluida en la información proporcionada)
