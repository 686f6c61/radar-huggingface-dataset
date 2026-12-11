# Charlie320/zils-mini-s1

## Resumen

zils-mini-s1 es un modelo de decisión de 4.539 millones de parámetros (4,54 B) publicado por el usuario Charlie320 en Hugging Face bajo licencia Apache 2.0. Se presenta como un "body" (cuerpo de pesos) para el pool de modelos tipo soup denominado d3-mini, asociado al subred 127 de Bittensor (Zils). El modelo parte de Qwen/Qwen3.5-4B y se construye mediante un promedio uniforme de pesos de cuatro cuerpos base Apache 2.0, seguido de seis fine-tunes LoRA independientes que se fusionan de nuevo en un promedio uniforme.

La propuesta técnica es un modelo especializado en tareas de decisión en formato de examen, con entrenamiento supervisado mediante entropía cruzada combinada con pérdida de Brier (adecuada para calibración de probabilidades). Incorpora una torre de visión heredada del modelo padre, lo que sugiere capacidades multimodales, aunque la model card no detalla su funcionamiento.

Es relevante ahora porque ejemplifica una tendencia creciente: modelos derivados mediante weight souping y LoRA merging sobre bases abiertas, orientados a tareas concretas (decisión, evaluación) en lugar de chat generalista. No obstante, la información pública es muy escasa: cero descargas, cero likes, sin pipeline declarado y sin benchmarks publicados, lo que limita seriamente su evaluación para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B), con torre de visión heredada del padre |
| Parámetros totales | 4.539.265.536 (4,54 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en BF16 según model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,1 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer derivado de Qwen/Qwen3.5-4B, adaptado al "chassis layout" descrito por el autor. El proceso de construcción es un weight soup en dos fases: primero se promedia uniformemente el peso de cuatro cuerpos base Apache 2.0 (torchcast-ai/torchcast-decision-4b, perplexity-ai/pplx-decider-flash-v1.2, vllm-sr/d3-mini y Maincode/Matilda-Decision-v1-Mini, cada uno en un commit concreto); después se realizan seis fine-tunes LoRA independientes de una época sobre ese punto de partida, con rango 32, alpha 64 y learning rate entre 5e-5 y 1e-4, que se fusionan en los pesos y se promedian de nuevo uniformemente.

Los datos de entrenamiento son ítems de decisión en formato de examen, entre 4.100 y 10.000 por fine-tune, generados con la receta pública de autoría de Zils (scripts/author_exam.py) por Claude Opus y por un modelo abierto local, a partir de filas de datasets públicos (BIG-bench y otros, mayoritariamente splits de validación/test reservados, excluyendo tareas usadas en los exámenes semilla públicos) y de respuestas del profesor de relay público de Zils. La pérdida combina entropía cruzada y Brier, lo que apunta a un objetivo de calibración probabilística además de clasificación. No se usaron ítems de exámenes de validador ni ítems semilla públicos.

## Capacidades

- Tareas de decisión en formato de examen: el modelo está entrenado específicamente para responder ítems con estructura de examen y producir decisiones calibradas (la pérdida de Brier sugiere salidas probabilísticas).
- Razonamiento y clasificación sobre opciones múltiples o decisiones estructuradas.
- Capacidades de visión: hereda la torre de visión del modelo padre Qwen/Qwen3.5-4B, aunque la model card no detalla el alcance ni el entrenamiento de esta componente.
- Capacidades lingüísticas: derivadas de Qwen3.5-4B, pero no se documentan idiomas soportados.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Evaluación automática de exámenes y tests de decisión: el modelo está entrenado con ítems en formato de examen y pérdida de Brier, por lo que puede usarse para puntuar o clasificar respuestas con probabilidades calibradas en plataformas de evaluación tipo benchmark.
- Sistemas de decisión con umbral de confianza: la calibración probabilística permite integrar el modelo en pipelines donde la confianza de la predicción determina si se escala a revisión humana.
- Clasificación de ítems en dominios nuevos: la model card menciona tareas de estilo "new-domain" entrenadas con pools públicos, lo que sugiere uso en clasificación de dominios no vistos durante el preentrenamiento base.
- Componente de un pool de modelos (soup pool): puede servir como cuerpo candidato en ensembles o procesos de selección de modelos dentro de infraestructuras tipo Bittensor/Zils, donde se comparan múltiples variantes.
- Investigación en weight souping y LoRA merging: el repositorio documenta explícitamente la receta de construcción, lo que lo hace útil como referencia reproducible para estudiar el efecto del promediado de pesos en modelos de 4 B.
- Experimentación con modelos derivados de Qwen3.5-4B: al compartir arquitectura con el padre, puede integrarse en toolchains existentes para Qwen3.5 y evaluarse en tareas de decisión frente a la base.
- Prototipado de asistentes con entrada visual: la torre de visión heredada permite explorar aplicaciones multimodales, aunque sin garantías documentadas de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,1 GB solo para pesos (coincide con el tamaño del repo), más overhead de activaciones y KV cache; en la práctica, 12-16 GB para contexto moderado.
- Cuantización a 8 bits: alrededor de 4,5-5 GB de pesos, viable en GPUs consumer de 8 GB con contexto corto.
- Cuantización a 4 bits: alrededor de 2,3-2,8 GB de pesos, viable en GPUs de 6-8 GB.
- GPU recomendadas: A100 40/80 GB, H100 para despliegue de alto throughput; RTX 4090 (24 GB) para inferencia BF16 cómoda; RTX 3090/4080 (16-24 GB) para BF16 con contexto moderado.
- Cabe en GPU consumer: sí, en RTX 4090, 3090, 4080 y potencialmente en 3060 12 GB con cuantización 8 o 4 bits.
- Opciones de despliegue: vLLM (soporte estándar para arquitecturas Qwen), llama.cpp/Ollama tras conversión a GGUF, TGI. El formato nativo es safetensors, por lo que requiere conversión para llama.cpp.
- Latencia y throughput estimados: no disponibles; sin benchmarks publicados no es posible estimar tokens por segundo de forma fiable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-s1 | 4,54 B | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Fine-tune de decisión sobre soup de Qwen3.5-4B |
| Qwen/Qwen3.5-4B | ~4 B | no disponible en esta ficha | según modelo padre | Hugging Face, ampliamente usado | Base generalista; zils-mini-s1 deriva de él |
| Maincode/Matilda-Decision-v1-Mini | no disponible | no disponible | Apache 2.0 (según tags del base) | Hugging Face | Uno de los cuatro cuerpos base del soup |
| torchcast-ai/torchcast-decision-4b | ~4 B | no disponible | Apache 2.0 | Hugging Face | Otro cuerpo base del soup |

La comparativa con alternativas generalistas de 4 B (Llama 3.2 3B, Gemma 2 2B, Phi-3.5-mini) no es directa porque zils-mini-s1 está especializado en decisión y no publica benchmarks; no disponible para una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay métricas publicadas de MMLU, HumanEval, GSM8K ni de tareas de decisión, lo que impide validar su calidad frente a la base Qwen3.5-4B.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.
- Idiomas no documentados: se desconoce si conserva el multilingüismo del padre o si el fine-tune lo ha degradado.
- Contexto no documentado: no se especifica la longitud de ventana, dato crítico para planificar despliegues.
- Riesgo de alucinación: al ser un modelo de decisión entrenado con ítems de examen, puede fallar fuera de ese formato y producir respuestas plausibles pero incorrectas en dominios no cubiertos.
- Sesgos: los datos de entrenamiento provienen de datasets públicos y de respuestas generadas por Claude Opus y un modelo abierto local; los sesgos de esas fuentes pueden propagarse sin que se documente ningún proceso de mitigación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card advierte de que los pesos derivan de datasets públicos cuyos términos deben verificarse antes de su reutilización; además, los modelos base tienen sus propias licencias que conviene revisar.
- Naturaleza experimental: el modelo forma parte de un pool de souping (subred Bittensor 127) y su propósito parece ser la experimentación, no la producción.
- La torre de visión heredada no está documentada en cuanto a rendimiento ni a datos de entrenamiento específicos.
- Sin pipeline declarado en Hugging Face: la integración con librerías estándar no está garantizada sin pruebas manuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Charlie320/zils-mini-s1
- Modelo base principal: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuerpo base 1: https://huggingface.co/torchcast-ai/torchcast-decision-4b
- Cuerpo base 2: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.2
- Cuerpo base 3: https://huggingface.co/vllm-sr/d3-mini
- Cuerpo base 4: https://huggingface.co/Maincode/Matilda-Decision-v1-Mini
