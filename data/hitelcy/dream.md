# Hitelcy/DREAM

## Resumen

DREAM es un modelo de lenguaje de arquitectura propia desarrollado por Hitelcy (bajo el proyecto "Lumen"), publicado en diciembre de 2026 con licencia Apache 2.0. No es un transformer convencional: combina 20 bloques de mezcladores de estado gated-delta (state-space) con 4 capas de atención de ventana deslizante, lo que le da un estado de contexto de tamano fijo y capacidad de recall preciso en ventanas locales. El modelo base tiene 578.803.205 parámetros (d_model 1.280, 24 bloques, SwiGLU con hidden 3.413 y embeddings BPE a nivel de byte de 32.000 tokens).

Su rasgo diferencial es un "adjuster" que permite crecer o encoger el modelo y el contexto durante la inferencia, junto con un mecanismo de niveles de "thinking" (0 a 4) que el propio modelo elige. El primer entrenamiento real (run-1b-1, 1.000 millones de tokens sobre 2xT4 en Kaggle) estaba en curso en el momento de publicar la model card, con un objetivo posterior de 5.000 millones de tokens y una ventana de contexto objetivo de 2 millones de tokens. Es un proyecto de investigación abierto, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 20 bloques gated-delta state mixer + 4 bloques de atención de ventana deslizante (ventana 512; capa 11 con ventana 2.048) |
| Parametros totales | 578.803.205 (~578,8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Objetivo de 2M tokens entrenado por chunks con state carry; ventana de atención local de 512/2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en fp32 en formato `.dream`; autocast fp16 en proyecciones, atención y lm_head) |
| Idiomas soportados | no disponible (entrenado solo con FineWeb-Edu en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.dream` (fp32 con zlib, momentos del optimizador int8 por bloques); también se publican checkpoints en HF |

## Arquitectura y entrenamiento

La arquitectura es un híbrido entre mezcladores de estado gated-delta (estilo Mamba/linear attention) y atención de ventana deslizante. Los 20 bloques de state mixer llevan el contexto con un estado de tamano fijo (16 cabezas x 80), mientras que los 4 bloques de atención (uno cada 6 capas, ventana 512 salvo la capa 11 con 2.048) aportan recall preciso. El feed-forward es SwiGLU con hidden 3.413 y los embeddings están atados (tied) con un tokenizador BPE híbrido byte-level de 32.000 tokens. La implementación usa gated-delta por chunks WY-style (chunk 128, matmuls en fp16, solve/decay en fp32) con checkpointing de gradientes por bloque.

El entrenamiento usa únicamente FineWeb-Edu sample-10BT (14 shards parquet, 28,5 GB) con predicción de siguiente token, sin dataset de asistente ni RLHF/DPO. La run-1b-1 (1.000 millones de tokens, 262.144 tokens/step, 3.814 steps, warmup 200 + cosine a 10%, lr 3e-4) se ejecutó sobre 2xT4 DDP en Kaggle. Los niveles de "thinking" (0 a 4, con loops de 1, 2, 3, 4 y 6) están definidos en el diseño, pero la señal de entrenamiento del level-head no está implementada y la primera run usa loops fijos a 0. El adjuster (v0.3) incluye policy head, predictor, verificador en sandbox con margen, closures de commit/rollback y presupuesto `max_progressive_parameters`; las operaciones estructurales (ADD_BLOCK, CLONE, WIDEN, NARROW) están codificadas pero desactivadas hasta reconstruir el optimizador/DDP por nombre.

## Capacidades

- Generación de texto autoregresiva con predicción de siguiente token.
- Razonamiento y tool-use: etiquetados como objetivos de diseño (`reasoning`, `tool-use`), pero sin entrenamiento específico ni dataset de asistente en la run actual.
- Niveles de "thinking" 0 a 4 con loops de 1, 2, 3, 4 y 6 iteraciones; el modelo debería elegir el nivel, aunque el level-head aún no se entrena.
- Crecimiento/decrecimiento dinámico de parámetros y contexto en inferencia mediante el adjuster (operaciones SCALE, ZERO, NORM_CLIP y PATCH activas por defecto).
- Contexto largo por chunks con state carry, con objetivo de 2M tokens.
- Capacidades multilingües: no disponibles (entrenamiento solo en inglés).
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Investigación en arquitecturas híbridas state-space/atención: el modelo sirve como banco de pruebas reproducible para comparar mezcladores gated-delta frente a atención pura en tareas de recall y contexto largo, con código de paridad numérica incluido.
- Experimentos de contexto largo: el mecanismo de state carry por chunks permite estudiar degradación de memoria y coste computacional al escalar hasta el objetivo de 2M tokens sin recalcular toda la secuencia.
- Pruebas de crecimiento dinámico en inferencia: el adjuster con operaciones SCALE/ZERO/NORM_CLIP/PATCH y presupuesto `max_progressive_parameters` permite investigar adaptación en tiempo de ejecución y política de rollback ante degradación.
- Prototipado de formatos y optimizadores propios: el formato `.dream` (fp32 zlib + momentos int8) y el optimizador `dream_rust` (AdamW con momentos bf16) son útiles para validar pipelines de entrenamiento alternativos en hardware modesto (2xT4).
- Educación y divulgación técnica: al ser un proyecto abierto con código, tests de paridad y logs de entrenamiento, sirve para demostrar el ciclo completo de diseño, implementación y entrenamiento de un LM desde cero.
- Reproducción de bajo coste en Kaggle: la run completa cabe en 2xT4 con ~7,23 GB de VRAM a seq 4096, lo que permite replicar experimentos en entornos gratuitos o de bajo presupuesto.
- Base para fine-tuning posterior: al ser un modelo base de ~579M con licencia Apache 2.0, puede servir como punto de partida para ajustes supervisados una vez completado el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento y verificación: pérdida inicial CE 10,6256 en step 0 y 10,633 en step 1; primeros 15 steps de la run-1b-1 con pérdida de 10,60 a 8,65 y gnorm ~1,8; paridad numpy/torch con errores ~1e-15 y ~1e-8 en forward y ~1e-10 en gradientes; throughput de 12.076 tok/s en el mixer (13,1x sobre el token loop) y 333 tok/s en el modelo completo (12,3 s/step) en 1 T4 a seq 4096 con checkpointing y 7,23 GB de VRAM; ~651 tok/s totales en la run DDP con 2xT4.

## Requisitos de hardware

- VRAM estimada para inferencia: ~7,23 GB en entrenamiento a seq 4096 con checkpointing de gradientes en 1 T4 (fp16 autocast); en inferencia pura con pesos fp32 de ~2,3 GB más estado y KV, el consumo es menor, aunque no se ha medido explícitamente.
- GPU recomendadas: T4 (verificado en Kaggle), A100/H100 para escalar contexto o throughput; RTX 4090 compatible por VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB (RTX 3060 Ti, 3070, 4060 Ti, 4070, 4080, 4090).
- Opciones de despliegue: no hay integración publicada con vLLM, llama.cpp, Ollama o TGI; el modelo usa formato `.dream` propio y código Python/Torch del repositorio.
- Latencia y throughput: 333 tok/s en 1 T4 a seq 4096 (modelo completo, entrenamiento); 387 tok/s mb1 y 499 tok/s mb2 en la versión v0.6; ~651 tok/s totales en 2xT4 DDP. No hay cifras de inferencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Rendimiento |
|---|---|---|---|---|---|
| DREAM (Hitelcy) | 578,8M | Objetivo 2M (atención local 512/2.048) | Híbrida gated-delta + atención ventana | Apache 2.0 | Sin benchmarks publicados |
| Mamba-2 (state-spaces) | ~130M–2,7B | Hasta 16K+ | SSM puro | Apache 2.0 | Benchmarks publicados |
| Qwen2.5-0.5B | 494M | 32.768 | Transformer denso | Apache 2.0 | Benchmarks publicados |
| SmolLM2-360M | 362M | 8.192 | Transformer denso | Apache 2.0 | Benchmarks publicados |

La comparativa es orientativa: DREAM no tiene benchmarks publicados, por lo que no se puede establecer una comparación de rendimiento directa con alternativas de tamano similar. Su principal diferencia es arquitectónica (state mixer híbrido con crecimiento dinámico) y su estado de madurez (entrenamiento en curso, 1B tokens frente a los billones de tokens de los modelos citados).

## Limitaciones y advertencias

- Modelo en entrenamiento activo (run-1b-1, 1B tokens de un objetivo de 5B): la pérdida está en ~8,65 tras los primeros steps, lejos de convergencia; no es apto para uso en producción.
- Sin dataset de asistente, RLHF ni DPO: no está alineado para instrucciones ni conversación; solo predice siguiente token sobre texto crudo de FineWeb-Edu.
- Sesgos conocidos: no documentados, pero hereda los sesgos de FineWeb-Edu (corpus web filtrado en inglés).
- Riesgo de alucinación: alto en su estado actual por el bajo número de tokens entrenados y la ausencia de alineación.
- Idiomas: entrenamiento exclusivamente en inglés; el soporte multilingüe no está verificado ni documentado.
- Niveles de "thinking" y adjuster: el level-head no está entrenado y el adjuster está desactivado en la run actual; las operaciones estructurales (ADD_BLOCK, CLONE, WIDEN, NARROW) no están operativas.
- Formato `.dream` propietario: sin soporte en herramientas estándar de inferencia; requiere el código del repositorio.
- Optimizador `dream_rust`: el crate Rust existe pero no está compilado ni testeado en paridad; la versión activa es la referencia en Python.
- Licencia Apache 2.0: permite uso comercial, pero el estado inmaduro del modelo y la falta de benchmarks desaconsejan cualquier despliegue productivo.
- Contexto objetivo de 2M tokens: solo entrenado por chunks; los tokens de resumen de memoria larga son solo configuración, sin verificación publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Hitelcy/DREAM
- Dataset FineWeb-Edu 10BT raw (Kaggle): https://www.kaggle.com/datasets/nnajilumenchristi/fineweb-edu-10bt-raw
- Notebook de entrenamiento (Kaggle): https://www.kaggle.com/nnajilumenchristi/dream-train
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
