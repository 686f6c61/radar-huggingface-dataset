# Hooshaai/qwen-2.5-0.5b-decay-linear-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-decay-linear-attention-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que el autor ha sustituido quirurgicamente 18 de las 24 capas de atencion del decoder (esquema hibrido 3:1) por el operador `decay_linear_attention` (`DecayLinearAttention`) de la libreria NeuralOps, un mecanismo de atencion lineal con compuerta de decaimiento exponencial dependiente de los datos. Las 6 capas restantes (indices 3, 7, 11, 15, 19 y 23) conservan la atencion GQA softmax original de Qwen2 como anclas de recuperacion global.

Tras la cirugia, el modelo se destila en dos etapas mediante destilacion de representaciones ocultas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), partiendo de una perplejidad cero-shot de 535.483,80 y alcanzando 374,42 tras la destilacion, frente a los 15,38 del profesor original. El modelo tiene 535.590.520 parametros segun los metadatos del Hub, se distribuye en safetensors con licencia MIT y esta orientado a generacion de texto en ingles.

Su relevancia es fundamentalmente experimental: sirve como banco de pruebas reproducible de "attention surgery" y atencion subcuadratica sobre un modelo compacto de 0,5B, no como sustituto de produccion de Qwen2.5-0.5B. La brecha de perplejidad respecto al profesor (374,42 frente a 15,38) indica que la recuperacion de calidad es parcial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder hibrido: 18/24 capas con `decay_linear_attention` (atencion lineal con compuerta de decaimiento) y 6/24 capas con GQA softmax nativa de Qwen2 |
| Parametros totales | 535.590.520 (metadatos del Hub); el modelo base Qwen2.5-0.5B declara 494M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B soporta 32.768 tokens; el checkpoint derivado no declara contexto propio) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 1021,62 MB, mas adaptador) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador); tamano del repo 1,3 GB |

## Arquitectura y entrenamiento

La arquitectura parte de `Qwen/Qwen2.5-0.5B`: 24 capas de decoder, dimension de modelo D=896, 14 cabezas de consulta (H_q=14), 2 cabezas KV (H_kv=2), dimension por cabeza d_h=64 y RoPE con theta=1.000.000. Sobre esa base, NeuralOps aplica una cirugia determinista `hybrid_3_1`: las capas `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` se sustituyen por `decay_linear_attention` envuelto en `QwenAttentionAdapter`, mientras que `[3, 7, 11, 15, 19, 23]` mantienen la atencion GQA softmax preentrenada. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y una unica `o_proj` sin duplicacion. El operador soporta causalidad autorregresiva, manejo de GQA y RoPE gestionado por el adaptador, con despacho de kernels en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consiste en destilacion de conocimiento en dos etapas sobre WikiText-2, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con la arquitectura de cache offline de representaciones de NeuralOps (0 MB de VRAM del profesor en GPU). La etapa 1 (30% del presupuesto, 47 pasos) congela embeddings, MLP y `lm_head` y entrena solo modulos de atencion y layer norms con AdamW (lr=2.0e-4, weight_decay=0.01, clipping 1.0), pesos maestros FP32 con AMP FP16 y objetivo MSE por capa mas 0.25*(1 - coseno). La etapa 2 (70% del presupuesto, 111 pasos) hace destilacion end-to-end de representaciones en los 24 flujos residuales con lr=6.0e-5 y objetivo MSE mas 0.50*(1 - coseno), con `lm_head` omitido segun la model card. No se documenta entrenamiento adicional con RLHF ni DPO.

## Capacidades

- Generacion de texto causal autorregresiva en ingles, heredada del modelo base Qwen2.5-0.5B.
- Razonamiento basico y respuesta conversacional de un modelo de 0,5B, degradados respecto al profesor por la brecha de perplejidad.
- Capacidad de atencion subcuadratica en 18 de 24 capas, lo que reduce el coste asintotico frente a softmax en secuencias largas.
- Recuperacion de contexto global mediante las 6 capas GQA softmax conservadas como anclas.
- Soporte de tool calling y function calling: no documentado en la model card (el modelo base Qwen2.5 si lo soporta, pero no hay verificacion en este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales: no se documentan modo thinking, vision ni audio.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint permite medir el impacto real de sustituir atencion softmax por atencion lineal con decaimiento en un modelo de 0,5B, usando la perplejidad en WikiText-2 como metrica reproducible.
- Experimentos de destilacion de conocimiento: la telemetria publicada (perplejidad cero-shot de 535.483,80 frente a 374,42 tras destilacion) sirve como linea base para comparar protocolos de alineacion de representaciones ocultas.
- Validacion de la libreria NeuralOps: sirve para probar el despacho de kernels CUDA/Triton/PyTorch, el adaptador `QwenAttentionAdapter` y el flujo de serializacion determinista de pesos en un caso real.
- Prototipado de modelos hibridos 3:1: permite evaluar si la proporcion 75% lineal / 25% softmax es adecuada antes de escalar la cirugia a modelos mayores.
- Docencia y formacion: ejemplo practico y de bajo coste (cabe en una GPU de consumo) para explicar cirugia de atencion, GQA y destilacion por capas.
- Pruebas de inferencia en entornos con recursos limitados: con 535M parametros y pesos FP16 de aproximadamente 1 GB, puede ejecutarse en GPU de consumo para validar pipelines de generacion, aunque la calidad del texto sera baja.
- Generacion de texto en ingles de baja exigencia: solo si se acepta una perplejidad muy superior a la del modelo base, por lo que no es recomendable para cargas de produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados, `verified: false`), medidos en el split de validacion de WikiText-2 (`wikitext-2-raw-v1`) con longitud de secuencia 512, batch_size=8 y grad_accum=4 sobre una RTX 3090 de 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad cero-shot del estudiante (pre-KD) | 535.483,80 | Inmediatamente tras el transplante de 18/24 capas |
| Perplejidad del estudiante destilado (post-KD) | 374,42 | Tras destilacion en dos etapas |
| Delta absoluto de perplejidad | -535.109,38 | Cambio logrado por la destilacion |
| Reduccion relativa de perplejidad | 99,93% | Recuperacion respecto al pico cero-shot |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en FP16 (pesos de 1021,62 MB mas adaptador y overhead de activaciones); en cuantizacion de 8 bits rondaria 0,6 GB y en 4 bits unos 0,35 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM para FP16; el propio autor uso una NVIDIA GeForce RTX 3090 de 24 GB para la destilacion. Modelos como A100 o H100 no aportan ventaja relevante a este tamano.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares; tambien en CPU con llama.cpp si se convierte a GGUF.
- Opciones de despliegue: la libreria nativa es `neuralops` (el campo `library_name` del Hub); al estar basado en Qwen2, es previsible compatibilidad con transformers, vLLM, TGI, llama.cpp y Ollama, aunque el autor no documenta conversion a GGUF ni recetas de servidor.
- Latencia y throughput estimados: no disponibles. La model card no publica mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-decay-linear-attention-wikitext2 | 535.590.520 | No disponible | 374,42 (validacion, seq 512) | MIT | Hugging Face, 170 descargas |
| Qwen/Qwen2.5-0.5B (profesor) | 494M | 32.768 tokens | 15,38 (referencia del autor) | Apache 2.0 (modelo base) | Hugging Face |
| Qwen/Qwen2.5-1.5B | No disponible en esta ficha | 32.768 tokens | No disponible | Apache 2.0 | Hugging Face |
| Modelos con atencion lineal comparables (p. ej. variantes Mamba o RWKV de ~0,5B) | No disponible | No disponible | No disponible | Variable | No disponible |

La comparativa directa mas informativa es con su propio profesor: mismo linaje, misma tokenizacion y misma evaluacion, con una diferencia de perplejidad de 359 puntos a favor de Qwen2.5-0.5B. No se dispone de datos de otros modelos con atencion lineal de tamano equivalente en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad degradada: la perplejidad post-destilacion (374,42) es 24 veces la del profesor (15,38); el modelo no es apto para produccion ni para tareas que requieran coherencia fina.
- Riesgo alto de alucinacion y de texto incoherente, derivado de la cirugia de atencion y de la destilacion limitada a 158 pasos totales.
- Sesgos conocidos: no documentados por el autor; hereda los sesgos del corpus de Qwen2.5-0.5B y de WikiText-2, sin filtrado adicional reportado.
- Limitacion de idioma: solo ingles declarado; no hay evaluacion multilingue.
- Limitacion de contexto: el checkpoint no declara ventana propia; aunque el modelo base soporta 32.768 tokens, el comportamiento de las capas lineales transplantadas mas alla de la longitud de entrenamiento (512) no esta verificado.
- Restricciones de licencia: MIT para este checkpoint, pero el modelo base Qwen2.5-0.5B se distribuye bajo Apache 2.0; conviene revisar ambas condiciones antes de uso comercial.
- Dependencia de la libreria `neuralops`: el checkpoint requiere esa libreria para cargar el operador `decay_linear_attention`; no se documenta exportacion a formatos estandar como GGUF.
- Metricas no verificadas: el unico resultado del model-index tiene `verified: false` y procede del propio autor.
- Caveat de reproducibilidad: la model card menciona pesos FP16 completos mas adaptador y una arquitectura de cache offline de representaciones; no se detalla el procedimiento completo de carga en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-decay-linear-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de `DecayLinearAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/gated/decay_linear_attention.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
