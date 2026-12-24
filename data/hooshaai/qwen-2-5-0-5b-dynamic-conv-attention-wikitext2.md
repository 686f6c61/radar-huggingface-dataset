# Hooshaai/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2

## Resumen
`Hooshaai/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2` es un checkpoint experimental de Qwen2.5-0.5B publicado por Hooshaai dentro del proyecto NeuralOps Attention Surgery Zoo. El autor ha sustituido 18 de las 24 capas de atencion del decodificador (un 75 %, con patron hibrido 3:1) por el operador `dynamic_conv_attention` (`DynamicConvAttention`), una convolucion causal depthwise dinamica que se usa como reemplazo directo de la atencion softmax y que solo conserva las proyecciones V y O. Las 6 capas restantes (indices 3, 7, 11, 15, 19 y 23) mantienen la GQA nativa de Qwen2 como anclas de recuperacion contextual.

Tras la cirugia, el modelo se somete a destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), con el objetivo de reducir la complejidad subcuadratica de la atencion y medir el coste en perplejidad frente al profesor original. El checkpoint resulta relevante no como modelo de produccion, sino como evidencia empirica reproducible de un experimento de arquitectura: la perplejidad cae de 356 266,72 (cero-shot tras la cirugia) a 216,40 tras la destilacion, frente a 15,38 del Qwen2.5-0.5B original.

El modelo tiene 494 M de parametros, contexto de 32 768 tokens heredado de Qwen2.5, licencia MIT y pesos en FP16 (1035,20 MB) mas adaptador. Solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal autoregresivo derivado de Qwen2.5-0.5B; 18/24 capas con `DynamicConvAttention` (convolucion causal depthwise dinamica) y 6/24 con GQA softmax nativa; topologia `hybrid_3_1` |
| Parametros totales | 494 M (heredados de Qwen/Qwen2.5-0.5B); D=896, H_q=14, H_kv=2, d_h=64 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32 768 tokens (heredada de Qwen2.5-0.5B) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP16; el autor no documenta variantes GGUF ni INT8/INT4) |
| Idiomas soportados | Ingles (segun campo `language: en` de la model card) |
| Licencia | MIT (enlace a github.com/tahamajs/NeuralOps/blob/main/LICENSE) |
| Formato de pesos | Safetensors en FP16 (1035,20 MB) + adaptador; libreria `neuralops`, repositorio de 1,6 GB |

## Arquitectura y entrenamiento
El operador `DynamicConvAttention` sustituye a la atencion softmax generando, para cada token t y cada cabeza h, un filtro de K taps mediante `w_t = softmax(MLP(x_t))` en R^(H x K), y aplicandolo como convolucion causal depthwise sobre las proyecciones V: `out_t[h,:] = sum_{k=0}^{K-1} w_t[h,k] * V_{t-K+1+k}[h,:]`. Q y K se fijan a `None`, por lo que solo se emplean las proyecciones V y O. La disposicion hibrida `hybrid_3_1` conserva GQA nativa en una de cada cuatro capas (indices 3, 7, 11, 15, 19 y 23) para mantener las cabezas de induccion y el enrutado global de contexto en un modelo de 0,5B.

Cada capa trasplantada hereda de forma inicial los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de KV de 2 a 14 cabezas via adaptador (`QwenAttentionAdapter`) y manejo de RoPE (theta = 1 000 000) tambien en el adaptador. El entrenamiento consiste en destilacion de conocimiento de representaciones ocultas en dos etapas: la etapa 1 es alineacion de subespacio con backbone congelado (30 % del presupuesto, 96 pasos), entrenando modulos de atencion y layer norm; los detalles completos de la etapa 2 no estan disponibles en la informacion proporcionada. El pipeline usa cache offline de representaciones (NeuralOps seccion 21.1) sobre una NVIDIA GeForce RTX 3090 de 24 GB, con 0 MB de VRAM de profesor en GPU, y dispatch de kernel en tres niveles CUDA/Triton/PyTorch. No se documenta RLHF ni DPO, ni el volumen de tokens de entrenamiento.

## Capacidades
- Generacion de texto causal autoregresiva en ingles.
- Razonamiento y generacion de codigo solo en la medida en que se conserven en el checkpoint destilado; el autor no publica evaluaciones especificas de codigo ni matematicas.
- Soporte de conversacion (`pipeline_tag: text-generation`, tag `conversational`), heredado de Qwen2.5-0.5B, aunque no hay evaluacion de calidad conversacional.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Idiomas: solo ingles declarado; el multilingue de Qwen2.5 no se garantiza tras la cirugia y la destilacion en WikiText-2.
- Capacidades especiales: ninguna declarada (sin vision, audio ni modo de razonamiento).

## Casos de uso
- Investigacion en atencion subcuadratica: reproduccion del experimento de cirugia de atencion sobre Qwen2.5-0.5B y comparacion con otras variantes del Attention Surgery Zoo mediante el leaderboard, gracias a la serializacion determinista de pesos.
- Banco de pruebas para kernel dispatch CUDA/Triton/PyTorch: validar el comportamiento de `DynamicConvAttention` con adaptadores GQA y RoPE en un modelo de 494 M.
- Docencia y formacion: ejemplo tangible de como sustituir atencion softmax por convolucion dinamica y medir la perdida de perplejidad resultante.
- Experimentos de destilacion en hardware consumer: la arquitectura de cache offline permite entrenar destilacion sobre una sola RTX 3090 de 24 GB sin mantener el profesor en GPU.
- Analisis de degradacion arquitectonica: cuantificar el coste de sustituir 18 de 24 capas (PPL de 15,38 a 216,40) y estudiar el papel de las capas ancla GQA.
- Generacion de texto en ingles de baja exigencia en entornos de laboratorio, siempre que se acepte la calidad reducida respecto al modelo base.
- Base para experimentos adicionales de ajuste fino sobre WikiText-2 u otros corpus ingleses pequenos, partiendo del checkpoint destilado.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados, campo `verified: false`) sobre WikiText-2 `wikitext-2-raw-v1`, split de validacion, longitud de secuencia 512, batch_size 8, grad_accum 4, en una NVIDIA GeForce RTX 3090 de 24 GB.

| Metric | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal |
| Perplejidad del estudiante tras la cirugia (cero-shot) | 356 266,72 | Inmediatamente despues de trasplantar 18/24 capas |
| Perplejidad del estudiante destilado (post-KD) | 216,40 | Tras destilacion de representaciones en 2 etapas |
| Delta absoluto de perplejidad | -356 050,32 | Cambio logrado con la destilacion |
| Reduccion relativa de perplejidad | 99,94 % | Recuperacion respecto al pico cero-shot |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La perplejidad post-KD (216,40) sigue siendo catorce veces superior a la del profesor (15,38), lo que indica una degradacion sustancial pese a la recuperacion descrita.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 1 GB de pesos (1035,20 MB) mas cache KV; margen recomendado de 2-3 GB.
- GPU recomendadas: entrenamiento de destilacion realizado por el autor en NVIDIA GeForce RTX 3090 (24 GB); para inferencia, cualquier GPU consumer moderna de 4 GB o mas es suficiente (RTX 3060, RTX 4060, RTX 4090). GPU de datacenter (A100, H100) no son necesarias.
- Cabe holgadamente en GPU consumer; la cache KV con 32 768 tokens de contexto es el principal consumidor adicional de memoria.
- Opciones de despliegue: la model card solo documenta la libreria `neuralops` con dispatch CUDA/Triton/PyTorch. No hay pesos GGUF ni safetensors compatibles con Transformers publicados, por lo que vLLM, llama.cpp, Ollama y TGI no estan soportados de forma directa segun la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2 | 494 M | 32 768 | 216,40 (val, segun autor) | MIT | Hugging Face, libreria `neuralops` |
| Qwen/Qwen2.5-0.5B (profesor) | 494 M | 32 768 | 15,38 (val, mismo protocolo) | Qwen Research License / Apache 2.0 segun version | Hugging Face, compatible con Transformers |
| Otras variantes del Attention-Zoo de Hooshaai | no disponible | no disponible | no disponible | MIT (segun repositorio NeuralOps) | Leaderboard en Hugging Face Spaces |

El checkpoint destilado es aproximadamente 14 veces peor en perplejidad que el Qwen2.5-0.5B original, por lo que su valor comparativo esta en el eje arquitectonico (complejidad subcuadratica) y no en la calidad de generacion.

## Limitaciones y advertencias
- Perplejidad de 216,40 frente a 15,38 del profesor: la calidad de generacion es muy inferior a la del modelo base y no es apta para tareas de produccion sin ajuste adicional.
- La metrica declarada no esta verificada (`verified: false`), por lo que procede de telemetria propia del autor.
- Pico de perplejidad de 356 266,72 tras la cirugia: la recuperacion depende criticamente del protocolo de destilacion documentado.
- Entrenamiento y evaluacion limitados a WikiText-2 en ingles; sesgos y dominio distintos no estan caracterizados.
- Modelo solo en ingles; el multilingue de Qwen2.5 no esta garantizado tras la sustitucion de capas.
- Riesgo de alucinacion y degeneration probablemente elevado dado el nivel de perplejidad.
- Restricciones de licencia: MIT, uso comercial permitido segun el repositorio NeuralOps; no obstante, conviene revisar la licencia del modelo base Qwen2.5-0.5B.
- Sin soporte documentado de tool calling ni agentes; sin variantes cuantizadas ni integracion con frameworks de inferencia estandar.
- Los datos de la seccion de entrenamiento (etapa 2 de la destilacion, volumen de tokens) no estan disponibles.

## Enlaces
- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-dynamic-conv-attention-wikitext2
- Leaderboard: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/dynamic_conv_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
