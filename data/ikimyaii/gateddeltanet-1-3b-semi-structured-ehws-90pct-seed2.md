# ikimyaii/GatedDeltaNet-1.3B-semi-structured-EHWS-90pct-seed2

## Resumen

GatedDeltaNet-1.3B-semi-structured-EHWS-90pct-seed2 es una variante podada del modelo base m-a-p/1.3B-100B-GatedDeltaNet-pure, un transformer híbrido con capas GatedDeltaNet (atención lineal con decaimiento) publicado por el grupo m-a-p. El autor ikimyaii aplica una poda semi-estructurada del 90% sobre todas las capas lineales internas de los bloques, manteniendo embeddings y lm_head densos. El resultado es un checkpoint de 1.466 millones de parámetros (1,3B nominales) con un patrón de ceros uniforme por fila, lo que permite aceleración real en hardware que explota la dispersión estructurada.

El interés de esta ficha no reside en el rendimiento absoluto del modelo (que cae de forma notable respecto al denso), sino en el método: una rutina de dos fases con ADMM (Alternating Direction Method of Multipliers) que combina poda local tipo ALPS con optimización global sobre la pérdida de entropía cruzada y destilación de conocimiento. Todo el proceso se completa en 3,84 horas sobre una única A100 de 40 GB, lo que lo convierte en un caso práctico de compresión agresiva reproducible con recursos modestos.

Es relevante ahora porque demuestra que se puede alcanzar un 89,99% de dispersión efectiva en un modelo de 1,3B con un coste computacional bajo, a cambio de una degradación medible en perplejidad y en tareas de razonamiento zero-shot. Sirve como referencia para quienes investigan poda estructurada, no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GatedDeltaNet (transformer híbrido con atención lineal de decaimiento) |
| Parámetros totales | 1.466.343.808 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó secuencias de 2.048 tokens) |
| Tipos de cuantización | no disponible (pesos en safetensors; el autor evalúa en fp16) |
| Idiomas soportados | no disponible (entrenado sobre C4, predominantemente inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dispersión aplicada | 90% semi-estructurada (0,8999 medida) |
| Modelo base | m-a-p/1.3B-100B-GatedDeltaNet-pure |
| Tamaño del repo | 5,9 GB |

## Arquitectura y entrenamiento

El modelo base es un GatedDeltaNet de 1,3B parámetros entrenado sobre 100B tokens (según el nombre del checkpoint de origen). La arquitectura GatedDeltaNet sustituye la atención cuadrática por un mecanismo de atención lineal con compuerta y decaimiento, lo que reduce el coste de contexto largo. Sobre ese checkpoint, el autor aplica una poda en dos fases:

- **Fase 1 (local, estilo ALPS):** poda cada capa al 70% minimizando el error de reconstrucción ||(W − W0)X||², con matrices de Hessian estimadas a partir de secuencias de calibración de C4.
- **Fase 2 (global):** ADMM sobre la pérdida combinada de entropía cruzada y destilación de conocimiento, con paso Z basado en Diag(H), 128 rondas de 32 pasos, learning rate 0,0006, lambda constante de 0,01, Adam con beta2 = 0,95 y semilla 2. Esta fase lleva la dispersión del 70% al 90%.

Los datos de calibración son las 32.768 secuencias de C4 de 2.048 tokens que usa el código oficial de ELSA, tokenizadas con el tokenizador del propio modelo (fla-hub_hgrn-1.3B-100B), vistas una sola vez. La poda afecta a todas las capas lineales internas de los bloques (240 capas verificadas), mientras que embeddings y lm_head permanecen densos. El patrón es semi-estructurado: cada fila conserva exactamente el mismo número de pesos (el top 10%), de modo que el trabajo por fila queda perfectamente balanceado. El run completo, incluida la evaluación, tarda 3,84 horas en una A100 de 40 GB.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base, aunque degradada por la poda agresiva.
- Razonamiento zero-shot limitado: la precisión media en lm-evaluation-harness cae de 0,5123 (denso) a 0,3815 (podado).
- Comprensión lectora básica y clasificación de pares de frases (rendimiento cercano al denso en boolq y rte).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el calibrado con C4 sugiere dominio predominantemente inglés.
- No dispone de modo thinking, visión ni audio.
- El interés principal es como artefacto de investigación en compresión de modelos, no como modelo de propósito general.

## Casos de uso

- Investigación en poda estructurada: sirve como punto de comparación reproducible para medir el impacto de ADMM de dos fases frente a otras técnicas (SparseGPT, Wanda, ALPS) sobre arquitecturas de atención lineal.
- Estudio de arquitecturas GatedDeltaNet: permite analizar cómo se comporta la atención lineal con decaimiento bajo dispersión extrema, un régimen poco explorado.
- Benchmarking de kernels dispersos: al tener un patrón semi-estructurado uniforme por fila, es útil para validar aceleradores y kernels que explotan el 2:4 o el 90% de dispersión balanceada.
- Docencia y experimentación con compresión: el coste de 3,84 horas en una A100 40GB lo hace viable en entornos académicos con recursos limitados.
- Análisis de degradación por tarea: la tabla de resultados permite estudiar qué capacidades resisten mejor la poda (boolq, rte) y cuáles se destruyen (arc_easy, hellaswag).
- Reproducción de pipelines de destilación: el registro completo en results.json facilita replicar la configuración de ADMM y KD en otros modelos.

## Benchmarks y rendimiento

Perplejidad con el protocolo de evaluación de ELSA (WikiText-2 / C4, fp16, ejecución única):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 10,31 | 13,76 |
| Este modelo (90% sparsity) | 36,37 | 32,63 |

Precisión zero-shot (lm-evaluation-harness):

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,3763 | 0,1800 |
| arc_easy | 0,7222 | 0,3910 |
| boolq | 0,6159 | 0,6095 |
| hellaswag | 0,4629 | 0,2862 |
| openbookqa | 0,2920 | 0,1480 |
| rte | 0,4982 | 0,5271 |
| winogrande | 0,6188 | 0,5288 |
| Media | 0,5123 | 0,3815 |

Dispersión medida sobre los pesos publicados: 0,8999. Verificado en 240 capas que cada fila tiene el mismo número de no-ceros.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: alrededor de 3 GB solo para pesos (1,466B × 2 bytes), más overhead de activaciones y caché; en la práctica, 4-6 GB.
- En cuantización de 8 bits: aproximadamente 1,5 GB de pesos; en 4 bits, en torno a 0,8 GB (no se publican cuantizaciones oficiales).
- GPU recomendadas: A100 40GB (usada por el autor para el run de poda), H100, o cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4090) para inferencia.
- Cabe en GPU consumer: sí, holgadamente, incluso en fp16 con 8 GB.
- Opciones de despliegue: requiere `flash-linear-attention` (`import fla`) y `AutoModelForCausalLM.from_pretrained(...)`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un checkpoint de investigación con pesos en safetensors y sin GGUF, el soporte en esos runtimes no está garantizado.
- Latencia y throughput: no disponibles. La ventaja teórica del patrón semi-estructurado es que el trabajo por fila está balanceado, pero no se publican mediciones de speedup.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (90% sparsity) | 1,466B | no disponible | no disponible | Hugging Face | Poda semi-estructurada, perplejidad WikiText-2 36,37 |
| m-a-p/1.3B-100B-GatedDeltaNet-pure (denso) | 1,3B | no disponible | no disponible | Hugging Face | Base sin podar, perplejidad WikiText-2 10,31 |
| Alternativas de poda tipo SparseGPT/Wanda sobre modelos densos | variable | variable | variable | según implementación | No hay comparación directa publicada en la información disponible |

No se dispone de datos de benchmarks de otros modelos podados comparables en la información proporcionada.

## Limitaciones y advertencias

- Degradación severa del rendimiento: la perplejidad en WikiText-2 se multiplica por 3,5 (de 10,31 a 36,37) y la media zero-shot cae 13 puntos (de 0,5123 a 0,3815).
- Colapso en tareas de razonamiento y sentido común: arc_easy baja de 0,7222 a 0,3910 y openbookqa de 0,2920 a 0,1480.
- Riesgo elevado de alucinación y generación incoherente por la poda agresiva; no recomendado para producción sin validación exhaustiva.
- Licencia no especificada: no se puede confirmar el uso comercial; hay que remitirse a la licencia del modelo base m-a-p/1.3B-100B-GatedDeltaNet-pure.
- Idiomas no documentados; el calibrado con C4 sugiere sesgo hacia inglés.
- Longitud de contexto no documentada; el entrenamiento usó secuencias de 2.048 tokens.
- Ejecución única: los resultados provienen de un solo run con semilla 2, sin intervalos de confianza ni repeticiones.
- Dependencia de `flash-linear-attention`: sin esa librería instalada, el modelo no carga con `AutoModelForCausalLM`.
- Sin cuantizaciones oficiales ni formatos GGUF: el despliegue en runtimes ligeros no está soportado de serie.
- Sesgos conocidos: no documentados por el autor; hereda los del corpus C4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/GatedDeltaNet-1.3B-semi-structured-EHWS-90pct-seed2
- Modelo base: https://huggingface.co/m-a-p/1.3B-100B-GatedDeltaNet-pure
- Tokenizador referenciado: fla-hub_hgrn-1.3B-100B
- Librería flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Paper de GatedDeltaNet: no disponible en la información proporcionada
- Paper de ALPS: no disponible en la información proporcionada
- Paper de ELSA (protocolo de evaluación y calibración): no disponible en la información proporcionada
- Repositorio de lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
