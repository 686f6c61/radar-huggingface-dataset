# hakimi20274/candidate-50m-1b-chinese-tied

## Resumen

Candidate-50M es un modelo de lenguaje causal de tipo transformer, desarrollado por el usuario hakimi20274, diseñado como base ligera de 50,40 millones de parámetros entrenada exclusivamente en chino. El modelo se entrena desde cero sobre 1.000 millones de tokens de texto chino (60% académico-educativo y 40% novela web) con el objetivo de servir como candidato de referencia en comparaciones de preentrenamiento a pequeña escala sobre una única GPU NVIDIA L4. A fecha de la model card, el entrenamiento está en curso en el paso 65.100 de 81.380 (unos 800 millones de tokens procesados).

La arquitectura es una variante propia denominada Candidate-50M, que combina 13 capas (una capa MLP inicial más 12 bloques de atención y MLP), dimensión oculta de 512, MLP intermedio de 2.112 con activación ReLU², atención GQA 2:1 con 4 cabezas de consulta y 2 de clave-valor, RoPE parcial de 32 dimensiones, RMSNorm en QK, hash de bigramas de doble tabla, proyección ortogonal de valores (XSA), residuos de doble flujo (mHC), conexiones de salto largas y una cabeza auxiliar de baja秩. La particularidad más destacable es el uso de embeddings atados (input embed y LM head comparten matriz), lo que fija el recuento total en 50.397.804 parámetros exactos.

Su relevancia es fundamentalmente metodológica: documenta con detalle la curva de validación, la configuración del optimizador Muon (con ortogonalización Newton-Schulz en BF16) y el particionado de datos, lo que lo convierte en un banco de pruebas reproducible para investigar técnicas de entrenamiento eficiente en chino a muy baja escala. No está pensado como modelo de producción, sino como objeto de estudio comparativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con 13 capas (1 MLP blk0 + 12 bloques atención+MLP), GQA 2:1, RoPE parcial (32 dims), QK-RMSNorm, Value Residual, XSA, mHC, Longskip, Bigram Hash, cabeza auxiliar de baja秩 |
| Parametros totales | 50.397.804 (50,40M), con embeddings atados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (SEQ=1024) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos FP32 y BF16) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | .pth (PyTorch): model_final_ema.pth (FP32), model_final_ema_bf16.pth (BF16), model_final.pth, model_final_bf16.pth |

## Arquitectura y entrenamiento

El modelo sigue un diseño de transformer causal con 13 capas y dimensión oculta de 512. La primera capa es un MLP de preprocesado (blk0) con activación ReLU², seguida de 12 bloques que combinan atención y MLP. La atención usa GQA con 4 cabezas de consulta y 2 de clave-valor (ratio 2:1), dimensión por cabeza de 128 y RoPE aplicado solo a 32 dimensiones (RoPE parcial). Incorpora QK-RMSNorm con ganancia escalar, Value Residual Learning (VRL) para mejorar el flujo de información, XSA (proyección ortogonal de valores), residuos de doble flujo mHC y conexiones de salto largas entre capas. Además, incluye un hash de bigramas de doble tabla sin colisiones (2 cabezas × 16.384 cubos × 128 dimensiones) y una cabeza auxiliar de predicción de baja秩 (rango 128) que predice el token t+2 como pérdida auxiliar.

El entrenamiento se realiza sobre 1.000 millones de tokens puros en chino: 600 millones (60%) de texto académico-educativo procedente de `openbmb/Ultra-FineWeb` (normalizado a simplificado con OpenCC t2s) y 400 millones (40%) de novela web china de `wdndev/webnovel-chinese` (8.675 novelas, muestreo no contiguo entre capítulos). Se reserva un conjunto de validación de 2 millones de tokens sin fuga con la misma proporción 60/40. La configuración usa batch global de 12.288 tokens por paso (batch 12 × seq 1.024) durante 81.380 pasos en una sola NVIDIA L4. El optimizador es Muon con batched 3D (ortogonalización Newton-Schulz de 5 pasos en BF16 + RMS Clip 0.2) para pesos 2D, Adam para embeddings, tabla de bigramas y compuertas escalares, y EMA con factor 0.997. El scheduler hace warmup de 1.500 pasos, meseta constante y annealing de raíz cuadrada en el 40% final hasta el 10% del learning rate inicial.

## Capacidades

- Generación de texto causal en chino simplificado, orientada a dominios académico-educativo y narrativa de ficción.
- Modelado de lenguaje base: no incluye ajuste por instrucciones ni RLHF, por lo que no sigue instrucciones de forma fiable.
- Razonamiento de corto alcance limitado por su tamaño (50M) y por una ventana de contexto de solo 1.024 tokens.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe prácticamente nula: el tokenizador y el corpus son exclusivamente chinos.
- No incorpora visión, audio ni modo de razonamiento extendido (etiquetas think).
- Tokenizador ByteLevel BPE de 16.384 entradas específico para chino.

## Casos de uso

- Investigación comparativa de preentrenamiento a pequeña escala: sirve como baseline reproducible de 50M parámetros en chino para comparar arquitecturas, optimizadores (Muon frente a AdamW) y esquemas de datos sobre una única GPU L4.
- Estudio de embeddings atados: permite medir el impacto de compartir la matriz de embedding con la LM head en modelos de menos de 100M parámetros y en corpus de bajo资源 como el chino.
- Prototipado de generación de texto educativo: puede completar fragmentos de estilo académico o expositivo en chino para validar pipelines de generación antes de escalar a modelos mayores.
- Generación de texto narrativo de dominio acotado: útil para experimentos de continuación de novela web china dentro de ventanas de 1.024 tokens.
- Enseñanza y docencia: ejemplo didáctico completo de un pipeline de entrenamiento (tokenizador, dataset, script JAX/cuDNN, inferencia PyTorch) para cursos de NLP.
- Pruebas de infraestructura de inferencia: su reducido tamaño permite validar integraciones de PyTorch en CPU/GPU y medir latencias base antes de desplegar modelos mayores.
- Ablación de componentes arquitectónicos: al documentar por separado Bigram Hash, XSA, VRL, mHC y Longskip, facilita experimentos controlados sobre cada módulo.

## Benchmarks y rendimiento

Los datos disponibles son métricas de entrenamiento y validación, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan tal cual los reporta la model card.

| Metrica | Valor |
|---|---|
| Throughput (L4) | 57,7 kt/s |
| Latencia por paso | 213,2 ms |
| Eval Loss a 120M tokens | 4,7577 |
| Eval PPL a 120M tokens | 116,48 |
| Eval Loss a 800M tokens | 4,8219 |
| Eval PPL a 800M tokens | 124,20 |
| Eval Loss final (1.000M tokens) | Entrenamiento en curso |

| Step | Tokens | Eval Loss | Eval PPL |
|---|---|---|---|
| 500 | 6,14M | 6,9459 | 1.038,91 |
| 1.000 | 12,29M | 5,7548 | 315,71 |
| 2.500 | 30,72M | 5,1231 | 167,85 |
| 5.000 | 61,44M | 4,8865 | 132,49 |
| 10.000 | 122,88M | 4,7577 | 116,48 |
| 20.000 | 245,76M | 4,7726 | 118,23 |
| 40.000 | 491,52M | 5,3003 | 200,40 |
| 60.000 | 737,28M | 4,8960 | 133,75 |
| 65.104 | 800,00M | 4,8219 | 124,20 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (50,4M parámetros × 4 bytes ≈ 202 MB de pesos, más activaciones y KV cache) y en torno a 100 MB en BF16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una NVIDIA L4 (23 GB, sm_89) por comodidad, no por necesidad.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el autor proporciona `infer.py` (solo requiere `torch`, `numpy` y `tokenizers`) para CPU o GPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos en GGUF ni safetensors, la integración con esos motores requeriría conversión manual.
- Latencia y throughput estimados: 57,7 kt/s y 213,2 ms por paso en entrenamiento con batch de 12.288 tokens en L4. No se reportan métricas de inferencia desagregadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Candidate-50M (este) | 50,40M | 1.024 | Apache 2.0 | zh | Entrenamiento en curso (800M/1.000M tokens), sin benchmarks estándar |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Multilingüe | Ajustado por instrucciones, benchmarks publicados |
| SmolLM2-135M | 135M | 8.192 | Apache 2.0 | Inglés principalmente | Base y instruct, benchmarks publicados |
| Pythia-70M | 70M | 2.048 | Apache 2.0 | Inglés | Suite de investigación con checkpoints intermedios |

La comparación es orientativa: los tres alternativos son modelos más grandes, multilingües o centrados en inglés, con contextos mayores y evaluaciones públicas. Candidate-50M se distingue por su escala mínima, su foco exclusivo en chino y su documentación detallada del proceso de entrenamiento, no por rendimiento absoluto.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones ni mantiene diálogos de forma fiable; requiere fine-tuning para tareas concretas.
- Entrenamiento incompleto: a fecha de la model card, el proceso está en el paso 65.100 de 81.380, por lo que los pesos finales y las métricas definitivas pueden cambiar.
- Ventana de contexto muy corta (1.024 tokens): inadecuado para documentos largos, conversaciones multi-turno extensas o recuperación aumentada.
- Solo chino: el tokenizador y el corpus no cubren otros idiomas; el rendimiento fuera del chino será marginal.
- Riesgo elevado de alucinación y de texto incoherente por su reducido tamaño (50M parámetros) y por el dominio acotado del corpus (texto educativo y novela web).
- Sesgos potenciales derivados del corpus: sobrerrepresentación de estilo académico y narrativo, posible infrarrepresentación de registros técnicos, legales o conversacionales.
- Sin evaluaciones de seguridad ni de sesgo publicadas.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base sin garantías, el usuario asume la responsabilidad de validar sus salidas.
- Formatos de pesos solo en .pth: no hay safetensors ni GGUF, lo que complica la integración con ecosistemas estándar y añade riesgo al cargar checkpoints de origen no verificado (aunque se indica `weights_only=True`).
- Repositorio con 0 descargas y 0 likes: sin validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hakimi20274/candidate-50m-1b-chinese-tied
- Dataset asociado: https://huggingface.co/datasets/hakimi20274/rwkv7-zh-1b-dataset-tokenizer-16k
- Corpus educativo de origen: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Corpus de novela web de origen: https://huggingface.co/datasets/wdndev/webnovel-chinese
