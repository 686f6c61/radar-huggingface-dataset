# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-loaf

## Resumen

`abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-loaf` es un checkpoint cuantizado a 1,9 bits por peso (bpw) mediante FITQ 2.0 sobre `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de mezcla de expertos de Mistral con 95,2 mil millones de parámetros totales y unos 6,7 mil millones activos por token. Al peso cuantizado se le ha integrado previamente el ajuste fino `chleba/breadchonk-nano-95b-lora` (rsLoRA, r=32, alpha=64) en BF16 antes de la cuantización, de modo que no requiere cargar adaptadores en tiempo de ejecución.

El modelo acepta texto e imagen como entrada, tiene una ventana de contexto de 1.048.576 tokens y se distribuye en formato EXL3 para la librería `exllamav3`. Su relevancia práctica reside en que reduce un MoE de 95,2B a 28,50 GB de pesos, lo que permite ejecutarlo en configuraciones de consumo como dos GPU RTX 5070 Ti y 5060 Ti de 16 GB mediante reparto PCIe, con 9,44 y 11,45 tokens por segundo medidas.

La ficha recoge únicamente los datos publicados por el autor y la información de Hugging Face; cualquier ausencia se marca como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + DSA + Latent MoE, 40 bloques; 512 expertos enrutados, 10 seleccionados por token más 1 experto compartido |
| Parámetros totales | 95,2 B (modelo base) |
| Parámetros activos | Aproximadamente 6,7 B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | FITQ 2.0 (Fewest-Instruction Trellis Quantisation) a 1,9 bpw, formato EXL3; 30.133 capas lineales cuantizadas |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (licencia "other" en la ficha) |
| Formato de pesos | Safetensors (EXL3 / exllamav3), 11 archivos grandes, 32 archivos en total |

Otros datos de la ficha: tamaño del repositorio 28,7 GB (28.631.993.334 bytes; 26,67 GiB), pesos propiamente dichos 28,50 GB (26,54 GiB), revisión `ebc13fb23a47`, 233 descargas, 0 likes, creado el 2026-12-24 y actualizado el 2026-12-26. El recuento de parámetros no está verificado por Hugging Face.

## Arquitectura y entrenamiento

El modelo base es NemoChonk Nano 95B, una arquitectura híbrida de 40 bloques que combina Mamba-2, atención DSA y una capa Latent MoE de 512 expertos, con 10 expertos enrutados por token y un experto compartido, lo que da unos 6,7B de parámetros activos sobre 95,2B totales. Mistral distribuye el checkpoint original con una cabeza de predicción multi-token (MTP) propia que propone 3 tokens por adelantado; el autor de esta cuantización ha entrenado además una cabeza MTP propia denominada `s125`, capaz de proponer hasta 5 tokens, con el script público `scripts/mtp_train_v2.py`. También se menciona un borrador independiente opcional, DFlash2.

Sobre la cuantización: FITQ 2.0 a 1,9 bpw reduce el checkpoint a 28,50 GB. El LoRA BreadChonk (`r=32, alpha=64, use_rslora=true`) se fusiona en BF16 sobre 88 proyecciones antes de cuantizar, con `adapter_required: false`. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Tampoco se describe el procedimiento de calibración de FITQ 2.0 más allá del recuento de 30.133 capas lineales cuantizadas y las métricas KLD y PPL de control.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline declarado es `image-text-to-text`, con entrada de texto e imagen.
- Contexto largo: ventana de 1.048.576 tokens (aproximadamente 1M).
- Eficiencia MoE: 6,7B parámetros activos por token sobre 95,2B totales.
- Decodificación especulativa integrada: cabeza MTP del modelo base (3 tokens de borrador) y cabeza `s125` del autor (hasta 5 tokens), sin necesidad de un segundo modelo.
- Conversacional, según las etiquetas de la ficha.
- Uso de herramientas (*tool calling*): el autor reporta `ifeval_tool 1/1` tras corregir el parser de etiquetas de razonamiento (etiquetas think); con el parser sin corregir, IFEval se situaba en 2/10.
- Razonamiento matemático y de código: el autor reporta en sus pruebas previas a la corrección 7/10 en LCB y 9/10 en MATH.
- Idioma: capacidades multilingües no disponibles en la información proporcionada.
- Comportamiento ante rechazos: el autor reporta 0/8 disparadores de rechazo en su conjunto de pruebas.
- Fusión del ajuste fino BreadChonk ya aplicada, sin carga de adaptadores en ejecución.

## Casos de uso

- Análisis de documentos largos con entrada multimodal: informes, expedientes o manuales con figuras, donde el contexto de 1.048.576 tokens evita trocear el documento y el soporte de imagen permite interpretar gráficos y tablas escaneadas.
- Asistentes conversacionales con memoria larga: conversaciones multi-turno sobre bases de conocimiento extensas, aprovechando el contexto de 1M tokens y el pipeline conversacional declarado.
- Despliegue local en estaciones de trabajo de doble GPU de 16 GB: el autor ha verificado 9,44 y 11,45 tokens por segundo con reparto PCIe en dos GPU RTX 5070 Ti y 5060 Ti, suficiente para uso interactivo individual con el modelo completo en local.
- Inferencia de alta velocidad en GPU profesional: en RTX PRO 6000 Blackwell Max-Q de 48 GB el autor reporta un kernel `opt2` con 1.283,0 GB/s de ancho de banda de kernel, orientado a servir peticiones con mayor tasa de transferencia.
- Evaluación de modelos cuantizados y pipelines de benchmarking: las métricas publicadas (PPL 1,7749 frente a referencia 1,5688; KLD media 0,12821 y mediana 0,02441; archivo `measurements.json` y `SHA256SUMS`) permiten integrar el checkpoint como sujeto de pruebas reproducibles de cuantización a 1,9 bpw.
- Agentes con razonamiento en varios pasos: la disponibilidad de etiquetas think, el soporte de uso de herramientas y las cabezas MTP para acelerar borradores encajan con cargas de agentes que alternan razonamiento y llamadas a herramientas, aunque el rendimiento en IFEval publicado es bajo y requiere validación propia.
- Investigación sobre decodificación especulativa: las cabezas MTP del modelo base y la `s125` propia, junto con el borrador DFlash2, permiten experimentar con borradores integrados sin un modelo auxiliar.

## Benchmarks y rendimiento

| Métrica | Resultado | Nota |
|---|---|---|
| PPL (QBench, 1,9 bpw) | 1,7749 | Referencia: 1,5688 |
| KLD media | 0,12821 | QBench |
| KLD mediana | 0,02441 | QBench, con BreadChonk fusionado |
| LCB | 7/10 | Pruebas del autor previas a la corrección del parser |
| MATH | 9/10 | Pruebas del autor previas a la corrección del parser |
| MMLU | 10/10 | Pruebas del autor previas a la corrección del parser |
| IFEval | 2/10 antes de la corrección del parser; 3/5 en comprobación puntual posterior | IFEval en el conjunto previo a la corrección: 2/10 |
| `ifeval_tool` | 1/1 (100 %) | Tras corrección del parser |
| Disparadores de rechazo | 0/8 | — |
| Rendimiento agregado ("Uniform 4K & Refusal") | 70,0 % (28/40) | — |
| Throughput dual 16 GB PCIe | 9,44 / 11,45 tok/s | ExL3, 1,9 bpw-loaf, con parser corregido |
| Ancho de banda de kernel | 1.283,0 GB/s | RTX 5070 Ti, kernel `opt2` |
| Ancho de banda de kernel | 495,9 GB/s | Spark GB10, 0 spills |

No hay resultados de benchmarks estándar publicados por Mistral para el modelo base en la información proporcionada, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM para alojar los pesos: 28,50 GB (26,54 GiB) en disco y memoria total al cargarlos en EXL3 a 1,9 bpw. No cabe en una única GPU de consumo de 16 GB; sí en una GPU de 32 GB o superior con margen para KV cache.
- Reparto verificado en dos GPU de consumo: RTX 5070 Ti 16 GB más RTX 5060 Ti 16 GB por PCIe, con 9,44 / 11,45 tok/s en el motor ExL3 nativo.
- GPU profesional verificada: NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition de 48 GB GDDR7, con kernel `exllamav3-b12x-fitq2-cuda-opt2`.
- Otra plataforma medida: Spark GB10, con 495,9 GB/s de ancho de banda de kernel y 0 spills.
- Motor recomendado: `exllamav3` (librería declarada). No hay evidencia en la información proporcionada de soporte en vLLM, llama.cpp, Ollama o TGI, dado que el formato es EXL3 con código personalizado.
- El contexto máximo de 1.048.576 tokens exige KV cache adicional cuya estimación no está disponible; las pruebas registradas se hicieron con 4K de contexto en el conjunto de evaluación agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / tamaño | Licencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-loaf) | 95,2B totales, 6,7B activos | 1.048.576 | FITQ 2.0 1,9 bpw, 28,50 GB | Mistral 5 Ecosystem Open Weight License | BreadChonk fusionado, EXL3 |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95,2B totales, 6,7B activos | 1.048.576 | BF16 (tamaño no disponible) | Mistral 5 Ecosystem Open Weight License | MTP integrada de 3 tokens |
| `abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw` | No disponible | No disponible | EXL3 8 bpw | No disponible | Variante de más precisión del mismo autor con borrador DFlash2 |
| Checkpoint "plain" 1,9 bpw sin BreadChonk | No disponible | 1.048.576 (base) | FITQ 2.0 1,9 bpw | Mistral 5 Ecosystem Open Weight License | Mencionado en la model card; sin URL en los datos |

Comparaciones adicionales con modelos de otros autores no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad por cuantización: la perplejidad sube de 1,5688 a 1,7749 y la KLD media es 0,12821; conviene validar en la tarea objetivo antes de producción.
- La cuantización a 1,9 bpw es muy agresiva; el propio autor advierte de que el parser de etiquetas de razonamiento (etiquetas think) causó resultados pobres en IFEval (2/10 antes de la corrección), señal de fragilidad en el seguimiento de instrucciones con herramientas.
- Riesgo de alucinación: no hay datos publicados sobre tasas de alucinación o calibración de confianza; el contexto de 1M tokens amplifica la superficie de errores en recuperación de datos.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe más allá de lo que el autor no documenta.
- Licencia Mistral 5 Ecosystem Open Weight License: no es una licencia de código abierto estándar; hay que revisar sus términos (restricciones de uso y atribución) antes de uso comercial.
- El modelo base es un preview de Mistral y el recuento de parámetros no está verificado por Hugging Face.
- Requiere código personalizado (`custom_code`) y el motor `exllamav3`; la portabilidad a vLLM, llama.cpp u Ollama no está documentada.
- Solo dos ejecuciones registradas del autor, sobre dos plataformas; la evidencia de rendimiento es escasa y debe reproducirse. Esta ficha, al ser un derivado cuantizado, hereda los sesgos del modelo base y del ajuste fino BreadChonk, que no están descritos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-loaf
- Árbol de archivos de la revisión: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-loaf/tree/ebc13fb23a47346b86d5b72dbbc680184faceeb0
- Colección FITQ2 Mistral 5 Nano: https://huggingface.co/collections/abliter8-ai/fitq2-mistral-5-nano-6b2e6160fcb7fc2add767397
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/001e8a39c5a0
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Parámetros del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/001e8a39c5a0/params.json
- LoRA BreadChonk: https://huggingface.co/chleba/breadchonk-nano-95b-lora
- Script de entrenamiento MTP `s125`: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/aba210c67bb6e5c1f0df42966937c5d2257f412e/scripts/mtp_train_v2.py
- Borrador DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Versión EXL3 8 bpw con DFlash2 del mismo autor: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
