# Hooshaai/qwen-2.5-0.5b-compressed-mha-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-compressed-mha-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor ha sustituido 18 de las 24 capas de atencion del decoder por el operador `compressed_mha_attention` (`CompressedDistilBertAttention`, basado en SVD truncada conjunta) de la libreria NeuralOps, y ha aplicado despues una destilacion de conocimiento en dos etapas sobre WikiText-2. El objetivo es explorar atencion subcuadratica en modelos causales pequenos sin perder la capacidad de recuperacion de contexto que aportan las capas de atencion softmax nativas.

El modelo conserva la arquitectura Qwen2.5-0.5B (494M parametros, 24 capas, dimension oculta 896, 14 cabezas de consulta y 2 de clave/valor con GQA, RoPE con theta 1.000.000) y mantiene 6 capas ancla con GQA softmax original (indices 3, 7, 11, 15, 19 y 23) en un patron hibrido 3:1. Tras la cirugia, la perplejidad cero-shot se dispara a 366.648,51 y la destilacion la reduce a 78,13 en el split de validacion de WikiText-2, frente a 15,38 del profesor original.

Es relevante ahora como banco de pruebas reproducible de "attention surgery": muestra cuanto coste de calidad implica reemplazar atencion softmax por operadores comprimidos en un modelo de 0,5B y documenta el protocolo de destilacion necesario para recuperar parte del rendimiento. No es un modelo listo para produccion, sino una pieza de investigacion sobre eficiencia de atencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 con atencion hibrida 3:1: 18 capas `compressed_mha_attention` (SVD truncada) y 6 capas GQA softmax nativas |
| Parametros totales | 501.827.200 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el entrenamiento y evaluacion usan secuencia de 512 tokens. El modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens, pero no se confirma que la cirugia preserve ese contexto |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 957,21 MB, mas adaptador) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador); libreria `neuralops` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 bloques decoder, D=896, Hq=14, Hkv=2, dh=64, RoPE con theta=1.000.000). NeuralOps aplica una "cirugia" determinista `hybrid_3_1`: las capas [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] se reemplazan por `compressed_mha_attention` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atencion GQA softmax preentrenada como anclas de enrutamiento contextual. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador soporta enmascarado causal, GQA, RoPE y despacho de kernels en tres niveles (CUDA, Triton, PyTorch).

El entrenamiento consiste en una destilacion de representaciones ocultas en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), ejecutada en una RTX 3090 de 24 GB con cacheado offline de representaciones del profesor (0 MB de VRAM del profesor en GPU). La etapa 1 (30% del presupuesto, 107 pasos) congela embeddings, MLPs y `lm_head`, y entrena solo modulos de atencion y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, grad clipping 1.0), objetivo MSE por capa mas 0.25 veces (1 - coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 no aparece detallada en la informacion disponible. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Conversacion multi-turno (tag `conversational` en el Hub), aunque sin evaluacion publicada de calidad conversacional.
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen2.5-0.5B, no verificadas tras la cirugia.
- Soporte de tool calling y function calling: no disponible de forma explicita; el modelo base lo soporta, pero no hay confirmacion tras la destilacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun metadatos.
- No dispone de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir atencion softmax por operadores SVD comprimidos en un modelo causal de 0,5B, comparando perplejidad en WikiText-2 antes y despues de la destilacion.
- Experimentos de destilacion de representaciones: el protocolo de dos etapas con cacheado offline de estados ocultos del profesor es reutilizable en entornos con una sola GPU de 24 GB, sin necesidad de cargar profesor y estudiante simultaneamente.
- Banco de pruebas de "attention surgery": permite validar implementaciones de adaptadores (`QwenAttentionAdapter`) y de ratios hibridos (3:1 frente a otros) sobre una arquitectura Qwen2 conocida.
- Analisis de recuperacion tras cirugia: la caida de perplejidad de 366.648,51 a 78,13 documenta cuanta capacidad se pierde y cuanto se recupera con destilacion, util para decidir si merece la pena en modelos mayores.
- Prototipado educativo de operadores SVD: el codigo de `CompressedDistilBertAttention` en NeuralOps puede estudiarse y extenderse para entender atencion comprimida en modelos pequenos.
- Evaluacion de despliegue en GPU de consumo: con 501M parametros y pesos FP16 de 957 MB, el modelo cabe en tarjetas de 8-12 GB para pruebas de inferencia local, aunque su calidad degradada lo desaconseja para aplicaciones reales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion de WikiText-2 (`wikitext-2-raw-v1`), secuencia de 512, batch 8, grad accum 4, en una NVIDIA GeForce RTX 3090 de 24 GB. No estan verificados de forma independiente.

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad cero-shot del estudiante tras la cirugia | 366.648,51 | Inmediatamente despues del transplante de 18/24 capas |
| Perplejidad del estudiante tras destilacion | 78,13 | Tras destilacion de representaciones en dos etapas |
| Delta absoluto de perplejidad | -366.570,37 | Cambio logrado con la destilacion |
| Reduccion relativa de perplejidad | 99,98% | Recuperacion desde el pico cero-shot |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,0-1,2 GB de pesos mas overhead de activaciones y cache KV; en torno a 1,5-2 GB en la practica para secuencias de 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; el autor uso una RTX 3090 de 24 GB para la destilacion.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, y en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: la model card indica la libreria `neuralops`, que implementa el operador `compressed_mha_attention` con despacho CUDA/Triton/PyTorch. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al tratarse de un operador de atencion no estandar, es probable que estos motores no lo soporten sin adaptacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen2.5-0.5B con cirugia 3:1) | 501,8M | No disponible (evaluado a 512) | 78,13 | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 tokens | 15,38 | Apache 2.0 (modelo base) | Hugging Face, amplio soporte en vLLM, llama.cpp, Ollama |
| `Qwen/Qwen2.5-1.5B` | 1.540M | 32.768 tokens | No disponible en la informacion | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased` | 66M | 512 tokens | No disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa mas directa es con el propio profesor: el modelo cirugizado multiplica por mas de cinco la perplejidad (78,13 frente a 15,38) tras la destilacion, a cambio de un operador de atencion comprimido que no demuestra aqui una ventaja de velocidad o memoria medida.

## Limitaciones y advertencias

- Calidad degradada: la perplejidad de 78,13 frente a 15,38 del modelo base indica una perdida sustancial de modelado del lenguaje; no es apto para produccion sin evaluacion adicional.
- Riesgo elevado de alucinacion y texto incoherente, especialmente en generaciones largas, dado el deterioro de la atencion.
- Idioma: solo ingles; no hay soporte multilingue verificado.
- Contexto: el entrenamiento y la evaluacion se limitan a 512 tokens; no se confirma que la ventana nativa de 32.768 tokens del modelo base siga funcionando correctamente con las 18 capas comprimidas.
- Dependencia de la libreria `neuralops`: el operador `compressed_mha_attention` no es estandar en transformers ni en motores de inferencia populares, lo que complica el despliegue.
- Licencia MIT del checkpoint, pero el modelo base Qwen2.5-0.5B se distribuye bajo Apache 2.0; conviene revisar obligaciones de atribucion al redistribuir.
- Benchmarks no verificados: los resultados de perplejidad son declarados por el autor (`verified: false`) y no han sido reproducidos de forma independiente.
- Sesgos: no documentados; al heredar el preentrenamiento de Qwen2.5-0.5B, arrastra los sesgos del corpus original, potencialmente amplificados por la destilacion en un unico dataset (WikiText-2).
- Uso comercial: tecnicamente permitido por MIT, pero la calidad del modelo lo hace inadecuado para aplicaciones comerciales reales.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-compressed-mha-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/compressed_mha_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
