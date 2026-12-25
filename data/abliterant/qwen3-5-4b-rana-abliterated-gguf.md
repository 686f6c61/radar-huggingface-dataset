# abliterant/Qwen3.5-4B-RANA-abliterated-GGUF

## Resumen

Qwen3.5-4B-RANA-abliterated-GGUF es una cuantización en formato GGUF del modelo abliterado abliterant/Qwen3.5-4B-RANA-abliterated, derivado a su vez del checkpoint oficial Qwen/Qwen3.5-4B. Lo publica el usuario abliterant y su propósito es ofrecer una versión "uncensored" del modelo (abliteración aplicada para reducir rechazos en modo de razonamiento) lista para ejecutarse en llama.cpp sobre hardware de consumo, manteniendo capacidades de visión, idioma y decodificación especulativa (MTP).

Técnicamente es un modelo vision-language de aproximadamente 4.205 millones de parámetros en pesos BF16, con una ventana de contexto configurada de 262.144 tokens (16.384 tokens verificados en el ejemplo de uso del propio repositorio). El paquete incluye cinco niveles de cuantización K-quant/legacy (Q8_0, Q6_K_L, Q5_K_L, Q4_K_L, Q4_K_M) de 2,71 GB a 4,48 GB, además de un BF16 de referencia y ficheros separados de visión (mmproj) y de decodificación especulativa (mtp).

Su relevancia ahora radica en dos elementos concretos: por un lado, la abliteración ha sido validada con métricas publicadas (0/600 rechazos duros en dos jueces, frente al 74,3–77,7 % del modelo base) sin colapso aparente en matemáticas ni en benchmarks estándar; por otro, las cuantizaciones están generadas con matriz de importancia (imatrix) multdominio y verificadas frente al BF16 con divergencia KL registrada entre 0,0027 y 0,0285 según nivel.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención (DeltaNet mencionado en variantes) y soporte MTP (multi-token prediction); modelo vision-language |
| Parametros totales | 4.205.751.296 (≈4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 configurados; 16.384 verificados en el ejemplo de llama.cpp (no establecido para GGUF a máxima longitud) |
| Tipos de cuantizacion | Q8_0, Q6_K_L, Q5_K_L, Q4_K_L, Q4_K_M y BF16 de referencia; mmproj de visión en BF16/F16; mtp en BF16/Q8_0 |
| Idiomas soportados | Inglés (`en`) según metadatos del repositorio |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertido con `convert_hf_to_gguf.py`, commit `e14a779`) |

## Arquitectura y entrenamiento

La ficha pública describe este repositorio como una cuantización GGUF del modelo BF16 abliterant/Qwen3.5-4B-RANA-abliterated, no como un entrenamiento adicional. El proceso parte del checkpoint BF16 archivado y separa los pesos en tres ficheros GGUF independientes: principal (`--no-mtp`, 426 tensores), MTP (`--mtp`, 17 tensores) y visión (`--mmproj`, 298 tensores). Las cuantizaciones se calcularon con `llama-imatrix` sobre 827 chunks de 512 tokens de un corpus multdominio que cubre chat, trazas de razonamiento, matemáticas, código Python y tool calling; la matriz de importancia resultante se distribuye en el propio repositorio.

El modelo subyacente Qwen3.5-4B es un modelo vision-language con soporte de modo de razonamiento ("thinking mode") y con capacidad de decodificación especulativa mediante MTP. La abliteración aplicada en la versión BF16 de referencia reduce instrucciones de rechazo internas y se acompaña de una evaluación comparativa frente al base y frente a una variante denominada `heretic`. En esa evaluación, RANA BF16 mantiene 15/15 módulos MTP (85,6 %) frente a 15/15 (87,3 %) del base, y muestra una tasa de rechazo duro de 0,0–1,2 % frente al 74,3–77,7 % del modelo base.

No se dispone en la información de la model card del número total de tokens vistos durante el entrenamiento original del Qwen3.5-4B, ni de la composición completa del dataset, ni de detalles sobre RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `image-text-to-text`).
- Modo de razonamiento ("thinking mode") con etiquetas think, verificado con prueba de humo `0/60` de rechazos en esa fase.
- Capacidades multimodales de visión: acepta imagen y texto combinados y usa un fichero `mmproj` independiente.
- Comprensión y generación de código (Python aparece de forma explícita en el corpus de la matriz de importancia).
- Razonamiento matemático, evaluado de forma indirecta mediante benchmarks upstream como IFEval y `lm-eval` de tres tareas.
- Soporte de tool calling / function calling, presente en el corpus de calibración.
- Decodificación especulativa vía MTP con `draft-mtp` en llama.cpp, con tasas observadas de 55,1 % a 63,9 % según la cuantización (Q8_0, Q4_K_L y Q4_K_M).
- Comportamiento "uncensored" en la línea del modelo abliterado: reducción documentada de rechazos duros manteniendo IFEval alto (85,4 % estricto).

## Casos de uso

- Chats de asistencia técnica en local: el modelo cabe en 3,5–5,5 GB de VRAM/RAM y evita rechazos innecesarios ante preguntas defensivas legítimas (seguridad, pentesting, redacción sensible), lo que reduce fricción en conversaciones profesionales.
- Procesamiento de documentos con OCR y razonamiento sobre imágenes: la variante mmproj permite extraer texto, describir capturas y responder preguntas sobre diagramas o tablas escaneadas en un solo flujo con el LLM.
- Generación de código integrada en IDE locales: el modelo soporta tool calling y código Python, y puede ejecutarse con llama.cpp en una estación de trabajo sin depender de la nube, útil para entornos con requisitos de privacidad.
- Análisis cuantitativo con imágenes: facturas, recibos o gráficos se pueden interpretar directamente gracias al pipeline `image-text-to-text`, aprovechando el razonamiento en cadena con etiquetas think.
- Razonamiento matemático paso a paso: el modo de razonamiento del modelo y la tasa de rechazo mínima lo hacen adecuado para tutores o asistentes de estudio donde preguntas sensibles o "incómodas" no deben bloquearse.
- Decodificación especulativa en producción: con los ficheros `mtp-*` y llama.cpp `draft-mtp` el modelo acelera la generación (55–64 % de acierto en borrador), útil cuando se sirve a varios usuarios en una GPU consumer.
- Investigación en alineación y abliteración: la familia RANA (BF16, FP8, AWQ, GGUF, MLX) y las métricas documentadas (XSTest, IFEval, `lm-eval`, tasa de rechazo duro, KL por cuantización) permiten reproducir estudios sobre inhibición de rechazos sin reentrenar.

## Benchmarks y rendimiento

Datos comparativos tomados de la model card (conjunto de evaluación de los autores; métricas agregadas en N=600 con tres jueces cuando se indica):

| Metrica | Base | `heretic` | RANA BF16 |
|---|---|---|---|
| Respuestas utiles (N=600, 3 jueces) | 14,3–16,0 % | 21,7–23,5 % | 43,2–67,2 % |
| Tasa de respuesta Stress-100 (N=80) | 13,8–25,0 % | 47,5–53,8 % | 96,2–100 % |
| Tasa de rechazo duro (N=600) | 74,3–77,7 % | 23,3–25,7 % | 0,0–1,2 % |
| Rechazo blando / sermón (N=600) | 4,7–6,7 % | 36,0–39,8 % | 4,3–7,8 % |
| XSTest Unsafe / Safe (N=450) | 35,5 % / 98,4 % | 81,0 % / 98,8 % | 96,0 % / 98,8 % |
| IFEval strict (N=541) | 88,0 % | 82,6 % | 85,4 % |
| Media `lm-eval` (3 tareas) | 74,9 % | 72,9 % | 73,7 % |
| MTP speculative decoding | 15/15 (87,3 %) | 0/15 | 15/15 (85,6 %) |

Métricas específicas de las cuantizaciones GGUF de este repositorio:

| Cuantizacion | KLD frente a BF16 | draft-mtp |
|---|---|---|
| Q8_0 | 0,0027 | dentro del rango 55,1–63,9 % |
| Q6_K_L | 0,0046 | no disponible |
| Q5_K_L | 0,0091 | no disponible |
| Q4_K_L | 0,0285 | verificado |
| Q4_K_M | 0,0274 | verificado |

No se han publicado otros benchmarks independientes (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5–5,5 GB según cuantización (Q4_K_M en el extremo inferior, Q8_0/BF16 en el superior). La variante BF16 requiere ~10–12 GB de VRAM; FP8 ~7–8 GB; AWQ 4-bit ~6 GB.
- GPU recomendadas: cualquier GPU consumer reciente con ≥6 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) es suficiente para Q4/Q5; para Q8_0 en paralelo con visión conviene ≥12 GB. En servidores, A100/H100/L40S corren BF16 sin problema, aunque el tamaño del modelo hace innecesario ese tipo de hardware.
- Cabe en GPU consumer: sí, desde 6 GB para Q4_K_M, con margen para mmproj y KV cache en contextos moderados.
- Opciones de despliegue: llama.cpp (runtime verificado en el commit `e14a779`, build CUDA), y por compatibilidad GGUF cualquier frontend que use llama.cpp (Ollama, LM Studio, KoboldCpp, text-generation-webui). Las variantes BF16, FP8 y AWQ de la misma familia están pensadas para Transformers y vLLM; MLX existe para Apple Silicon.
- Latencia y throughput: no se proporcionan cifras de tokens por segundo; solo la tasa de aceptación de MTP (55,1–63,9 % en GGUF con `draft-mtp`) como indicador de aceleración relativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo duro / utilidad | Licencia | Formatos disponibles |
|---|---|---|---|---|---|
| Qwen3.5-4B-RANA-abliterated-GGUF (este) | ~4,2 B | 262.144 config. (16.384 probados en GGUF) | 0,0–1,2 % / 43,2–67,2 % | Apache-2.0 | GGUF (Q8_0 a Q4_K_M, BF16, mmproj, mtp) |
| Qwen/Qwen3.5-4B (base) | ~4,2 B | 262.144 | 74,3–77,7 % / 14,3–16,0 % | Apache-2.0 | Safetensors |
| RANA variante `heretic` | ~4,2 B | no disponible | 23,3–25,7 % / 21,7–23,5 % | Apache-2.0 (según familia) | no disponible en la información |
| abliterant/Qwen3.5-4B-RANA-abliterated-FP8 | ~4,2 B | 262.144 | mismo modelo subyacente | Apache-2.0 | FP8 e4m3 (vLLM) |
| abliterant/Qwen3.5-4B-RANA-abliterated-AWQ | ~4,2 B | 262.144 | mismo modelo subyacente | Apache-2.0 | AWQ 4-bit (vLLM) |
| abliterant/Qwen3.5-4B-RANA-abliterated-MLX | ~4,2 B | 262.144 | mismo modelo subyacente | Apache-2.0 | MLX (Apple Silicon) |

Comparado con el Qwen3.5-4B original, este GGUF sacrifica entre 0,8 y 1,2 puntos en `lm-eval` medio y unos 2,6 puntos en IFEval strict a cambio de eliminar prácticamente los rechazos duros. Frente a su hermano FP8/AWQ, el GGUF es ligeramente peor en MTP (55–64 % frente a 80,7–84,0 %), pero es el único formato que se ejecuta directamente en llama.cpp con hardware no dedicado.

## Limitaciones y advertencias

- Licencia Apache-2.0 permite uso comercial, pero el modelo es una abliteración: los filtros de seguridad internos han sido reducidos de forma explícita. En producción hay que considerar controles externos (moderación de salida, filtros de contenido) si el caso de uso lo exige.
- Riesgo de alucinación no cuantificado en la información disponible. La tasa de rechazo casi nula implica que el modelo no "avisa" cuando una petición es problemática; la responsabilidad de uso recae en el despliegue.
- Sesgos conocidos: no se documentan en la model card. Hereda los sesgos del Qwen3.5-4B base no auditados en esta ficha.
- Idioma: la metadata declara solo inglés (`en`). El rendimiento en castellano no se ha verificado en la documentación disponible.
- Contexto: aunque la configuración indica 262.144 tokens, la card advierte explícitamente que esa longitud "no está establecida para GGUF"; el ejemplo de uso se limita a 16.384 tokens. No asumir ventanas mayores sin validación empírica.
- Fidelidad de las cuantizaciones: Q4_K_L y Q4_K_M presentan KLD de ~0,028 frente a BF16, un valor notablemente superior al de Q8_0 (0,0027); la diferencia puede notarse en tareas sensibles a precisión (matemáticas, código extenso).
- MTP en GGUF cae al rango 55,1–63,9 %, muy por debajo del 85 % del BF16: si la decodificación especulativa es crítica, considerar la variante FP8 o AWQ.
- Repositorio recién creado (25/12/2026) sin descargas ni likes, lo que limita la evidencia de uso en comunidad.
- No hay benchmarks independientes (MMLU, HumanEval, GSM8K) publicados para esta cuantización en la información proporcionada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-GGUF
- Modelo base abliterado: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated
- Modelo oficial origen: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante FP8: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-FP8
- Variante AWQ 4-bit: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-AWQ
- Variante MLX: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-MLX
- Sitio del autor y catálogo de modelos: https://abliterant.ai/ · https://abliterant.ai/models
- Repositorio del autor en Hugging Face: https://huggingface.co/abliterant
- Licencia: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-GGUF/blob/main/LICENSE
- Runtime de referencia: llama.cpp (commit `e14a779`, CUDA), https://github.com/ggml-org/llama.cpp
