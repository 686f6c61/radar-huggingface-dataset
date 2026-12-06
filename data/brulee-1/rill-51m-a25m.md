# brulee-1/Rill-51M-A25M

## Resumen

Rill-51M-A25M es un modelo de lenguaje causal de tipo decoder-only desarrollado por el usuario independiente brulee-1, publicado en Hugging Face bajo licencia MIT. Se trata de un modelo de investigacion de escala muy reducida (51,5 millones de parametros totales, 25 millones activos por token) que emplea una arquitectura hibrida poco habitual: combina capas Gated DeltaNet-2 (una variante de atencion lineal con estado recurrente) con capas de atencion GQA tradicional, y sustituye la FFN por una capa Mixture-of-Experts con 8 expertos enrutados y top-2 mas un experto compartido.

El modelo parte de una version Base preentrenada desde cero sobre 2.000 millones de tokens de texto en ingles (FineWeb-Edu y FineWeb), y esta version Instruct se ha afinado sobre Dolly-15k y OpenAssistant oasst2 para conversacion multi-turno. Su interes no reside en el rendimiento absoluto, sino en servir como banco de pruebas reproducible de arquitecturas hibridas con cuantizacion integrada (NVFP4 en expertos, FP8 en proyecciones de atencion) y de recetas de entrenamiento eficientes: todo el preentrenamiento y el ajuste se ejecutaron en una unica NVIDIA RTX 5090 en aproximadamente 5,4 horas.

Con una ventana de contexto de 4.096 tokens y un vocabulario de 32.768 entradas, el modelo esta pensado para investigacion, prototipado local y experimentacion con arquitecturas alternativas al transformer denso clasico, no para uso en produccion. Su licencia MIT y su reducido tamano (0,1 GB de repo, 103 MB en BF16, 45,8 MB en la variante mixta) lo hacen especialmente accesible para pruebas en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only hibrida: Gated DeltaNet-2 + GQA, FFN Mixture-of-Experts |
| Parametros totales | 51.524.854 |
| Parametros activos | 24.982.774 por token |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | BF16 (canonica); variante mixta NVFP4 (expertos enrutados) + FP8 E4M3 (proyecciones Q/K/V/O de GDN2 y GQA) + BF16 (resto) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16 y variante mixta NVFP4/FP8/BF16) |
| Tamano oculto | 384 |
| Capas | 12 (patron GDN2 x3 -> GQA, repetido 3 veces: 9 GDN2 + 3 GQA) |
| Gated DeltaNet-2 | 6 cabezas, dimension de cabeza 64, convolucion corta de 4 |
| Atencion GQA | 6 cabezas de consulta, 2 cabezas KV, dimension de cabeza 64, RoPE theta=10000 |
| MoE FFN | 8 expertos SwiGLU enrutados (intermedio 320), top-2, + 1 experto compartido (intermedio 128) |
| Normalizacion | RMSNorm (pre-norm), RMSNorm con compuerta sobre salidas GDN2 |
| Embedding | Factorizado y atado, rango 128 |
| Vocabulario | 32.768 |
| Tokenizer | Rill-Tokenizer-32768, BPE a nivel de byte con normalizacion NFKC |
| Modelo base | brulee-1/Rill-51M-A25M-Base |

## Arquitectura y entrenamiento

La arquitectura es un decoder-only hibrido que alterna bloques Gated DeltaNet-2 (una forma de atencion lineal con estado recurrente y convolucion corta de 4) con bloques de atencion GQA clasica, en el patron GDN2 x3 -> GQA repetido tres veces, lo que da 9 capas GDN2 y 3 capas GQA. La FFN de cada bloque es una capa Mixture-of-Experts con 8 expertos SwiGLU enrutados de dimension intermedia 320, seleccion top-2, mas un experto compartido de dimension 128. El modelo oculto es de 384 dimensiones y el embedding esta factorizado (rango 128) y atado con la cabeza de salida.

El preentrenamiento se hizo desde cero sobre exactamente 2.000 millones de tokens (30.518 pasos de 65.536 tokens, secuencia de 4.096, documentos empaquetados con reinicio de estado y atencion por documento). Los datos fueron 1.400 millones de tokens de FineWeb-Edu (int_score >= 3) y 600 millones de FineWeb sample-10BT, en ingles y deduplicados, con licencia ODC-By 1.0. Se uso AdamW (beta 0.9/0.95, weight decay 0.1), LR pico 4e-4, warmup de 40 millones de tokens y decaimiento coseno hasta 4e-5. Destaca el entrenamiento consciente de cuantizacion: BF16 al inicio, expertos enrutados en NVFP4 desde los 100 millones de tokens y proyecciones de atencion/KV en FP8 desde los 200 millones. La entropia cruzada de validacion final fue 3,426 en BF16 y 3,439 con simulacion de cuantizacion.

El ajuste de instrucciones se realizo sobre 19.350 conversaciones (14.227 de Dolly-15k y 5.123 de oasst2, hasta 3 turnos), con 3.253.450 tokens supervisados por epoca (solo respuestas del asistente y fin de turno), 2 epocas y 324 pasos, LR 1e-4 (mejor de 2e-5 / 5e-5 / 1e-4 por CE de validacion), warmup del 3 % y decaimiento coseno hasta 1e-5, manteniendo la cuantizacion consciente. La CE de validacion sobre respuestas bajo de 2,9607 a 2,6260. Todo el proceso se ejecuto en una unica NVIDIA RTX 5090.

## Capacidades

- Generacion de texto causal en ingles con modo conversacional multi-turno (hasta 3 turnos vistos en entrenamiento).
- Razonamiento basico y respuesta a instrucciones gracias al ajuste sobre Dolly-15k y oasst2.
- Soporte de contexto opcional por turno mediante el token `<|context|>`, util para tareas de respuesta sobre pasajes.
- Formato de chat definido por plantilla jinja (`chat_template.jinja`) con tokens especiales dedicados (`<|instruction|>`, `<|context|>`, `<|response|>`, `<|endoftext|>`).
- Inferencia local en CUDA, Apple Silicon (MPS) y CPU mediante un `inference.py` autocontenido que solo depende de torch, safetensors y tokenizers.
- Variante mixta de precision (NVFP4/FP8/BF16) para reducir huella de memoria a 45,8 MB frente a 103,1 MB en BF16.
- No dispone de soporte de tool calling, function calling, agentes, vision, audio ni modo thinking segun la informacion disponible.

## Casos de uso

- Investigacion de arquitecturas hibridas: el modelo sirve como referencia reproducible para estudiar el comportamiento de Gated DeltaNet-2 combinado con GQA y MoE a escala de laboratorio, con receta de entrenamiento y resultados de validacion publicados.
- Prototipado de pipelines de generacion de texto: al ser autocontenido y ligero (103 MB en BF16), permite montar demos de generacion en portatiles o en CPU sin infraestructura GPU dedicada.
- Pruebas de cuantizacion: la variante NVFP4/FP8 permite validar flujos de cuantizacion mixta y medir el impacto en calidad (CE 3,426 vs 3,439) antes de aplicar tecnicas similares a modelos mayores.
- Educacion y docencia: util para explicar el funcionamiento interno de un transformer hibrido con MoE, atencion lineal y atencion tradicional en un modelo cuyo entrenamiento cabe en una sola GPU.
- Experimentos de ajuste fino: su tamano reducido permite iterar rapidamente sobre el ajuste de instrucciones con Dolly-15k u oasst2 en una RTX 5090 en horas, sirviendo de banco de pruebas para recetas de SFT.
- Evaluacion comparativa de tokenizers: con un vocabulario de 32.768 y BPE a nivel de byte, sirve para estudiar el efecto del tokenizer en tareas de generacion en ingles a escala pequena.
- Generacion de texto conversacional basica en ingles para pruebas de integracion de plantillas de chat y tokens especiales en frameworks propios.

## Benchmarks y rendimiento

Evaluacion zero-shot con lm-evaluation-harness 0.4.13, conjuntos completos de test/validacion, sin plantilla de chat, pesos BF16 en CUDA. MMLU es la puntuacion de grupo (57 materias ponderadas por numero de preguntas).

| Tarea | Metrica | Shots | Base | Instruct | Delta |
|---|---|---:|---:|---:|---:|
| HellaSwag | acc_norm | 0 | 27,88 % | 27,97 % | +0,09 pp |
| PIQA | acc_norm | 0 | 59,85 % | 58,27 % | -1,58 pp |
| ARC-Easy | acc_norm | 0 | 37,96 % | 37,37 % | -0,59 pp |
| ARC-Challenge | acc_norm | 0 | 23,29 % | 24,32 % | +1,02 pp |
| LAMBADA OpenAI | acc | 0 | 20,20 % | 22,30 % | +2,10 pp |
| WinoGrande | acc | 0 | 50,28 % | 50,91 % | +0,63 pp |
| BoolQ | acc | 0 | 51,53 % | 58,47 % | +6,94 pp |
| MMLU (57 materias, ponderado por tamano) | acc | 0 | 22,95 % | 23,00 % | +0,04 pp |
| Media de ocho tareas | — | 0 | 36,74 % | 37,83 % | +1,08 pp |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MT-Bench, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (103,1 MB de pesos) y aproximadamente 0,5 GB en la variante mixta (45,8 MB de pesos); el consumo real dependera de la implementacion y del tamaño de lote.
- GPU recomendadas: cualquier GPU moderna con al menos 1-2 GB de VRAM; el autor lo entreno en una NVIDIA RTX 5090, pero el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100, H100 y similares.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo de los ultimos anos, e incluso en iGPU y CPU.
- Opciones de despliegue: el bundle incluye un `inference.py` autocontenido que solo requiere torch, safetensors y tokenizers. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI; la carga mediante `transformers.AutoModel` no esta soportada por tratarse de una arquitectura personalizada.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano (25 millones de parametros activos) se espera baja latencia en GPU y CPU modernas, pero no hay cifras publicadas.
- Plataformas soportadas: CUDA, Apple Silicon (MPS) y CPU.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. Por tamano y naturaleza (modelo de investigacion de ~50 millones de parametros con arquitectura hibrida y licencia permisiva), los candidatos habituales serian modelos pequenos tipo GPT-2 small (124 M), SmolLM-135M o TinyLlama-1.1B, pero no se dispone de datos comparativos oficiales de este modelo frente a ellos, por lo que no se presentan cifras.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rill-51M-A25M | 51,5 M (25 M activos) | 4.096 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento absoluto muy bajo: la media de ocho tareas es 37,83 %, con MMLU en el 23,00 %, lo que lo situa lejos de modelos utiles para tareas reales de conocimiento o razonamiento.
- Entrenado exclusivamente en ingles; no soporta castellano ni otros idiomas de forma fiable.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo elevado de alucinacion y de respuestas incoherentes por el reducido volumen de preentrenamiento (2.000 millones de tokens) y el tamano del modelo.
- El ajuste de instrucciones solo cubre hasta 3 turnos y se basa en Dolly-15k y oasst2, por lo que la generalizacion conversacional es limitada.
- No soporta tool calling, function calling, agentes, vision, audio ni modo thinking.
- No es compatible con `transformers.AutoModel`; requiere el `inference.py` incluido o una implementacion propia de la arquitectura.
- Las etiquetas de razonamiento tipo think no estan soportadas por el modelo.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado ni validado para produccion; se recomienda tratarlo como material de investigacion.
- Los datos de entrenamiento (FineWeb-Edu, FineWeb, Dolly-15k, oasst2) pueden introducir sesgos presentes en esas fuentes; no se documentan evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brulee-1/Rill-51M-A25M
- Modelo base: https://huggingface.co/brulee-1/Rill-51M-A25M-Base
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset OpenAssistant oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
