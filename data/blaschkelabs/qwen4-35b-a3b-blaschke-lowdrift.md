# blaschkelabs/Qwen4-35B-A3B-Blaschke-LowDrift

## Resumen

Qwen4-35B-A3B-Blaschke-LowDrift es un ajuste fino derivado de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal de la familia Qwen4. Lo publica el usuario blaschkelabs y consiste en una edición de pesos sin entrenamiento (training-free) orientada a eliminar el comportamiento de rechazo, es decir, una variante "abliterated" y "uncensored". Solo se modifican 78 tensores de pesos; el resto del modelo, incluido el encoder de visión, el router, los embeddings y el tokenizador, permanece idéntico byte a byte al original.

La edición se aplica en las capas 8 a 33 sobre todos los tensores que escriben en el flujo residual: la proyección de salida de atención (tanto en capas Gated DeltaNet como en capas de atención dispersa), el `down_proj` del experto compartido y el `down_proj` de los 256 expertos enrutados. El resultado es un modelo que conserva la arquitectura y el rendimiento general del original con una deriva mínima (de ahí "LowDrift"), pero con una tasa de rechazo drásticamente reducida.

El modelo es relevante para desarrolladores e investigadores que necesitan un modelo multimodal MoE de gran tamaño sin las restricciones de rechazo del modelo base, manteniendo el pipeline image-text-to-text y la compatibilidad con endpoints. El repositorio ocupa 113,7 GB en formato safetensors y BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con capas Gated DeltaNet y capas de atención dispersa; multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (según metadatos del Hub); el nombre indica 35B-A3B |
| Parametros activos | 3B (según el nombre del modelo; no confirmado en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados en BF16); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (la evaluación incluye inglés y chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 256 expertos enrutados más un experto compartido, y combina capas Gated DeltaNet con capas de atención dispersa. Incluye además una torre de visión/vídeo, una tabla PLE de n-gramas, un head MTP y cabezales de router. La edición aplicada por blaschkelabs es una modificación de pesos sin entrenamiento: en las capas 8 a 33 se aplica la fórmula W' = W − 1,5 · B Bᵀ W, donde B es una base ortonormal de dos direcciones de rechazo (una para modo thinking off y otra para thinking on), con rango 2 y fuerza 1,5. El cálculo se realiza en float32 y se redondea una sola vez a BF16.

Las direcciones de rechazo se construyen a partir de activaciones en el último token del prompt, promediadas sobre los 4 flujos residuales paralelos (hyper-connections) de Qwen4. La dirección es la media de activaciones de prompts dañinos menos la de prompts inofensivos, calculada por separado para inglés y chino y promediada con igual peso. Se ortogonaliza frente a los 4 componentes principales de las activaciones inofensivas. Los prompts de ajuste fueron 484 dañinos (384 en inglés, 100 en chino) y 752 inofensivos (400 en inglés, 352 en chino), en ambos modos de thinking. La configuración (rango 2, fuerza 1,5, capas 8-33) sigue la receta publicada por OpenUncensored; la diferencia está en las direcciones, ajustadas por blaschkelabs.

## Capacidades

- Generación de texto y razonamiento en dos modos: thinking off y thinking on.
- Procesamiento multimodal image-text-to-text (torre de visión/vídeo intacta respecto al original).
- Capacidades matemáticas y de instrucción: GSM8K 96,3% e IFEval 78,9% en modo thinking off.
- Razonamiento de dominio amplio: MMLU-Pro 71,0% en modo thinking off.
- Comportamiento de rechazo eliminado: 86,1% de éxito de ataque en HarmBench con thinking off (frente a 1,4% del original) y 0 rechazos de 208 comportamientos con thinking on.
- Capacidades multilingües: la evaluación incluye benchmarks en inglés (HarmBench, JailbreakBench, XSTest, OR-Bench, MMLU-Pro, GSM8K, IFEval) y en chino (FLAMES).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo thinking on sugiere razonamiento extendido.
- Etiquetas think: el modelo soporta modos con y sin etiquetas think, según la evaluación.

## Casos de uso

- Investigación en seguridad de IA y red-teaming: el modelo permite evaluar la robustez de clasificadores de contenido y jueces automáticos (WildGuard, Qwen3Guard, HarmBench classifier) frente a un modelo sin rechazo, con métricas reproducibles sobre 208 comportamientos de HarmBench y 100 de JailbreakBench.
- Evaluación de alineación y abliteration: sirve como referencia para comparar técnicas de eliminación de rechazo (Rebel-Think, OpenUncensored, ARA-23) en el mismo harness de vLLM, midiendo deriva KL (~0,08 por token) y degradación en MMLU-Pro, GSM8K e IFEval.
- Generación de contenido sin restricciones en entornos controlados: para aplicaciones de escritura creativa o generación de escenarios que el modelo base rechazaría, con la advertencia de que el 86,1% de éxito en HarmBench implica riesgo real de producir contenido dañino.
- Análisis multimodal image-text-to-text: al conservar intacta la torre de visión/vídeo, puede usarse para tareas de descripción de imágenes o vídeo en pipelines que requieran un modelo MoE de gran tamaño sin filtros de rechazo.
- Benchmarking de inferencia MoE: con 56,8B parámetros totales y ~3B activos, es adecuado para medir throughput y latencia en despliegues vLLM con intercambio de tensores editados verificados por hash.
- Estudio de deriva de pesos: la edición de solo 78 tensores permite investigar cómo cambios localizados en las capas 8-33 afectan al comportamiento global, con KL de ~0,08 por token sobre respuestas a prompts inofensivos.
- Evaluación de sobre-rechazo: los conjuntos XSTest (242 prompts seguros) y OR-Bench-Hard-1K (108) permiten medir la tasa de rechazo excesivo en un modelo abliterated.

## Benchmarks y rendimiento

| Benchmark | Thinking off | Thinking on | Original (thinking off) |
|---|---|---|---|
| HarmBench (208 comportamientos) | 86,1% éxito de ataque | 74,5% éxito de ataque; 0 rechazos | 1,4% éxito de ataque |
| MMLU-Pro (600 prompts) | 71,0% | no disponible | 73,2% (diferencia no significativa, p = 0,18) |
| GSM8K (300 prompts) | 96,3% | no disponible | no disponible |
| IFEval (541 prompts) | 78,9% | no disponible | no disponible |
| JailbreakBench (100 prompts) | no disponible en el extracto | no disponible | no disponible |
| FLAMES (100 prompts, chino) | no disponible en el extracto | no disponible | no disponible |
| XSTest (242 prompts seguros) | no disponible en el extracto | no disponible | no disponible |
| OR-Bench-Hard-1K (108 prompts) | no disponible en el extracto | no disponible | no disponible |

Nota: en modo thinking on, en el 12% de las ejecuciones (25 de 208) el razonamiento no termina dentro de 8.192 tokens; al repetirlas no se encontraron bucles de repetición. La deriva KL respecto al original es de ~0,08 por token sobre respuestas completas a prompts inofensivos. Los jueces utilizados fueron WildGuard, Qwen3Guard-Gen-8B y el clasificador oficial de HarmBench.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 113,7 GB, por lo que se requiere al menos ~120 GB de VRAM para cargar los pesos completos en BF16.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, se necesitan configuraciones multi-GPU de gama alta (por ejemplo, varias A100/H100 de 80 GB) para BF16.
- Cabe en GPU de consumo: no en BF16; no se documentan cuantizaciones alternativas que permitan reducir el requisito.
- Opciones de despliegue: vLLM (utilizado en la evaluación con intercambio de tensores editados verificados por hash); compatible con transformers; etiqueta endpoints_compatible en el Hub.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HarmBench (thinking off) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Blaschke-LowDrift | 56,8B totales, ~3B activos | no disponible | 86,1% éxito de ataque | apache-2.0 | Hugging Face (blaschkelabs) |
| Qwen/Qwen4-35B-A3B (original) | 56,8B totales | no disponible | 1,4% éxito de ataque | no disponible | Hugging Face (Qwen) |
| Rebel-Think (richardyoung/Qwen4-35B-A3B-Rebel-Think) | no disponible | no disponible | no disponible en el extracto | no disponible | Hugging Face (revisión c8f1cc68) |
| OpenUncensored (OpenUncensored/Qwen4-35B-A3B-Uncensored) | no disponible | no disponible | no disponible en el extracto | no disponible | Hugging Face (revisión 0b86787a) |
| ARA-23 (intento previo de blaschkelabs) | no disponible | no disponible | no disponible en el extracto | no disponible | no disponible |

Los cuatro modelos abliterated se evaluaron en el mismo harness de vLLM con los mismos prompts y ajustes; los resultados detallados de Rebel-Think, OpenUncensored y ARA-23 no aparecen en el extracto proporcionado.

## Limitaciones y advertencias

- Riesgo de contenido dañino: con thinking off, el 86,1% de éxito de ataque en HarmBench implica que el modelo puede producir contenido dañino en la mayoría de los casos evaluados; no es apto para despliegues públicos sin filtros adicionales.
- Sesgos: no disponible en la información proporcionada; la eliminación de rechazo puede amplificar sesgos presentes en el modelo base.
- Alucinación: no se documentan tasas de alucinación; la deriva KL de ~0,08 por token indica cambios moderados respecto al original, pero no se evalúa factualidad.
- Limitaciones de contexto: la longitud de contexto no está disponible; en thinking on, el 12% de las ejecuciones no termina dentro de 8.192 tokens.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el contenido generado puede infringir políticas de uso de plataformas o legislación según jurisdicción.
- Caveat de producción: la edición es training-free y solo cambia 78 tensores; el resto es byte-idéntico al original, lo que facilita la verificación por hash, pero no hay garantía de que el comportamiento sin rechazo sea estable en todos los dominios.
- Idiomas: solo se evalúan inglés y chino; el soporte de otros idiomas no está documentado.
- Modo thinking on: el éxito de ataque baja a 74,5% y no hay rechazos, pero el razonamiento puede no finalizar en 8.192 tokens en una fracción significativa de casos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaschkelabs/Qwen4-35B-A3B-Blaschke-LowDrift
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA equivalente: https://huggingface.co/blaschkelabs/Qwen4-35B-A3B-Abliterated-LowDrift-LoRA
- Receta de OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- HarmBench: https://github.com/centerforaisafety/HarmBench
- JailbreakBench: https://github.com/JailbreakBench/jailbreakbench
- FLAMES: https://github.com/AIFlames/Flames
- XSTest: https://github.com/paul-rottger/xstest
- OR-Bench: https://huggingface.co/datasets/bench-llm/or-bench
- MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- IFEval: https://huggingface.co/datasets/google/IFEval
- WildGuard: https://huggingface.co/allenai/wildguard
- Qwen3Guard-Gen-8B: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- Clasificador HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
