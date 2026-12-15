# Hooshaai/qwen-2.5-0.5b-decay-linear-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-decay-linear-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decoder (topología híbrida 3:1) por el operador `decay_linear_attention` (`DecayLinearAttention`) de la librería NeuralOps. Tras la cirugía, el modelo se sometió a una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`). El objetivo es explorar atención subcuadrática de complejidad lineal en un modelo causal compacto de 0,5B, manteniendo 6 capas con GQA softmax nativa como anclas de recuperación contextual.

El modelo tiene 535.590.520 parámetros según los metadatos del Hub (el autor cita 494M para el base), una ventana de contexto heredada de Qwen2.5-0.5B y licencia MIT. Es relevante ahora como ejemplo reproducible de "attention surgery" y destilación de representaciones ocultas en hardware de consumo (una RTX 3090 de 24 GB), aunque su perplexity post-destilación (374,42) sigue muy lejos del baseline del profesor (15,38), lo que lo sitúa como artefacto de investigación más que como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con atención híbrida: 18/24 capas `decay_linear_attention` (gated, decaimiento exponencial dependiente de datos) y 6/24 capas GQA softmax nativas |
| Parametros totales | 535.590.520 (metadatos Hub); el autor cita 494M para el base Qwen2.5-0.5B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 1021,62 MB, más adaptador) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP16) + adaptador; librería `neuralops` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión oculta D=896, 14 cabezas de query, 2 cabezas KV, dimensión por cabeza 64, RoPE con theta=1.000.000). La cirugía reemplaza las capas de índice `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` por `DecayLinearAttention` envuelto en `QwenAttentionAdapter`, mientras que las capas `[3, 7, 11, 15, 19, 23]` conservan la atención GQA softmax original como anclas. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una única proyección de salida. El operador soporta causalidad autoregresiva, GQA y RoPE mediante adaptador, con despacho de kernels en tres niveles (CUDA / Triton / PyTorch).

La destilación se realizó en dos etapas con la arquitectura de caché offline de representaciones de NeuralOps (§21.1) sobre una NVIDIA GeForce RTX 3090 de 24 GB, con 0 MB de VRAM de profesor en GPU. La etapa 1 (30% del presupuesto, 47 pasos) congela embeddings, MLPs y `lm_head` y entrena solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight_decay=0.01, grad clipping 1.0) y pérdida MSE + 0.25·(1 − coseno) sobre estados ocultos por capa. La etapa 2 (70% del presupuesto, 111 pasos) hace destilación end-to-end de representación con lr=6.0e-5 y pérdida MSE + 0.50·(1 − coseno) en los 24 flujos residuales, con `lm_head` omitido en la pérdida según la model card.

## Capacidades

- Generación de texto causal autoregresiva en inglés.
- Razonamiento y generación de código heredados del base Qwen2.5-0.5B, aunque degradados por la destilación incompleta (PPL 374,42 frente a 15,38 del profesor).
- Soporte de conversación multi-turno (pipeline `text-generation`, tags `conversational`).
- Atención subcuadrática de complejidad lineal en el 75% de las capas, con decaimiento exponencial dependiente de datos.
- Soporte de GQA y RoPE mediante adaptador.
- Tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades de agente multi-paso: no disponible de forma explícita.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en atención subcuadrática: sirve como punto de partida reproducible para comparar `decay_linear_attention` frente a GQA softmax en modelos compactos, midiendo perplexity en WikiText-2 con el mismo protocolo del autor.
- Experimentos de "attention surgery": permite estudiar el efecto de ratios híbridos (3:1, 1:1, etc.) sobre la recuperación de representaciones tras transplantar operadores lineales en modelos preentrenados.
- Destilación de representaciones en hardware de consumo: el flujo de caché offline descrito (RTX 3090, 0 MB de VRAM de profesor) es replicable para otros pares profesor-alumno de 0,5B.
- Benchmarking de kernels CUDA/Triton/PyTorch: el despacho en tres niveles del operador permite medir latencia y throughput de implementaciones alternativas en la misma arquitectura.
- Docencia y formación: ejemplo didáctico de cómo una cirugía agresiva de atención provoca un pico de perplexity (535.483,80) y cómo la destilación por alineación de estados ocultos recupera parcialmente el rendimiento.
- Prototipado de modelos lineales compactos: útil para validar pipelines de entrenamiento y serialización determinista antes de escalar a modelos mayores.
- No se recomienda para atención al cliente, generación de código en producción ni tareas que requieran calidad cercana al base Qwen2.5-0.5B, dado el gap de perplexity.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split de validación de WikiText-2, `wikitext-2-raw-v1`, secuencia 512, batch_size=8, grad_accum=4, RTX 3090 24 GB):

| Metrica | Valor | Notas |
|---|---:|---|
| Teacher baseline (`Qwen/Qwen2.5-0.5B`) | 15,38 | Perplexity GQA softmax causal de referencia |
| Pre-KD zero-shot student PPL | 535.483,80 | Inmediatamente tras el transplante de 18/24 capas |
| Post-KD distilled student PPL | 374,42 | Tras destilación de representaciones en 2 etapas |
| Delta absoluto de perplexity | −535.109,38 | Cambio logrado por la destilación |
| Reducción relativa de PPL | 99,93% | Recuperación desde el pico post-cirugía |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en FP16 (1021,62 MB de pesos más adaptador); en cuantización de 8 bits rondaría 0,6 GB y en 4 bits unos 0,35 GB, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; el autor usó una RTX 3090 de 24 GB para la destilación.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: la librería `neuralops` es la referencia; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el operador `decay_linear_attention` no es estándar en esos motores.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-decay-linear-attention-wikitext2` | 535,6M | No disponible | 374,42 (post-KD) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | ~494M | 32.768 tokens (según Qwen2.5) | 15,38 | Apache 2.0 | Hugging Face, ampliamente soportado |
| Alternativas de 0,5B con atención lineal | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base porque no se han identificado en la información proporcionada otros checkpoints de 0,5B con atención lineal comparable.

## Limitaciones y advertencias

- La perplexity post-destilación (374,42) es unas 24 veces superior a la del profesor (15,38), lo que indica una degradación severa de la calidad lingüística; no es apto para producción sin fine-tuning adicional.
- La destilación solo cubrió 158 pasos en total (47 + 111), un presupuesto muy reducido que probablemente explica el gap respecto al profesor.
- El modelo solo declara soporte de inglés; no se ha verificado comportamiento multilingüe.
- Riesgo elevado de alucinación y de generación incoherente por la degradación de representaciones tras el transplante.
- La dependencia de la librería `neuralops` y del operador `decay_linear_attention` limita la portabilidad a motores de inferencia estándar.
- La licencia MIT permite uso comercial, pero la calidad actual del checkpoint hace inviable ese escenario sin trabajo adicional.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index).
- El checkpoint incluye un adaptador además de los pesos FP16; es necesario cargar ambos artefactos correctamente para reproducir los resultados.
- No se documentan sesgos específicos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-decay-linear-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación de `DecayLinearAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/gated/decay_linear_attention.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
