# Egzakta/Kvark-Sparkle-2.1-35B-A3B

## Resumen

Kvark-Sparkle-2.1-35B-A3B es un ajuste fino (fine-tune) de razonamiento del modelo Qwen4-35B-A3B, desarrollado por Egzakta AI Lab y publicado bajo licencia Apache 2.0. Su objetivo principal es reducir de forma drastica el numero de tokens de pensamiento (thinking tokens) necesarios para resolver una tarea, manteniendo la precision del modelo base. Segun el autor, consigue un 42% menos de tokens de razonamiento en mediana, un 1,40x mas velocidad en agentes de codigo y un 39% menos de coste de API en tareas de agente, con una precision media practicamente identica (78,6% frente a 78,4% del base).

El modelo conserva la arquitectura del Qwen4-35B-A3B original: un transformer de tipo mixture-of-experts (MoE) con capacidad multimodal image-text-to-text, capa de vision y cabeza de decodificacion especulativa MTP (multi-token prediction) con 3 tokens de borrador. El fine-tune no modifica los expertos en FP8, las capas de vision ni la cabeza MTP; solo ajusta el comportamiento de razonamiento. Esto lo convierte en un reemplazo directo (drop-in replacement) del modelo base en despliegues existentes.

Es relevante ahora porque el coste de inferencia en modelos de razonamiento esta dominado por la longitud de las cadenas de pensamiento. Un modelo que mantiene la precision reduciendo casi a la mitad los tokens de razonamiento tiene un impacto directo en coste por tarea, latencia y viabilidad de despliegue en produccion, especialmente en pipelines de agentes de codigo y atencion automatizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con cabeza MTP de decodificacion especulativa |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B; no disponible desglose oficial en la informacion) |
| Longitud de contexto | 131.072 tokens (configuracion recomendada en vLLM); no disponible el maximo nativo exacto |
| Tipos de cuantizacion | BF16 (repo principal), FP8 (variante recomendada), GGUF de Q8_0 a IQ4_XS |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y FP8), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con capacidades multimodales (procesa imagen y texto) y una cabeza de prediccion multi-token (MTP) que actua como borrador para decodificacion especulativa. El fine-tune de Egzakta se centra en el comportamiento de razonamiento: segun el autor, deja intactos todos los expertos en FP8, las capas de vision y la cabeza MTP=3, y solo ajusta la politica de generacion de tokens de pensamiento. El resultado es un modelo que produce cadenas de razonamiento mas cortas para el mismo problema.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona el uso de un parametro `reasoning_effort` (por ejemplo, `high`) para acotar el pensamiento, lo que sugiere un control explicito del presupuesto de razonamiento en tiempo de inferencia. La innovacion destacable es la combinacion de reduccion de tokens de pensamiento con decodificacion especulativa MTP=3, que acelera la generacion en vLLM y llama.cpp.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento acotable mediante `reasoning_effort`.
- Razonamiento matematico de competicion (AIME, HMMT) y resolucion de problemas cientificos (GPQA).
- Generacion de codigo y agentes de codigo (LiveCodeBench, OpenCode, Pi).
- Soporte de tool calling / function calling con parser `qwen4` en vLLM.
- Capacidades multimodales image-text-to-text heredadas del modelo base (capas de vision intactas).
- Razonamiento sobre documentos financieros (FinBench) y busqueda multi-documento (FRAMES).
- Planificacion multi-paso (F2 Planning) y uso de herramientas (BFCL).
- Multilingue limitado: solo ingles declarado.

## Casos de uso

- Agentes de codigo en produccion: integrado en OpenCode o Pi con `reasoning_effort` explicito, el modelo reduce el coste por tarea un 39% frente al base y es 1,40x mas rapido, lo que lo hace adecuado para pipelines de CI/CD y revision automatizada de codigo.
- Atencion al cliente automatizada: la ventana de contexto de hasta 131k tokens permite gestionar conversaciones multi-turno largas, y la reduccion de tokens de pensamiento baja la latencia por respuesta.
- Razonamiento matematico asistido: con un 88,0% en AIME 25+26, sirve para tutoria y verificacion de problemas de competicion, usando `reasoning_effort: high` para acotar el pensamiento.
- Analisis de documentos financieros: el 92,2% en FinBench lo hace util para extraccion y razonamiento sobre informes financieros con coste de razonamiento reducido.
- Automatizacion de tareas con herramientas: el soporte de tool calling (71,1% en BFCL) permite construir agentes que invocan APIs y funciones externas.
- Planificacion de tareas multi-paso: el 78,8% en F2 Planning lo habilita para orquestacion de flujos con multiples pasos y dependencias.
- Procesamiento multimodal: al conservar las capas de vision, puede usarse en tareas image-text-to-text como descripcion de imagenes o extraccion de informacion visual combinada con razonamiento.

## Benchmarks y rendimiento

Datos declarados por el autor, evaluados en pesos FP8 con vLLM, MTP=3 y `reasoning_effort: high`. Muestreo: temperature 1,0, top_p 0,95, top_k 20, limite de 32.768 tokens.

| Benchmark | Items | Sparkle 2.1 | Qwen4 base | Tokens medios (2.1 / base) | Coste razonamiento por 1.000 tareas | Reduccion tokens y coste |
|---|---:|---:|---:|---:|---:|---:|
| MMLU-Pro | 524 | 83,0% | 83,4% | 704 / 1.752 | 0,21 $ / 0,53 $ | -59,8% |
| IFEval | 251 | 86,1% | 82,5% | 703 / 1.625 | 0,21 $ / 0,49 $ | -56,8% |
| FinBench | 77 | 92,2% | 92,2% | 208 / 373 | 0,06 $ / 0,11 $ | -44,2% |
| GPQA Diamond | 97 | 79,4% | 82,5% | 4.286 / 7.136 | 1,29 $ / 2,14 $ | -39,9% |
| FRAMES | 400 | 70,8% | 72,3% | 260 / 385 | 0,08 $ / 0,12 $ | -32,4% |
| LiveCodeBench v6 | 76 | 52,6% | 51,3% | 8.613 / 11.651 | 2,58 $ / 3,50 $ | -26,1% |
| BFCL | 45 | 71,1% | 68,9% | 34 / 44 | 0,01 $ / 0,01 $ | -22,1% |
| AIME 25+26 | 25 | 88,0% | 84,0% | 6.815 / 8.238 | 2,04 $ / 2,47 $ | -17,3% |
| F2 Planning | 104 | 78,8% | 75,0% | 12.575 / 14.848 | 3,77 $ / 4,45 $ | -15,3% |
| HMMT 25+26 | 33 | 72,7% | 78,8% | 11.897 / 13.918 | no disponible | no disponible |

Precision media: 78,6% (Sparkle 2.1) frente a 78,4% (Qwen4 base). Reduccion media de tokens de pensamiento: -31,9%. Coste medio de razonamiento: 0,66 $ frente a 0,97 $ por 1.000 tareas. Las truncaciones por el limite de 32k cayeron de 71 a 43 (-39,4%). Los benchmarks FRAMES y FinBench fueron evaluados por jueces cruzados (Gemma-4-31B-IT y Qwen4-35B-A3B-FP8, 97,7% de acuerdo).

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 106 GB de pesos; FP8 unos 55 GB; GGUF entre 32 y 50 GB segun cuantizacion (Q8_0 a IQ4_XS).
- GPU recomendadas: 1x A100 80 GB o H100 80 GB para FP8 con vLLM/SGLang; multiples GPU para BF16.
- Consumer GPU: la variante GGUF Q4_K_M (en torno a 32-40 GB) puede caber en GPUs de 48 GB como RTX 6000 Ada o A6000; no cabe en RTX 4090 (24 GB) sin cuantizaciones agresivas por debajo de IQ4_XS.
- Despliegue: vLLM y SGLang (FP8, recomendado), llama.cpp, Ollama y LM Studio (GGUF), Transformers (BF16).
- Latencia y throughput: el autor declara 1,40x mas rapido en agentes de codigo que el base, gracias a la reduccion de tokens de pensamiento y a la decodificacion especulativa MTP=3. No se dispone de cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media (benchmarks del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.1-35B-A3B | 56,8B totales, 3B activos | 131k (recomendado) | 78,6% | Apache 2.0 | HF (BF16, FP8, GGUF) |
| Qwen4-35B-A3B (base) | 56,8B totales, 3B activos | 131k | 78,4% | Apache 2.0 | HF |
| Gemma-4-31B-IT | no disponible | no disponible | no disponible | no disponible | citado como juez en la model card |

La comparativa directa mas fiable es con su modelo base Qwen4-35B-A3B: misma precision media, pero con un 31,9% menos de tokens de pensamiento y un 39% menos de coste de razonamiento. No se dispone de datos de benchmarks de terceros para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- Ligera perdida de precision en GPQA Diamond (79,4% frente a 82,5%) y HMMT 25+26 (72,7% frente a 78,8%) respecto al base; conviene validar en tareas cientificas y matematicas de alta dificultad.
- Riesgo de alucinacion inherente a los modelos de razonamiento; la reduccion de tokens de pensamiento podria agravar errores en tareas que requieren cadenas largas.
- El limite de 32k tokens en las evaluaciones provoco truncaciones (43 casos), lo que puede afectar a tareas de razonamiento muy extenso.
- Requiere pasar `reasoning_effort` explicitamente en agentes de codigo para acotar el pensamiento; sin ello el comportamiento puede diferir del reportado.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de adopcion en produccion.

## Enlaces

- Modelo en Hugging Face (BF16): https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Variante FP8: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-FP8
- Variante GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Egzakta AI Lab: https://egzakta.com
