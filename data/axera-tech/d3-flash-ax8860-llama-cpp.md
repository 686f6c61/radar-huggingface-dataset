# AXERA-TECH/D3-flash-AX8860-llama.cpp

## Resumen

D3-flash-AX8860-llama.cpp es un paquete de despliegue publicado por AXERA-TECH que permite ejecutar el modelo multimodal de decisión vllm-sr/d3-flash en la NPU AX8860 de cuatro núcleos mediante llama.cpp con el backend ggml-axera. No se trata de un modelo entrenado desde cero por AXERA, sino de una adaptación de inferencia: incluye pesos GGUF cuantizados, kernels .axmodel precompilados para NPU, binarios ARM64 estáticos y scripts de verificación y benchmark listos para copiar en la placa.

El modelo responde a un paradigma distinto al de los LLM generativos: es un modelo de decisión de un solo paso (output_tokens = 0) con atención bidireccional no causal sobre todo el prompt, que devuelve respuestas estructuradas del tipo choice (selección entre opciones), noul (sí/no) y score (puntuación). Acepta texto e imágenes, con un contexto máximo de 2048 tokens paginado en bloques de 256 y hasta 768 tokens visuales por imagen.

Su relevancia reside en que demuestra la viabilidad de ejecutar un modelo de decisión de aproximadamente 9.000 millones de parámetros en hardware de borde con NPU de bajo consumo, con latencias de 129 ms para prompts de una página y hasta 2.002 tokens/s de prefill, manteniendo una precisión del 100 % frente a la referencia Q8_0 en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con backbone no causal `qwen35` (32 capas, Full Attention bidireccional + GDN causal) y codificador visual ViT `qwen3vl_merger` de 27 capas |
| Parametros totales | 8.953.803.264 (aprox. 8,95 mil millones), según metadatos del Hub |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens, paginados en bloques de 256 (de 1 a 8 páginas dinámicas) |
| Tipos de cuantizacion | Backbone en Q8_0 con readout disperso FP32 de 255 dimensiones; codificador visual en BF16; kernels NPU en MXFP8 (texto) y BF16 (visión) |
| Idiomas soportados | no disponibles (los ejemplos de la model card están en chino e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) más kernels `.axmodel` para NPU AX8860 y `manifest.json` de contrato de ejecución |

## Arquitectura y entrenamiento

El modelo base vllm-sr/d3-flash emplea un backbone denominado `qwen35_d3` de 32 capas compuesto por atención completa bidireccional no causal y capas GDN (gated delta network) causales, más un readout disperso de 255 dimensiones en FP32. El codificador visual es un ViT de 27 capas compatible con el merger de Qwen3-VL, que procesa hasta 3072 patches (768 tokens visuales) por imagen. En la NPU AX8860 el backbone se ejecuta como un kernel MXFP8 de cuatro núcleos (`qwen35_9b_d3_prefill2048_mx8_npu4.axmodel`) y el ViT como un kernel BF16 (`qwen35_9b_vit3072_npu4.axmodel`).

La inferencia es de un único forward pass no causal: el prompt completo debe caber en un solo ubatch (`-c 2048 -b 2048 -ub 2048`), y el modelo no genera tokens de salida (`output_tokens = 0`). No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. El paquete de AXERA no añade entrenamiento, sino compilación de kernels y cuantización para el hardware destino.

## Capacidades

- Decisión estructurada en un solo paso: consultas `choice` (selección entre múltiples opciones con criterios definidos), `noul` (respuesta sí/no) y `score` (puntuación de relevancia).
- Entrada multimodal: texto e imágenes (hasta 768 tokens visuales por imagen, 3072 patches).
- API compatible TypeSafe `/v1/systemone`, que recibe un estado textual y un conjunto de preguntas con su tipo y criterios.
- Atención bidireccional sobre todo el contexto, lo que permite razonamiento comparativo sobre el prompt completo en lugar de generación autoregresiva.
- Enrutamiento y clasificación multietiqueta (por ejemplo, asignación de un ticket a un equipo entre 20 candidatos).
- Evaluación de relevancia para reordenamiento en pipelines RAG.
- Detección de inyección de prompt y guardarraíles de seguridad.
- Procesamiento de documentos con imagen (por ejemplo, recibos y facturas en tareas de antifraude).
- No soporta tool calling generativo, agentes multi-paso ni generación de texto libre: el diseño es puramente discriminativo.
- Modo texto solo (`--text-only`) para omitir el codificador visual y ahorrar aproximadamente 1 GiB de memoria CMM.

## Casos de uso

- Enrutamiento de atención al cliente: el modelo recibe el texto del ticket y un mapa de equipos con criterios; con la consulta `choice` selecciona el destino en una sola pasada de 129-450 ms según el tamaño del prompt, lo que permite enrutar miles de tickets por hora en un único dispositivo de borde.
- Guardarraíles contra inyección de prompt: con consultas `noul`, se evalúa si una entrada del usuario contiene instrucciones maliciosas antes de enviarla a un LLM generativo, añadiendo un filtro determinista en la ruta de entrada.
- Selección de herramientas en agentes: la consulta `choice` con 20 opciones permite elegir qué herramienta invocar en una pipeline de agentes, con latencia prácticamente idéntica a la de una selección de 3 opciones (131,3 ms frente a 133,0 ms por pregunta).
- Reordenamiento de contexto en RAG: la consulta `score` puntúa fragmentos recuperados en cinco niveles de relevancia; con prompts de hasta 1826 tokens (8 páginas) se obtiene hasta 2.002 tokens/s de prefill para reordenar candidatos antes de la generación final.
- Análisis de registros longos para diagnóstico: los prompts de 4 páginas (896 tokens) se resuelven en 449 ms, aptos para clasificar la causa de un fallo a partir de logs extensos en un dispositivo de campo.
- Verificación antifraude de recibos: con entrada de imagen 512x384, el codificador ViT añade solo unos 10 ms sobre el coste del texto equivalente, con 246,3 ms por pregunta en modo multimodal, adecuado para validar tickets en puntos de venta o dispositivos portátiles.
- Clasificación local en placas industriales: al ejecutarse íntegramente en la NPU AX8860 con menos de 1,80 GiB de memoria Linux, encaja en despliegues donde no hay conectividad a la nube ni GPU disponible.

## Benchmarks y rendimiento

La model card publica datos de latencia, throughput y memoria medidos en placa AX8860 (4 núcleos NPU, AXHELIX_SDK_V0.13.0):

| Prueba | Tokens por pregunta | Páginas (256 tok/pág.) | Tiempo medio por pregunta | QPS de decisión | Prefill (tok/s) |
|---|---:|---:|---:|---:|---:|
| Texto, 1 página | 176 | 1 / 8 | 129,3 ms | 7,73 | 1361,3 |
| Texto, 2 páginas | 416 | 2 / 8 | 236,5 ms | 4,23 | 1759,3 |
| Texto, 4 páginas | 896 | 4 / 8 | 449,0 ms | 2,23 | 1995,5 |
| Texto, 6 páginas | 1316 | 6 / 8 | 674,9 ms | 1,48 | 1949,8 |
| Texto, 8 páginas | 1826 | 8 / 8 | 912,2 ms | 1,10 | 2001,8 |
| Texto, 1 página (3 preguntas encadenadas) | 153 | 1 / 8 | 123,4 ms | 8,10 | 1242,7 |
| Imagen 512x384 | 291 | 2 / 8 | 246,3 ms | 4,06 | 1181,3 |
| Imagen 512x384 (3 preguntas encadenadas) | 292 | 2 / 8 | 239,8 ms | 4,17 | 1217,5 |

La model card propone la siguiente aproximación lineal para estimar la latencia: total ≈ número de preguntas × (18 ms + páginas × 112 ms). En pruebas de exactitud frente a la línea base Q8_0 ejecutada en CPU (`test/verify_board.py`) se alcanzó una coincidencia del 9/9 (100 %) con un error absoluto máximo de probabilidad inferior a 0,014. En la batería de seis escenarios de negocio con 16 preguntas (`test/benchmark_board.py`) se obtuvo un 16/16 (100 %).

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otros estándares abiertos, ni comparaciones numéricas frente a modelos alternativos.

## Requisitos de hardware

- NPU AXERA AX8860 de cuatro núcleos (requisito obligatorio para los kernels `.axmodel`); no se ha validado en otras NPU ni en GPU.
- SDK de placa >= V0.5.1, recomendado V0.13.0.
- Memoria CMM: 8.358 MB (8,16 GiB) en modo multimodal con caché completamente residente; en modo texto solo (`--text-only`) aproximadamente 7,0 GiB de CMM. Se recomienda reservar ≥ 8,5 GiB de CMM.
- Memoria del sistema Linux: menos de 1,80 GiB.
- La NPU se ocupa en exclusiva durante la ejecución: no deben ejecutarse otros procesos que usen NPU simultáneamente.
- Almacenamiento: repositorio de 10,5 GB (pesos GGUF de 8,87 GiB, mmproj de 879 MiB, kernels y binarios).
- Despliegue: `llama-server`, `llama-cli` y `llama-mtmd-cli` incluidos como binarios ARM64 estáticos en `bin/`; el backend `ggml-axera` está enlazado internamente. No se ofrece soporte documentado para vLLM, Ollama ni TGI.
- Latencia y throughput: ver la tabla de la sección de benchmarks; entre 123,4 ms y 912,2 ms por pregunta según el número de páginas, con 7,73 a 1,10 QPS de decisión y hasta 2.002 tokens/s de prefill.
- No es posible ejecutarlo en GPU de consumo (RTX 4090, etc.) con este paquete: los kernels están compilados específicamente para la NPU AX8860. Sí se puede usar el GGUF en CPU mediante llama.cpp convencional, aunque la model card no publica cifras de esa configuración.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de decisión multietiqueta o con otras integraciones de LLM en la NPU AX8860, ni datos internos de rendimiento del modelo base vllm-sr/d3-flash.

## Limitaciones y advertencias

- Modelo discriminativo de un solo paso: no genera texto libre ni mantiene diálogo multi-turno; la respuesta es una decisión estructurada (choice, noul, score).
- El contexto efectivo está limitado a 2048 tokens (8 páginas de 256); prompts más largos deben recortarse o dividirse, dado que la atención es bidireccional sobre el prompt completo y no equivale a un contexto extenso generativo.
- Máximo de 768 tokens visuales por imagen (3072 patches); imágenes de mayor resolución o con texto denso pueden degradar la respuesta.
- El paquete está compilado exclusivamente para NPU AX8860 con 4 núcleos y SDK >= V0.5.1; fuera de ese hardware los kernels `.axmodel` no son utilizables.
- La NPU queda monopolizada por el proceso: ejecutar otras cargas de NPU al mismo tiempo puede provocar fallos o corrupción de resultados.
- La model card está redactada principalmente en chino; los idiomas oficialmente soportados no se documentan, por lo que la cobertura multilingüe fuera de chino e inglés no está garantizada.
- Riesgo de alucinación inherente a modelos discriminativos: en las consultas `choice` y `noul`, el modelo puede seleccionar opciones incorrectas o responder afirmativamente ante entradas ambiguas; los datos de exactitud publicados proceden de una batería privada de 16 preguntas y de 9 verificaciones, no de un conjunto estándar externo, por lo que no debe extrapolarse sin evaluación propia.
- Licencia Apache 2.0: uso comercial permitido con atribución y conservación de avisos; el modelo base `vllm-sr/d3-flash` también declara Apache 2.0, pero conviene revisar las condiciones de sus propios kernels y del SDK AXERA para distribución en producto.
- Sin garantías de latencia bajo carga concurrente: las cifras publicadas son de una sola solicitud por proceso (`-np 1`); la concurrencia debe validarse en placa.
- Los test de verificación y benchmark dependen de scripts incluidos (solo biblioteca estándar de Python) y no sustituyen a una evaluación de aceptación del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/D3-flash-AX8860-llama.cpp
- Modelo base vllm-sr/d3-flash: https://huggingface.co/vllm-sr/d3-flash
- Imagen de benchmark incluida en el repositorio: ./assets/ax8860_benchmark.svg
