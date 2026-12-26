# Murari0817/Orion

## Resumen
Orion es un modelo de lenguaje decoder-only de 113,3 millones de parámetros desarrollado por Murari0817 y publicado en Hugging Face bajo licencia Apache 2.0. Su rasgo distintivo es que se ha preentrenado desde cero —sin ajuste fino posterior, sin fusiones de checkpoints y sin destilación de otro modelo— sobre 5,60 mil millones de tokens, lo que lo convierte en un caso poco habitual de "small language model" con trazabilidad completa del entrenamiento.

La arquitectura sigue el esquema del transformer denso de Qwen3: 14 capas, anchura de 768, 12 cabezas de atención con 4 cabezas KV (GQA), RMSNorm pre-norm, RoPE con theta 500000, QK-norm y SwiGLU sin sesgos, con embeddings atados y un vocabulario de 32 768 tokens. El contexto declarado es de 4096 tokens, aunque el entrenamiento se hizo principalmente a 1024 tokens y solo el último 5 % de los tokens se procesó con la ventana completa de 4096.

El modelo resulta relevante para quienes investigan el entrenamiento desde cero de modelos pequeños, el uso del optimizador Muon en lugar de AdamW convencional y la inclusión de idiomas indios (hindi, bengalí, tamil y odia) en la mezcla de datos. Su tamaño permite ejecutarlo en hardware de consumo y experimentar con él sin infraestructura de nivel empresarial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (layout Qwen3): pre-norm RMSNorm, GQA, RoPE con theta 500000, QK-norm, SwiGLU, sin sesgos |
| Parametros totales | 113.270.272 (embeddings atados) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (entrenado a 1024 durante el 95 % de los tokens) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en safetensors y ONNX; no se declaran cuantizaciones concretas) |
| Idiomas soportados | Inglés, indio (hindi, bengalí, tamil, odia) y código; no se publica lista formal de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento
Orion es un transformer denso de 14 capas con anchura 768, 12 cabezas de atención y 4 cabezas KV, configurado en el layout `Qwen3` de la librería `transformers`. Emplea RMSNorm en posición pre-norm, atención con GQA, RoPE con theta 500000, QK-norm para estabilizar la atención, activación SwiGLU y eliminación de sesgos en las proyecciones lineales. Los embeddings están atados, de modo que los 113,3 M de parámetros corresponden al total con matriz de entrada y salida compartidas. El vocabulario es de 32 768 tokens.

El entrenamiento consumió 5,60 mil millones de tokens en dos fases: una mezcla inicial de 2 B de tokens con web, datos sintéticos, código, matemáticas y texto en hindi, bengalí, tamil y odia; a continuación, una continuación sobre esa misma mezcla más 2 B de tokens de FineWeb-Edu y FineMath. El optimizador declarado es Muon (Muon para matrices más AdamW para el resto) con un schedule WSD (warmup-stable-decay). No se menciona RLHF ni DPO. El código de entrenamiento original (`model.py`, `train.py`, `run_cfg.json`) y el checkpoint sin procesar están incluidos en la carpeta `training/` del repositorio, lo que facilita la reproducibilidad.

## Capacidades
- Generación de texto en inglés y lenguas indias incluidas en la mezcla de datos (hindi, bengalí, tamil, odia).
- Generación de código y contenido matemático básico, aprovechando la presencia de código y FineMath durante el preentrenamiento.
- Continuación de secuencias y prompts de contexto medio-largo gracias a una ventana declarada de 4096 tokens, si bien el modelo estuvo expuesto a esa longitud solo en el tramo final del entrenamiento.
- Razonamiento y matemáticas de nivel básico, sin capa de instrucción explícita (el modelo es base, no instruct).
- Soporte de tool calling / function calling: no disponible (no se declara ni se entrena para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso
- Investigación en entrenamiento desde cero: el repositorio incluye `model.py`, `train.py` y `run_cfg.json`, por lo que se puede reproducir la receta con Muon y el schedule WSD sobre 5,6 B de tokens y comparar curvas de pérdida frente a AdamW.
- Banchmark de arquitecturas: la configuración `Qwen3` a escala de 113 M permite contrastar el efecto de GQA, QK-norm y RoPE con theta 500000 frente a configuraciones más clásicas sin reentrenar desde cero por falta de recursos.
- Demo educativa de modelos de lenguaje: su tamaño (1,9 GB el repositorio completo, probablemente menos en FP16/BF16) y su licencia Apache 2.0 permiten desplegarlo en una GPU de consumo para ilustrar cómo funciona un transformer decoder-only sin cajas negras.
- Generación de texto en lenguas indias a pequeña escala: la mezcla incluye hindi, bengalí, tamil y odia, de modo que sirve para explorar calidad multilingüe en un modelo de 113 M antes de escalar.
- Prototipado de pipelines de inferencia con `text-generation-inference` y endpoints compatibles, aprovechando los tags `transformers` y `onnx` para validar exportaciones a ONNX y despliegue en TGI.
- Elaboración de modelos base para posteriores ajustes: al ser un modelo preentrenado puro, es un punto de partida limpio para aplicar después SFT o DPO propio sin heredar sesgos de un checkpoint ya instruido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en BF16/FP16: alrededor de 0,45 GB de activaciones de pesos (113 M × 2 bytes ≈ 226 MB) más overhead de contexto y KV cache; el repositorio ocupa 1,9 GB porque incluye ONNX, checkpoint bruto y código de entrenamiento.
- Con cuantización a 8 bits bajaría a ~120 MB y a 4 bits a ~60 MB de pesos, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: por tamaño, cabe en RTX 2060/3060/4060, RTX 4080/4090 y también en GPUs profesionales como A10, A100 o H100 para ejecuciones por lotes.
- Cabe holgadamente en cualquier GPU de consumo (incluso en iGPU con llama.cpp o en CPU con cuantización GGUF), con contexto 4096 el KV cache es mínimo (14 capas × 4 cabezas KV × 768/12 × 2 × 4096 × 2 bytes ≈ 28 MB en FP16).
- Opciones de despliegue: `transformers` (referencia declarada), `text-generation-inference` (tag `text-generation-inference`), ONNX Runtime (tag `onnx`), y añadiendo una conversión propia a GGUF podría usarse en llama.cpp y Ollama; el autor no publica artefactos GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| Orion (Murari0817) | 113 M | 4096 | Apache 2.0 | safetensors, ONNX | No disponible |
| Qwen2.5-0.5B / Qwen3 pequeños | ~500 M a 1 B | 32768+ | Apache 2.0 (series open) | safetensors, GGUF, ONNX | Benchmarks oficiales Qwen |
| SmolLM2-135M (Hugging Face) | 135 M | 8192 | Apache 2.0 | safetensors, GGUF | Benchmarks publicados por HF |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | safetensors, ONNX | Benchmarks históricos |

Todos los modelos de la comparativa son transformers densos de escala similar. Orion se diferencia por incluir entrenamiento multilingüe con lenguas indias y por usar Muon y QK-norm (la mayoría de los 100-135 M clásicos no usan GQA ni QK-norm). No hay benchmarks comparables publicados para Orion, por lo que la decisión entre estos modelos debe basarse en licencia, ventana de contexto y disponibilidad de cuantizaciones, no en métricas.

## Limitaciones y advertencias
- El modelo es base (no instruct): no está ajustado con RLHF ni DPO, por lo que no sigue instrucciones y requiere prompts de continuación o ajuste fino posterior.
- Ventana de contexto de facto menor de lo declarado: aunque soporta 4096 tokens, solo el último 5 % de los tokens de entrenamiento se procesó con esa longitud, por lo que la calidad con contextos largos puede degradarse notablemente.
- Riesgo de alucinación alto propio de modelos de 113 M parámetros entrenados con 5,6 B de tokens: conoce menos que un modelo de 500 M o 1 B, y la generación de código y matemáticas será limitada.
- Sesgos: el autor no publica análisis de sesgos, ni composición exacta de la mezcla web; los datos en lenguas indias pueden ser escasos y estar desbalanceados frente al inglés.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios, pero al ser un modelo base, el riesgo de salidas incorrectas se traslada a quien lo despliega.
- Estado de madurez: 91 descargas y 0 likes en el momento de la ficha, creado el 20 de diciembre de 2026, con última actualización el 25 de diciembre de 2026; es un modelo de investigación reciente, sin comunidad que lo valide.
- El tag `region:us` y la carpeta `training/` con el checkpoint bruto sugieren un uso pensado para experimentación, no para producción.

## Enlaces
- Hugging Face: https://huggingface.co/Murari0817/Orion
- No se han encontrado otros enlaces (paper, blog, repositorio independiente ni demo) en la información disponible.
