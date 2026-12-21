# Hooshaai/qwen-2.5-0.5b-minimal-nova-wikitext2

## Resumen
`Hooshaai/qwen-2.5-0.5b-minimal-nova-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` (485.819.008 parametros completos segun metadatos del Hub) en el que el autor ha sustituido 18 de las 24 capas de atencion del decoder por un operador experimental denominado `minimal_nova` (`MinimalNOVAAttention`, factorizacion SVD de proyecciones de bajo rango) de la libreria NeuralOps. Las 6 capas restantes (indices 3, 7, 11, 15, 19 y 23) conservan la atencion GQA softmax original de Qwen2, configurando una topologia hibrida 3:1.

Tras la cirugia de atencion, el modelo se sometio a una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split de validacion), pasando de una perplejidad cero-shot de 398.525,01 a 71,15. El modelo base de referencia (`Qwen/Qwen2.5-0.5B`) obtiene 15,38 en el mismo conjunto. Es relevante como demostracion tecnica de "attention surgery" y destilacion de representaciones ocultas sobre modelos compactos, no como sustituto de produccion del modelo original.

La ficha se limita a los datos publicados por el autor; no hay informacion sobre el rendimiento en tareas generativas, solo perplejidad en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only Qwen2 hibrido: 18/24 capas con `MinimalNOVAAttention` (SVD, bajo rango) y 6/24 con GQA softmax nativa; RoPE con theta=1.000.000 |
| Parametros totales | 485.819.008 (metadatos del Hub); ~494M segun la model card para el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens; la evaluacion se hizo con secuencia de 512) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 completo, 926,69 MB, mas un adaptador) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimension oculta D=896, 14 cabezas de query, 2 cabezas KV, dimension de cabeza 64). El autor aplica una "cirugia" determinista `hybrid_3_1`: las capas `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` usan `minimal_nova` envuelto en `QwenAttentionAdapter`, mientras que `[3, 7, 11, 15, 19, 23]` mantienen la atencion GQA original como anclas de recuperacion global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` preentrenados del profesor, con expansion de cabezas KV de 2 a 14 y una unica `o_proj` sin duplicados. El operador declara despacho de kernels en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento consistio en una destilacion de conocimiento de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con cacheado offline de representaciones (0 MB de VRAM del profesor). Etapa 1 (30 % del presupuesto, 129 pasos): backbone congelado salvo `self_attn` y `layernorm`, AdamW con `lr=2.0e-4`, `weight_decay=0.01`, clipping 1.0, AMP FP16 y pesos maestros FP32, minimizando `MSE + 0.25 * (1 - cos(h_s, h_t))` por capa. Etapa 2 (70 % del presupuesto, 289 pasos): destilacion end-to-end con `lr=6.0e-5` y perdida `MSE + 0.50 * (1 - cos(h_s, h_t))` sobre los 24 flujos residuales, con `lm_head` omitido segun la model card (el texto disponible se corta en ese punto). La perplejidad cero-shot tras la cirugia fue 398.525,01 y la final 71,15.

## Capacidades
- Generacion de texto causal autoregresiva en ingles.
- Conversacion multirrunda (pipeline `text-generation`, etiqueta `conversational`).
- Manejo de atencion causal con GQA y RoPE mediante adaptador.
- Capacidad de ejecutar el operador `minimal_nova` con despacho CUDA, Triton o PyTorch.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, codigo, matematicas, vision, audio ni modo de pensamiento (etiquetas think).
- No se documenta soporte multilingue mas alla del ingles.

## Casos de uso
- Investigacion en atencion subcuadratica: servir como banco de pruebas reproducible para comparar `minimal_nova` frente a GQA softmax en un modelo de 0,5B con perplejidad WikiText-2 medida (71,15 frente a 15,38 del profesor).
- Validacion de tecnicas de destilacion de representaciones ocultas: el checkpoint documenta el protocolo de dos etapas con hiperparametros concretos (129 y 289 pasos, pesos `MSE`/coseno), util para replicar o ajustar la metodologia en otros modelos compactos.
- Experimentos de "attention surgery" en modelos pequenos: la topologia hibrida 3:1 (18/24 capas transplantadas) permite estudiar el equilibrio entre eficiencia y recuperacion de cabezas de induccion en modelos de menos de 1B de parametros.
- Evaluacion comparativa de operadores en pipelines de investigacion: el modelo puede cargarse con la libreria `neuralops` para medir latencia y perplejidad por capa en una GPU consumer de 24 GB.
- Prototipado de modelos de lenguaje ligeros en ingles sobre hardware modesto: los pesos FP16 de 926,69 MB permiten inferencia en GPUs consumer, aunque la calidad generativa no esta validada.
- Docencia y demostraciones de cirugia de atencion: ilustra como sustituir bloques de atencion manteniendo anclas nativas y recuperar perplejidad mediante destilacion.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados por terceros):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad WikiText-2 del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax exacta |
| Perplejidad cero-shot del estudiante tras la cirugia | 398.525,01 | Inmediatamente tras transplantar 18/24 capas |
| Perplejidad WikiText-2 tras destilacion (post-KD) | 71,15 | Estudiante destilado, split de validacion, longitud 512 |
| Delta absoluto de perplejidad | -398.453,86 | Cambio logrado por la destilacion |
| Reduccion relativa de perplejidad | 99,98 % | Recuperacion desde el pico cero-shot |

No se han publicado resultados de benchmarks en la informacion disponible para tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 1 GB de pesos (926,69 MB) mas overhead de activaciones y cache KV; el autor ejecuto la destilacion en una RTX 3090 de 24 GB.
- GPU recomendadas: no disponible de forma explicita; el checkpoint se entreno en NVIDIA GeForce RTX 3090 (24 GB) con 0 MB de VRAM del profesor gracias al cacheado offline de representaciones.
- Cabe en GPU consumer: si, por tamano de pesos (sub-1 GB en FP16), aunque no se documentan pruebas en tarjetas concretas.
- Opciones de despliegue: la model card declara la libreria `neuralops` con despacho CUDA/Triton/PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el operador `minimal_nova` requeriria soporte especifico.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `Hooshaai/qwen-2.5-0.5b-minimal-nova-wikitext2` | 485.819.008 | no disponible | 71,15 (post-KD) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | ~494M | no disponible en esta ficha (hasta 32.768 segun documentacion del base) | 15,38 | no disponible en esta ficha | Hugging Face |
| Alternativas de ~0,5B (p. ej. modelos de la familia Qwen2.5-0.5B o similares) | ~0,5B | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos medidos es frente al profesor `Qwen/Qwen2.5-0.5B`, que obtiene 15,38 frente a 71,15 del estudiante destilado. No hay datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Perplejidad muy superior a la del modelo base (71,15 frente a 15,38), lo que indica una degradacion sustancial de la calidad del modelado del lenguaje tras la cirugia y la destilacion.
- Solo se ha evaluado en WikiText-2 en ingles; no hay validacion en tareas generativas, razonamiento, codigo ni conversacion.
- El modelo solo declara soporte de ingles.
- La perplejidad post-KD de 71,15 no esta verificada por terceros (`verified: false` en el model-index).
- La model card esta truncada en la descripcion de la etapa 2 de destilacion (`lm_head` omitido), por lo que el protocolo completo no es reproducible con la informacion disponible.
- El operador `minimal_nova` y la libreria `neuralops` son experimentales; el despliegue en produccion requeriria soporte especifico de kernels y no se documenta compatibilidad con servidores de inferencia estandar.
- Riesgo de alucinacion y sesgos: no disponible; no se han publicado evaluaciones al respecto.
- Licencia MIT: permite uso comercial, pero el modelo base `Qwen/Qwen2.5-0.5B` tiene su propia licencia, no detallada en esta ficha, que debe revisarse antes de uso comercial.
- El checkpoint incluye pesos FP16 completos mas un adaptador; no se documentan versiones cuantizadas.

## Enlaces
- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-minimal-nova-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador `minimal_nova`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/minimal_nova.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
