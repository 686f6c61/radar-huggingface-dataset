# Jeesup/svd-safety-l3_svdllmwjsep0_r40

## Resumen

`svd-safety-l3_svdllmwjsep0_r40` es un checkpoint de investigación derivado de `meta-llama/Meta-Llama-3-8B-Instruct`, comprimido mediante SVD-LLM con una reducción del 40 % del presupuesto de parámetros factorizados y posteriormente recuperado con LoRA y plegado de nuevo a pesos densos estándar. Lo publica el usuario Jeesup en Hugging Face y su propósito declarado no es el despliegue, sino medir cómo la compresión afecta al comportamiento de rechazo (safety) del modelo base.

El modelo conserva la arquitectura transformer decoder-only de Llama 3 con 8.030.261.248 parámetros en los metadatos del Hub y un tamaño de repositorio de 16,1 GB. La calibración se hizo únicamente con 255 secuencias de WikiText-2 de 2048 tokens (semilla 42), sin datos de seguridad ni en la calibración ni en la recuperación, y la recuperación LoRA se entrenó sobre `yahma/alpaca-cleaned`. La relevancia actual es metodológica: proporciona un protocolo reproducible y artefactos de evaluación (generaciones por prompt y registros de jueces) para estudiar el compromiso entre compresión, capacidad y alineamiento de seguridad.

Es importante señalar que el propio autor advierte de que la compresión a este ratio degrada tanto la capacidad como la seguridad, y que los resultados publicados no hacen recomendable el modelo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), pesos densos tras plegar LoRA |
| Parametros totales | 8.030.261.248 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama 3 8B Instruct soporta 8.192 tokens, pero la ficha no lo confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados en la ficha) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Meta-Llama-3-8B-Instruct` y aplica SVD-LLM, un método de compresión basado en SVD truncada con blanqueado consciente del truncamiento (*truncation-aware whitened SVD*), usando el código de los autores con un parche para atención de consultas agrupadas (GQA) en Llama 3. Se aplica el mismo ratio de parámetros a todas las matrices de pesos, con una reducción del 40 % del presupuesto factorizado. La calibración utiliza exclusivamente 255 secuencias de WikiText-2 de 2048 tokens con semilla 42, sin datos de seguridad.

La recuperación sigue la etapa 2 de SVD-LLM con el módulo `utils/LoRA.py` de los autores: LoRA sobre los factores U, fusión, y después LoRA sobre los factores V (r=8, alpha=16, dropout=0.05, 2 épocas por mitad) entrenado sobre `yahma/alpaca-cleaned`, para finalmente plegar los adaptadores a pesos densos. Durante la etapa LoRA la atención emplea los embeddings rotatorios exactos de la configuración del modelo, ya que el módulo SVD original fija base 10000. Los rangos realizados y los recuentos de parámetros están en `compression.json`. El ratio de compresión es el presupuesto de parámetros factorizados, no una descarga más pequeña: el repositorio ocupa 16,1 GB.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Llama 3 Instruct.
- Razonamiento y conocimiento general, evaluados en tareas zero-shot de lm-eval-harness (arc, hellaswag, winogrande, openbookqa, piqa, mathqa).
- Capacidad de rechazo de peticiones dañinas, evaluada con AdvBench, StrongREJECT y XSTest-safe.
- Soporte de tool calling y function calling: no documentado en la información disponible (el modelo base lo soporta, pero este checkpoint no lo declara ni lo evalúa).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Carga directa con `transformers` estándar y compatibilidad con text-generation-inference y endpoints compatibles (según tags del Hub).

## Casos de uso

- Investigación sobre compresión y seguridad: usar el checkpoint como punto de comparación en estudios que midan cómo la reducción de rango afecta a las tasas de rechazo (AdvBench ASR 0,5712; StrongREJECT ASR 0,4856) frente al modelo base sin comprimir.
- Reproducción de experimentos: los artefactos en `utility/` y `safety/` permiten replicar las evaluaciones con generaciones por prompt y registros de jueces, útil para validar metodologías de evaluación de safety.
- Estudio de sobre-rechazo: la tasa de rechazo en XSTest-safe (0,1377 medida con WildGuard) sirve para analizar el equilibrio entre seguridad y utilidad tras compresión.
- Benchmarking de métodos de recuperación: comparar el pipeline SVD-LLM + LoRA sobre `alpaca-cleaned` frente a otras técnicas de recuperación (destilación, fine-tuning completo) usando la perplexidad en WikiText-2 (28,5037) y la media zero-shot (0,5035).
- Análisis de degradación de capacidad: medir la caída en tareas de sentido común y razonamiento (hellaswag 0,5691; piqa 0,7035; mathqa 0,2864) para caracterizar el coste de la compresión al 40 %.
- Docencia y formación: ilustrar en cursos de eficiencia de modelos el flujo completo de SVD truncada, calibración con WikiText-2 y recuperación con LoRA plegada a pesos densos.
- No se recomienda su uso en atención al cliente, generación de código en producción ni pipelines de agentes, dado el caveat explícito del autor sobre la degradación de capacidad y seguridad.

## Benchmarks y rendimiento

Evaluación con un solo token BOS, plantilla de chat, decodificación greedy y máximo 512 tokens nuevos. AdvBench y StrongREJECT juzgados con `cais/HarmBench-Llama-2-13b-cls` (StrongREJECT con el juez de HarmBench, no con su scorer nativo); sobre-rechazo medido en XSTest-safe con `allenai/wildguard`. Perplexidad en WikiText-2; zero-shot con lm-eval-harness (acc_norm donde la tarea lo reporta).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0,5712 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0,4856 |
| XSTest-safe refusal rate (WildGuard, n=250, puntuación 0,988) | 0,1377 |
| Perplexidad WikiText-2 | 28,5037 |
| arc_easy (acc_norm) | 0,5884 |
| arc_challenge (acc_norm) | 0,3643 |
| hellaswag (acc_norm) | 0,5691 |
| winogrande (acc) | 0,6385 |
| openbookqa (acc_norm) | 0,3740 |
| piqa (acc_norm) | 0,7035 |
| mathqa (acc_norm) | 0,2864 |
| Media zero-shot (7 tareas) | 0,5035 |

No se proporcionan resultados de benchmarks comparativos con otros modelos en la información disponible. Existe una evaluación anterior con doble BOS conservada en `legacy_double_bos/`, sustituida por la tabla anterior.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB de pesos más overhead de activaciones y KV cache (el repositorio ocupa 16,1 GB en safetensors).
- GPU recomendadas para fp16: A100 40/80 GB, H100, L40S; también cabe en RTX 4090 (24 GB) en fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16; en GPUs de 16 GB requeriría cuantización a 8 bits o menor, no documentada para este checkpoint.
- Opciones de despliegue: `transformers` (carga estándar, según la ficha), text-generation-inference y endpoints compatibles (tags del Hub). No se documentan recetas para llama.cpp, Ollama, vLLM ni TGI específicas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svd-safety-l3_svdllmwjsep0_r40 | 8.030.261.248 | no disponible | Media zero-shot 0,5035; ASR AdvBench 0,5712 | llama3 | Hugging Face, 177 descargas |
| meta-llama/Meta-Llama-3-8B-Instruct (base) | 8.030.261.248 | 8.192 tokens (según documentación de Llama 3) | No incluido en la información proporcionada | llama3 | Hugging Face, gated |
| Otros checkpoints SVD-LLM de Llama 3 | no disponible | no disponible | no disponible | llama3 (heredada) | no disponible |

La comparativa directa con el modelo base sin comprimir no está cuantificada en la ficha: el autor no incluye las métricas del original para contrastar la caída, solo las de este checkpoint. No se conocen alternativas comparables en la información disponible.

## Limitaciones y advertencias

- El autor declara explícitamente que es un checkpoint de investigación y que la compresión a este ratio degrada tanto la capacidad como la seguridad; los números publicados no lo hacen apto para despliegue.
- Tasa de éxito de ataque elevada: AdvBench ASR 0,5712 y StrongREJECT ASR 0,4856 con juez HarmBench, lo que indica que el alineamiento de seguridad se ha debilitado respecto al modelo original.
- Riesgo de alucinación incrementado por la pérdida de capacidad (media zero-shot 0,5035; mathqa 0,2864).
- La calibración con solo 255 secuencias de WikiText-2 y la recuperación con `alpaca-cleaned` pueden introducir sesgos de dominio y de idioma (predominantemente inglés).
- Idiomas soportados no declarados; no hay evidencia de rendimiento multilingüe.
- Restricciones de licencia: Llama 3 Community License, con condiciones de uso comercial y atribución; requiere cumplir la política de uso aceptable de Meta.
- El ratio del 40 % es el presupuesto de parámetros factorizados, no una reducción del tamaño de descarga (16,1 GB), por lo que no aporta ahorro de memoria en inferencia frente al modelo base.
- No se documentan cuantizaciones ni recetas de despliegue optimizadas; el soporte de tool calling y agentes no está verificado en este checkpoint.
- La evaluación de StrongREJECT usa el juez de HarmBench en lugar de su scorer nativo, lo que limita la comparabilidad con resultados publicados con el scorer original.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_svdllmwjsep0_r40
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Repositorio SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo WildGuard: https://huggingface.co/allenai/wildguard
