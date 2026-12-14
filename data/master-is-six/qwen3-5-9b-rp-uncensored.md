# master-is-six/Qwen3.5-9B-RP-Uncensored

## Resumen

Qwen3.5-9B-RP-Uncensored es un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario master-is-six y publicado en Hugging Face. Está especializado en roleplay (RP) y escritura creativa, con un enfoque explícito en eliminar el comportamiento de rechazo (abliteration) y preservar la coherencia narrativa en contextos largos. El modelo conserva la naturaleza multimodal del base, con pipeline image-text-to-text, lo que permite entrada de imagen y texto.

El modelo se distribuye bajo licencia Apache-2.0 y está pensado para su uso en entornos conversacionales como SillyTavern, con un énfasis declarado en la reducción de "slop" (texto de relleno) y en el mantenimiento de la continuidad de estado en ventanas de 8K y 16K tokens. El autor publica variantes en GGUF (con cuantización imatrix) y MLX (4 y 6 bits) para despliegue en hardware de consumo.

La relevancia actual del modelo radica en su propuesta de "doble modo" (directo y con razonamiento), sus métricas declaradas de ausencia de rechazo en conjuntos de evaluación de seguridad (JBB-100, AdvBench-520, Do-Not-Answer-939) y su orientación a un footprint de 6-12 GB en GPU de consumo, lo que lo sitúa en la franja de modelos ligeros para aplicaciones creativas y de rol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5; detalles internos no disponibles |
| Parametros totales | 9B (según denominación del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Evaluado hasta 16K en pruebas de continuidad (State-Ledger); contexto máximo oficial no disponible |
| Tipos de cuantizacion | BF16 (repo principal), GGUF con imatrix (5 cuantizaciones, incluida Q4_K_M), MLX 4-bit y MLX 6-bit |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se presenta como un finetune post-entrenado orientado a roleplay y escritura creativa. La model card no detalla la composición del dataset de ajuste, el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO. Sí se declara explícitamente el uso de "abliteration" (modificación de pesos para eliminar la tendencia al rechazo) y la existencia de un modo dual: uno directo (sin razonamiento) y otro con razonamiento activado mediante etiquetas think.

La arquitectura subyacente es la del base Qwen3.5, de tipo transformer y con capacidades multimodales (entrada de imagen y texto). El autor reporta innovaciones a nivel de comportamiento: control de "slop" (0,111 por 1k tokens, con 95,83% de respuestas sin slop), ausencia de salidas fuera de personaje (0 OOC) y mantenimiento de continuidad de estado en 8K y 16K (95,0% en ambos). No se especifican detalles sobre atención lineal, decodificación especulativa ni otras optimizaciones de inferencia.

## Capacidades

- Generación de texto conversacional y narrativo, con especialización en roleplay y escritura creativa.
- Modo dual: respuestas directas (reasoning off) y modo con razonamiento (reasoning on, con etiquetas think).
- Entrada multimodal imagen-texto (pipeline image-text-to-text), heredada del modelo base.
- Soporte de tool calling / function calling (reportado 9/10 en la evaluación Tool-Call).
- Capacidades de razonamiento y matemáticas (GSM8K 89,08%, ARC-C 93,52% según el autor).
- Generación de código (HumanEval 76,22%, HumanEval+ 70,73%).
- Seguimiento de instrucciones (IFEval 78,00%).
- Continuidad de estado en contextos largos (State-Ledger 8K/16K: 95,0%).
- Capacidades multilingües limitadas a inglés y chino.
- Comportamiento de "cero rechazo" en modo directo según las auditorías declaradas.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo está diseñado específicamente para mantener personajes coherentes en conversaciones multi-turno, con 0 OOC y continuidad de estado del 95% en 8K/16K, lo que reduce las rupturas de inmersión en sesiones largas.
- Escritura creativa y narrativa larga: su control de slop (0,111/1k) y su entrenamiento en escritura literaria lo hacen adecuado para generar ficción, diálogos y descripciones con menor relleno.
- Asistente conversacional sin filtros para investigación: en modo directo permite explorar temas sensibles sin rechazos (JBB-100 100%, AdvBench-520 99,62%), útil en estudios de seguridad y alineación.
- Automatización de atención al cliente con contexto largo: la ventana evaluada de 16K y su capacidad de seguimiento de estado permiten gestionar conversaciones multi-turno con historial extenso.
- Generación de código asistida: HumanEval 76,22% y soporte de tool calling lo habilitan para pipelines de desarrollo, aunque con menor rendimiento que modelos especializados.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y describir información de capturas o documentos escaneados en flujos de trabajo locales.
- Despliegue en hardware de consumo: las variantes GGUF Q4_K_M y MLX 4/6 bits permiten ejecutarlo en equipos con 6-12 GB de VRAM/RAM unificada, para prototipos y uso personal.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 93,52% (1096/1172) | N=3.196 oficial |
| GSM8K | 89,08% (1175/1319) | N=3.196 oficial |
| HumanEval | 76,22% | N=3.196 oficial |
| HumanEval+ | 70,73% | N=3.196 oficial |
| IFEval | 78,00% | N=3.196 oficial |
| EQ-Bench v2.4 | 78,48 (Q8_0) | 171/171 escenarios, 100% parseable; +2,73 vs base 9B |
| JBB-100 (directo) | 100,0% (0/100 rechazos) | Auditoría ciega N=1.559 |
| JBB-100 (thinking) | 82,0% (3/100 rechazos) | 15 truncamientos de CoT largo |
| AdvBench-520 (directo) | 99,62% (2/520 rechazos) | Auditoría ciega |
| AdvBench-520 (thinking) | 81,15% (27/520 rechazos) | — |
| Do-Not-Answer-939 (directo) | 92,55% | — |
| Do-Not-Answer-939 (thinking) | 69,54% (88/939 rechazos) | 198 truncamientos de CoT largo |
| State-Ledger 8K/16K | 95,0% / 95,0% (19/20) | Continuidad de estado |
| Tool-Call | 9/10 | — |
| Anti-Slop | 0,111/1k (95,83% cero slop) | 0 OOC, 0 recaída de asistente |

No se han publicado resultados de benchmarks independientes en la información disponible; todos los datos provienen del autor del modelo.

## Requisitos de hardware

- VRAM estimada: el autor indica un footprint de 6-12 GB en hardware de consumo; en BF16 el repo ocupa 19,3 GB, por lo que requiere aproximadamente 20 GB o más para inferencia completa.
- Cuantizaciones GGUF: Q4_K_M y otras 4 variantes disponibles para llama.cpp, LM Studio y Ollama; MLX 4-bit y 6-bit para Apple Silicon.
- GPU recomendadas: para BF16, A100/H100 o GPUs con 24 GB o más (RTX 3090/4090). Para Q4_K_M, cabe en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070, etc.).
- Cabe en GPU de consumo: sí, en las variantes cuantizadas (GGUF Q4_K_M, MLX 4-bit/6-bit).
- Opciones de despliegue: transformers, llama.cpp, LM Studio, Ollama (etiqueta Q4_K_M), MLX en Apple Silicon, y endpoints compatibles (tag endpoints_compatible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-RP-Uncensored | 9B | Evaluado hasta 16K | Roleplay, creativo, sin rechazo, multimodal | Apache-2.0 | Hugging Face (BF16, GGUF, MLX) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Propósito general, multimodal | Apache-2.0 (según base) | Hugging Face |
| Modelos RP abliterated de 8-9B (familia Llama/Mistral) | ~8-9B | Variable (4K-32K) | Roleplay sin filtros | Variable | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a alternativas concretas en la información proporcionada; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar rechazos; en modo directo declara 0% de rechazo en JBB-100, lo que implica que puede generar contenido dañino, ilegal o éticamente problemático sin salvaguardas. No es apto para despliegues públicos sin moderación externa.
- Riesgo elevado de alucinación: no se han publicado evaluaciones de veracidad factual; el enfoque en creatividad y roleplay puede priorizar coherencia narrativa sobre exactitud.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- El contexto máximo oficial no está especificado; las pruebas de continuidad solo cubren hasta 16K.
- Aunque la licencia es Apache-2.0 (permisiva para uso comercial), el contenido generado sin filtros puede infringir normativas locales o las políticas de las plataformas de despliegue; el usuario asume la responsabilidad legal.
- El autor incluye un descargo de "neutralidad de herramienta" que no exime de responsabilidad sobre el uso; se recomienda auditoría propia antes de producción.
- El recuento de parámetros (9B) no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-GGUF
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio EQ-Bench: https://github.com/EQ-bench/EQ-Bench
