# abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw

## Resumen

Gemma-4-12B-it-FITQ2-4.5bpw es una cuantización de 4,5 bits por peso (bpw) del modelo multimodal google/gemma-4-12B-it, publicada por el usuario abliter8-ai bajo el formato FITQ 2.0 y la librería de inferencia ExLlamaV3. El checkpoint base tiene 11.960 millones de parámetros y acepta texto, imagen y audio como entrada con una ventana de contexto de 262.144 tokens. Esta versión comprimida ocupa 7,97 GB en pesos safetensors y se distribuye como "parent checkpoint", es decir, como fuente desde la que se generan los packs específicos de cada motor de inferencia.

El interés de esta ficha no está en el modelo de Google, sino en la técnica de cuantización: FITQ 2.0 aplica una asignación tipo trellis sobre 328 matrices con códigos heterogéneos (q4k6, fq3, q2k3p5) para preservar calidad a un presupuesto medio de 4,5 bpw. El autor reporta una perplejidad de 21,0076 frente a 20,8800 en BF16 y un KLD medio de 0,0703, con una retención declarada del 97 % de la calidad del modelo original. La relevancia práctica es que permite ejecutar un modelo multimodal de 12B con contexto largo en una GPU de consumo de 16 GB.

La arquitectura del modelo base es transformer multimodal con codificador visual y de audio; el autor no documenta en esta ficha los detalles internos del transformer. La licencia declarada en los metadatos es Apache 2.0, aunque la model card enlaza a la licencia propia de Gemma 4 en ai.google.dev, por lo que conviene verificar ese punto antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del modelo base google/gemma-4-12B-it (entrada texto, imagen y audio); detalles internos no disponibles en esta ficha |
| Parametros totales | 11.960 millones en el modelo base; 3.984.219.184 parametros de pesos reportados por los metadatos del Hub (metrica no equivalente, no confundir) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens en el modelo base; los tests registrados se ejecutaron con 8.192 tokens de contexto |
| Tipos de cuantizacion | FITQ 2.0 (trellis) a 4,5 bpw; codigos fitq_q4k6, fitq_fq3 y fitq_q2k3p5 sobre 328 matrices |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 en metadatos; la model card enlaza a la licencia Gemma 4 de Google (https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors (compatible con ExLlamaV3 CUDA, builders nativos y runtimes Apple Metal / NAX) |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Tamano del repositorio | 8,1 GB (7,48 GiB, 8.034.171.882 bytes) |
| Tamano de pesos | 7,97 GB (7,43 GiB) |
| Perplejidad | 21,0076 con 4,5 bpw frente a 20,8800 en BF16 |
| KLD medio / mediana / p90 | 0,0703 / 0,0251 / 0,1411 |
| Pico de memoria registrado | 8,42 GB |
| Libreria | exllamav3 |
| Pipeline | image-text-to-text |
| Descargas / likes | 177 / 0 |
| Fecha de creacion / actualizacion | 2026-12-24 / 2026-12-26 |

## Arquitectura y entrenamiento

El modelo base, google/gemma-4-12B-it, es un modelo de Google de 11.960 millones de parámetros con entrada de texto, imagen y audio y una ventana de contexto de 262.144 tokens. El autor no detalla en la ficha el tipo de transformer, el preentrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la documentación oficial de Google, no disponibles aquí.

La innovación técnica relevante de esta ficha es la cuantizacion FITQ 2.0: una asignación trellis de 4,5 bpw sobre 328 matrices que combina tres códigos distintos (149 matrices fitq_q4k6, 100 matrices fitq_fq3 y 34 matrices fitq_q2k3p5), priorizando mayor resolución en las matrices más sensibles. El autor reporta KLD medio de 0,0703 y perplejidad 21,0076 frente a 20,8800 en BF16, lo que sitúa la degradación del punto base bastante cerca del original. Los benchmarks declarados (LCB, MATH, MMLU, IFEval) avalan una retención del 97 % de la calidad en la métrica agregada. El checkpoint se ofrece como "parent checkpoint" del que derivan los packs por motor (ExLlamaV3 CUDA, builders nativos, Metal), con paridad de 4/4 capas verificada (cos=1,0) en modo nativo CUDA.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas, según las métricas reportadas (LCB 6/10, MATH 9/10, MMLU 10/10, IFEval 7/10).
- Entrada multimodal: texto, imagen y audio en el modelo base, con pipeline declarado image-text-to-text.
- Conversación multi-turno (tag conversational).
- Instrucciones seguibles: 7/10 en IFEval en la evaluación del autor sobre el conjunto de 40 tareas.
- Ventana de contexto larga: 262.144 tokens en el modelo base (los tests registrados se ejecutaron con 8.192).
- Ejecución en runtime ExLlamaV3 CUDA y, según el autor, compatibilidad con Apple Metal / NAX (no probado en tests registrados).
- Soporte de tool calling y agentes: no disponible en la información proporcionada (la ficha del modelo base no se incluye; solo se menciona Agents/AGENTS.md como documento de setup del repo).

## Casos de uso

- Atención al cliente con contexto largo: el modelo base soporta 262.144 tokens de ventana, lo que permite mantener historiales extensos o adjuntar documentación de referencia en la conversación.
- Asistentes multimodales de escritorio en GPU de 16 GB: al pedir 8,42 GB de pico de memoria, cabe en una RTX 5070 Ti con espacio para el context cache y buffers del motor, sirviendo para chat con imágenes.
- Generación de código asistida: las métricas declaradas (LCB 6/10, MATH 9/10) indican capacidad razonable para completado y resolución de problemas, integrable en entornos de desarrollo locales.
- Evaluación de cuantizaciones: el repo publica measurements.json con hash de traza y SHA256SUMS, útil para comprobar reproducibilidad de comparativas entre bpw o configuraciones FITQ.
- Prototipos de investigación sobre agentes multimodales: el autor referencia AGENTS.md en la ficha y el pipeline image-text-to-text, aunque el soporte de tool calling no está confirmado en la información disponible.
- Procesamiento de documentos con audio o transcripción: la模式下 de entrada del modelo base incluye audio, útil para aplicaciones de transcripción de llamadas o análisis de notas de voz con dosificación de contexto.
- Despliegue multienlguerda con ExLlamaV3: si se usa junto con los engine packs del autor, sirve para generar respuestas en local a 35–45 tok/s en una RTX 5070 Ti (B=1 y B=4).

## Benchmarks y rendimiento

| Benchmark | FITQ2 4.5 bpw | BF16 (control) | Diferencia |
|---|---:|---:|---:|
| Conjunto 40 tareas (agregado) | 80,0 % (32/40) | 82,5 % (33/40) | -2,5 pp (97 % retención) |
| LCB (LiveCodeBench) | 6/10 | no disponible | no disponible |
| MATH | 9/10 | no disponible | no disponible |
| MMLU | 10/10 | no disponible | no disponible |
| IFEval | 7/10 | no disponible | no disponible |
| Perplejidad (PPL) | 21,0076 | 20,8800 | +0,1276 |
| KLD medio | 0,0703 | 0 (referencia) | no aplica |
| KLD mediana | 0,0251 | no aplica | no aplica |
| KLD p90 | 0,1411 | no aplica | no aplica |

Mediciones de velocidad registradas (ExLlamaV3 nativo CUDA, contexto 8.192):

| Dispositivo | Build | B=1 (tok/s) | B=4 (tok/s) | Notas |
|---|---|---:|---:|---|
| RTX 5070 Ti 16 GB (sm_120) | exllamav3-native-fitq2-cuda | 35,30 / 44,74 | 45,09 / 44,75 | 4/4 capas con cos=1,0; 8,42 GB pico |
| RTX PRO 6000 Blackwell Max-Q 48 GB | exllamav3-b12x-fitq2-cuda | no disponible | no disponible | 1 run registrado |

Verificaciones kernel adicionales (no ejecución completa del modelo): DGX Spark GB10 / RTX 3090, 495,9 / 678,1 GB/s y paridad 18/18 sin spills; Apple Silicon metal 4 NAX verificado offline en desempaquetado binario, no probado en ejecución.

## Requisitos de hardware

- VRAM estimada: 8,42 GB de pico registrado en RTX PRO 6000 Max-Q con contexto 8.192; el checkpoint pesa 7,43 GiB en disco, por lo que en la práctica cabe holgadamente en 16 GB con contexto largo y en 12 GB con contexto reducido.
- GPU recomendadas: RTX 5070 Ti 16 GB (sm_120) y RTX PRO 6000 Blackwell Max-Q 48 GB, ambos probados. También hay verificaciones de kernel en DGX Spark GB10 y RTX 3090 (sm_121a/86), aunque no son ejecuciones completas del modelo.
- GPU de consumo: sí. La RTX 5070 Ti de 16 GB ejecuta el modelo a 35,3/44,7 tok/s (B=1) y 45,1 tok/s (B=4). No se recomienda bajar de 16 GB si se quiere contexto largo.
- Despliegue: ExLlamaV3 (exllamav3_ext CUDA, builders nativos) es el motor oficial del repo. La ficha menciona compatibilidad con Apple Metal / NAX (no probado). No hay mención de vLLM, llama.cpp, Ollama o TGI para este formato FITQ2; son formatos distintos a GGUF.
- Latencia y throughput: 35,3 tok/s en B=1 en RTX 5070 Ti; 45,1 tok/s en B=4 en el mismo dispositivo. No se reporta latencia por token ni time-to-first-token en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Gemma-4-12B-it-FITQ2-4.5bpw (este) | 11,96B (base) | 262.144 (base) | Apache 2.0 en metadatos (enlaza licencia Gemma 4) | safetensors FITQ2, ExLlamaV3 | 80,0 % en 40 tareas, PPL 21,0076, RTX 5070 Ti 35,3 tok/s |
| google/gemma-4-12B-it (BF16) | 11,96B | 262.144 | Google Gemma 4 | safetensors BF16 | Referencia de calidad: 82,5 % (33/40), PPL 20,8800 |
| Otras cuantizaciones de Gemma 4 12B (pack específico de motor) | 11,96B | 8.192 en tests | Apache 2.0 (según el pack) | safetensors FITQ2 | El autor recomienda el pack por motor si solo se usa uno |
| Modelos comparables de otras familias (p. ej. 12B multimodal) | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de comparativas externas |

No se han encontrado en la información disponible modelos comparables de otros fabricantes ni métricas cruzadas con alternativas (llama, qwen, mistral); los datos anteriores son todos del autor o del modelo base.

## Limitaciones y advertencias

- La cuantización introduce una pérdida medible: PPL 21,0076 frente a 20,8800 (+0,6 %) y KLD medio 0,0703, con cola de p90 0,1411. En tareas de razonamiento largo o matemáticas puede haber degradación mayor que la agregada.
- Riesgo de alucinación: inherente al modelo base y no cuantificado en la información disponible; el autor no publica evaluación de factualidad.
- Idiomas: no disponible; la ficha no declara la lista de idiomas soportados y el checkpoint no incluye esa información.
- Nota técnica frecuente en cuantizaciones: la evaluación de calidad se ha hecho con un conjunto de 40 tareas, no con benchmarks estándar completos, y las métricas por tarea (LCB, MATH, MMLU, IFEval) solo se reportan en formato x/10, lo que reduce la granularidad.
- Licencia: doble declaración (Apache 2.0 en los metadatos del Hub y enlace a los términos de Gemma 4 en Google). Antes de uso comercial conviene confirmar cuál prevalece y si el modelo base tiene restricciones de uso aceptable adicionales.
- Contexto real en producción: aunque el modelo base soporta 262.144 tokens, las pruebas del autor se ejecutaron con 8.192, de modo que la estabilidad y el coste de memoria a contextos largos no están verificados en los packs FITQ2.
- Inferencia limitada a ExLlamaV3 (y Metal/NAX según el autor): no hay soporte descrito para vLLM, llama.cpp, Ollama o TGI, lo que reduce la portaabilidad a stacks ya existentes.
- Documentación de arquitectura interna del modelo base: no disponible en esta ficha; se remite a la ficha oficial de google/gemma-4-12B-it.
- Estado de pruebas: solo 2 ejecuciones registradas; el soporte en Apple Silicon y DGX Spark está verificado a nivel de kernel o binario, no como inferencia completa.
- Modelo no abliterado: el autor indica explícitamente que es el checkpoint estándar (no abliterated); si se requiere ese comportamiento, habrá que buscar la variante correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw
- Revisión de pesos: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw/tree/d35f6b0f5e4a36eec829739ff51ae194b7e8cf4a
- Ficheros del repo: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw/tree/d35f6b0f5e4a36eec829739ff51ae194b7e8cf4a
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Revisión del modelo base enlazada por el autor: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b2
- Colección FITQ2 · Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Documento AGENTS.md (en el repo): https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw/blob/main/AGENTS.md
- card.json (en el repo): https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw/blob/main/card.json
- Imagen de cabecera del proyecto: https://artifacts.abliter8.ai/a8-github/fitq2-card-gemma4.png
