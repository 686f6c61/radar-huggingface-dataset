# 1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF-loom

## Resumen

Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF-loom es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF sin modificar `1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF`, en su cuantización Q8_0. El modelo subyacente es un merge de dominios "16 en 1" derivado de Qwen3.5 con 0,8B de parámetros, lo que lo sitúa en la categoría de modelos pequeños orientados a inferencia local.

El autor, 1bit-MONSTER, publica el paquete con orientación específica a hardware AMD: se generó en un Ryzen AI Max+ 395 "Strix Halo" (gfx1151) mediante el flujo `loom-skills` y se validó también en una Radeon RX 9070 XT (gfx1201). La relevancia radica en que Loom es una pila de inferencia nativa para GPUs AMD vía ROCm/HIP, un terreno históricamente menos cubierto que CUDA; el paquete incluye programas ya compilados y mediciones de rendimiento reproducibles.

El repositorio es muy reciente (diciembre de 2026), con 61 descargas y sin likes. La model card no documenta datos de entrenamiento, idiomas ni benchmarks de calidad estándar; la información disponible se centra en el motor de ejecución y en métricas de cuantización.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer), con merge de dominios "16 en 1"; detalles internos no disponibles |
| Parametros totales | 0,8B (según nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el sweep de rendimiento del motor mide hasta 32.768 tokens de prompt |
| Tipos de cuantizacion | Q8_0 (paquete principal); el GGUF base publica además BF16 y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0) empaquetado como Loom (`.loom` + `model.json`); 833.594.240 bytes con SHA256 `1b2f4582b29d443d02b82147ef39d431630125a5dd1aa44adda313ebb9fa891f` |
| Runtime | Loom / `loom-serve` (`hrx-loom==0.3.0` en Strix Halo, 0.2.0 en Radeon) |
| Backends ROCm | gfx1151 (Strix Halo) y gfx1201 (Radeon RX 9070 XT) |

## Arquitectura y entrenamiento

No se dispone de información sobre el entrenamiento del modelo base ni del merge de dominios: la model card no documenta número de tokens, composición del dataset, ni si hubo RLHF o DPO. Por el nombre del repositorio, se trata de una fusión de 16 dominios sobre Qwen3.5 en su variante de 0,8B parámetros; el procedimiento de merge y las fuentes de cada dominio no están disponibles.

La innovación destacable de este repositorio no está en el modelo sino en el empaquetado: un build Loom generado con el flujo `loom-skills` que usa vistas nativas sobre las proyecciones fusionadas y activaciones en coma flotante (`ACT_Q8=0`, registrado como `decode.mv.act_q8` en los overrides del generador). El paquete expone un servidor compatible con la API de `chat/completions` de OpenAI, con control de modo razonamiento mediante la etiqueta de parámetro `enable_thinking`, y opciones de motor como `--pool_backing=fixed` (reserva fija del pool de memoria) y `completion_spin_ns=4294967295` (espera activa para completions de GPU). Las mediciones se realizaron con MTP (multi-token prediction) desactivado.

## Capacidades

- Generación de texto conversacional en formato chat mediante servidor compatible con la API de OpenAI (`/v1/chat/completions`).
- Modo razonamiento opcional controlable por petición con `enable_thinking` (en los ejemplos de la card se desactiva).
- Especialización por dominios derivada de un merge de 16 dominios sobre Qwen3.5; el detalle de qué dominios cubre no está disponible.
- Ejecución en GPU AMD (ROCm) mediante Loom, con concurrencia verificada: 4 flujos simultáneos midieron 814,8 tokens/s agregados en la Radeon RX 9070 XT.
- Tool calling: la model card indica explícitamente que en Strix Halo el tool calling y los flujos concurrentes "permanecen sin verificar", aunque la API expuesta es compatible con el estándar de OpenAI.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Visión, audio y otras modalidades: no disponibles.

## Casos de uso

- Asistente local de baja latencia en estaciones de trabajo AMD: con 0,8B parámetros y Q8_0 (833 MB), el modelo cabe holgadamente en la memoria unificada de un Strix Halo o en la VRAM de una Radeon RX 9070 XT, y el servidor ofrece 211–462 tokens/s de decodificación según GPU, suficiente para chat interactivo local sin dependencia de nube.
- Clasificación y reescritura por dominios en pipelines batch: el merge de 16 dominios apunta a tareas heterogeneous; un uso razonable es el procesamiento por lotes de prompts cortos con 8 workers y pool fijo (`--pool_backing=fixed`), aprovechando la espera activa de completions para maximizar ocupación de GPU.
- Generación asistida en IDE o editor con backend AMD: el modelo sirve como autocompletado o chat lateral en entornos donde no hay GPU NVIDIA, usando `loom-serve` como endpoint OpenAI-compatible al que apuntar extensiones existentes.
- Servicio multiusuario ligero en una sola GPU: la prueba de 4 flujos en paralelo con ~2K tokens de prompt por petición alcanzó 814,8 tokens/s agregados, lo que permite atender a varios usuarios simultáneos en entornos de laboratorio o intranet.
- Prototipado de agentes en hardware ROCm: aunque el tool calling no está verificado en Strix Halo, la API compatible con OpenAI y el modo razonamiento conmutables permiten experimentar con flujos de varios pasos y comparar con backends CUDA en condiciones controladas.
- Investigación en cuantización y fidelidad numérica: el repositorio publica comparativas BF16 / Q8_0 / Q4_K_M frente a la referencia F32 con `llama-perplexity --kl-divergence` sobre WikiText-2, por lo que es un caso útil para estudiar el impacto de cuantizaciones en modelos pequeños sobre GPU AMD.
- Evaluación de la pila Loom como alternativa a llama.cpp/vLLM en ROCm: el paquete incluye protocolo de medición detallado (cuatro rondas intercaladas, medianas, prefill y decode separados), lo que lo hace apropiado para benchmarks comparativos de motores de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las mediciones publicadas son del motor de inferencia y de fidelidad de cuantización.

**Motor en Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Q8_0, MTP off, mediana de cuatro rondas:**

| Backend | Decode tokens/s | Prefill proxy (tokens/s) |
|---|---:|---:|
| Direct loom-serve | 211,58 | 13.229 |
| 1bit serve con override Loom | 211,02 | 13.136 |
| 1bit serve con HRX | 198,77 | 4.202 |

**Motor en Radeon RX 9070 XT (gfx1201), Q8_0, MTP off, mediana de cuatro rondas:**

| Backend | Decode tokens/s | Prefill proxy (tokens/s) |
|---|---:|---:|
| Direct loom-serve | 462,47 | 34.696 |
| 1bit serve con override Loom | 463,83 | 34.558 |

**Barrido de contexto en Radeon RX 9070 XT (direct `loom-serve` 0.2.0, `--parameter_mode=preload`, mediana de tres peticiones en caliente):**

| Tokens de prompt | Decode tokens/s | Prefill proxy tokens/s |
|---:|---:|---:|
| 64 | 453,4 | 11.599 |
| 1.024 | 444,9 | 38.277 |
| 2.048 | 432,4 | 38.243 |
| 4.096 | 431,1 | 37.275 |
| 8.192 | 406,9 | 34.832 |
| 16.384 | 345,0 | 31.008 |
| 32.768 | 314,5 | 25.396 |

**Fidelidad de cuantización (top-1 coincidente frente a referencia F32, WikiText-2, 2.040 tokens, `llama-perplexity --kl-divergence`):**

| Formato | Bytes | Top-1 igual vs F32 |
|---|---:|---:|
| BF16 | 1.557.664.640 | 99,412% |
| Q8_0 | 833.594.240 | 98,382% |
| Q4_K_M | 547.312.512 | 87,402% |

## Requisitos de hardware

- Peso del modelo: 833.594.240 bytes (≈833 MB) en Q8_0; el checkpoint base también se publica en BF16 (≈1,56 GB) y Q4_K_M (≈547 MB).
- VRAM estimada: no disponible de forma explícita; por tamaño de pesos, Q8_0 cabe en cualquier GPU con ~1,5–2 GB libres incluyendo overhead de runtime, y Q4_K_M en torno a ~1 GB.
- GPU verificadas por el autor: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon RX 9070 XT (gfx1201). El entorno de la segunda prueba es un Ryzen 7 9800X3D con parámetros precargados (`--parameter_mode=preload`).
- GPU NVIDIA (A100, H100, RTX 4090, etc.): no evaluadas en la documentación disponible; el paquete Loom está orientado a ROCm/HIP.
- Consumer GPU: sí, dado el tamaño de los pesos; la evidencia pública es con GPU AMD de escritorio (RX 9070 XT) y APU Strix Halo.
- Opciones de despliegue:
  - `loom-serve` con `hrx-loom==0.3.0` (comando de ejemplo con `--pool_backing=fixed`, `--workers=8` y `completion_spin_ns=4294967295`).
  - `1bit serve` con override Loom o con backend HRX (medido en Strix Halo: 211,02 y 198,77 tokens/s de decode respectivamente).
  - El GGUF subyacente es un checkpoint Q8_0 estándar, por lo que en principio puede cargarse con otras herramientas GGUF; no hay mediciones de ello en la información disponible.
- Latencia y throughput:
  - Strix Halo: 211,58 tokens/s decode, 13.229 tokens/s de prefill proxy (loom-serve directo).
  - RX 9070 XT: 462,47 tokens/s decode, 34.696 tokens/s de prefill proxy; 4 flujos concurrentes: 814,8 tokens/s agregados.
  - Escalado con contexto en RX 9070 XT: de 453,4 tokens/s a 64 tokens de prompt hasta 314,5 tokens/s a 32.768 tokens.
- Condiciones de medida: cuatro rondas intercaladas, decodes secuenciales de 128 tokens, dos prompts de 2.188 tokens, MTP off; el prefill incluye overhead del servidor.

## Comparativa con modelos similares

No hay datos de rendimiento de calidad (benchmarks) para comparar frente a alternativas. Comparativa estructural con modelos cercanos en tamaño, basada solo en la información disponible:

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF-loom | 0,8B | no disponible en la card (sweep hasta 32K en motor) | Apache 2.0 | Paquete Loom para ROCm; mediciones de motor en Strix Halo y RX 9070 XT |
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF | 0,8B | no disponible | Apache 2.0 | Checkpoint base GGUF sin paquete; métricas de cuantización publicadas |
| Qwen3.5 (variante base 0,8B) | 0,8B | no disponible en el material | no disponible en el material | Modelo del que deriva el merge; specs no incluidas en la ficha del repositorio |
| Otros modelos GGUF de ~0,8B para inferencia local | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- No hay benchmarks de calidad (razonamiento, código, matemáticas, multilingüismo) publicados; no es posible inferir capacidad real a partir de las métricas del motor.
- Tool calling y flujos concurrentes en Strix Halo permanecen sin verificar según el propio autor.
- El barrido hasta 32.768 tokens mide rendimiento, no calidad de respuesta en contexto largo; el autor no hace ninguna afirmación sobre calidad a esa longitud.
- Los datos de entrenamiento, composición del merge y sesgos del modelo no están documentados; no se puede evaluar el riesgo de sesgos ni de alucinaciones.
- Idiomas soportados no declarados; no es recomendable asumir buen rendimiento multilingüe.
- Las pruebas de comparación de texto generado (393/393 posiciones coincidentes frente a HRX) no demuestran igualdad de logits.
- Las mediciones en Strix Halo y en Radeon usan overrides experimentales del motor y, en la Radeon, un build explícito (`418490a38076`); la reproducibilidad depende de esas configuraciones.
- Tamaño reducido (0,8B): previsible menor capacidad en tareas complejas de razonamiento, aunque no hay datos cuantitativos que lo confirmen.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y los términos del modelo base derivado.
- El paquete está ligado a ROCm/Loom; su uso en NVIDIA o CPU no está documentado ni medido.
- Repositorio reciente y con poca adopción (61 descargas, 0 likes): soporte y mantenimiento no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF-loom
- Checkpoint GGUF base: https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF
- Pesos fijados (commit `08cecf3dcc8ec638c22282c8be6f63aa4496e6bc`): https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF/tree/08cecf3dcc8ec638c22282c8be6f63aa4496e6bc
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo `loom-skills`: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
