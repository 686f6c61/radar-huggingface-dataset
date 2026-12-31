# au-ai-soc/EscarpmentLLM-100M

## Resumen

EscarpmentLLM-100M es un modelo de lenguaje en inglés de 100.279.936 parámetros entrenado desde cero por The Australian AI Society sobre Apple silicon. Emplea una arquitectura Mixture-of-Experts (MoE) con ocho bloques reutilizados dos veces, de modo que cada token atraviesa 16 bloques de cómputo, y una ventana de contexto de 512 tokens. Se distribuye en dos checkpoints (base y chat) y en varios formatos: SafeTensors originales, GGUF en FP32 y paquetes mixtos de precisión inspirados en KQuant.

El modelo tiene un carácter marcadamente experimental y de investigación: su licencia no está especificada y el propio autor advierte de errores factuales (ante "The capital of Australia is", la versión base responde "Sydney"). Su relevancia actual radica en que documenta de forma inusualmente transparente el proceso completo de entrenamiento, cuantización y evaluación en hardware de consumo, con código público en Rust y MLX, lo que lo convierte en una referencia útil para quienes estudian modelos pequeños y despliegue local en Apple silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), 8 bloques reutilizados dos veces (16 bloques de cómputo por token) |
| Parametros totales | 100.279.936 |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | FP32 (GGUF de referencia), paquetes mixtos MLX affine de 4 y 8 bits (6,22 bits por parámetro efectivos) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture-of-Experts entrenado desde cero en Apple silicon. La innovación estructural principal es la reutilización de bloques: los mismos ocho bloques se aplican dos veces, de forma que cada token pasa por 16 bloques de cómputo con solo ocho conjuntos de pesos. El contexto máximo es de 512 tokens, coherente con el tamaño del modelo y su orientación a experimentación.

Los datos de entrenamiento provienen de tres fuentes declaradas: `wikimedia/wikipedia`, `manu/project_gutenberg` y `HuggingFaceTB/smol-smoltalk`. No se especifica el número total de tokens ni si hubo RLHF o DPO; el ajuste de instrucciones se realizó sobre conversaciones de smol-smoltalk, lo que redujo la perplejidad de respuesta de 42,12 a 10,58 en 11.176 conversaciones retenidas, a costa de empeorar la perplejidad de texto general (de 34,60 a 50,71 en texto mixto y de 68,28 a 102,25 en Project Gutenberg). La cuantización mixta propia, basada en la descripción de KQuant, reduce el peso de 401,1 MB a 78,0 MB (un 80,6 %) usando matrices MLX affine de 4 y 8 bits con escalas, offsets y tensores FP32 pequeños.

## Capacidades

- Generación de texto en inglés: completado de frases (checkpoint base) y respuestas cortas conversacionales (checkpoint chat).
- Razonamiento básico y respuesta a preguntas de opción múltiple, con rendimiento limitado (ver benchmarks).
- Capacidad de seguir instrucciones muy acotada: el ajuste de instrucciones apenas cambia la precisión en tareas de opción múltiple (menos de 0,3 puntos porcentuales) y mejora la predicción de respuestas conversacionales.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües: únicamente inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre entrenamiento desde cero: el modelo sirve como caso de estudio reproducible para analizar el efecto de la reutilización de bloques y de la cuantización mixta en modelos de ~100M, con código de entrenamiento público en Rust y MLX.
- Experimentación con despliegue local en Apple silicon: al estar implementado en MLX y pesar 78 MB en los paquetes mixtos, es adecuado para probar pipelines de inferencia en Mac sin GPU dedicada.
- Evaluación de técnicas de cuantización: los paquetes KQuant-inspired permiten medir el impacto de 4 y 8 bits frente al FP32 de referencia en un modelo pequeño y bien documentado.
- Completado de texto corto en inglés: el checkpoint base puede usarse para autocompletar frases o generar texto breve en aplicaciones de demostración, siempre con revisión humana por su tasa de error factual.
- Docencia y divulgación: su transparencia en evaluación (perplejidades, pruebas diagnósticas, comparación con SmolLM) lo hace útil para explicar cómo se mide un LLM pequeño.
- Línea base en benchmarks: puede emplearse como referencia de un modelo de 100M entrenado con presupuesto reducido al comparar arquitecturas MoE frente a densas en el rango 100-135M.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 15.428 preguntas de opción múltiple (precisión bruta / precisión normalizada por longitud):

| Checkpoint | ARC-Easy | ARC-Challenge | PIQA | HellaSwag |
|---|---:|---:|---:|---:|
| EscarpmentLLM 100M base | 33,38 / 32,53 | 18,26 / 22,53 | 55,01 / 52,56 | 26,32 / 26,57 |
| EscarpmentLLM 100M chat | 33,59 / 31,73 | 18,52 / 22,35 | 55,06 / 52,83 | 26,35 / 26,78 |
| SmolLM-135M | 61,62 / 56,48 | 26,02 / 28,67 | 68,61 / 68,12 | 35,18 / 42,60 |
| SmolLM2-135M | 64,44 / 58,59 | 28,07 / 29,61 | 68,44 / 68,50 | 35,52 / 43,12 |

Perplejidades comparadas base frente a chat:

| Evaluación | Base | Chat |
|---|---:|---:|
| Texto mixto | 34,60 | 50,71 |
| Wikipedia en inglés simple | 21,93 | 32,82 |
| Wikipedia en inglés | 37,60 | 56,07 |
| Project Gutenberg | 68,28 | 102,25 |
| Respuesta del asistente | 42,12 | 10,58 |
| Capitales correctas (primera palabra) | 0/9 | 1/9 |
| Recuerdo de cuatro colores tras 384 tokens | 4/16 | 4/16 |

Los dos modelos SmolLM de 135M superan a EscarpmentLLM en las cuatro tareas. El autor no comprobó solapamiento entre datos de preentrenamiento y preguntas de benchmark.

## Requisitos de hardware

- VRAM estimada: los pesos originales ocupan 401,1 MB (FP32), por lo que la inferencia cabe holgadamente en cualquier GPU con 1 GB o más; los paquetes mixtos ocupan 78,0 MB.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en Apple silicon y la implementación de referencia es MLX, por lo que el entorno natural es un Mac con chip Apple (M1 o superior).
- Cabe en GPU de consumo: sí, en cualquier RTX o GPU integrada con memoria suficiente para 0,5 GB de pesos; también en CPU.
- Opciones de despliegue: MLX (implementación oficial en Rust y MLX), GGUF para llama.cpp/Ollama; no hay información sobre soporte en vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ARC-Easy | PIQA | HellaSwag | Licencia |
|---|---:|---:|---:|---:|---:|---|
| EscarpmentLLM-100M | 100,3M | 512 | 33,38 % | 55,01 % | 26,57 % | no disponible |
| SmolLM-135M | 135M | no disponible | 61,62 % | 68,61 % | 42,60 % | no disponible |
| SmolLM2-135M | 135M | no disponible | 64,44 % | 68,44 % | 43,12 % | no disponible |

SmolLM2-135M rinde claramente mejor en todas las tareas publicadas, a cambio de un tamaño ligeramente mayor. EscarpmentLLM destaca por su transparencia y por su cuantización mixta de 78 MB, pero no por su rendimiento bruto.

## Limitaciones y advertencias

- Errores factuales documentados: el modelo base responde "Sydney" a la capital de Australia; solo 1 de 9 capitales se acierta en la versión chat.
- Riesgo de alucinación alto: el propio autor advierte que ambos checkpoints cometen errores factuales.
- Contexto muy limitado: 512 tokens, insuficiente para conversaciones largas o documentos.
- Solo inglés; no hay soporte multilingüe.
- El ajuste de instrucciones degrada la perplejidad de texto general (de 34,60 a 50,71 en texto mixto; de 68,28 a 102,25 en Project Gutenberg), por lo que la versión chat es peor para completado de texto.
- Licencia no especificada: no puede asumirse uso comercial sin consultar al autor.
- Rendimiento inferior a modelos de tamaño comparable (SmolLM-135M y SmolLM2-135M) en todos los benchmarks publicados.
- No hay información sobre sesgos, y la evaluación se limita a cuatro tareas de opción múltiple sin comprobar solapamiento con el preentrenamiento.
- El recuento de parámetros no está verificado por la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/au-ai-soc/EscarpmentLLM-100M
- Repositorio GitHub del proyecto: https://github.com/ausaisoc/modelTrainingSample
- Implementación en Rust y MLX: https://github.com/ausaisoc/modelTrainingSample/tree/main/rust-mlx
- Resultados de evaluación: https://huggingface.co/au-ai-soc/EscarpmentLLM-100M/blob/main/evaluation.json
- Checksums de archivos: https://huggingface.co/au-ai-soc/EscarpmentLLM-100M/blob/main/checksums.json
- Resultados V1 y código de entrenamiento: https://github.com/ausaisoc/modelTrainingSample#v1-benchmarks
- Paquetes mixtos base: https://huggingface.co/au-ai-soc/EscarpmentLLM-100M/tree/main/kquant-mixed/base
- Paquetes mixtos chat: https://huggingface.co/au-ai-soc/EscarpmentLLM-100M/tree/main/kquant-mixed/chat
- SmolLM-135M: https://huggingface.co/HuggingFaceTB/SmolLM-135M
- SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Descripción de KQuant: https://www.reddit.com/r/LocalLLaMA/comments/1xu9onk/kquant_new_quantization_technique_37_better/
- LM Evaluation Harness: https://github.com/EleutherAI/lm-evaluation-harness/tree/main/lm_eval/tasks
