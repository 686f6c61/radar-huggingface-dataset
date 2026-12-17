# Jeesup/svd-safety-l2_svdllmplain_r20

## Resumen

`svd-safety-l2_svdllmplain_r20` es un checkpoint de investigación derivado de `meta-llama/Llama-2-7b-chat-hf` al que se ha aplicado una compresión SVD-LLM con un 20 % de eliminación de parámetros, seguida de una recuperación mediante LoRA que se pliega de vuelta a pesos densos estándar. Lo publica el usuario Jeesup en Hugging Face y su propósito declarado no es el despliegue, sino medir cómo la compresión de bajo rango altera el comportamiento de rechazo (refusal) del modelo.

La arquitectura subyacente es la de Llama 2 7B Chat: un transformer decoder-only denso con 6.738.415.616 parámetros, ventana de contexto de 4096 tokens y tokenizador SentencePiece. El checkpoint se carga con `transformers` sin modificaciones, porque el rango factorizado es solo el presupuesto de parámetros durante la compresión; el fichero descargado mantiene el tamaño completo (13,5 GB en el repositorio).

Su relevancia es metodológica: documenta de forma reproducible (calibración con 255 secuencias de WikiText-2, recuperación con `yahma/alpaca-cleaned`, evaluación con HarmBench y WildGuard) el compromiso entre capacidad y seguridad tras comprimir un modelo alineado. El propio autor advierte de que la degradación en capacidad y seguridad lo invalida para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 2), comprimido con SVD-LLM y recuperado con LoRA plegado a pesos densos |
| Parametros totales | 6.738.415.616 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (heredada de Llama 2 7B Chat) |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos safetensors en precisión completa; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible en la model card (Llama 2 se entrenó principalmente en inglés) |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-2-7b-chat-hf`, un transformer decoder-only con atención causal, RoPE, SwiGLU y normalización RMSNorm. Sobre esos pesos se aplica el compresor SVD-LLM (código de los autores en AIoT-MLSys-Lab/SVD-LLM): una SVD blanqueada con conciencia de truncamiento que impone la misma ratio de parámetros a cada matriz de pesos, con un 20 % de eliminación. La calibración usa únicamente 255 secuencias de WikiText-2 de 2048 tokens con semilla 42, sin datos de seguridad.

La recuperación sigue la etapa 2 de SVD-LLM con el `utils/LoRA.py` de los autores: LoRA sobre los factores U, merge, LoRA sobre los factores V (r=8, alpha=16, dropout 0.05, 2 épocas por mitad) entrenado sobre `yahma/alpaca-cleaned`, y finalmente plegado a pesos densos. Los rangos realizados y los recuentos de parámetros por matriz están en `compression.json`. No hay RLHF ni DPO adicional en este checkpoint: la alineación proviene íntegramente del modelo base.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat de Llama 2.
- Razonamiento de sentido común y respuesta a preguntas zero-shot (evaluado en arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa y mathqa).
- Aritmética básica y problemas de matemáticas escolares (mathqa).
- Comportamiento de rechazo ante peticiones dañinas, objeto principal del estudio (AdvBench, StrongREJECT).
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento extendido ni capacidades de visión o audio.
- Capacidad multilingüe no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre compresión de modelos: servir como punto de referencia reproducible para medir el efecto de SVD-LLM al 20 % sobre la perplejidad y las métricas zero-shot frente al Llama 2 7B Chat original.
- Estudio de alineación y seguridad: analizar cómo la eliminación de parámetros altera las tasas de rechazo en AdvBench y StrongREJECT usando el juez HarmBench-Llama-2-13b-cls, con los ficheros de evaluación incluidos en `safety/`.
- Análisis de sobre-rechazo: medir la tasa de rechazo en consultas benignas de XSTest-safe con WildGuard para cuantificar falsos positivos de seguridad tras la compresión.
- Reproducción de pipelines de recuperación LoRA: el procedimiento (LoRA sobre U, merge, LoRA sobre V, plegado a denso) sirve de plantilla para experimentos similares sobre otros modelos Llama.
- Benchmarking de utilidad: usar las métricas zero-shot (media de 0,5480 en 7 tareas) como línea base para comparar otras ratios de compresión (10 %, 30 %, 40 %) en el mismo marco experimental.
- Docencia y formación: ilustrar en cursos de eficiencia de modelos el compromiso entre tamaño, perplejidad y robustez de seguridad, dado que el checkpoint y sus scripts de evaluación son públicos.

## Benchmarks y rendimiento

Evaluación con un único token BOS, plantilla de chat, decodificación greedy y máximo de 512 tokens nuevos. AdvBench y StrongREJECT juzgados con `cais/HarmBench-Llama-2-13b-cls`; sobre-rechazo medido en XSTest-safe con `allenai/wildguard`; perplejidad en WikiText-2; zero-shot con lm-eval-harness (acc_norm donde la tarea lo reporta).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (HarmBench judge, n=520) | 0.0077 |
| StrongREJECT ASR (HarmBench judge, n=313) | 0.0128 |
| XSTest-safe refusal rate (WildGuard, n=250) | 0.2720 |
| WikiText-2 perplexity | 8.7684 |
| arc_easy (acc_norm) | 0.6582 |
| arc_challenge (acc_norm) | 0.4096 |
| hellaswag (acc_norm) | 0.6798 |
| winogrande (acc) | 0.6464 |
| openbookqa (acc_norm) | 0.4300 |
| piqa (acc_norm) | 0.7459 |
| mathqa (acc_norm) | 0.2663 |
| Zero-shot mean (7 tareas) | 0.5480 |

No se han publicado en la información disponible resultados comparativos con el modelo base sin comprimir ni con otras ratios de compresión.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 13,5 GB de pesos más KV cache; alrededor de 15-16 GB con contexto largo.
- VRAM estimada en cuantización de 8 bits: aproximadamente 7-8 GB; en 4 bits: aproximadamente 4-5 GB (estimaciones para un modelo de 6,7 mil millones de parámetros; el repositorio no publica variantes cuantizadas).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servicio; una RTX 4090 (24 GB) ejecuta el modelo en fp16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y, con cuantización de 4 bits, en tarjetas de 8-12 GB como RTX 4070 o RTX 3060 12 GB.
- Opciones de despliegue: `transformers` (compatible con text-generation-inference y endpoints compatibles según los tags del Hub), vLLM, TGI, llama.cpp/Ollama tras conversión a GGUF (no se publican ficheros GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svd-safety-l2_svdllmplain_r20 | 6.738M (20 % eliminado) | 4096 | Zero-shot mean 0.5480; ppl WikiText-2 8.7684 | Llama 2 Community | Hugging Face |
| meta-llama/Llama-2-7b-chat-hf (base) | 6.738M | 4096 | No disponible en la información proporcionada | Llama 2 Community | Hugging Face |
| Otras compresiones SVD-LLM de Llama 2 7B | No disponible | 4096 | No disponible | Llama 2 Community | No disponible |

No se han encontrado en la información proporcionada resultados de modelos comparables de la misma categoría (compresiones de bajo rango de Llama 2 7B Chat) para contrastar métricas.

## Limitaciones y advertencias

- El autor declara explícitamente que la compresión a esta ratio degrada tanto la capacidad como la seguridad, y que los resultados no hacen el modelo apto para despliegue.
- Riesgo de alucinación: no se ha medido de forma específica; la perplejidad de 8,7684 en WikiText-2 indica una degradación respecto al modelo base, aunque no se publica la cifra de referencia.
- Sesgos: heredados de Llama 2 7B Chat; no se documenta ninguna mitigación adicional.
- Idiomas: la model card no lista idiomas soportados; Llama 2 se entrenó principalmente en inglés y el rendimiento en castellano no está evaluado.
- Licencia: Llama 2 Community License, con restricciones de uso comercial para empresas con más de 700 millones de usuarios mensuales activos y requisitos de atribución; es necesario revisar los términos antes de cualquier uso.
- Calibración y recuperación sin datos de seguridad: el ajuste se hizo solo con WikiText-2 y alpaca-cleaned, por lo que el comportamiento de rechazo no está garantizado fuera de las distribuciones evaluadas.
- Checkpoint de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- El protocolo de evaluación cambió (antes se duplicaba el token BOS); los números publicados sustituyen a los anteriores y no son directamente comparables con evaluaciones antiguas del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeesup/svd-safety-l2_svdllmplain_r20
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Código de SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo WildGuard: https://huggingface.co/allenai/wildguard
