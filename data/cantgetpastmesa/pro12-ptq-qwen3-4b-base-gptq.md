# cantgetpastmesa/pro12-ptq-Qwen3-4B-Base-gptq

## Resumen

Los checkpoints `pro12-ptq-Qwen3-4B-Base-gptq` son una colección de pesos cuantizados mediante GPTQ (weight-only, W*b*A16) del modelo base `Qwen/Qwen3-4B-Base` de Alibaba. No se trata de un modelo nuevo, sino de un artefacto de investigación producido por el autor `cantgetpastmesa` para el proyecto "Cuantización post-entrenamiento en LLMs densos y Mixture-of-Experts: evaluación comparativa" del curso de Procesamiento de Lenguaje Natural de la Universidad de los Andes (2026).

El repositorio contiene doce configuraciones de cuantización que varían en número de bits (2, 3, 4 y 8), tamaño de grupo (32, 64 y 128) y corpus de calibración (The Pile, C4 en inglés y mC4 en español), con el objetivo de estudiar el impacto de estas decisiones en la calidad del modelo. Es relevante para desarrolladores e investigadores que necesiten reproducir experimentos de cuantización controlados o comparar GPTQ frente a RTN bajo condiciones idénticas.

El modelo subyacente es un transformer denso de 4.000 millones de parámetros con licencia Apache 2.0 y soporte para inglés y español. El formato de los pesos es personalizado (no es el GPTQ estándar de AutoGPTQ ni GPTQModel), por lo que requiere el código del repositorio del autor para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Base) |
| Parametros totales | 4.000 millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ weight-only asimétrico min-max por grupos, sin act-order, un bloque por capa; bits 2, 3, 4 y 8; grupos 32, 64 y 128 |
| Idiomas soportados | en, es |
| Licencia | Apache 2.0 |
| Formato de pesos | `quant.safetensors` (enteros empaquetados + escalas fp16 + zero-points uint8) y `meta.json`; formato personalizado, no compatible con AutoGPTQ |

## Arquitectura y entrenamiento

El modelo base `Qwen3-4B-Base` es un transformer denso de 4.000 millones de parámetros. Sobre él se aplica cuantización post-entrenamiento GPTQ con cuantizador asimétrico min-max por grupos, sin act-order y con un único bloque por capa, de forma que la cuadrícula de escalas y zero-points es idéntica a la de RTN con los mismos bits y grupo. El enrutador de los MoE (irrelevante aquí al ser un modelo denso), el `lm_head` y los embeddings permanecen en bf16.

La calibración emplea 128 secuencias de 2.048 tokens, con la semilla seleccionando las secuencias. Se ofrecen tres corpus: validación de The Pile (`mit-han-lab/pile-val-backup`), C4 en inglés (`allenai/c4`) y mC4 en español. No se proporciona información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos se consideran no disponibles en esta ficha.

## Capacidades

- Generación de texto y modelado de lenguaje en inglés y español (modelo base, sin ajuste instructivo).
- Razonamiento y conocimiento general heredados del modelo base Qwen3-4B-Base.
- Generación de código y matemáticas (capacidades del modelo base, no verificadas en esta ficha).
- No incluye soporte nativo de tool calling ni function calling (es un modelo base, no instruct).
- No incluye modo thinking ni capacidades de visión o audio.
- Multilingüe limitado a inglés y español según la model card.

## Casos de uso

- Investigación en cuantización: reproducir la comparativa GPTQ frente a RTN con bits y grupos idénticos para estudiar el impacto en la calidad, usando las doce configuraciones del repositorio.
- Evaluación de degradación por bits: comparar las variantes de 2, 3, 4 y 8 bits sobre el mismo modelo base para medir la pérdida de perplejidad y capacidades.
- Estudio del efecto del corpus de calibración: contrastar las variantes calibradas con The Pile, C4 inglés y mC4 español para analizar el sesgo lingüístico de la calibración.
- Despliegue en entornos con VRAM limitada: la variante de 2 bits (1,25 GB) permite ejecutar un modelo de 4B en GPUs de gama baja, a costa de calidad.
- Docencia y experimentación académica: servir como material de referencia en cursos de PLN sobre cuantización post-entrenamiento.
- Análisis de formatos de cuantización: estudiar un formato personalizado basado en safetensors con metadatos en `meta.json` frente a los formatos estándar de AutoGPTQ.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según configuración: 1,25 GB (w2g32), 1,53 GB (w3g64), 1,99 GB (w4g64) y 3,72 GB (w8g128), más el modelo base en bf16 para las capas no cuantizadas (el repositorio ocupa 24,4 GB en total).
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM para las variantes de 2 a 4 bits; A100 o H100 para experimentación a mayor escala.
- Cabe en GPU consumer (RTX 3060, RTX 4060, RTX 4090) para las variantes de 2, 3 y 4 bits.
- Opciones de despliegue: únicamente mediante el código del repositorio del autor (`src/inc_rtn_gptq.py`, función `load_quantized`); no es compatible con vLLM, llama.cpp, Ollama ni TGI al usar un formato personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| pro12-ptq-Qwen3-4B-Base-gptq | 4B | no disponible | GPTQ 2/3/4/8 bits | Apache 2.0 | Personalizado (safetensors) |
| Qwen/Qwen3-4B-Base | 4B | no disponible | bf16 | Apache 2.0 | safetensors |
| Qwen3-4B-GPTQ-Int4 (oficial) | 4B | no disponible | GPTQ Int4 | Apache 2.0 | AutoGPTQ |
| Qwen3-4B-GGUF (oficial) | 4B | no disponible | GGUF Q2-Q8 | Apache 2.0 | GGUF |

## Limitaciones y advertencias

- Es un modelo base, no ajustado para instrucciones: no sigue instrucciones ni conversa de forma fiable sin ajuste adicional.
- Formato de pesos personalizado: no se carga con AutoGPTQ, GPTQModel, vLLM ni llama.cpp; requiere el código del repositorio del autor.
- La carga descarga también el modelo base completo, lo que incrementa el espacio en disco y los requisitos de memoria.
- Las variantes de 2 y 3 bits presentan degradación de calidad esperable; no se han publicado métricas que la cuantifiquen.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el formato personalizado limita su integración en pipelines de producción estándar.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cantgetpastmesa/pro12-ptq-Qwen3-4B-Base-gptq
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio del proyecto: https://github.com/cantgetpastmesa/pro12_ptq
- Dataset de calibración The Pile (validación): https://huggingface.co/datasets/mit-han-lab/pile-val-backup
- Dataset C4: https://huggingface.co/datasets/allenai/c4
