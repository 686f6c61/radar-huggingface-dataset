# LT-services/Tilia-Bractea-3M

## Resumen

Tilia Bractea-3M es un modelo de lenguaje de tipo base, es decir, sin ajuste por instrucciones ni alineamiento de seguridad, desarrollado por LT Services y entrenado desde cero. Con 2.821.056 parametros (2,82 millones) y embeddings atados, es el miembro mas pequeno de la familia Tilia, cuyo objetivo declarado es explorar hasta donde pueden llegar unos pocos millones de parametros. Se trata, por tanto, de un ejercicio de investigacion sobre modelos de lenguaje de escala minima, no de una herramienta orientada a produccion.

Arquitectonicamente sigue el esquema de Qwen3: decoder-only con atencion por grupos de consultas (GQA), normalizacion QK, RoPE y activacion SwiGLU. Dispone de 9 capas, anchura de 128 y FFN de 384, con 4 cabezas de consulta y 2 de clave-valor. La longitud de contexto es de 1.024 tokens y el tokenizador es un BPE a nivel de byte de 8.192 tokens entrenado tambien desde cero.

El modelo se entreno con 2,87 mil millones de tokens procedentes de mezclas web de alta calidad en ingles (ClimbMix, FineWeb-Edu, DCLM-Edu, FineWeb-HQ, Cosmopedia v2) y aritmetica sintetica generada localmente. Su relevancia es acotada: sirve como referencia de escalado minimo y como banco de pruebas de recetas de entrenamiento, pero sus capacidades practicas son muy limitadas incluso para texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only, esquema Qwen3 (GQA, QK-norm, RoPE, SwiGLU) |
| Parametros totales | 2.821.056 (embeddings atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos almacenados en fp32, entrenamiento en fp16 mixto) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Capas / anchura / FFN | 9 / 128 / 384 |
| Cabezas | 4 de consulta, 2 de clave-valor |
| Tokenizador | BPE a nivel de byte, 8.192 tokens, entrenado desde cero |
| Tokens de entrenamiento | 2,87 mil millones |
| Precision | fp16 mixta, pesos en fp32 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only que replica el diseno de Qwen3 a escala reducida: atencion con GQA (4 cabezas de consulta frente a 2 de clave-valor), normalizacion QK, embeddings rotatorios (RoPE) y FFN con activacion SwiGLU. Los embeddings de entrada y salida estan atados, lo que reduce el recuento de parametros. La ventana de contexto es de 1.024 tokens y el vocabulario de 8.192 tokens, coherente con un modelo de este tamano.

El entrenamiento se realizo desde cero sobre 2,87 mil millones de tokens, una relacion de aproximadamente 1.000 tokens por parametro. La mezcla de datos combina ClimbMix (mezcla web inglesa agrupada por clusters y de alta calidad), conjuntos educativos filtrados (FineWeb-Edu, DCLM-Edu, FineWeb-HQ, Cosmopedia v2 y similares) y aritmetica sintetica generada localmente. El optimizador es Muon para las matrices y AdamW para el resto, con un esquema warmup-stable-decay en el que el 27% final de los pasos consiste en un decaimiento lineal sobre una porcion reservada de los datos. No se menciona RLHF, DPO ni ninguna fase de ajuste posterior.

## Capacidades

- Generacion de texto en ingles a nivel de modelo base: produce texto con apariencia fluida pero frecuentemente incorrecto, segun advierte el propio autor.
- Razonamiento aritmetico basico: se incluyo aritmetica sintetica en el entrenamiento y se evalua con ArithMark-2 y ArithMark-3.
- Continuacion de texto y modelado de lenguaje: tarea principal para la que fue entrenado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles; no se declara soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre escalado minimo: sirve para estudiar como evolucionan las metricas de modelado de lenguaje con 2,82 millones de parametros y 2,87 mil millones de tokens, y para comparar recetas de entrenamiento a esa escala.
- Banco de pruebas de optimizadores: al usar Muon para matrices y AdamW para el resto, es util para reproducir y validar variantes de optimizacion en entornos de bajo coste computacional.
- Validacion de pipelines de entrenamiento: su tamano permite ejecutar ciclos completos de preentrenamiento en una sola GPU consumer, lo que facilita depurar tokenizadores, mezclas de datos y schedules de learning rate antes de escalar.
- Experimentos de tokenizacion: el tokenizador BPE de 8.192 tokens entrenado desde cero permite estudiar el impacto del vocabulario en modelos pequenos.
- Demostraciones educativas: ilustra de forma tangible los limites de los modelos de lenguaje de muy baja escala, util en docencia sobre fundamentos de LLM.
- Evaluacion de arneses de benchmark: su integracion con lm-evaluation-harness 0.4.12 y con los scripts de ArithMark lo hace adecuado para probar configuraciones de evaluacion zero-shot.

## Benchmarks y rendimiento

Resultados zero-shot con lm-evaluation-harness 0.4.12, metrica `acc_norm`:

| Benchmark | Resultado |
|---|---|
| HellaSwag | 26,60 |
| ARC-Easy | 31,36 |
| ARC-Challenge | 22,18 |
| PIQA | 54,62 |
| ArithMark-3 | 30,70 |
| ArithMark-2 | 29,16 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (unos 11 MB de pesos) y aun menor en fp16; el cuello de botella es el runtime, no el modelo.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, con enorme holgura, en cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (segun los tags del repo) y endpoints compatibles; no se documenta soporte explicito de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tilia Bractea-3M | 2,82 M | 1.024 | Apache 2.0 | Base, solo ingles, entrenado desde cero |
| Tilia (otros miembros) | No disponible | No disponible | No disponible | Familia del mismo autor; no se detallan especificaciones |
| SmolLM2-135M | 135 M | 8.192 | Apache 2.0 | Alternativa de escala pequena con ajuste por instrucciones; no comparable en tamano |
| Qwen3 (variantes pequenas) | No disponible | No disponible | No disponible | Referencia arquitectonica del diseno, no comparable en escala |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones ni alineamiento de seguridad: no debe usarse como asistente conversacional.
- A 2,82 millones de parametros produce texto con apariencia fluida pero a menudo incorrecto, segun advierte el propio autor.
- Riesgo elevado de alucinacion y de incoherencia a partir de pocas decenas de tokens.
- Ventana de contexto muy limitada (1.024 tokens), insuficiente para documentos o conversaciones largas.
- Solo entrenado en ingles; no hay garantia de comportamiento en castellano ni en otros idiomas.
- Sesgos: no se documentan sesgos especificos, pero la mezcla web y educativa en ingles puede arrastrar sesgos de esas fuentes; no se ha aplicado filtrado de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones tecnicas hacen inviable su uso en produccion real.
- Sin datos publicados de latencia, throughput ni soporte en runtimes de inferencia optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LT-services/Tilia-Bractea-3M
- Dataset ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Dataset ArithMark-2.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-2.0
- Dataset nvidia/Nemotron-ClimbMix: https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset HuggingFaceTB/dclm-edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Dataset epfml/FineWeb-HQ: https://huggingface.co/datasets/epfml/FineWeb-HQ
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
