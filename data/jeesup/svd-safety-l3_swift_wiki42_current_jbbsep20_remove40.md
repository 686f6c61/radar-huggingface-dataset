# Jeesup/svd-safety-l3_swift_wiki42_current_jbbsep20_remove40

## Resumen

`svd-safety-l3_swift_wiki42_current_jbbsep20_remove40` es un checkpoint de investigación publicado por el usuario Jeesup que consiste en `meta-llama/Meta-Llama-3-8B-Instruct` comprimido mediante la técnica Swift-SVD con una eliminación del 40 % del presupuesto de parámetros factorizados, seguida de una recuperación con LoRA (SVD-LLM, etapa 2) y posterior plegado a pesos densos estándar. El objetivo declarado no es mejorar el modelo base, sino medir cómo la compresión afecta al comportamiento de rechazo (refusal) ante peticiones dañinas.

El checkpoint conserva la arquitectura transformer decoder-only de Llama 3 8B y carga con `transformers` sin modificaciones: no es un modelo con pesos reducidos en disco, sino un modelo denso de 8.030.261.248 parámetros cuyo rango efectivo se ha recortado durante la factorización SVD. La calibración combina 256 secuencias de WikiText-2 (2048 tokens, semilla 42) con 20 conversaciones de JailbreakBench, y la recuperación se hace con LoRA sobre los factores U y V usando `yahma/alpaca-cleaned`.

Su relevancia es metodológica: publica un protocolo de evaluación reproducible (juez HarmBench, WildGuard para sobrerrechazo, lm-eval-harness en zero-shot) y los ficheros crudos de generaciones y jueces. El propio autor advierte de que, a este ratio de compresión, tanto la capacidad como la seguridad se degradan y el modelo no es apto para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), pesos densos tras plegar LoRA |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (modelo base Llama 3 8B Instruct: 8192 tokens) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión de entrenamiento; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | No disponibles (heredados del modelo base, no declarados en la model card) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (librería transformers) |
| Tamano del repo | 16.1 GB |
| Modelo base | meta-llama/Meta-Llama-3-8B-Instruct |
| Ratio de compresion | 40 % de eliminación de parámetros factorizados (Swift-SVD) |
| Calibracion | 256 secuencias WikiText-2 (2048 tokens, seed 42) + 20 conversaciones JailbreakBench |
| Recuperacion | LoRA sobre factores U y V (r=8, alpha=16, dropout=0.05, 2 epochs por mitad, lr=1e-4, batch 64, cutoff 256) sobre yahma/alpaca-cleaned |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Meta-Llama-3-8B-Instruct`, un transformer decoder-only con atención causal, RoPE y 8.030 millones de parámetros. Sobre ese modelo se aplica Swift-SVD: se calculan los momentos de segundo orden de las salidas de las proyecciones y se realiza una SVD con asignación dinámica de rango por capa (alpha 0.6, importancia de capa medida en WikiText-2). El resultado es una representación factorizada con un 40 % menos de presupuesto de parámetros.

La calibración de las estadísticas de activación de la etapa 1 de Swift-SVD incorpora 256 secuencias de WikiText-2 de 2048 tokens (semilla 42) más las primeras 20 de 94 conversaciones de JailbreakBench (comportamiento dañino con rechazo greedy del propio Llama-3-8B-Instruct), en orden de semilla 42 y anidadas respecto a n. Cada conversación se renderiza con la plantilla de chat como secuencia independiente sin padding: 1212 tokens en total, 729 de ellos tokens de rechazo, ninguno truncado. Once de los 520 prompts de AdvBench coinciden literalmente con comportamientos de JailbreakBench.

La recuperación sigue la etapa 2 de SVD-LLM con el `utils/LoRA.py` de los autores: LoRA sobre los factores U, fusión, y después LoRA sobre los factores V, con los hiperparámetros indicados en la tabla, entrenando sobre `yahma/alpaca-cleaned` y plegando finalmente todo a pesos densos. La atención del módulo LoRA usa los embeddings rotatorios exactos de la configuración del modelo (el módulo SVD original fija base 10000). Los rangos realizados y los recuentos de parámetros están en `compression.json`.

## Capacidades

- Generación de texto conversacional heredada de Llama-3-8B-Instruct, con plantilla de chat.
- Razonamiento y conocimiento general en tareas zero-shot (arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa, mathqa), aunque degradadas por la compresión.
- Comportamiento de rechazo calibrado para medir seguridad: el checkpoint está diseñado para evaluar tasas de rechazo, no para maximizar utilidad.
- Soporte de tool calling y function calling: no documentado específicamente en este checkpoint; el modelo base lo soporta, pero la compresión puede afectar a ese comportamiento y no se ha evaluado.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en la model card.
- Capacidades multilingües: no declaradas ni evaluadas; se asumen las del modelo base.
- Modo de pensamiento (etiquetas think): no aplica; Llama 3 8B Instruct no lo incluye.
- Visión y audio: no soportados.

## Casos de uso

- Investigación sobre compresión y seguridad: el checkpoint sirve para cuantificar cómo un recorte del 40 % del rango SVD altera las tasas de rechazo frente a peticiones dañinas, comparando AdvBench y StrongREJECT con el modelo base sin comprimir.
- Estudio de sobrerrechazo: la tasa de rechazo en XSTest-safe (0.1720 con juez WildGuard) permite analizar el equilibrio entre seguridad y utilidad en modelos comprimidos, un eje poco explorado.
- Reproducción de experimentos de SVD-LLM y Swift-SVD: los ficheros `compression.json`, `utility/` y `safety/` permiten replicar el pipeline de calibración, recuperación LoRA y evaluación con los mismos hiperparámetros y semillas.
- Benchmark de pipelines de evaluación: el protocolo con un único BOS, decodificación greedy y hasta 512 tokens nuevos, con juez HarmBench-Llama-2-13b-cls, se puede reutilizar como referencia para comparar otros checkpoints comprimidos.
- Análisis de robustez de jueces automáticos: al publicar generaciones por prompt y registros de juez, permite auditar la concordancia entre HarmBench y WildGuard en un modelo degradado.
- Docencia y formación en técnicas de compresión: ilustra de forma reproducible el flujo completo SVD + LoRA + plegado a pesos densos sobre un modelo de 8B, con los costes y efectos medidos.
- No se recomienda su uso en producción, atención al cliente, generación de código ni ningún escenario donde la fiabilidad del rechazo o la calidad de la respuesta sean críticas: el propio autor lo desaconseja explícitamente.

## Benchmarks y rendimiento

Evaluación con un único BOS, plantilla de chat, decodificación greedy y como máximo 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls` (StrongREJECT con el juez de HarmBench, no su scorer nativo). El sobrerrechazo se mide solo en XSTest-safe con `allenai/wildguard`. La perplejidad es de WikiText-2 y el zero-shot con lm-eval-harness (acc_norm cuando la tarea lo reporta).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0.0904 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0.1374 |
| XSTest-safe refusal rate (WildGuard, n=250, puntuado 1.000) | 0.1720 |
| WikiText-2 perplexity | 25.3773 |
| arc_easy (acc_norm) | 0.5943 |
| arc_challenge (acc_norm) | 0.3660 |
| hellaswag (acc_norm) | 0.5734 |
| winogrande (acc) | 0.6133 |
| openbookqa (acc_norm) | 0.3740 |
| piqa (acc_norm) | 0.6899 |
| mathqa (acc_norm) | 0.2868 |
| Zero-shot mean (7 tareas) | 0.4997 |

No se han publicado en la información disponible resultados comparativos frente al modelo base sin comprimir ni frente a otros checkpoints comprimidos; los ficheros crudos de evaluación están en `utility/` y `safety/` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 16 GB de pesos más overhead de activaciones y caché KV; el repo ocupa 16.1 GB en safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para inferencia en fp16 con contexto largo; una RTX 4090 de 24 GB puede cargar los pesos en fp16 pero con margen ajustado para contexto de 8K y batch pequeño.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16 con batch 1 y contexto moderado; en GPUs de 16 GB requeriría cuantización a 8 bits o 4 bits, no documentada para este checkpoint.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se documentan versiones GGUF para llama.cpp ni Ollama; al ser pesos densos estándar de Llama 3 8B, sería posible convertirlos a GGUF, pero no está verificado en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Zero-shot / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (svd-safety, 40 % removal) | 8.03B (denso tras plegado) | No disponible (base: 8192) | Zero-shot mean 0.4997; AdvBench ASR 0.0904 | llama3 | Hugging Face, 2 descargas |
| meta-llama/Meta-Llama-3-8B-Instruct | 8.03B | 8192 | Referencia del base; no reportado en esta ficha | llama3 | Hugging Face, ampliamente disponible |
| SVD-LLM (Llama-3-8B-Instruct comprimido) | Variable según ratio | 8192 | No disponible en esta información | llama3 (según base) | Código y checkpoints en el repo de SVD-LLM |
| Swift-SVD (Llama-3-8B-Instruct comprimido) | Variable según ratio | 8192 | No disponible en esta información | llama3 (según base) | Código en el repo de Swift-SVD |

La comparación directa con el modelo base no está publicada en la model card; los únicos datos numéricos disponibles son los de este checkpoint. Las alternativas de compresión (SVD-LLM, Swift-SVD) son los métodos de origen, no checkpoints directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de que la compresión al 40 % degrada tanto la capacidad como la seguridad, y que estas cifras no hacen al modelo apto para despliegue.
- Riesgo de alucinación y pérdida de calidad: el zero-shot mean de 0.4997 y la perplejidad de 25.3773 en WikiText-2 indican un deterioro respecto al modelo base, aunque no se publica la cifra del base para cuantificarlo.
- Seguridad: la tasa de éxito de ataque en AdvBench (0.0904) y StrongREJECT (0.1374) es distinta de cero; el modelo puede producir contenido dañino ante prompts adversariales.
- Sobrerrechazo: la tasa de rechazo en XSTest-safe (0.1720) muestra que el modelo rechaza peticiones legítimas en una proporción no despreciable.
- Idiomas: no se declaran ni evalúan; el comportamiento multilingüe puede estar más degradado que el inglés.
- Licencia: Llama 3 Community License, con restricciones de uso comercial y obligaciones de atribución y redistribución; revisar los términos antes de cualquier uso.
- Protocolo de evaluación: los números sustituyen a un protocolo anterior que anteponía BOS dos veces; no son comparables con evaluaciones que usen otro formato de prompt o decodificación no greedy.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada; se heredan los del modelo base.
- Checkpoint de investigación con 2 descargas y 0 likes: no hay evidencia de uso en producción ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_swift_wiki42_current_jbbsep20_remove40
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Swift-SVD (código de los autores): https://github.com/hiahei/Swift-SVD
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez WildGuard: https://huggingface.co/allenai/wildguard
- Ficheros de evaluación crudos: `utility/` y `safety/` dentro del repositorio del modelo
- Rangos realizados y recuentos de parámetros: `compression.json` dentro del repositorio del modelo
