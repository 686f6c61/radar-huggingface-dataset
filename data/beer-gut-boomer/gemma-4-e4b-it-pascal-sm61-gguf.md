# Beer-Gut-Boomer/Gemma-4-E4B-it-Pascal-sm61-GGUF

## Resumen

Gemma-4-E4B-it-Pascal-sm61-GGUF es una redistribución cuantizada en formato GGUF del modelo google/gemma-4-E4B-it, publicada por el usuario Beer-Gut-Boomer. Su objetivo no es crear un modelo nuevo, sino ofrecer una versión optimizada específicamente para GPUs NVIDIA Pascal (arquitectura sm_61, como GTX 1050 Ti, Quadro P2000/P2200, GTX 1070/1080 o Tesla P40) y hosts antiguos con AVX1, evitando los formatos de cuantización habituales (IQ*, Q3_K, Q5_K, BF16, F16) que degradan el rendimiento o la precisión en hardware sin Tensor Cores.

El pipeline aplicado incluye un ajuste LoRA específico de código y tool calling (120 pasos sobre 3.783 ejemplos verificados), calibración con llama-imatrix sobre un corpus de aproximadamente 630.000 tokens centrado en Python, C++17, CUDA sm_61 y llamadas a herramientas, y una cuantización estricta a Q4_K, Q6_K y Q8_0 con normas y routers en F32. Se publican tres ficheros GGUF (4,85 GiB, 5,80 GiB y 7,48 GiB) auditados con un script que verifica la ausencia de tensores prohibidos y acompaña de sumas SHA256.

La relevancia actual radica en el parque instalado de GPUs Pascal y estaciones de trabajo antiguas, que siguen siendo muy abundantes y no pueden aprovechar las optimizaciones para Tensor Cores de la comunidad. Esta ficha documenta qué contiene realmente el repositorio y qué no está verificado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no detalla la arquitectura interna del modelo base) |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado; el nombre sugiere un modelo de la familia E4B, pero no se confirma) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de arranque usa `-c 32768` |
| Tipos de cuantización | Q4_K, Q6_K, Q8_0 (lineales, con normas y routers en F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros `gemma4_e4b-pascal_q4k.gguf`, `gemma4_e4b-pascal_q6k.gguf`, `gemma4_e4b-pascal_q8_0.gguf` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base google/gemma-4-E4B-it. Lo que sí documenta es el proceso de adaptación aplicado sobre ese modelo base antes de cuantizarlo. Primero se realizó un ajuste LoRA supervisado (SFT) de 120 pasos sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`, con rango 16, `lora_alpha=32`, tasa de aprendizaje 2e-5 y planificación coseno) usando 3.783 ejemplos de código y llamadas a herramientas verificados por ejecución, sin solapamiento con el conjunto de evaluación `coding_eval_v1`. Después se fusionó el adaptador en BF16.

En segundo lugar se calibró el modelo fusionado con `llama-imatrix` sobre un corpus de aproximadamente 630.000 tokens compuesto por un 40 % de Python, C++17 y CUDA sm_61, un 25 % de llamadas a herramientas y JSON, un 20 % de matemáticas y razonamiento y un 15 % de prosa. Finalmente se cuantizó de forma estricta a K-quants lineales de ancho de bit par (Q4_K, Q6_K y Q8_0) con normas y routers en F32, y se auditó el binario resultante para confirmar la ausencia de tensores BF16, F16, IQ*, Q3_K, Q5_K y MXFP4. La justificación técnica es que Pascal sm_61 carece de Tensor Cores, tiene una tasa FP16 nativa de 1:64 y depende de la instrucción INT8 `__dp4a`; los bloques `block_q4_K` de 144 bytes se alinean con líneas de caché de 128 bytes y se desempaquetan en dos operaciones ALU antes de `__dp4a`, mientras que los formatos IQ requieren tablas de búsqueda más costosas.

## Capacidades

- Generación de texto conversacional en formato instruct (etiqueta `conversational` en el repositorio).
- Generación de código, reforzada por el ajuste LoRA específico en Python, C++17 y CUDA sm_61.
- Llamadas a herramientas y function calling con salida JSON estructurada, reforzadas durante el SFT.
- Razonamiento matemático y de varios pasos, presente en el corpus de calibración.
- Ejecución en GPUs Pascal sm_61 mediante llama.cpp con soporte de FlashAttention y reutilización de KV.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: mencionado de forma indirecta en la descripción del pipeline de RL del proyecto matriz, no confirmado para este modelo concreto.

## Casos de uso

- Asistente de código en estaciones de trabajo antiguas: el modelo puede ejecutarse en GPUs de 4 a 6 GB como GTX 1050 Ti o Quadro P2000 gracias a la variante Q4_K de 4,85 GiB, ofreciendo generación de código Python, C++ y CUDA en equipos que no pueden cargar modelos más grandes.
- Automatización de llamadas a herramientas en pipelines locales: el ajuste LoRA sobre ejemplos de tool calling y la calibración imatrix con un 25 % de JSON protegen el formato de las llamadas, lo que permite integrar el modelo en agentes que invocan APIs mediante JSON estructurado.
- Servidor de inferencia en red interna con llama-server: el ejemplo de arranque documenta `llama-server` con `-ngl 999 -fa on -c 32768`, adecuado para desplegar un endpoint HTTP local en una máquina con GPU Pascal.
- Evaluación comparativa de cuantizaciones en hardware legacy: el repositorio publica tres niveles (Q4_K, Q6_K y Q8_0) auditados con sumas SHA256, lo que permite medir el compromiso precisión/velocidad en GPUs sm_61 sin introducir formatos incompatibles.
- Sustitución de modelos base en entornos con restricciones de memoria: la variante Q8_0 de 7,48 GiB ofrece precisión casi BF16 en GPUs de 8 a 24 GB, útil cuando se requiere máxima fidelidad sin recurrir a pesos de 16 bits.
- Reproducción de experimentos de cuantización: los scripts y manifiestos del proyecto matriz (Pascal-sm61-LLM-Training-Factory) permiten reproducir el pipeline completo de SFT, calibración y auditoría sobre otros modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las mediciones de tokens por segundo en prefill y decode sobre hardware HP Z420 (GP102, GP106, GP107, GP108) y las evaluaciones con `coding_eval_v1` se realizarán tras completar el lote en la nube y se registrarán en el repositorio del proyecto matriz.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,85 GiB para Q4_K, 5,80 GiB para Q6_K y 7,48 GiB para Q8_0, según los tamaños de fichero publicados (sin contar el overhead de contexto KV).
- GPU recomendadas: GTX 1050 Ti 4 GB y Quadro P2000/P2200 5 GB para Q4_K; GPUs Pascal de 8 a 24 GB (GTX 1070/1080, GTX 1080 Ti, Tesla P40, Quadro P5000/P6000) para Q6_K y Q8_0.
- Cabe en GPU de consumo: sí, en GTX 1050 Ti (4 GB) con Q4_K y en GPUs de 8 GB o más con Q6_K y Q8_0.
- Opciones de despliegue: llama.cpp (variante Pascal-tuned), sFNX y PolyStrata, con soporte de FlashAttention y reutilización de KV.
- Latencia y throughput estimados: no disponible.
- Hosts de CPU compatibles: Ivy Bridge (AVX1 + F16C, sin AVX2, FMA ni BMI2) según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-Pascal-sm61-GGUF (este) | no disponible | no disponible (ejemplo con 32768) | Q4_K, Q6_K, Q8_0 lineales para sm_61 | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | pesos originales (BF16/F16) | Apache 2.0 | Hugging Face |
| GGUFs comunitarios estándar de Gemma-4-E4B-it | no disponible | no disponible | IQ*, Q3_K, Q5_K y otros formatos para Ampere/Hopper | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (14 de diciembre de 2026), por lo que no existe validación comunitaria ni evidencia de uso en producción.
- Las mediciones de rendimiento en hardware real y las evaluaciones con `coding_eval_v1` están pendientes según la propia model card; no hay datos verificados de precisión tras la cuantización.
- El recuento de parámetros del repositorio está marcado como no verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La model card no documenta la arquitectura interna, los idiomas soportados ni la longitud de contexto oficial del modelo base.
- El ajuste LoRA se realizó sobre 3.783 ejemplos de código y tool calling, lo que puede sesgar el modelo hacia ese dominio en detrimento de otras tareas.
- Las cuantizaciones Q4_K y Q6_K introducen pérdida de precisión respecto a BF16, mitigada pero no eliminada por la calibración imatrix.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales del modelo base google/gemma-4-E4B-it; conviene revisar la licencia del modelo original.
- Riesgo de alucinación y sesgos: no disponible (no documentados en la información proporcionada).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Gemma-4-E4B-it-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Proyecto matriz (scripts de entrenamiento y auditoría): https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría GGUF: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Checkpoints y manifiestos de calibración: https://huggingface.co/Beer-Gut-Boomer/pascal-training-checkpoints
