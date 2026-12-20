# Hooshaai/qwen-2.5-0.5b-fusion-attn-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-fusion-attn-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de las 24 capas de atencion del decoder (disposicion hibrida 3:1) por el operador `fusion_attn` (`FUSIONATTN`) de la libreria NeuralOps, seguido de una destilacion de conocimiento en dos etapas sobre WikiText-2. Lo publica el usuario Hooshaai dentro del proyecto NeuralOps ("Attention Surgery Zoo"), un esfuerzo por explorar atencion subcuadratica y hibrida en modelos causales pequenos.

El modelo conserva la arquitectura base de Qwen2.5-0.5B (494M parametros, 24 capas, dimension oculta 896, 14 cabezas de consulta y 2 de clave/valor con GQA, RoPE con theta 1.000.000) y anade un adaptador que gestiona GQA y RoPE sobre las capas transplantadas. Su relevancia es fundamentalmente de investigacion: sirve como banco de pruebas reproducible para medir el coste de reemplazar atencion softmax densa por atencion dispersa con compuerta por bloques en un LM causal compacto.

El resultado empirico es contundente y conviene leerlo con cautela: la perplejidad en WikiText-2 tras la destilacion es de 6215,12 frente a 15,38 del profesor original, es decir, el modelo no es utilizable en produccion como generador de texto, sino como objeto de estudio de tecnicas de cirugia de atencion y destilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2) con 18/24 capas sustituidas por atencion hibrida `fusion_attn` (disposicion `hybrid_3_1`) |
| Parametros totales | 535.963.552 (metadatos del Hub); la model card cita 494M para el base Qwen2.5-0.5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la evaluacion se realiza a longitud de secuencia 512) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 completo, 1022,33 MB, mas adaptador) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`: 24 bloques de decoder con atencion de consulta agrupada (GQA), \(D=896\), \(H_q=14\), \(H_{kv}=2\), \(d_h=64\) y RoPE con \(\theta=1.000.000\). Sobre esa base, NeuralOps aplica una "cirugia" determinista con ratio `hybrid_3_1`: las capas con indices `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` (18 de 24, el 75%) usan `fusion_attn` envuelto en `QwenAttentionAdapter`, mientras que las capas `[3, 7, 11, 15, 19, 23]` (6 de 24, el 25%) conservan la atencion softmax GQA original como anclas de recuperacion global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` preentrenados del profesor, con una unica `o_proj` y expansion de cabezas KV de 2 a 14.

El operador `fusion_attn` (`FUSIONATTN`, familia `hybrid`) implementa atencion dispersa hibrida con compuerta por bloques y dos rutas de ejecucion: atencion densa para secuencias cortas (\(N \le 128\)) o atencion cruzada, y atencion dispersa con compuerta por bloques para secuencias largas. Soporta causalidad autoregresiva, GQA y RoPE gestionado por adaptador, con despacho de kernel en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consiste en una destilacion de representaciones ocultas en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), realizada con la arquitectura de cacheado offline de representaciones de NeuralOps en una RTX 3090 de 24 GB y 0 MB de VRAM de profesor. La etapa 1 (30% del presupuesto, 136 pasos) congela el backbone y entrena solo modulos de atencion y layer norms con AdamW (`lr=2.0e-4`, `weight_decay=0.01`, clipping 1.0), minimizando MSE por capa mas \(0.25 \cdot (1 - \cos(h_s, h_t))\). La etapa 2 (70% del presupuesto, 323 pasos) hace destilacion extremo a extremo con la misma perdida pero peso coseno 0.50 y `lr=6.0e-5`.

## Capacidades

- Generacion de texto causal autoregresiva en ingles, heredada de la arquitectura Qwen2.5-0.5B.
- Razonamiento basico, codigo y matematicas a nivel de modelo de 0,5B, aunque degradados severamente por la destilacion (ver benchmarks).
- Soporte de atencion causal con GQA y RoPE.
- Atencion hibrida: ruta densa para secuencias cortas y ruta dispersa con compuerta por bloques para secuencias largas.
- Compatibilidad con el pipeline `text-generation` de Hugging Face a traves de la libreria `neuralops`.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint permite reproducir y extender experimentos de sustitucion de atencion softmax por operadores dispersos con compuerta por bloques en un LM causal de 0,5B, comparando perplejidad antes y despues de la cirugia.
- Estudio de destilacion de representaciones: sirve como caso de referencia para evaluar protocolos de destilacion en dos etapas (alineamiento de subespacio con backbone congelado y destilacion extremo a extremo) sobre representaciones ocultas por capa.
- Banco de pruebas de adaptadores GQA/RoPE: las capas transplantadas usan `QwenAttentionAdapter`, util para validar la correctitud de adaptadores que gestionan GQA (2 a 14 cabezas KV) y RoPE con theta 1.000.000.
- Evaluacion de topologias hibridas: la disposicion `hybrid_3_1` (75% capas dispersas, 25% anclas softmax) permite medir el impacto de la proporcion de capas nativas frente a transplantadas en tareas de recuperacion contextual.
- Pruebas de kernel y despacho CUDA/Triton/PyTorch: el operador `fusion_attn` con despacho en tres niveles es adecuado para validar kernels en hardware consumer (RTX 3090) antes de escalar a modelos mayores.
- Referencia negativa para calibracion de expectativas: documenta el coste real (perplejidad 6215,12 frente a 15,38 del profesor) de sustituir atencion densa sin un presupuesto de destilacion suficiente, util para justificar disenos alternativos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados, `verified: false`), medidos en el split de validacion de WikiText-2 (`wikitext-2-raw-v1`) a longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, en una NVIDIA GeForce RTX 3090 de 24 GB.

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad zero-shot del estudiante tras la cirugia (pre-KD) | 176.122,80 | Inmediatamente despues del transplante de 18/24 capas |
| Perplejidad del estudiante destilado (post-KD) | 6.215,12 | Tras destilacion de representaciones en dos etapas |
| Delta absoluto de perplejidad | -169.907,68 | Cambio logrado mediante destilacion |
| Reduccion relativa de perplejidad | 96,47% | Recuperacion respecto al pico post-cirugia |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB en FP16 (pesos de 1022,33 MB mas adaptador) y del orden de 0,3-0,5 GB en cuantizacion de 4 bits, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; el autor uso una NVIDIA GeForce RTX 3090 (24 GB) para la destilacion.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) y en CPU con suficiente RAM.
- Opciones de despliegue: la libreria `neuralops` es la via declarada; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, y la ausencia de pesos GGUF publicados limita el despliegue en llama.cpp/Ollama sin conversion previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 (val) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `Hooshaai/qwen-2.5-0.5b-fusion-attn-wikitext2` | 535.963.552 | no disponible (evaluado a 512) | 6.215,12 (post-KD) | MIT | Hugging Face (176 descargas, 0 likes) |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 tokens (segun documentacion de Qwen2.5) | 15,38 | Apache 2.0 (segun Qwen2.5) | Hugging Face |
| `Qwen/Qwen2.5-0.5B-Instruct` | 494M | 32.768 tokens (segun documentacion de Qwen2.5) | no disponible | Apache 2.0 (segun Qwen2.5) | Hugging Face |

La comparativa relevante es con el propio profesor: el estudiante destilado multiplica por mas de 400 la perplejidad del original, lo que confirma que el checkpoint es un artefacto de investigacion y no un sustituto funcional de Qwen2.5-0.5B.

## Limitaciones y advertencias

- Perplejidad muy elevada: 6215,12 frente a 15,38 del profesor; la calidad de generacion es previsiblemente muy baja y el modelo no es apto para uso en produccion.
- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de Qwen2.5-0.5B hereda los sesgos del corpus de entrenamiento original, no analizados en esta ficha.
- Riesgo de alucinacion: muy alto, coherente con la degradacion de perplejidad observada.
- Limitaciones de contexto e idioma: solo ingles declarado; no se especifica longitud de contexto soportada tras la cirugia, y la evaluacion se limita a secuencias de 512 tokens.
- Restricciones de licencia: MIT para este checkpoint, pero el modelo base Qwen2.5-0.5B se distribuye bajo Apache 2.0; conviene verificar la compatibilidad de obligaciones al redistribuir.
- Caveat de produccion: la libreria `neuralops` es el unico runtime declarado; no hay pesos GGUF ni integracion confirmada con vLLM, TGI, llama.cpp u Ollama.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) y proceden del propio autor.
- El checkpoint se publica con 0 likes y 176 descargas; no hay evidencia de validacion independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-fusion-attn-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de `fusion_attn`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/fusion_attn.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
