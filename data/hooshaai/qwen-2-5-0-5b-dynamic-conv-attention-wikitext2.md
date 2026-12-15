# Hooshaai/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atencion del decoder (75 %, distribucion 3:1) por el operador `dynamic_conv_attention` (`DynamicConvAttention`) de la libreria NeuralOps, seguido de una destilacion de conocimiento en dos etapas sobre WikiText-2. El objetivo es explorar sustitutos subcuadraticos de la atencion softmax clasica en modelos causales compactos, manteniendo 6 capas nativas de Grouped-Query Attention como anclas de recuperacion global.

El modelo conserva la arquitectura base de Qwen2.5-0.5B (494 M de parametros, 24 capas, dimension oculta 896, 14 cabezas de consulta y 2 de clave/valor, dimension de cabeza 64), pero reemplaza la atencion por una convolucion causal depthwise dinamica donde cada token genera un filtro de K taps por cabeza mediante un MLP con softmax; solo se usan las proyecciones V y O, y Q/K quedan desactivadas. Es relevante como pieza de investigacion en el campo de la "attention surgery" y la eficiencia subcuadratica, no como modelo listo para produccion.

El checkpoint se distribuye en FP16 completo (1035,20 MB) mas un adaptador, bajo licencia MIT, y declara una perplejidad de 216,40 en la particion de validacion de WikiText-2 tras la destilacion, frente a los 15,38 del profesor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal (Qwen2) con atencion hibrida: 18/24 capas `dynamic_conv_attention` + 6/24 capas GQA nativas |
| Parametros totales | 494 M (modelo base Qwen2.5-0.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-0.5B, no se declara en la model card) |
| Tipos de cuantizacion | No disponible (pesos en FP16 completo; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | FP16 completo (1035,20 MB) + adaptador; libreria `neuralops` |

## Arquitectura y entrenamiento

La arquitectura parte de `Qwen/Qwen2.5-0.5B` (24 bloques decoder, D=896, H_q=14, H_kv=2, d_h=64, RoPE con theta=1.000.000). La cirugia `hybrid_3_1` sustituye las capas con indices `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` por `DynamicConvAttention` envuelto en `QwenAttentionAdapter`, mientras que las capas `[3, 7, 11, 15, 19, 23]` conservan la atencion GQA softmax preentrenada. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas; el adaptador gestiona RoPE y la compatibilidad GQA.

El operador `DynamicConvAttention` genera, para cada token t y cada cabeza h, un filtro de K taps mediante `w_t = softmax(MLP(x_t))` y aplica una convolucion causal depthwise sobre los valores V: `out_t[h,:] = sum_{k=0}^{K-1} w_t[h,k] · V_{t-K+1+k}[h,:]`. Q y K se fijan a `None`, de modo que la complejidad pasa de cuadratica a lineal en la longitud de secuencia. El despacho de kernels es de tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consistio en destilacion de representaciones ocultas en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con la arquitectura de cache offline de representaciones de NeuralOps (0 MB de VRAM del profesor). La etapa 1 (30 % del presupuesto, 96 pasos) congela el backbone y entrena solo modulos de atencion y layer norms con AdamW (lr=2.0e-4, weight_decay=0.01, grad clipping 1.0), pesos maestros en FP32 con AMP FP16 y GradScaler, minimizando un objetivo de MSE por capa mas 0.25 veces (1 - coseno) de similitud. Los detalles completos de la etapa 2 no aparecen en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva causal en ingles.
- Razonamiento y generacion de codigo heredados del modelo base Qwen2.5-0.5B, aunque degradados por la destilacion (ver benchmarks).
- Soporte conversacional segun el pipeline declarado (`text-generation`, `conversational`).
- Capacidad de procesar secuencias largas con coste lineal en las 18 capas transplantadas, gracias a la convolucion causal depthwise dinamica.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Investigacion en atencion subcuadratica: banco de pruebas para medir el impacto de sustituir atencion softmax por convolucion causal dinamica en un modelo de 0,5 B, comparando perplejidad antes y despues de la destilacion (356.266,72 -> 216,40).
- Experimentos de "attention surgery": validar la topologia hibrida 3:1 (18 capas conv + 6 capas GQA) como receta reproducible para otros modelos Qwen2 de mayor tamano.
- Destilacion de conocimiento con cache offline de representaciones: referencia de implementacion para entrenar estudiantes sin mantener el profesor en VRAM (0 MB declarados en una RTX 3090).
- Evaluacion de operadores en la libreria NeuralOps: probar el despacho de kernels CUDA/Triton/PyTorch y el adaptador `QwenAttentionAdapter` en un checkpoint real.
- Estudio de recuperacion tras cirugia: analizar cuanto rendimiento se recupera con destilacion en dos etapas y que capas actuan como anclas de recuperacion global.
- Prototipado educativo: demostrar de forma tangible la diferencia entre atencion cuadratica y sustitutos lineales en un modelo pequeno ejecutable en GPU de consumo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal |
| Perplejidad del estudiante tras cirugia (zero-shot) | 356.266,72 | Inmediatamente despues del transplante de 18/24 capas |
| Perplejidad del estudiante tras destilacion (post-KD) | 216,40 | WikiText-2 validacion, seq_len 512, batch 8, grad_accum 4 |
| Delta absoluto de perplejidad | -356.050,32 | Mejora lograda por la destilacion |
| Reduccion relativa de perplejidad | 99,94 % | Recuperacion desde el pico post-cirugia |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,0-1,2 GB de pesos mas overhead de activaciones y cache KV; cabe holgadamente en cualquier GPU de consumo con 4 GB o mas.
- GPU recomendadas: cualquier NVIDIA con soporte CUDA (RTX 3060, RTX 4090, A100, H100); el entrenamiento de destilacion se realizo en una RTX 3090 de 24 GB.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con al menos 4 GB de VRAM; incluso en CPU es viable por el tamano reducido.
- Opciones de despliegue: la model card declara la libreria `neuralops` con despacho CUDA/Triton/PyTorch. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el operador `dynamic_conv_attention` no es estandar en esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2` | 494 M | No disponible | 216,40 (post-KD) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | No disponible en esta ficha | 15,38 | Apache 2.0 (segun modelo base) | Hugging Face, amplio soporte en vLLM, llama.cpp, Ollama |
| `Qwen/Qwen2.5-0.5B-Instruct` | 494 M | No disponible en esta ficha | No disponible | Apache 2.0 (segun modelo base) | Hugging Face, amplio soporte |

La comparativa se limita al modelo base y su variante instruct porque no se dispone de datos de otros modelos con atencion subcuadratica equivalente en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion severa del rendimiento: la perplejidad post-KD (216,40) es aproximadamente 14 veces la del profesor (15,38), lo que indica una perdida sustancial de calidad linguistica.
- El checkpoint es un artefacto de investigacion, no un modelo listo para produccion; no se recomienda su uso en aplicaciones reales sin evaluacion adicional.
- Solo soporta ingles; no se declara cobertura multilingue.
- Riesgo elevado de alucinacion y de generacion incoherente debido a la perplejidad alta y a la destilacion limitada en WikiText-2.
- La longitud de contexto efectiva no esta documentada y puede diferir de la del modelo base por el cambio de operador.
- Compatibilidad limitada: depende de la libreria `neuralops` y de sus kernels CUDA/Triton; no hay evidencia de soporte en motores de inferencia estandar.
- La licencia MIT del checkpoint no exime de revisar las condiciones del modelo base Qwen2.5-0.5B (Apache 2.0) para usos derivados.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/dynamic_conv_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
