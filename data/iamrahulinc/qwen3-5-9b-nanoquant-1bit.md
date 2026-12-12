# iamrahulinc/Qwen3.5-9B-NanoQuant-1bit

## Resumen

Qwen3.5-9B-NanoQuant-1bit es una cuantización extrema a 1 bit por peso del modelo base Qwen/Qwen3.5-9B-Base, desarrollada por iamrahulinc (autor original del método: @dantecomedia) mediante la técnica NanoQuant de cuantización post-entrenamiento. El modelo base es un transformer híbrido que combina capas Gated DeltaNet (atención lineal) con capas de atención completa, y esta versión binariza las 200 capas lineales de los 32 bloques del decodificador, manteniendo en bf16 los embeddings, la cabeza de salida, las normas y algunos componentes específicos del bloque DeltaNet.

El objetivo es reducir drásticamente el espacio de almacenamiento de los pesos: los factores binarios empaquetados ocupan 0,8 GiB frente a los 12,9 GiB en bf16. Sin embargo, el checkpoint resultante sigue pesando 5,0 GB en el repositorio porque los embeddings y el `lm_head` (con vocabulario de 248k tokens) suponen 3,8 GiB de los 4,6 GiB del archivo. El modelo es de tipo base, no instruct, y solo está etiquetado para inglés.

Es relevante como demostración práctica de los límites de la cuantización a 1 bit en modelos de ~9B: cuantifica la viabilidad técnica del método, pero también evidencia el coste en calidad (la perplejidad se duplica aproximadamente y el razonamiento difícil cae a nivel de azar). El número real de parámetros en safetensors es de 2.257.499.424, muy inferior a los 9B nominales del modelo base, lo que refleja la representación comprimida de los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + atención completa, con capas MLP |
| Parámetros totales | 2.257.499.424 (safetensors del checkpoint cuantizado); modelo base nominal de 9B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 1 bit por peso en capas lineales (~0,99 bits/peso); componentes no lineales en bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con tensores empaquetados `*_packed` + `*_shape` y escalas bf16) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base emplea una arquitectura híbrida con 32 bloques de decodificador: 24 bloques con Gated DeltaNet (atención lineal) y 8 bloques con atención completa. NanoQuant reemplaza cada capa lineal W ∈ R^(m×n) por la factorización Ŵ = s₁ ⊙ (U_±1 V_±1^T) ⊙ s₂^T, donde U_±1 y V_±1 son matrices binarias en {±1} empaquetadas a 32 signos por int32, y s₁ (scale_post) y s₂ (scale_pre) son vectores de escala en bf16. El rango r se elige para que r(m+n) + 16(m+n) ≈ mn bits, es decir, aproximadamente 1 bit por peso.

Se binarizan las proyecciones `linear_attn.in_proj_qkv / in_proj_z / out_proj` (24 bloques DeltaNet), `self_attn.q/k/v/o_proj` (8 bloques de atención completa) y `mlp.gate/up/down_proj` (los 32 bloques). Se mantienen en bf16 los embeddings de tokens, el `lm_head`, las normas, la `conv1d` de DeltaNet y las compuertas `in_proj_a/b` de 32 salidas. El proceso de cuantización usó 128 muestras de calibración de WikiText-2 de 2048 tokens, 400 iteraciones de ADMM, 8 épocas de ajuste por bloques y 8 de destilación de escalas; el pipeline completo tardó aproximadamente 2 h 15 min en una GPU. No se realizó RLHF ni DPO: es un modelo base.

## Capacidades

- Generación de texto por continuación: al ser un modelo base, completa texto y no sigue instrucciones de chat.
- Razonamiento básico y respuesta a preguntas de conocimiento general, con degradación notable respecto al bf16.
- Comprensión lectora limitada (BoolQ, ARC-Easy) y tareas de sentido común (PIQA, HellaSwag, WinoGrande) a un nivel muy inferior al original.
- No soporta tool calling ni function calling de forma nativa (modelo base, sin ajuste para ello).
- No soporta agentes ni razonamiento multi-paso de forma fiable.
- Capacidades multilingües limitadas al inglés según la model card.
- No dispone de modo thinking, visión ni audio.
- Almacenamiento comprimido: los factores binarios ocupan 0,8 GiB frente a 12,9 GiB en bf16.

## Casos de uso

- Investigación sobre cuantización extrema: sirve como referencia reproducible para estudiar el impacto de la binarización a 1 bit en un transformer híbrido de ~9B, comparando perplejidad y zero-shot frente al bf16 original.
- Experimentos de compresión de almacenamiento: útil para evaluar la reducción de los factores lineales (0,8 GiB frente a 12,9 GiB) en escenarios donde el espacio en disco es crítico, aunque el checkpoint completo siga pesando 5,0 GB por embeddings y `lm_head`.
- Docencia y divulgación: ejemplo práctico de factorización binaria con escalas y empaquetado int32 para explicar técnicas de cuantización post-entrenamiento.
- Pruebas de pipelines de carga: validación de la integración con transformers 5.x y flash-linear-attention para capas Gated DeltaNet.
- Generación de texto de baja exigencia: continuación de texto corto donde no se requiera precisión factual, asumiendo el riesgo de deriva.
- Benchmarking de kernels futuros: base para comparar el rendimiento de kernels GEMV/GEMM empaquetados a 1 bit cuando estén disponibles, ya que el loader de referencia descomprime a bf16.

## Benchmarks y rendimiento

| Métrica | bf16 original | 1-bit |
|---|---|---|
| Bits por peso (capas lineales) | 16 | ~0,99 |
| WikiText-2 PPL ↓ | 6,98 | 12,72 |
| C4 PPL ↓ | 11,84 | 39,48 |
| Zero-shot avg ↑ | 72,6 | 49,2 |
| BoolQ | 86,3 | 63,5 |
| PIQA | 79,9 | 61,4 |
| HellaSwag | 59,7 | 35,4 |
| WinoGrande | 73,8 | 58,4 |
| ARC-Easy | 82,1 | 51,5 |
| ARC-Challenge | 53,9 | 24,7 |

Perplejidad medida con ventanas de 2048 tokens. Zero-shot con lm-eval-harness 0.4.13, 0 shots; la media es el promedio de `acc` sobre BoolQ, PIQA, HellaSwag, WinoGrande, ARC-Easy y ARC-Challenge. Velocidad de generación: aproximadamente 23 tokens/s frente a 29 tokens/s del bf16 con `transformers.generate`.

## Requisitos de hardware

- VRAM estimada: el loader de referencia descomprime los factores binarios a bf16, por lo que ocupa en GPU aproximadamente lo mismo que el original, unos 16,5 GB.
- GPU recomendadas: A100, H100 o RTX 4090 para la carga de referencia; una GPU con al menos 16-17 GB de VRAM.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB); en GPUs de 16 GB el margen es muy ajustado.
- Opciones de despliegue: requiere el código de NanoQuant (GitHub dantecomedia/NanoQuant), transformers 5.x y flash-linear-attention. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 23 tokens/s con `transformers.generate` en la configuración de referencia; no hay ganancia de velocidad hasta que existan kernels GEMV/GEMM empaquetados a 1 bit.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-NanoQuant-1bit | 2,26B en safetensors (base 9B) | No disponible | WikiText-2 PPL 12,72; zero-shot 49,2 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B-Base (bf16) | ~9B | No disponible | WikiText-2 PPL 6,98; zero-shot 72,6 | Apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (p. ej. 4-bit) | No disponible | No disponible | No disponible | Apache-2.0 (presumible) | No disponible |

No se dispone de datos de benchmarks de otras cuantizaciones del mismo modelo base en la información proporcionada, por lo que la comparación cuantitativa se limita al par bf16 frente a 1-bit.

## Limitaciones y advertencias

- Calidad: la compresión a 1 bit duplica aproximadamente la perplejidad y degrada el razonamiento difícil (ARC-Challenge cae a 24,7, cerca del azar).
- Deriva factual: los hechos suelen comenzar correctamente y luego desviarse; alto riesgo de alucinación.
- Datos de calibración: solo WikiText-2, lo que explica que la perplejidad en C4 (39,48) degrade mucho más que en WikiText-2 (12,72).
- Modelo base: no sigue instrucciones de chat; hay que formular las peticiones como continuación de texto.
- Idiomas: solo inglés según la model card.
- Velocidad: el loader de referencia no aporta ganancia de memoria ni de velocidad hasta que existan kernels empaquetados a 1 bit.
- Licencia: Apache-2.0, permite uso comercial, pero la calidad degradada hace desaconsejable su uso en producción.
- Dependencias: requiere transformers 5.x y flash-linear-attention; no es compatible con stacks de inferencia estándar sin adaptación.

## Enlaces

- Hugging Face: https://huggingface.co/iamrahulinc/Qwen3.5-9B-NanoQuant-1bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Código NanoQuant: https://github.com/dantecomedia/NanoQuant
- Paper: https://arxiv.org/abs/2602.06694
- Perfil del autor del método: https://github.com/dantecomedia
