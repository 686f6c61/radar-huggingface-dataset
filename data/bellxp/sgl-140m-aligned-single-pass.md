# BellXP/sgl-140m-aligned-single-pass

## Resumen

`sgl-140m-aligned-single-pass` es un modelo de lenguaje de 143,1 millones de parametros desarrollado por BellXP como referencia controlada dentro de la familia Sphere Gated Loop (SGL). Se trata de un transformer de 6 capas y `d_model = 768` entrenado en modo single-pass (`T = 1`, `bypass = false`), es decir, sin bucle recurrente activo, pensado como linea base para comparar arquitecturas de transformers con bucles (looped transformers) frente a un transformer convencional con el mismo presupuesto de computo y datos.

El modelo se entrena sobre 11,2B tokens del dataset `fineweb_edu_100BT-shuffled` y comparte configuracion exacta con su hermano `sgl-140m-aligned-flatloop`: ReLU² MLP, QK-norm, residuales de valor con compuerta alternados, endpoints de esfera sin pesos y embeddings atados. Su interes es principalmente de investigacion: permite aislar el efecto del bucle y de los mecanismos de compuerta comparando contra variantes con `loop_times > 1`.

Con un contexto de 2048 tokens, tokenizer BPE propio de 32.768 entradas y licencia MIT, es un modelo pequeno y ligero (repo de 0,3 GB) orientado a experimentacion en entornos academicos y de prototipado, no a produccion de alta calidad. No dispone de descargas ni likes en Hugging Face en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (looped transformer, single-pass `T = 1`) |
| Parametros totales | 143.142.144 (embeddings y LM head atados; incluye 3 tablas de value-residual) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (RoPE, `theta = 50.000`) |
| Tipos de cuantizacion | no disponible (pesos almacenados en `bfloat16`) |
| Idiomas soportados | no disponible (entrenado sobre `fineweb_edu_100BT-shuffled`, predominantemente ingles) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`model.safetensors`, `bfloat16`) |

## Arquitectura y entrenamiento

El backbone es un transformer decoder-only de 6 capas con `d_model = 768`, 6 cabezas de atencion de dimension 128 (MHA) y QK-norm. La MLP usa activacion ReLU² con `intermediate_size = 3072`. Incorpora residuales de valor con compuerta en las capas alternas (capas 1, 3 y 5) con 128 canales de compuerta, endpoints de esfera sin pesos (`emb_norm` y `final_norm`, `rms_norm_eps = 1e-5`) y embeddings atados con la LM head. La codificacion posicional es RoPE con `theta = 50.000` y contexto de 2048 tokens.

El entrenamiento cubre 21.362 pasos con batch de 256 × 2048, lo que suma 11,2B tokens. Usa AdamW con `lr = 6e-3` y schedule coseno (1.000 pasos de warmup), inicializacion `scaled-zero` y precision `bf16`. El tokenizer es Parcae BPE con vocabulario de 32.768 entradas. El modelo se define como referencia single-pass: el bucle esta desactivado (`loop_times = 1`, `bypass = false`), de modo que la profundidad efectiva es la de las 6 capas. La model card advierte que empujar la profundidad en inferencia (`K >= 2`) hace divergir la perdida (CE >= 7,5 nats), comportamiento esperado para un modelo `T = 1`.

## Capacidades

- Generacion de texto autoregresiva en ingles (dataset FineWeb-Edu).
- Razonamiento basico y respuesta a tareas de conocimiento general a nivel de modelo de 140M.
- Modelo de referencia para experimentos de arquitectura: comparacion single-pass frente a variantes con bucle.
- Soporte de `trust_remote_code` con codigo custom (`sgl.model.Model`), verificado con diferencia maxima absoluta de 0.0 frente al checkpoint nativo.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues no documentadas; el corpus de entrenamiento es fundamentalmente angloparlante.

## Casos de uso

- Investigacion en arquitecturas looped transformer: sirve como linea base controlada para medir la ganancia (o perdida) de anadir bucles recurrentes con el mismo presupuesto de tokens y parametros.
- Ablacion de mecanismos de compuerta: al incluir residuales de valor con compuerta alternados, permite aislar su contribucion frente a variantes sin compuerta.
- Reproducibilidad de experimentos academicos: el checkpoint, la configuracion y el protocolo de entrenamiento estan documentados con detalle (pasos, learning rate, inicializacion), lo que facilita replicar resultados.
- Prototipado de pipelines de evaluacion `lm_eval`: el modelo es pequeno y rapido de cargar, util para validar harness de evaluacion zero-shot antes de escalar a modelos mayores.
- Generacion de texto de bajo coste en entornos con recursos limitados: 143M parametros en `bf16` caben en cualquier GPU consumer y permiten inferencia en CPU con holgura.
- Docencia y divulgacion: ejemplo didactico de transformer decoder-only con innovaciones arquitectonicas (QK-norm, ReLU², endpoints sin pesos) sobre el que explicar tecnicas modernas de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Teacher-forced val CE (`K = 1`, 4.096 secuencias) | 3,0798 nats (PPL 21,75) |
| ARLoop BestFit-2049 primary val PPL (reconstruido) | 23,19 (CE 3,1439) |
| Media zero-shot en 10 tareas (`lm_eval`, `--prepend-bos`) | 38,93 |
| Push de profundidad no entrenado (`K >= 2`) | Diverge (CE >= 7,5 nats) |

La model card menciona como referencia el PreNormLoop `R=1` publicado por ARLoop con PPL 18,37, atribuyendo la diferencia a variaciones de formato de entrenamiento y BestFit-BOS. No se detallan los resultados por tarea individual del conjunto de 10 tareas zero-shot.

## Requisitos de hardware

- VRAM estimada en `bfloat16`: aproximadamente 0,3 GB de pesos, mas overhead de activaciones y cache KV; holgadamente por debajo de 2 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con soporte `bf16` (RTX 30xx/40xx, A100, H100); tambien funciona en GPUs mas antiguas en `fp16` o `fp32`.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 2 GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el codigo custom `sgl.model.Model`); compatible con frameworks que acepten pesos `safetensors` y arquitectura custom, aunque vLLM, llama.cpp, Ollama y TGI requeririan conversion y soporte especifico de la arquitectura, no documentado.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera inferencia de baja latencia en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `BellXP/sgl-140m-aligned-single-pass` | 143,1M | 2048 | MIT | Hugging Face (0 descargas) | Referencia single-pass de la familia SGL |
| `BellXP/sgl-140m-aligned-flatloop` | ~140M | 2048 | MIT | Hugging Face | Variante con bucle de la misma familia y mismo protocolo |
| ARLoop PreNormLoop `R=1` (referencia publicada) | ~140M | no disponible | no disponible | no disponible | PPL publicada de 18,37 en protocolo BestFit-2049 |
| GPT-2 small (referencia de tamano) | 124M | 1024 | MIT | Amplia | Modelo generalista de tamano comparable |

La comparacion mas directa es con las variantes de la propia familia SGL; frente a modelos generalistas de tamano similar como GPT-2 small, este checkpoint esta orientado a investigacion arquitectonica y no a calidad de generacion.

## Limitaciones y advertencias

- Modelo de investigacion: su proposito es servir de referencia controlada, no competir en calidad de generacion con modelos generalistas.
- Entrenado sobre `fineweb_edu_100BT-shuffled`, con sesgo hacia contenido educativo en ingles; rendimiento en otros idiomas no documentado.
- Riesgo elevado de alucinacion y errores factuales por su tamano reducido (143M) y presupuesto de entrenamiento limitado (11,2B tokens).
- La profundidad no puede incrementarse en inferencia: `K >= 2` diverge, por lo que no debe usarse como modelo looped.
- Requiere `trust_remote_code=True` y codigo custom (`sgl.model.Model`); auditar el codigo antes de desplegarlo en entornos de produccion.
- Sin datos publicados de sesgos, evaluaciones de seguridad ni resultados por tarea; la unica metrica agregada es la media zero-shot de 38,93.
- Licencia MIT permite uso comercial, pero la ausencia de evaluaciones de calidad y seguridad desaconseja su uso en produccion sin validacion adicional.
- Cero descargas y cero likes en Hugging Face: no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BellXP/sgl-140m-aligned-single-pass
- Variante de la familia (referencia en la model card): `BellXP/sgl-140m-aligned-flatloop`
- Dataset de entrenamiento: `fineweb_edu_100BT-shuffled` (FineWeb-Edu)
- Referencia ARLoop (PreNormLoop, citada en la model card): no disponible como enlace directo en la informacion proporcionada
