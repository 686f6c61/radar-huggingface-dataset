# AntonDziuin/Qwen3.8-27B-GDN-Super-RCO-GGUF

## Resumen

Qwen3.8-27B-GDN-Super-RCO-GGUF es una cuantización GGUF de precisión mixta del modelo Qwen/Qwen3.8-27B (26.895.998.464 parámetros reales según safetensors), publicada por el usuario AntonDziuin. El paquete combina el modelo base con un super-adapter de harness-hub y un LoRA ortogonal de 48 capas sobre Gated DeltaNet (GDN), manteniendo las puertas de recurrencia GDN en FP32 exacto para preservar la estabilidad numérica del estado recurrente. Se distribuye en dos ediciones orientadas a presupuestos de VRAM concretos: 11,20 GiB (3,57 bpw) para GPUs de 16 GB y 9,20 GiB (2,94 bpw) para GPUs de 12 GB.

La relevancia de esta ficha reside en que demuestra que un modelo híbrido de 26,9B parámetros con 48 capas recurrentes GDN y solo 16 capas de atención completa puede ejecutarse en GPUs de consumo con contexto de 32K, gracias a que el estado recurrente GDN ocupa 149,6 MiB constantes independientemente de la longitud de contexto. El autor reporta velocidades de 58,2-61,8 tok/s en modo plano y hasta 217,4 tok/s en generación de código con decodificación especulativa DFlash en una RTX 5080 de 16 GB.

La cuantización se realizó con el asignador de bits por programación dinámica de llama.cpp (`llama-quantize --target-size`) calibrado sobre una imatrix de 1.251 fragmentos, con fijación de sensibilidad inspirada en RCO: las 96 puertas `ssm_alpha`/`ssm_beta` en F32, `output.weight` en Q6_K y `token_embd` en Q5_K/Q4_K. La licencia es Apache 2.0 y el repositorio ocupa 36,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 48 capas Gated DeltaNet (recurrentes) y 16 capas de atención completa (64 mixers en total) |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K verificado en las builds; contexto nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF de precisión mixta: 3,57 bpw (11,20 GiB) y 2,94 bpw (9,20 GiB); sin tensores de 1 bit ni 2 bit; `output.weight` en Q6_K, `token_embd` en Q5_K/Q4_K, puertas GDN en F32; KV cache en q8_0 |
| Idiomas soportados | Inglés y multilingüe (según tags de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida en la que 48 de las 64 capas mixer son Gated DeltaNet, un mecanismo de atención lineal recurrente con compuertas, y las 16 restantes son capas de atención completa. Esta proporción reduce el crecimiento del KV cache: solo las 16 capas de atención completa contribuyen al KV, que crece a 544 MiB por cada 16K tokens en q8_0, mientras que el estado recurrente GDN se mantiene en 149,6 MiB constantes. Las 96 puertas de recurrencia (`ssm_alpha` y `ssm_beta`, dos por capa GDN) se mantienen en FP32 exacto en todas las builds para evitar deriva numérica en la recurrencia.

El proceso de cuantización parte de una fusión BF16 del super-adapter de harness-hub con el modelo base, más un LoRA ortogonal de 48 capas GDN. Sobre esa fusión se aplica una asignación de bits por programación dinámica de llama.cpp calibrada con una imatrix de 1.251 fragmentos generada con Unsloth (`imatrix_unsloth.gguf`). El autor aclara que las builds RCOv3-DP no ejecutan el solver riemanniano de ISTA-DASLab, sino que adoptan una fijación de sensibilidad inspirada en RCO combinada con el asignador DP nativo de llama.cpp. La model card no detalla el volumen de tokens de entrenamiento ni la composición del dataset del modelo base, y no se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 32K tokens.
- Razonamiento y resolución de problemas en varios pasos, orientado a flujos de agentes según los tags del repositorio.
- Generación de código, con rendimiento medido especialmente alto en decodificación especulativa DFlash (217,4 tok/s en tareas de código).
- Soporte de decodificación especulativa mediante DFlash con draft cuantizado en Q4_0.
- Capacidades multilingües según los tags del modelo (inglés y multilingüe).
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servicio.
- No se documenta soporte de tool calling, function calling ni visión en la información proporcionada.

## Casos de uso

- Asistencia de código en estación de trabajo local: con la build de 11,20 GiB en una GPU de 16 GB y DFlash activado, el modelo alcanza 217,4 tok/s en generación de código, lo que permite autocompletado e iteración interactiva sin depender de la nube.
- Agentes autónomos de varios pasos: el contexto de 32K y el bajo crecimiento del KV cache (544 MiB por 16K tokens en q8_0) permiten mantener historiales largos de herramientas y observaciones dentro de una GPU de consumo.
- Despliegue en GPUs de 12 GB: la build de 9,20 GiB a 2,94 bpw cabe con contexto de 16K en unos 10,8 GiB de proceso, adecuada para portátiles con RTX 4080/5070 o similares.
- Procesamiento de documentos largos en local: la naturaleza híbrida con 48 capas recurrentes mantiene el coste de memoria casi plano frente a la longitud de contexto, lo que abarata el análisis de textos extensos en hardware modesto.
- Servicio de inferencia autohospedado: al ser compatible con endpoints y con llama.cpp, puede exponerse tras una API interna para equipos que requieran privacidad de datos sin renunciar a un modelo de 26,9B.
- Prototipado e investigación en arquitecturas híbridas: sirve como banco de pruebas reproducible para comparar el comportamiento de atención lineal GDN frente a atención completa en tareas de razonamiento y código.
- Evaluación de cuantización de precisión mixta: útil para estudiar el impacto de mantener puertas recurrentes en F32 frente a cuantizarlas, dado que el autor documenta el esquema de asignación de bits.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Solo se documentan métricas de velocidad y memoria medidas por el autor:

| Metrica | Build 11,20 GiB (16 GB) | Build 9,20 GiB (12 GB) |
|---|---|---|
| Velocidad plana @ 32K (RTX 5080) | 58,2 tok/s | 61,8 tok/s |
| Velocidad DFlash media @ 32K | 155,6 tok/s | No aplica (no cabe en 12 GB) |
| Velocidad DFlash en código | 217,4 tok/s | No aplica |
| VRAM total medida (Win 11, nvidia-smi) | 13,5-13,9 GiB plano; 15,0-15,2 GiB con DFlash | ~11,5-11,8 GiB a 16K; 11,88-12,40 GiB a 32K |
| KV cache (q8_0) | 544 MiB por 16K tokens | 544 MiB por 16K tokens |
| Estado GDN constante | 149,6 MiB | 149,6 MiB |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada: 13,5-13,9 GiB para la build de 11,20 GiB en modo plano a 32K; 15,0-15,2 GiB con DFlash Q4_0 a 32K. La build de 9,20 GiB requiere ~10,8 GiB de proceso a 16K y 11,88-12,40 GiB a 32K en Windows.
- GPU recomendadas: RTX 5080 de 16 GB (mediciones del autor), RTX 4090/4080 de 16 GB para la build grande; RTX 4080 Laptop, 5070 o similares de 12 GB para la build compacta. En A100/H100 el modelo cabe holgadamente y permite contextos mayores.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB con la build de 11,20 GiB y en GPUs de 12 GB con la build de 9,20 GiB (en Linux headless o con `-ot token_embd.weight=CPU` si se apura a 32K en Windows).
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y servidores compatibles con endpoints; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: 58,2-61,8 tok/s en modo plano a 32K y 155,6 tok/s medios (217,4 en código) con DFlash en RTX 5080.
- Nota de plataforma: en Windows, WDDM y el escritorio reservan típicamente 0,6-1,2 GiB de VRAM, lo que hace que 32K a plena descarga en 12 GB quede al límite.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para comparar rendimiento con alternativas. La comparación se limita a parámetros, contexto y licencia según la información disponible:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-GDN-Super-RCO (esta ficha) | 26,9B | 32K verificado | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.8-27B (base) | 26,9B | No disponible | No disponible en la información | Pesos originales en Hugging Face |
| Alternativas de ~27B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad (benchmarks completos, KLD frente a BF16) en la información disponible; el autor indica que las verificaciones son "bounded smoke slices" de 30-40 elementos y que los conjuntos completos están planificados.
- La cuantización a 2,94 bpw puede degradar tareas sensibles; el autor no documenta la pérdida de calidad frente al modelo base.
- Las mediciones de VRAM y velocidad provienen de una única plataforma (RTX 5080, Windows 11) y pueden no trasladarse a otras GPUs o sistemas operativos.
- En GPUs de 12 GB bajo Windows, 32K de contexto queda al límite por la reserva de WDDM; se recomienda 16K o descargar `token_embd` a CPU.
- DFlash no cabe en GPUs de 12 GB según las mediciones del autor.
- El modelo está orientado principalmente al inglés y multilingüe sin detalle de cobertura por idioma; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el super-adapter deben verificarse por separado; la información disponible no detalla sus términos individuales.
- El nombre "RCO" es una inspiración de nomenclatura, no una implementación del solver riemanniano de ISTA-DASLab; no debe interpretarse como tal.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AntonDziuin/Qwen3.8-27B-GDN-Super-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Framework GSQ-RCO de ISTA-DASLab: https://github.com/IST-DASLab/RCO
- Build 11,20 GiB: https://huggingface.co/AntonDziuin/Qwen3.8-27B-GDN-Super-RCO-GGUF/resolve/main/Qwen3.8-27B-GDN-Super-RCOv3-DP-11.2GiB-3.57bpw.gguf
- Build 9,20 GiB: https://huggingface.co/AntonDziuin/Qwen3.8-27B-GDN-Super-RCO-GGUF/resolve/main/Qwen3.8-27B-GDN-Super-RCOv3-DP-9.2GiB-2.94bpw.gguf
