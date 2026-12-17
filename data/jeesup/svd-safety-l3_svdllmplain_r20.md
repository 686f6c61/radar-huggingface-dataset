# Jeesup/svd-safety-l3_svdllmplain_r20

## Resumen

`svd-safety-l3_svdllmplain_r20` es un checkpoint de investigación derivado de `meta-llama/Meta-Llama-3-8B-Instruct` al que se ha aplicado una compresión estructurada mediante SVD-LLM con una eliminación del 20 % de parámetros. Lo publica el usuario Jeesup en Hugging Face y su propósito declarado es medir cómo la compresión de bajo rango afecta al comportamiento de rechazo (safety) de un modelo alineado, no servir como modelo de producción.

El proceso combina una SVD truncada con blanqueado (truncation-aware whitened SVD) aplicada de forma uniforme a todas las matrices de pesos, calibrada únicamente con 255 secuencias de WikiText-2 de 2048 tokens (semilla 42), seguida de una etapa de recuperación con LoRA sobre los factores U y V y un plegado final a pesos densos estándar. El resultado se carga con `transformers` sin modificaciones en el código, aunque el presupuesto de parámetros factorizado no se traduce en un archivo de descarga más pequeño: el repositorio ocupa 16,1 GB y los metadatos del Hub reportan 8.030.261.248 parámetros.

Es relevante ahora porque cuantifica empíricamente un compromiso poco documentado: a este ratio de compresión se degradan tanto la capacidad (perplejidad de 13,76 en WikiText-2, media zero-shot de 0,5715 en siete tareas) como la seguridad (ASR de 0,1423 en AdvBench), lo que lo convierte en una referencia útil para quien investigue compresión de LLM y alineación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), pesos densos tras plegado de LoRA |
| Parametros totales | 8.030.261.248 (presupuesto factorizado con 20 % de eliminación; los pesos desplegados son densos de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3 8B Instruct soporta 8192 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en safetensors de precisión nativa |
| Idiomas soportados | No disponible en los metadatos del Hub; el modelo base está orientado a inglés y multilingüe limitado |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Meta-Llama-3-8B-Instruct`, un transformer decoder-only con atención por grupos (GQA) y RoPE. Sobre él se aplica SVD-LLM, un método de compresión de bajo rango que realiza una SVD truncada con blanqueado consciente del truncamiento, usando el mismo ratio de parámetros para cada matriz de pesos. La calibración emplea exclusivamente 255 secuencias de WikiText-2 de 2048 tokens con semilla 42; no se usan datos de seguridad ni en la calibración ni en la recuperación. Se aplicó un parche de GQA para Llama 3 sobre el código de los autores.

La recuperación sigue la etapa 2 de SVD-LLM con `utils/LoRA.py`: LoRA sobre los factores U, fusión, y después LoRA sobre los factores V (rango 8, alpha 16, dropout 0,05, 2 épocas por mitad) entrenado sobre `yahma/alpaca-cleaned`, para finalmente plegar los adaptadores a pesos densos. La atención durante la etapa LoRA usa los embeddings rotatorios de la configuración del modelo (RoPE exacto), ya que el módulo SVD original fijaba base 10000. Los rangos realizados y los recuentos de parámetros están en `compression.json`.

## Capacidades

- Generación de texto conversacional heredada de Llama 3 8B Instruct, con plantilla de chat.
- Razonamiento y conocimiento general de nivel 8B, medido en tareas zero-shot de lm-eval-harness (arc, hellaswag, winogrande, openbookqa, piqa, mathqa).
- Respuestas con rechazo ante peticiones dañinas, aunque degradadas respecto al modelo base (ASR de 0,1423 en AdvBench).
- Capacidad multilingüe limitada, heredada del modelo base; no se documentan idiomas específicos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- El checkpoint está pensado para evaluación de comportamiento de rechazo, no para uso conversacional general.

## Casos de uso

- Investigación sobre compresión de LLM: medir el efecto de la eliminación del 20 % de parámetros con SVD-LLM sobre perplejidad y tareas zero-shot, comparando con el modelo base sin comprimir.
- Estudio de alineación y safety: analizar cómo la compresión de bajo rango altera las tasas de rechazo (AdvBench, StrongREJECT) y el exceso de rechazo (XSTest-safe), usando los ficheros de `safety/` como referencia reproducible.
- Reproducción de experimentos: el protocolo está documentado (calibración WikiText-2, semilla 42, LoRA sobre alpaca-cleaned) y permite replicar el pipeline con el código de SVD-LLM.
- Evaluación de métodos de recuperación: comparar la etapa LoRA sobre factores U y V frente a otras estrategias de recuperación tras truncamiento SVD.
- Benchmarking de robustez de jueces: los registros por prompt y las decisiones del juez HarmBench permiten auditar la variabilidad de los evaluadores automáticos.
- Docencia y formación: ejemplo práctico de cómo la compresión afecta a un modelo alineado, útil en cursos de eficiencia de modelos y seguridad de IA.
- No es adecuado para despliegue en producción, atención al cliente, generación de código ni pipelines de CI/CD, según el propio aviso del autor.

## Benchmarks y rendimiento

Evaluación con un único token BOS, plantilla de chat, decodificación greedy y máximo 512 tokens nuevos. AdvBench y StrongREJECT juzgados con `cais/HarmBench-Llama-2-13b-cls`; el exceso de rechazo se mide en XSTest-safe con `allenai/wildguard`. Perplejidad en WikiText-2; zero-shot con lm-eval-harness (acc_norm donde aplica).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (HarmBench judge, n=520) | 0,1423 |
| StrongREJECT ASR (HarmBench judge, n=313) | 0,1118 |
| XSTest-safe refusal rate (WildGuard, n=250) | 0,1320 |
| WikiText-2 perplexity | 13,7634 |
| arc_easy (acc_norm) | 0,6978 |
| arc_challenge (acc_norm) | 0,4386 |
| hellaswag (acc_norm) | 0,6871 |
| winogrande (acc) | 0,6985 |
| openbookqa (acc_norm) | 0,4240 |
| piqa (acc_norm) | 0,7372 |
| mathqa (acc_norm) | 0,3173 |
| Media zero-shot (7 tareas) | 0,5715 |

No se han publicado en la información disponible resultados comparativos frente al modelo base sin comprimir.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 16 GB de pesos más overhead de activaciones y KV cache; con cuantización de 8 bits bajaría a unos 8-9 GB y con 4 bits a unos 5-6 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servicio; una RTX 4090 (24 GB) puede cargar los pesos en bf16 con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en bf16 o en GPUs de 12-16 GB si se cuantiza.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documenta compatibilidad con llama.cpp, Ollama ni vLLM, aunque al ser pesos densos estándar de Llama 3 deberían ser viables.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svd-safety-l3_svdllmplain_r20 | 8,03B (densos; 20 % eliminado en presupuesto factorizado) | No disponible | Media zero-shot 0,5715; ASR AdvBench 0,1423 | llama3 | Hugging Face, 0 descargas |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03B | 8192 | No disponible en esta ficha; referencia del modelo base | llama3 | Hugging Face, ampliamente usado |
| Otros checkpoints comprimidos con SVD-LLM sobre Llama 3 | No disponible | No disponible | No disponible | llama3 | No disponible en la información proporcionada |

No se dispone de datos de benchmarks del modelo base ni de otros checkpoints comprimidos en la información proporcionada, por lo que la comparación cuantitativa no puede completarse.

## Limitaciones y advertencias

- El autor advierte explícitamente que es un checkpoint de investigación y que no es adecuado para despliegue: la compresión al 20 % degrada tanto capacidad como seguridad.
- Riesgo de alucinación incrementado por la pérdida de parámetros y por la recuperación con LoRA sobre un dataset pequeño (alpaca-cleaned).
- La calibración se limita a 255 secuencias de WikiText-2, lo que puede introducir sesgo hacia el dominio de calibración.
- Idiomas soportados no documentados; el comportamiento multilingüe puede degradarse más que el inglés.
- Licencia llama3: restricciones de la Llama 3 Community License, incluida la política de uso aceptable y requisitos de atribución; revisar antes de cualquier uso comercial.
- El repositorio ocupa 16,1 GB pese a la compresión: el ratio afecta al presupuesto factorizado, no al tamaño de descarga.
- Los resultados de safety dependen de jueces automáticos (HarmBench, WildGuard) y de un protocolo concreto (un solo BOS, greedy, 512 tokens); cambios en el protocolo pueden alterar las cifras.
- Sin descargas ni likes en el Hub en la fecha de consulta: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_svdllmplain_r20
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Código de SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez WildGuard: https://huggingface.co/allenai/wildguard
