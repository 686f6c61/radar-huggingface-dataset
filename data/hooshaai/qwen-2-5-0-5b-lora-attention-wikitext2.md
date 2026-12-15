# Hooshaai/qwen-2.5-0.5b-lora-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-lora-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atencion del decodificador por el operador `LoRAAttention` de la libreria NeuralOps, con un patron hibrido 3:1. El modelo se ha sometido despues a una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`). Lo publica el usuario Hooshaai dentro del proyecto NeuralOps Attention Surgery Zoo.

El interes no es tanto la calidad final del modelo como la demostracion metodologica: sirve como banco de pruebas reproducible para evaluar tecnicas de "cirugia de atencion" (sustitucion de bloques de atencion softmax por operadores alternativos) y de destilacion de representaciones ocultas en modelos causales pequenos. Con 535.364.224 parametros en pesos y una ventana de contexto heredada de Qwen2.5-0.5B, el checkpoint ocupa 1,3 GB en el repositorio y se distribuye con licencia MIT.

Es relevante ahora porque documenta de forma transparente la degradacion inicial tras la sustitucion de capas (perplejidad de 126.790,99 en zero-shot) y la recuperacion parcial tras la destilacion (perplejidad de 207,14), frente a la linea base del profesor (15,38). Es un caso de estudio util para quienes investigan atencion subcuadratica y distillation pipelines, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal autoregresivo Qwen2 con 24 bloques decodificadores; 18/24 capas sustituidas por `LoRAAttention` (patron hibrido 3:1) y 6/24 capas nativas GQA softmax |
| Parametros totales | 535.364.224 (metadatos del Hub); el modelo base Qwen2.5-0.5B declara 494M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B, no se especifica en la ficha) |
| Tipos de cuantizacion | no disponible (el autor publica pesos completos en FP16, 1021,18 MB, mas adaptador) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,3 GB; FP16 completo 1021,18 MB + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimension oculta D=896, 14 cabezas de consulta, 2 cabezas KV, dimension por cabeza 64, RoPE con theta=1.000.000, soporte GQA y despacho de kernel en tres niveles CUDA/Triton/PyTorch). Sobre esa base se aplica la operacion `hybrid_3_1`: las capas con indices `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` (18 de 24, el 75%) se reemplazan por `LoRAAttention` envuelto en `QwenAttentionAdapter`, mientras que las capas `[3, 7, 11, 15, 19, 23]` (6 de 24, el 25%) conservan la atencion softmax GQA original como anclas de enrutamiento contextual global. Cada capa trasplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14, evitando proyecciones sin inicializar. Conviene subrayar que `LoRAAttention` es, segun la propia model card, un wrapper PEFT con residual LoRA entrenable sobre pesos de atencion congelados, no un compresor: `compression_rate` se mantiene en ~1,0 y `num_compressed_layers` en 0.

El entrenamiento consiste en una destilacion de representaciones ocultas en dos etapas sobre WikiText-2, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con la arquitectura de cacheado offline de representaciones de NeuralOps (0 MB de VRAM del profesor en GPU). La etapa 1 (30% del presupuesto, 115 pasos) congela embeddings, MLPs y `lm_head`, y entrena solo modulos de atencion y layer norms con AdamW (lr=2,0e-4, weight_decay=0,01, clipping de gradiente 1,0), pesos maestros FP32 con AMP FP16 y `GradScaler`, minimizando una perdida por capa de MSE mas 0,25 por el termino 1 menos similitud coseno entre estados ocultos del estudiante y del profesor. La etapa 2 (70% del presupuesto, 263 pasos) realiza destilacion de representaciones extremo a extremo con el coeficiente coseno elevado a 0,50.

## Capacidades

- Generacion de texto causal autoregresiva en ingles, heredada del modelo base Qwen2.5-0.5B.
- Conversacion y generacion de texto segun la etiqueta de pipeline `text-generation` y el tag `conversational`.
- Soporte de atencion causal con RoPE y GQA en las capas ancla no sustituidas.
- Capacidad de inferencia bajo el runtime NeuralOps con despacho de kernel CUDA, Triton o PyTorch.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento en la informacion disponible.
- El soporte multilingue se limita al ingles segun el campo `language` de la model card.

## Casos de uso

- Investigacion en cirugia de atencion: el checkpoint permite reproducir el protocolo de sustitucion de 18/24 capas y medir el impacto de distintas topologias hibridas sobre perplejidad en WikiText-2, sirviendo como referencia experimental para comparar operadores alternativos de atencion.
- Validacion de pipelines de destilacion de representaciones: los datos de la model card (perplejidad 126.790,99 en zero-shot frente a 207,14 tras destilacion) permiten calibrar recetas de destilacion en dos etapas y verificar que una cache offline de representaciones del profesor funciona con 0 MB de VRAM adicional.
- Banco de pruebas de operadores LoRA en atencion: al mantener `compression_rate` en ~1,0, el modelo sirve para estudiar el efecto de residuales LoRA entrenables sobre pesos congelados sin introducir cambios de complejidad algorítmica.
- Experimentos academicos de cuantizacion y despliegue en consumer GPU: con 535M parametros y pesos FP16 de 1021,18 MB, cabe en GPUs de consumo como la RTX 3090 empleada por el autor, lo que facilita replicar experimentos de bajo coste.
- Evaluacion comparativa de perplejidad en WikiText-2: el valor de 207,14 sobre el split de validacion a longitud de secuencia 512 (batch_size=8, grad_accum=4) actua como punto de referencia para futuras iteraciones del zoo de atencion.
- Docencia y formacion en tecnicas de knowledge distillation: la transparencia del protocolo (dos etapas con presupuestos 30/70, 115 y 263 pasos, hiperparametros completos) lo convierte en material didactico reproducible.
- Analisis de degradacion por trasplante quirurgico: la diferencia de perplejidad entre el profesor (15,38) y el estudiante destilado (207,14) permite cuantificar el coste de sustituir bloques de atencion softmax por operadores LoRA en modelos de 0,5B.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), medidos sobre WikiText-2 `wikitext-2-raw-v1` split de validacion a longitud de secuencia 512, batch_size=8 y grad_accum=4 en una NVIDIA GeForce RTX 3090 de 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia exacta GQA softmax causal |
| Perplejidad del estudiante en zero-shot tras cirugia | 126.790,99 | Inmediatamente despues del trasplante de 18/24 capas |
| Perplejidad del estudiante tras destilacion | 207,14 | Tras destilacion de representaciones en dos etapas |
| Delta absoluto de perplejidad | -126.583,85 | Cambio logrado mediante destilacion |
| Reduccion relativa de perplejidad | 99,84% | Recuperacion desde el pico post-cirugia |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos completos en FP16 ocupan 1021,18 MB, mas el adaptador, por lo que se puede inferir en torno a 2-3 GB de VRAM en funcion del overhead del runtime y la longitud de secuencia.
- GPU recomendadas: el autor valida el entrenamiento en NVIDIA GeForce RTX 3090 de 24 GB; para inferencia bastaria una GPU consumer de gama media.
- Cabe en GPU consumer: si, con margen amplio en tarjetas tipo RTX 3090, RTX 4090 o inferiores con al menos 4 GB de VRAM.
- Opciones de despliegue: la model card indica la libreria `neuralops` con despacho de kernel CUDA, Triton y PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WikiText-2 (PPL) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `Hooshaai/qwen-2.5-0.5b-lora-attention-wikitext2` | 535.364.224 | no disponible | 207,14 (destilado) | MIT | Hugging Face, 86 descargas |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | no disponible | 15,38 | no disponible en la informacion proporcionada | Hugging Face |
| Alternativas de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que la informacion proporcionada no incluye datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Degradacion severa de calidad: la perplejidad destilada de 207,14 es mas de trece veces superior a la del profesor (15,38), lo que indica que el modelo no es apto para tareas de generacion de texto en produccion.
- El resultado de 207,14 esta marcado como no verificado (`verified: false`) en el model-index; procede del propio autor.
- Idioma unico: solo ingles segun el campo `language`; no hay garantia de comportamiento en castellano u otros idiomas.
- El operador `LoRAAttention` no es un compresor: `compression_rate` ~1,0 y `num_compressed_layers` 0, por lo que no aporta eficiencia subcuadratica real pese a las etiquetas `subquadratic-attention`.
- Dependencia de la libreria `neuralops` y de sus adaptadores (`QwenAttentionAdapter`) para cargar el checkpoint; no se documenta interoperabilidad con runtimes estandar de transformers.
- Riesgo de alucinacion y de degeneracion de texto elevado por la combinacion de modelo base de 0,5B y destilacion parcial sobre WikiText-2.
- La evaluacion se limita a WikiText-2 a longitud de secuencia 512; no hay evidencia sobre contextos largos ni sobre tareas de instruccion, codigo o razonamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen2.5-0.5B.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen2.5-0.5B puede tener condiciones propias no detalladas aqui; conviene revisar la licencia del modelo base antes de reutilizarlo.
- Caveat de produccion: el checkpoint esta concebido como experimento de investigacion dentro del Attention Surgery Zoo, no como modelo listo para despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-lora-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `LoRAAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/lora_attention.py
- Licencia del proyecto NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
