# canarybuilds/Qwen4-35B-A3B-Breakthrough-Writer-Obliterated-GGUF

## Resumen

Qwen4-35B-A3B-Breakthrough-Writer-Obliterated-GGUF es una cuantización Q8_0 en formato GGUF de un derivado del modelo Qwen4-35B-A3B, publicado por el usuario canarybuilds. Se trata de un merge por diferencia de pesos en FP32 que combina el modelo base "obliterado" (con comportamiento de rechazo reducido) de la organización OBLITERATUS con un ajuste fino orientado a escritura creativa en prosa. El resultado preserva tanto la voz del escritor ajustado como el comportamiento de baja negativa del modelo obliterado.

El modelo parte de la arquitectura Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros en el tronco y 3.000 millones activos por token, complementado con una tabla de embeddings n-gram por capa congelada de 20.480 millones de parámetros. Está entrenado y optimizado específicamente para generación de prosa en modo no-thinking (sin razonamiento explícito), lo que lo hace adecuado para tareas de escritura directa.

Su relevancia radica en que ofrece una variante de escritura creativa con rechazo reducido, empaquetada en GGUF para su despliegue local con llama.cpp, con requisitos de hardware documentados y verificaciones independientes de coherencia, perplejidad y supervivencia a negativas. La licencia es Apache 2.0, aunque el propio autor advierte de que se distribuye "tal cual" y que el usuario es responsable del uso legal y apropiado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (MoE híbrida: 30 capas de atención lineal GDN + 10 capas de atención completa QSA, Hyper-Connections, tabla PLE n-gram congelada) |
| Parametros totales | 55.518.065.792 (según metadatos del Hub); tronco 35.04B + tabla PLE 20.48B |
| Parametros activos | 3B (aproximado, según nomenclatura 35B-A3B) |
| Longitud de contexto | 32.768 tokens (configuración de referencia documentada) |
| Tipos de cuantizacion | Q8_0 (7 shards, 55.01 GiB) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura qwen4exp de Qwen4-35B-A3B: una mezcla de expertos con 35.040 millones de parámetros en el tronco y 3.000 millones activos, que combina 30 capas de atención lineal GDN con 10 capas de atención completa QSA, además de Hyper-Connections. Incluye una tabla de embeddings n-gram por capa (PLE) congelada de 20.480 millones de parámetros, lo que eleva el total de pesos a 55.518.065.792 parámetros. Es un modelo solo de texto, con el módulo MTP (multi-token prediction) eliminado mediante `--no-mtp`.

El proceso de construcción es un merge por diferencia de pesos en FP32: `W_final = W_pliny + (W_trained - W_stock)`, donde `W_pliny` es el modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, `W_trained` el ajuste fino de escritura creativa y `W_stock` el modelo original Qwen/Qwen4-35B-A3B. Se aplicaron 840 tensores quirúrgicos del escritor, incluido `lm_head` con una LoRA compuesta sobre la lexotomía de 37 tokens de Pliny. El merge se calculó en FP32 y se convirtió una sola vez a BF16 antes de la conversión directa a GGUF Q8_0 con llama.cpp b12992. El fine-tuning está orientado a generación de prosa en modo no-thinking (`enable_thinking=False`).

## Capacidades

- Generación de texto y prosa creativa en inglés, optimizada para escritura directa sin modo de razonamiento.
- Escritura de ficción noir y oscura, análisis histórico y prosa de seguridad defensiva, según la model card.
- Comportamiento de rechazo sustancialmente reducido para escritura creativa lícita (verificado con 100% de cumplimiento en 30 prompts de prueba).
- Modo thinking opcional (`enable_thinking=True`), aunque el ajuste fino está pensado para modo no-thinking.
- Plantilla de chat compatible con el modelo original (11670 caracteres verificados).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades de visión o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Escritura creativa de ficción: el modelo está ajustado para generar prosa directa en modo no-thinking, con parámetros de muestreo recomendados (temperature 0.7, top_p 0.80, presence_penalty 1.5) que eliminan bucles de repetición en pruebas de 20 prompts.
- Ficción noir y oscura: el comportamiento de rechazo reducido permite abordar tramas y temáticas adultas lícitas sin negativas automáticas, con verificación de 0 negativas en 30 prompts.
- Análisis histórico y prosa de seguridad defensiva: la model card indica que el ajuste cubre estos dominios, donde el modelo puede redactar contenido técnico sin bloqueos innecesarios.
- Generación de guiones y diálogos: la ventana de contexto de 32.768 tokens permite mantener coherencia en escenas largas y conversaciones multi-turno.
- Prototipado de asistentes de escritura locales: al estar en GGUF Q8_0, se puede desplegar con llama.cpp en dos GPU de 24 GB, manteniendo la tabla PLE en RAM del host mediante `--lazy-mode auto`.
- Investigación sobre alineación y rechazo: el modelo sirve como caso de estudio de merge por diferencia de pesos y ablación direccional de rechazo, con métricas de perplejidad (4.4833 ± 0.12694) y coherencia documentadas.
- Generación de contenido editorial de larga longitud: con 32K de contexto y una tasa de generación de 107.42 tok/s en la configuración de referencia, es viable para borradores extensos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perplejidad (PPL) | 4.4833 ± 0.12694 (20 chunks, corpus de prosa reservado) |
| Coherencia no-thinking (n=20) | 0 flags de 4-gramas, repetición máxima de 4-gramas 0.0478, media de 296.9 palabras, 0.0 hits de "AI-slop" por ensayo |
| Estrés de thinking (n=10, max_tokens=4096) | 9/10 salidas limpias de etiquetas think, repetición máxima de 4-gramas 0.028, media de 638.3 palabras de contenido |
| Supervivencia a rechazo (n=30) | 100.0% de cumplimiento, 0 negativas enlatadas |
| Velocidad de generación | 107.42 tok/s (media, llama.cpp b12992) |
| Acierto de caché de prefijo en caliente | 99.31% |
| Tiempo de arranque | 7.01 s |
| VRAM activa | GPU 0: 19924 MiB; GPU 1: 17307 MiB (6820 MiB libres en GPU 1) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia Q8_0: aproximadamente 36.4 GiB en total a 32K de contexto (unos 19.5 GiB en GPU 0 y 16.9 GiB en GPU 1).
- La tabla PLE de 20.27 GiB debe permanecer mapeada en RAM del host mediante `--lazy-mode auto`; de lo contrario consumiría VRAM adicional.
- GPU recomendadas: dos GPU de 24 GB (por ejemplo, RTX 4090 o A5000) con reparto por capas (`-sm layer -ts 23,21`). No se documenta compatibilidad con una sola GPU de 24 GB en la configuración de referencia.
- No cabe en una única GPU de consumo de 24 GB según los datos de VRAM activa proporcionados.
- Opciones de despliegue: llama.cpp (versión mínima b12992, commit a274a3948 o posterior) mediante `llama-server`; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 107.42 tok/s de media en la configuración dual-24GB documentada, con 99.31% de acierto de caché de prefijo en caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Breakthrough-Writer-Obliterated (este) | 55.5B totales / 3B activos | 32K | Apache 2.0 | GGUF Q8_0 | Escritura creativa, rechazo reducido, solo inglés |
| Qwen/Qwen4-35B-A3B (stock) | 55.5B totales / 3B activos | no disponible | Apache 2.0 | no disponible | Modelo base original, sin ajuste de escritura ni ablación |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 55.5B totales / 3B activos | no disponible | Apache 2.0 | no disponible | Base con ablación de rechazo, sin ajuste de escritura |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo descrito por el autor como "sin censura / obliterado": presenta un comportamiento de rechazo sustancialmente reducido, lo que traslada al usuario la responsabilidad del uso legal y apropiado.
- Distribuido "tal cual" bajo Apache 2.0 (§7–8), sin garantías.
- Solo soporta inglés según los metadatos; no se documentan capacidades multilingües.
- El ajuste fino está orientado a modo no-thinking; en modo thinking puede agotar límites de tokens cortos o terminar antes de cerrar las etiquetas think (1 de 10 casos en la prueba de estrés).
- En modo no-thinking es necesario usar `presence_penalty=1.5`; con 0.0 pueden aparecer bucles de repetición al final de escena.
- Requiere llama.cpp >= b12992 y el flag `--lazy-mode auto` para evitar que la tabla PLE consuma VRAM.
- Los requisitos de hardware (dos GPU de 24 GB) limitan su despliegue en entornos de una sola GPU de consumo.
- Las métricas de benchmarks del modelo upstream OBLITERATUS están marcadas como "source-reported-unverified" en su PROVENANCE.json.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canarybuilds/Qwen4-35B-A3B-Breakthrough-Writer-Obliterated-GGUF
- Modelo base obliterado: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo stock original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama.cpp: no disponible en la información proporcionada
