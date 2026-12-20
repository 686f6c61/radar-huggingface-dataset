# Hooshaai/qwen-2.5-0.5b-flash-attention3-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-flash-attention3-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` (494 M de parametros, 24 capas de decoder, arquitectura transformer causal con GQA y RoPE) en el que el autor ha sustituido quirurgicamente el mecanismo de atencion de 18 de las 24 capas por un operador `flash_attention3` de la libreria NeuralOps. Las 6 capas restantes (indices 3, 7, 11, 15, 19 y 23) conservan la atencion GQA Softmax nativa de Qwen2, configurando lo que el autor denomina topologia hibrida `hybrid_3_1` (ratio 3:1).

Tras la sustitucion, el modelo se sometio a una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split de validacion) para recuperar la representacion interna del modelo docente. El resultado es un artefacto de investigacion orientado a validar la viabilidad de operadores de atencion subcuadraticos en modelos pequenos de 0,5 B, no un modelo listo para produccion: la perplejidad post-destilacion es de 669,12 frente a los 15,38 del Qwen2.5-0.5B original, lo que supone una degradacion de mas de 43x.

Su relevancia es fundamentalmente metodologica: documenta de forma transparente el coste de recuperacion (spike inicial de perplejidad de 779.190,64 tras la cirugia, reduccion relativa del 99,91 % gracias a la destilacion) y publica la topologia exacta de capas transplantadas, lo que permite reproducir o auditar el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con atencion hibrida: 18/24 capas con operador FlashAttention3 y 6/24 capas con GQA Softmax nativa |
| Parametros totales | 535.364.224 (metadatos del Hub); 494 M segun la model card para el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens, pero la evaluacion se realizo a longitud de secuencia 512 |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 completo, 1021,18 MB, mas adaptador) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

Datos adicionales de arquitectura del modelo base: 24 capas, dimension de modelo D = 896, 14 cabezas de query (Hq = 14), 2 cabezas KV (Hkv = 2), dimension por cabeza dh = 64, RoPE con theta = 1.000.000, soporte GQA y despacho de kernel en tres niveles (CUDA nativo / Triton).

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugia de atencion" determinista sobre los 24 bloques del decoder: las capas [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `flash_attention3` envuelto en un `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] mantienen la atencion GQA Softmax preentrenada como anclas de enrutamiento contextual global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del docente, con expansion de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas.

El entrenamiento consistio en una destilacion de conocimiento de representaciones ocultas en dos etapas, ejecutada con la arquitectura de cache offline de NeuralOps sobre una NVIDIA GeForce RTX 3090 de 24 GB y 0 MB de VRAM de docente en GPU. La etapa 1 (30 % del presupuesto, 121 pasos) congela embeddings, MLPs y `lm_head`, y entrena solo modulos de atencion y layer norms con AdamW (lr = 2,0e-4, weight decay 0,01, grad clipping 1,0), pesos maestros FP32 con AMP FP16 y `GradScaler`, minimizando MSE por capa mas 0,25 veces (1 menos coseno entre estados ocultos estudiante y docente). La etapa 2 (70 % del presupuesto, 279 pasos) realiza destilacion end-to-end de representaciones sobre los 24 flujos residuales con lr = 6,0e-5 y un peso de 0,50 en el termino coseno, omitiendo `lm_head` para maximizar el throughput.

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Soporte de atencion causal con Grouped-Query Attention y RoPE.
- Capacidad de procesamiento de secuencias largas potencialmente mejorada respecto al modelo base gracias al operador FlashAttention3, aunque no se han publicado mediciones especificas de latencia o memoria para este checkpoint.
- El modelo base Qwen2.5-0.5B soporta tool calling, generacion de codigo y matematicas basicas, pero la destilacion sobre WikiText-2 degrada severamente estas capacidades; no hay evaluaciones que confirmen su preservacion.
- No dispone de modo de razonamiento explicito, vision, audio ni capacidades multimodales.
- Multilingue: no; solo ingles segun los metadatos.

## Casos de uso

- Investigacion sobre atencion subcuadratica en modelos compactos: el checkpoint sirve como punto de partida reproducible para comparar operadores de atencion alternativos (FlashAttention3 frente a Softmax nativa) en un modelo de 0,5 B con topologia hibrida documentada.
- Auditoria de tecnicas de destilacion de representaciones: los datos publicados (perplejidad pre-KD de 779.190,64 y post-KD de 669,12) permiten validar protocolos de recuperacion de modelos tras cirugia de capas.
- Experimentos de "attention surgery" en entornos academicos: el codigo de NeuralOps y la especificacion exacta de capas transplantadas facilitan reproducir el pipeline en una unica GPU consumer de 24 GB.
- Benchmarking de kernels CUDA/Triton: el despacho en tres niveles (CUDA nativo / Triton) permite medir rendimiento de kernels de atencion en hardware modesto.
- Docencia y formacion en tecnicas de interpretabilidad de modelos: la comparacion entre capas hibridas y capas ancla ilustra el papel de las cabezas de induccion en modelos pequenos.
- Base para futuros ciclos de destilacion: el checkpoint puede servir como inicializacion para experimentos adicionales de fine-tuning o destilacion sobre corpus mas amplios que recuperen capacidades del Qwen2.5-0.5B original.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por terceros), medidos sobre WikiText-2 (`wikitext-2-raw-v1`, split de validacion) con longitud de secuencia 512, batch_size 8 y grad_accum 4 en una RTX 3090 de 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del docente (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA Softmax causal exacta |
| Perplejidad zero-shot del estudiante tras la cirugia (pre-KD) | 779.190,64 | Inmediatamente despues del transplante de 18/24 capas |
| Perplejidad del estudiante tras la destilacion (post-KD) | 669,12 | Tras destilacion de representaciones en dos etapas |
| Delta absoluto de perplejidad | -778.521,52 | Cambio logrado mediante destilacion |
| Reduccion relativa de perplejidad | 99,91 % | Recuperacion respecto al pico post-cirugia |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en FP16 para los pesos (1021,18 MB) mas memoria de activaciones y cache KV; en cuantizacion de 8 bits o 4 bits (si se generan conversiones GGUF) cabria en torno a 0,6-0,8 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer con 4 GB o mas de VRAM; el autor realizo el entrenamiento en una NVIDIA GeForce RTX 3090 de 24 GB.
- Cabe en GPU consumer: si, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y equivalentes.
- Opciones de despliegue: la libreria declarada es `neuralops`, por lo que la inferencia requiere esta libreria o la conversion manual de pesos a formatos compatibles con vLLM, llama.cpp, Ollama o TGI. No se documenta soporte directo para estas herramientas.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones de tokens por segundo ni de latencia para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-flash-attention3-wikitext2` | 535 M | no disponible (base: 32.768) | 669,12 (validacion, seq. 512) | MIT | Hugging Face |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 494 M | 32.768 tokens | 15,38 (referencia del autor) | Apache 2.0 | Hugging Face |
| `Qwen/Qwen2.5-1.5B` | 1.540 M | 32.768 tokens | no disponible | Apache 2.0 | Hugging Face |
| `meta-llama/Llama-3.2-1B` | 1.240 M | 131.072 tokens | no disponible | Llama 3.2 Community License | Hugging Face |

La comparativa directa con el modelo base muestra que el checkpoint experimental sacrifica mas de 43x en perplejidad a cambio de operadores de atencion subcuadraticos, lo que lo aleja de los modelos de proposito general en la misma categoria de tamano.

## Limitaciones y advertencias

- La perplejidad de 669,12 en WikiText-2 es mas de 43 veces superior a la del Qwen2.5-0.5B original (15,38), lo que indica una degradacion sustancial de la calidad del lenguaje; no es apto para produccion.
- El modelo solo esta entrenado y evaluado en ingles; no se ha verificado comportamiento en otros idiomas.
- No hay evaluaciones de sesgo, toxicidad, seguridad ni alucinacion; el riesgo de alucinacion es alto dada la degradacion de la representacion interna.
- La licencia MIT aplica al codigo de NeuralOps y al checkpoint, pero el modelo base Qwen2.5-0.5B esta bajo Apache 2.0; conviene revisar la compatibilidad antes de uso comercial.
- La inferencia requiere la libreria `neuralops` (no estandar en el ecosistema Hugging Face); la conversion a formatos como GGUF o vLLM no esta documentada.
- La topologia hibrida (18 capas FlashAttention3 y 6 capas GQA Softmax) es especifica de este checkpoint y no es compatible con las herramientas estandar de Qwen2.
- Los benchmarks publicados son declarados por el autor y no han sido verificados por terceros.
- El checkpoint se creo en noviembre de 2026 y se actualizo en diciembre de 2026; su mantenimiento futuro no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-flash-attention3-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion FlashAttention3 en NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/fast_kernels/flash_attention3.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
