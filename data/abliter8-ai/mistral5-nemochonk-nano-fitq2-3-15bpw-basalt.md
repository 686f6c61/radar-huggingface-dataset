# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-BASALT

## Resumen

`Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-BASALT` es un paquete de pesos cuantizados del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral, publicado por `abliter8-ai`. El modelo original es un MoE multimodal (texto e imagen) de 95.200 millones de parámetros totales con unos 6.700 millones activos por token, 512 expertos enrutados por capa (10 seleccionados por token más 1 experto compartido) y una ventana de contexto de 1.048.576 tokens.

Esta variante aplica la cuantización FITQ 2.0 (Fewest-Instruction Trellis Quantisation, una cuantización por trellis/vectorial con tasas mixtas) a 3,1452 bits por peso, generando un contenedor nativo para el motor Basalt de 42,73 GiB (45,88 GB). El paquete integra los pesos MoE cuantizados, el codificador de visión Pixtral, una cabeza MTP de decodificación especulativa entrenada por el autor (`s125`, hasta 5 tokens de borrador) y soporte de offload MoE a CPU vía AVX2.

Su relevancia práctica es que permite ejecutar un modelo de 95B en inferencia multimillonaria con dos GPU de 16 GB (RTX 5070 Ti + RTX 5060 Ti) combinadas con memoria RAM del host, algo que no sería viable con los pesos originales. La cuantización a 3,15 bpw mantiene una perplejidad de 1,5882 frente a los 1,5896 de la propia referencia de control EXL3 a 3,16 bpw.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 40 bloques de Mamba-2 + DSA (atención) + Latent MoE de 512 expertos; codificador de visión Pixtral |
| Parametros totales | 95.200 millones (modelo base) |
| Parametros activos | ~6.700 millones por token (~70 PUT k / 10 expertos + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FITQ 2.0 a 3,1452 bpw (tasas mixtas); control EXL3 a 3,16 bpw mencionado como referencia |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (license: other) |
| Formato de pesos | Contenedor nativo Basalt (`.basalt`), más un archivo complementario; repositorio de 45,9 GB (42,73 GiB en 8 archivos) |

## Arquitectura y entrenamiento

El modelo base combina un backbone híbrido Mamba-2 (modelo de espacio de estados) con atención DSA (Diagonal Selective Attention) y capas Latent MoE con 512 expertos enrutados, de los cuales 10 se seleccionan por token más 1 compartido. Un codificador de visión Pixtral procesa las imágenes en la entrada. La decodificación especulativa es nativa: el checkpoint de Mistral incluye una cabeza MTP (multi-token prediction) que borra 3 tokens por adelantado, y `abliter8-ai` ha entrenado una cabeza propia, `s125`, que borra hasta 5 tokens. También se ofrece un borrador separado, `DFlash2`.

No hay información sobre el dataset de entrenamiento original (tokens, composición, fases de RLHF/DPO o preferencias) en la información disponible. La cuantización FITQ 2.0 es una cuantización por trellis/vectorial con asignación de tasas mixtas calibrada para minimizar la divergencia KL: la medición reportada por el autor da una perplejidad de 1,5882 (frente a 1,5896 del control EXL3) y una KLD mediana de 0,00406. El paquete Basalt incluye además offload AVX2 a CPU para los pesos MoE, lo que reduce la VRAM necesaria a costa de memoria del host.

## Capacidades

- Generación de texto y razonamiento con ventana de 1.048.576 tokens.
- Entrada multimodal texto-imagen mediante el codificador Pixtral (pipeline `image-text-to-text`).
- Resolución de tareas de código y matemáticas (resultados reportados: 5/10 en LiveCodeBench, 9/10 en MATH, 8/10 en MMLU, 8/10 en IFEval con el banco 4×10).
- Soporte de tool calling: 16/16 en el banco de 94 prompts.
- Razonamiento multi-paso y seguimiento de instrucciones (IFEval 5/6 en el banco de 94 prompts, 8/10 en el banco 4×10).
- Decodificación especulativa integrada mediante cabeza MTP `s125` (hasta 5 tokens de borrador) sin necesidad de un modelo borrador independiente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad de visión en el paquete (Pixtral incluido).
- No se documentan capacidades de audio ni de visión en imagen→texto más allá de lo indicado.

## Casos de uso

- Asistente de análisis de documentos largos con imágenes: con 1.048.576 tokens de contexto y entrada multimodal, puede procesar expedientes completos (PDFs escaneados, informes con gráficos) en una sola pasada sin trocear.
- Agentes de automatización con tool calling: el paquete reporta 16/16 en el banco de herramientas, lo que lo hace apto para agentes que invocan APIs externas y encadenan llamadas en varios pasos.
- Generación y revisión de código en pipelines: el 5/10 de LiveCodeBench y el 8/10 de MMLU sugieren uso razonable en tareas de programación asistida y revisión de parches, integrable en herramientas de CI.
- Despliegue en estaciones de trabajo con dos GPU de 16 GB: el easi-split de pesos entre RTX 5070 Ti y RTX 5060 Ti más offload a RAM del host permite servir el modelo en hardware de consumo; la latencia medida es de 3,0–4,3 tok/s con full 4×10.
- Investigación sobre cuantización: el paquete sirve como referencia empírica de FITQ 2.0 a 3,15 bpw frente a EXL3 3,16 bpw, con métricas publicadas de KLD y PPL.
- Razonamiento matemático y análisis de informes técnicos: 9/10 en MATH y 8/10 en IFEval permiten usarlo en tareas de cálculo simbólico y seguimiento de instrucciones estructuradas, con contexto de más de un millón de tokens.
- Evaluación de decodificación especulativa: la cabeza MTP `s125` (56,96%, 2,14 tokens/ronda) sirve como base para replicar experimentos de decodificación especulativa en motores compatibles con Basalt.
- Enrutamiento de consultas multimodales de bajo tráfico: el tamaño del repo (45,9 GB) y la necesidad de memoria compartida lo hacen adecuado para un servicio interno con cargas moderadas, no para inferencia de alta concurrencia en una sola GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (la escala no está desglosada por benchmark; son tasas de acierto en bancos internos de prompts):

| Benchmark | Resultado |
|---|---|
| Perplejidad (3,15 bpw) | 1,5882 (control EXL3 3,16 bpw: 1,5896) |
| KLD mediana | 0,00406 (control: 0,00414; -1,9%) |
| KLD media | 0,02574 (control: 0,02707) |
| MTP-2 (`s125`) | 56,96% (2,14 tok/ronda) |
| Uniforme 4K completo | 75,0% (30/40), 0 paradas |
| Banco 4×10 (LCB/MATH/MMLU/IFEval) | 5/10, 9/10, 8/10, 8/10 |
| Banco de 94 prompts (código / tool / IFEval / bucles) | 8/10, 16/16, 5/6, 0/94 |
| Throughput dual-16 GB + CPU MoE | 3,0–4,3 tok/s (pp512 4,1/3,4; pp2048 4,3/3,0) |
| Offload AVX2 CPU (tier 1,9 bpw) | 15,8 / 19,8 tok/s (s6) |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 42,73 GiB de pesos en total; con reparto PCIe y offload de MoE a RAM del host, la carga queda en dos GPU de 16 GB (RTX 5070 Ti + RTX 5060 Ti), según la prueba registrada.
- GPU recomendadas: las pruebas oficiales son con RTX 5070 Ti 16 GB + RTX 5060 Ti 16 GB en Linux x86_64; no hay datos de ejecución en A100/H100.
- Cabe en GPU de consumo: sí, con reparto entre dos GPU de 16 GB más memoria del host; no cabe en una sola GPU de 16 GB sin offload agresivo.
- Opciones de despliegue: motor Basalt (`basalt-fitq2`) es el único reportado como probado. Para velocidades de decodificación más altas se mencionan las variantes `.faf` y `-STRATA`.
- Latencia y throughput: 3,0–4,3 tok/s (`pp512` 4,1/3,4; `pp2048` 4,3/3,0 tok/s) con dual 16 GB; 15,8/19,8 tok/s (s6) con offload AVX2 en el tier de 1,9 bpw.
- Repositorio: 45,9 GB (42,73 GiB en 8 archivos).

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. Como referencias del propio autor, están las variantes del mismo modelo base en otros motores:

| Modelo | bpw / formato | Repositorio | Licencia |
|---|---|---|---|
| Este paquete FITQ2 Basalt | 3,15 bpw, Basalt | 45,9 GB | mistral-5-ecosystem-open-weight-license |
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA | 3,15 bpw, formato `.faf` (UMA) | no disponible | no disponible |
| NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw | 8 bpw, EXL3 (borrador DFlash2) | no disponible | no disponible |
| Modelo base: NemoChonk-Nano-95B-A7B-Preview | pesos sin cuantizar, 95B totales | no disponible | mistral-5-ecosystem-open-weight-license |

## Limitaciones y advertencias

- Alucinación: no se reportan estudios de tasa de alucinación; el modelo base es un LLM de 95B y este tipo de modelos incurren en alucinación en tareas abiertas, especialmente con contexto muy largo.
- Sesgos: no hay información sobre sesgos conocidos en la model card.
- Idiomas: no se especifica la lista de idiomas soportados; no se puede garantizar cobertura multilingüe.
- Licencia: `mistral-5-ecosystem-open-weight-license` (no estándar); hay que revisar los términos para uso comercial, no asumir permisos de uso comercial por defecto.
- Rendimiento: el throughput es bajo (3–4,3 tok/s) con el reparto dual-16 GB; no es adecuado para servicios de alta concurrencia en ese hardware.
- Motor único: los pesos son un contenedor nativo Basalt; no son compatibles con vLLM, llama.cpp, Ollama o TGI, lo que limita las opciones de despliegue.
- Pruebas limitadas: 1 ejecución registrada en 1 combinación de dispositivo y motor; la evidencia empírica es pequeña.
- Etiquetas think: la model card no las menciona; no se documenta un modo de razonamiento explícito.
- Formato de cuantización propietario FITQ 2.0: la reproducibilidad depende del motor Basalt y de las herramientas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-BASALT
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Basalt: https://github.com/abliter8-ai/basalt
- Variante STRATA: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA
- Borrador DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Copia EXL3 8bpw del borrador: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Colección FITQ2 Mistral 5 Nano: https://huggingface.co/collections/abliter8-ai/fitq2-mistral-5-nano-6b2e6160fcb7fc2add767397
- Script de entrenamiento MTP `s125`: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/aba210c67bb6e5c1f0df42966937c5d2257f412e/scripts/mtp_train_v2.py
- Archivos del repositorio: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-BASALT/tree/cf11da7a765a
- Fichero de pesos principal: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-BASALT/blob/cf11da7a765a3a0e2e5965d89e4dc4dcf78e8553/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-vision.basalt
- AGENTS.md: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-BASALT/blob/main/AGENTS.md
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
