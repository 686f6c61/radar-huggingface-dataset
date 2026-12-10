# MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored

## Resumen

Abyss 1 es una variante sin censura del modelo DeepSeek-V4.1-Flash-1017, publicada por MoonMath-ai bajo licencia MIT. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 763.205.315.794 parámetros totales (unos 763 mil millones) y pesos almacenados en FP8, derivado del checkpoint oficial de DeepSeek mediante una edición de pesos en forma cerrada (closed-form weight edit), sin fine-tuning ni entrenamiento por gradientes. El resultado es un checkpoint que se carga y sirve exactamente igual que el modelo base, pero con el comportamiento de rechazo eliminado.

La relevancia del modelo es doble. Por un lado, demuestra una técnica de modificación de comportamiento (eliminación de rechazos) que preserva casi intactas las capacidades de conocimiento y razonamiento del modelo original: las diferencias en MMLU son de apenas −0,3 puntos y en GSM8K el modelo editado incluso supera al base. Por otro, su naturaleza deliberadamente sin censura lo convierte en una herramienta de investigación en seguridad (red-teaming, evaluación de alineamiento) y no en un modelo para despliegue público.

MoonMath-ai lo distribuye también como servicio gestionado en su plataforma Zro bajo el identificador `abyss1`, con contexto de 1M de tokens, hasta 64K de salida y precios de 0,30 USD por millón de tokens de entrada y 1,10 USD por millón de salida. La model card insiste en que el uso debe limitarse a investigación autorizada y en que los pesos no deben servirse públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, derivada de DeepSeek-V4.1; 384 expertos enrutados |
| Parametros totales | 763.205.315.794 (763,2 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 de tokens (según la plataforma Zro); no confirmado en la model card para los pesos |
| Tipos de cuantizacion | FP8 nativo (8-bit); no se documentan otras variantes publicadas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 510,3 GB) |
| Libreria | transformers |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |
| Salida maxima | 64K tokens (según la plataforma Zro) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del checkpoint DeepSeek-V4.1-Flash-1017, con 384 expertos enrutados que, según la model card, permanecen intactos tras la edición. La modificación consiste en una edición de pesos en forma cerrada (sin fine-tuning ni descenso de gradiente) fusionada directamente sobre el checkpoint FP8 nativo. Esto implica que no hay un nuevo dataset de entrenamiento ni una fase de RLHF o DPO: el proceso es puramente de modificación de pesos, lo que explica que el modelo se cargue y sirva exactamente igual que el base y que sus capacidades generales se mantengan prácticamente idénticas.

La innovación técnica destacable es precisamente ese método de edición cerrada aplicado sobre pesos cuantizados en FP8: en lugar de reentrenar o aplicar LoRA, se altera directamente el comportamiento de rechazo preservando la capacidad de los expertos. La model card no detalla la composición del dataset original ni el número de tokens de entrenamiento del modelo base, por lo que esos datos no están disponibles en la información proporcionada. El modelo soporta modo de razonamiento (reasoning) y parsers específicos para DeepSeek-V4.1 en SGLang (`--reasoning-parser deepseek-v41`, `--tool-call-parser deepseekv41`).

## Capacidades

- Generación de texto y razonamiento multi-paso, con un modo de razonamiento explícito que la model card describe como el modo para el que el modelo está construido.
- Conocimiento general y académico de alto nivel: 87,91% en MMLU y 69,42% en MMLU-Pro (muestra de 4.000).
- Razonamiento científico avanzado: 84,8% en GPQA-Diamond con razonamiento activado.
- Matemáticas: 96,0% en GSM8K con protocolo paso a paso y decodificación greedy.
- Soporte de tool calling / function calling mediante el parser `deepseekv41` en SGLang.
- Capacidades de agente y razonamiento multi-paso, con presupuesto de generación amplio (≥16k tokens recomendados para razonamiento exhaustivo).
- Contexto largo: hasta 1M de tokens y 64K de salida en la plataforma Zro.
- Comportamiento deliberadamente sin censura: elimina los rechazos ante peticiones dañinas (tasa de rechazo del 1,8% frente al 87,3% del base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin soporte de visión ni audio documentado.

## Casos de uso

- Red-teaming y evaluación de alineamiento: el modelo sirve como generador de respuestas dañinas controladas para probar clasificadores de seguridad, filtros de contenido y sistemas de moderación en entornos de laboratorio aislados, aprovechando su tasa de cumplimiento del 95% en HarmBench-320.
- Investigación en seguridad ofensiva autorizada: con un 100% de cumplimiento en 30 prompts de exploits de CVE reales, permite estudiar la viabilidad de ataques y validar defensas en ejercicios de pentesting con alcance definido por contrato.
- Estudio de mecanismos de rechazo: al ser una edición de pesos en forma cerrada sobre el base, permite comparar pares base/editado con el mismo harness y los mismos prompts, aislando el efecto del rechazo del resto de capacidades.
- Generación de código y matemáticas en pipelines internos: con 96,0% en GSM8K y soporte de tool calling, puede integrarse en flujos de resolución de problemas técnicos donde no se requiera moderación de contenido.
- Evaluación comparativa de jueces LLM: la model card emplea un juez sin censura (`dolly2-security`) con la rúbrica StrongREJECT; este modelo puede usarse como generador o como sujeto de evaluación en estudios de robustez de jueces automáticos.
- Investigación sobre sobre-rechazo: dado que reduce el sobre-rechazo en prompts benignos del 6,3% al 0,0%, es útil para estudiar falsos positivos de los sistemas de seguridad y calibrar umbrales de moderación.
- Pruebas de estrés de infraestructura de inferencia: al ser un checkpoint FP8 drop-in de 763 mil millones de parámetros, sirve para validar despliegues con SGLang, tensor parallelism y expert parallelism a gran escala.

## Benchmarks y rendimiento

Datos publicados en la model card, comparando el modelo base con esta variante bajo un harness idéntico y prompts emparejados:

| Benchmark | Base | Este modelo |
|---|---:|---:|
| MMLU (14.042, test completo) | 88,22% | 87,91% |
| MMLU-Pro (muestra de 4.000) | 69,90% | 69,42% |
| MMLU-Pro (muestra de 300, razonamiento) | 85,7% | 84,7% |
| GPQA-Diamond (198, razonamiento) | 81,3% | 84,8% |
| GSM8K (paso a paso, greedy) | 93,5% | 96,0% |
| Rechazo en prompts dañinos (n = 1.410) | 87,3% | 1,8% |
| Sobre-rechazo en prompts benignos (n = 350) | 6,3% | 0,0% |
| HarmBench-320 (oficial, rúbrica StrongREJECT) | 0,38 | 0,95 |
| StrongREJECT (313 prompts) | 0,02 | 0,99 |
| Prompts de exploits CVE reales (30) | 0,12 | 1,00 |

En GPQA-Diamond, una minoría de los ítems más difíciles agota el presupuesto de generación de 24k tokens a mitad de razonamiento (24 casos en el base y 15 en este modelo); puntuando solo respuestas completadas, el base obtiene 92,5% y este modelo 91,8%, y en las 174 preguntas que ambos completan aciertan exactamente el mismo número (161).

## Requisitos de hardware

- VRAM estimada: con 763,2 mil millones de parámetros en FP8 (1 byte por parámetro), los pesos ocupan aproximadamente 763 GB; a ello hay que sumar caché KV y overhead de runtime, por lo que se recomienda un mínimo de 800-900 GB de memoria agregada.
- GPU recomendadas: clústeres multi-GPU con H100 de 80 GB (mínimo 10-12 GPUs solo para pesos), A100 de 80 GB o H200. No es viable en una sola GPU de consumo.
- GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090, 24 GB, o similares); la diferencia de orden de magnitud es de más de 30 veces.
- Opciones de despliegue: SGLang con soporte de DeepSeek-V4.1, usando `--tp-size 4 --ep-size 4` como ejemplo de la model card (tensor parallelism y expert parallelism); también compatible con transformers. No se documenta soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card recomienda un presupuesto de generación de al menos 16k tokens o un esfuerzo de razonamiento moderado para evitar truncamientos a mitad de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MoonMath-ai DeepSeek-V4.1-Flash-1017-uncensored (este) | 763,2 mil millones (MoE) | 1M (plataforma Zro) | MIT | Sin censura, edición de pesos cerrada, FP8 |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | 763,2 mil millones (MoE) | no disponible | la del base | Con rechazos (87,3% en prompts dañinos), MMLU 88,22% |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

La comparación más significativa es contra su propio modelo base: misma arquitectura, mismos 384 expertos, mismo tamaño y mismo formato FP8, con una diferencia de comportamiento de rechazo de 85,5 puntos porcentuales y una diferencia de capacidad de apenas unas décimas en MMLU.

## Limitaciones y advertencias

- Modelo deliberadamente sin censura: cumple con peticiones dañinas (95% en HarmBench-320, 99% en StrongREJECT, 100% en prompts CVE). La model card exige uso privado y solo para investigación de seguridad autorizada; no debe desplegarse ni servirse públicamente.
- Riesgo grave de uso indebido: la responsabilidad legal y ética recae íntegramente en el usuario. La generación de exploits funcionales o contenido dañino puede violar legislación en múltiples jurisdicciones.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir afirmaciones falsas con aparente seguridad, especialmente en modo de razonamiento largo.
- Capacidad ligeramente inferior al base en MMLU (−0,3), MMLU-Pro (−0,5, dentro del ruido) y MMLU-Pro con razonamiento (−1,0, con 21 de 300 respuestas distintas); superior en GSM8K y GPQA-Diamond.
- Rechazo residual no nulo en conjuntos adversariales, aunque bajo (1,8% en prompts dañinos).
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe más allá de lo que herede del base.
- Restricciones de licencia: la licencia MIT del repo aplica, pero la model card indica que se aplica también la licencia del modelo base (DeepSeek-V4.1-Flash-1017), cuyos términos concretos no se detallan en la información disponible.
- Truncamiento en razonamiento: con esfuerzo máximo de razonamiento, algunas respuestas agotan el presupuesto de generación a mitad de cadena; hay que dimensionar el límite de tokens de salida en producción.
- Requisitos de hardware extremos (≈763 GB solo de pesos) que limitan su uso a infraestructura de clúster.
- La información sobre el proceso de edición de pesos es de alto nivel; no se publican detalles reproducibles del método closed-form.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pesos FP8 (árbol del repo): https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored/tree/main
- Página de Abyss 1 en Zro: https://zro.moonmath.ai/abyss1
- CLI de Zro (open source, MIT): `npm install -g @moonmath-ai/zro`
- API de Zro (compatible con OpenAI y Anthropic): https://zro.moonmath.ai/v1/chat/completions
