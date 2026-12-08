# Lazyshu/PyraLM-3M

## Resumen

PyraLM-3M es un modelo de lenguaje causal de tipo "small language model" (SLM) desarrollado por Lazyshu, con 2.974.952 parámetros totales. Se trata del miembro más pequeño de la familia PyraLM, una línea de modelos de investigación que explora arquitecturas híbridas en el régimen de los millones de parámetros. El modelo se publica bajo licencia MIT y está pensado exclusivamente para inglés.

La arquitectura es un transformer causal híbrido de 8 capas que combina 3 capas de Gated DeltaNet-2 (un mecanismo de atención lineal con convolución local) con 5 capas de atención GQA (grouped-query attention). Incorpora innovaciones como FFN ReLU² con dimensiones progresivamente decrecientes, Full Attention Residuals, Token Smear, mezcla local Canon A/C y RoPE parcial. El contexto nativo es de 1.024 tokens.

Su relevancia es fundamentalmente de investigación: permite estudiar el comportamiento de arquitecturas híbridas (atención lineal + atención completa) en un régimen de parámetros extremadamente reducido, con requisitos de cómputo mínimos. No está destinado a uso en producción ni a tareas de generación de texto de calidad, sino a la experimentación arquitectónica y a la comparación en leaderboards de SLMs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido de 8 capas (3 Gated DeltaNet-2 + 5 GQA) |
| Parametros totales | 2.974.952 (655.360 embeddings atados + 2.319.592 backbone) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (pesos y código) |
| Formato de pesos | safetensors |
| Tamano oculto | 160 |
| Cabezas de atencion | DeltaNet-2: 4 cabezas × 40 dim; GQA: 4 query / 2 KV, head_dim=40 |
| FFN | ReLU² con dimensiones [656, 624, 592, 560, 528, 496, 464, 448] |
| Codificacion posicional | RoPE parcial (fracción 0.5) |
| Tokenizer | BPE byte-level, vocabulario de 4.096, dígitos individuales, sin BOS, PAD=0, EOS=1 |
| Clase Transformers | `PyraLM3Mv3ForCausalLM` |
| Requiere custom_code | Sí |

## Arquitectura y entrenamiento

PyraLM-3M emplea una arquitectura híbrida de dos etapas en un solo paso: las 3 primeras capas usan Gated DeltaNet-2, un mecanismo de atención lineal con convolución local de kernel 4 y 4 cabezas de 40 dimensiones, mientras que las 5 capas restantes usan atención GQA con 4 cabezas de query y 2 de KV. El FFN es de tipo ReLU² con dimensiones que decrecen progresivamente desde 656 hasta 448, lo que reduce el cómputo en las capas profundas. El modelo incorpora Full Attention Residuals, Token Smear y mezcla local Canon A/C (k=4) para mejorar el flujo de información entre capas, además de QK-Norm, output gate y Value Residual entre capas en el bloque GQA.

La codificación posicional usa RoPE parcial con fracción 0.5. El tokenizer es un BPE byte-level de 4.096 entradas que separa los dígitos individualmente, sin token BOS y con PAD=0 y EOS=1. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo requiere código personalizado (`custom_code`) y la clase `PyraLM3Mv3ForCausalLM` para cargarse con transformers.

## Capacidades

- Generación de texto causal en inglés a nivel de investigación, con coherencia limitada por el reducido tamaño del modelo.
- Razonamiento básico y respuesta a preguntas simples (evaluado en ARC-Easy, ARC-Challenge, PIQA y HellaSwag).
- Capacidad de modelado de teoría de la mente a escala mínima (métrica ToM reportada en el leaderboard BETU).
- Evaluación en tareas de sentido común y benchmark BMB (BigBench Mini).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en arquitecturas híbridas: permite estudiar el comportamiento de la combinación Gated DeltaNet-2 + GQA en un régimen de 3 millones de parámetros, con coste computacional despreciable, para validar hipótesis antes de escalar a modelos mayores.
- Experimentación educativa: sirve para ilustrar el funcionamiento interno de mecanismos de atención lineal, RoPE parcial y FFN con dimensiones decrecientes en cursos y tutoriales, ya que el modelo entero cabe en memoria y se puede inspeccionar capa a capa.
- Benchmarking de SLMs: se puede usar como referencia base en comparaciones de leaderboards (Open SLM, BETU) para calibrar el rendimiento de modelos de menos de 3M de parámetros.
- Pruebas de infraestructura de inferencia: al ser tan pequeño, es útil para validar pipelines de despliegue con `custom_code` en transformers, verificar la carga de safetensors y probar integraciones de tokenizer antes de pasar a modelos mayores de la familia PyraLM.
- Generación de texto de relleno o sintético en inglés: para tareas de prueba donde se necesita un generador de texto trivial sin requisitos de calidad, con contexto de hasta 1.024 tokens.
- Estudio de tokenizers: el vocabulario de 4.096 con separación de dígitos permite analizar el impacto del tokenizer en modelos pequeños y comparar con alternativas del mismo rango de parámetros.

## Benchmarks y rendimiento

Resultados reportados en la model card (porcentajes de precisión; protocolo de referencia FP32, TF32 desactivado, sin BOS, contexto 512):

| Benchmark | PyraLM-3M |
|---|---|
| HellaSwag (HS) | 27,72 |
| ARC-Easy | 37,58 |
| ARC-Challenge | 22,01 |
| PIQA | 58,27 |
| AM3 | 34,90 |
| BETU Overall | 14,60 |
| BETU Quality | 13,59 |
| ToM | 32,60 |
| BMB | 41,71 |

Comparativa con pares del mismo rango (1M ≤ parámetros < 3M) en el leaderboard BETU:

| Modelo | Params | Overall | HS | ARC-E | PIQA | AM3 |
|---|---:|---:|---:|---:|---:|---:|
| PyraLM-3M | 2,97M | 14,60 | 27,72 | 37,58 | 58,27 | 34,90 |
| LX6-V0.2-3M | 2,99M | 22,03 | 27,53 | 32,66 | 54,03 | 81,40 |
| LX6-3M | 2,99M | 16,62 | 27,53 | 32,15 | 53,54 | 63,20 |
| GPT-S3-3M | 2,97M | 13,60 | 27,68 | 34,76 | 57,02 | 38,90 |
| Lemma-2.2M | 2,19M | 13,56 | 28,22 | 38,30 | 55,60 | 37,60 |

En el leaderboard Open SLM, PyraLM-3M obtiene HS 27,72, ARC-E 37,58, ARC-C 22,01 y PIQA 58,27, con AM4 no disponible (por lo que el índice II queda en blanco). Los resultados son mayoritariamente comparables a los de sus pares, con un rendimiento inferior en AM3 frente a LX6-V0.2-3M.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (el modelo pesa aproximadamente 12 MB en safetensors; el repo ocupa 0,0 GB). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU sin problema.
- Cabe en consumer GPU: sí, en todas las GPU modernas e incluso en Raspberry Pi y dispositivos embebidos.
- Opciones de despliegue: transformers con `custom_code` y `trust_remote_code=True` (requiere la clase `PyraLM3Mv3ForCausalLM`). No se ha confirmado soporte en vLLM, llama.cpp, Ollama o TGI; dado que usa una arquitectura personalizada con Gated DeltaNet-2, es probable que estos runtimes no lo soporten sin portar el código.
- Latencia y throughput estimados: no disponibles, pero por el tamaño (3M de parámetros) la inferencia es prácticamente instantánea en CPU y GPU.

## Comparativa con modelos similares

| Modelo | Params | Contexto | BETU Overall | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PyraLM-3M | 2,97M | 1.024 | 14,60 | MIT | Hugging Face, ModelScope |
| LX6-V0.2-3M | 2,99M | No disponible | 22,03 | No disponible | Hugging Face |
| GPT-S3-3M | 2,97M | No disponible | 13,60 | No disponible | Hugging Face |
| Lemma-2.2M | 2,19M | No disponible | 13,56 | No disponible | Hugging Face |

PyraLM-3M destaca por su contexto de 1.024 tokens (el doble que PyraLM-10M original) y por una licencia MIT explícita, aunque su rendimiento agregado en BETU queda por debajo de LX6-V0.2-3M y ligeramente por encima de GPT-S3-3M y Lemma-2.2M.

## Limitaciones y advertencias

- Tamaño extremadamente reducido (2,97M de parámetros): la calidad de generación de texto es muy limitada; no es apto para producción ni para tareas que requieran coherencia prolongada.
- Contexto nativo de solo 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo entrenado en inglés; no soporta castellano ni otros idiomas.
- Riesgo elevado de alucinación y de generar texto incoherente o repetitivo, inherente a su escala.
- Sesgos conocidos: no documentados en la información disponible; cabe esperar los sesgos presentes en los datos de entrenamiento, que no se detallan.
- Requiere `trust_remote_code=True` y código personalizado, lo que implica revisar el código del repositorio antes de ejecutarlo en entornos de producción.
- Licencia MIT para pesos y código, lo que permite uso comercial, pero el modelo no es funcionalmente adecuado para ello.
- No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni el proceso de alineación, lo que dificulta evaluar su robustez y sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lazyshu/PyraLM-3M
- Modelo en ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-3M
- Colección de la familia PyraLM: https://huggingface.co/collections/Lazyshu/pyralm-6b1511eb1966063404be1688
- Leaderboard Open SLM (fuente fijada): https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard/tree/206a6b168d943e5cfc2d409f70aff65c69beb6d6
- PyraLM-10M: https://huggingface.co/Lazyshu/PyraLM-10M
- PyraLM-10M-v2: https://huggingface.co/Lazyshu/PyraLM-10M-v2
- PyraLM-50M: https://huggingface.co/Lazyshu/PyraLM-50M
