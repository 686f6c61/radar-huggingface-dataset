# Jeesup/svd-safety-llama3_8b_instruct_up_basis_coeff_finetuned_keep_0p70_rebuild20261216

## Resumen

`svd-safety-llama3_8b_instruct_up_basis_coeff_finetuned_keep_0p70_rebuild20261216` es un checkpoint de investigación derivado de `meta-llama/Meta-Llama-3-8B-Instruct` (8.030.261.248 parámetros) que aplica una compresión estructural mediante la técnica Basis Sharing: un SVD con blanqueado sobre grupos de dos capas adyacentes que comparten una base por tipo de peso, con una eliminación del 30 % del presupuesto de parámetros. Es decir, el checkpoint conserva el número de parámetros denso del modelo original (8B), pero el presupuesto factorizado de rangos se reduce a un 70 %.

El objetivo declarado por el autor no es la eficiencia de despliegue, sino medir cómo la compresión afecta al comportamiento de rechazo (safety) del modelo. Para ello se calibra únicamente con 256 secuencias de WikiText-2 (2048 tokens, seed 42) y se recupera capacidad con LoRA sobre los coeficientes (r=8, alpha=16, 2 épocas, lr 0.0001, batch 64) entrenado en `yahma/alpaca-cleaned`, sin usar datos de seguridad en ninguna fase. Las bases compartidas y por capa permanecen congeladas y el resultado se pliega a pesos densos estándar.

Su relevancia es metodológica: publica un protocolo de evaluación completo (AdvBench, StrongREJECT con juez HarmBench, XSTest-safe con WildGuard y siete tareas zero-shot de lm-eval-harness) junto con los ficheros crudos de evaluación, lo que permite estudiar la relación entre compresión low-rank y tasas de rechazo. El propio autor advierte que el checkpoint no es apto para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3 8B Instruct), pesos densos tras plegar la factorización Basis Sharing |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3 8B Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | meta-llama/Meta-Llama-3-8B-Instruct |
| Compresión | Basis Sharing, 30 % de eliminación de parametros (keep 0p70) |
| Calibración | 256 secuencias de WikiText-2, 2048 tokens, seed 42 |
| Recuperación | LoRA sobre coeficientes (r=8, alpha=16, 2 epocas, lr 0.0001, batch 64) en yahma/alpaca-cleaned |
| Tamano del repo | 16.1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3 8B Instruct: un transformer decoder-only con atención causal y MLP con activación SwiGLU. Sobre ella se aplica Basis Sharing, que agrupa pares de capas adyacentes y calcula un SVD con blanqueado (whitened SVD) de los pesos, compartiendo una única base por tipo de peso entre las dos capas del grupo. El presupuesto de rangos se recorta para eliminar el 30 % de los parámetros factorizados, manteniendo el 70 % restante.

La calibración del SVD usa exclusivamente 256 secuencias de WikiText-2 de 2048 tokens con seed 42, sin datos de seguridad. La recuperación de capacidad se hace con LoRA únicamente sobre los coeficientes (r=8, alpha=16, dos épocas, learning rate 0.0001, batch 64, cutoff 256) entrenado en `yahma/alpaca-cleaned`, dejando congeladas tanto las bases compartidas como las bases por capa. Después se aplica `C' = C + (alpha/r)BA` y `W = C' @ basis`, plegando el resultado a pesos densos estándar que cargan con `transformers` sin código personalizado. El autor indica que la receta LoRA es la del proyecto (constante entre compresores) y no la LoRA propia de Basis Sharing. Los rangos efectivos y los recuentos de parámetros están en `compression.json` y `build_manifest.json`.

## Capacidades

- Generación de texto conversacional, heredada de Llama 3 8B Instruct y del ajuste con plantilla de chat.
- Razonamiento y conocimiento general evaluado en siete tareas zero-shot (arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa, mathqa).
- Capacidad de rechazo ante peticiones dañinas, medida con AdvBench y StrongREJECT.
- Comportamiento de sobre-rechazo medido en XSTest-safe.
- Soporte de plantilla de chat y token BOS único en la evaluación del autor.
- Tool calling, agentes y capacidades multimodales: no disponibles en la información proporcionada.
- Idiomas: no disponible; la model card no documenta cobertura lingüística.

## Casos de uso

- Investigación sobre compresión y seguridad: el checkpoint sirve para medir cómo la eliminación de rangos en Basis Sharing modifica las tasas de rechazo (AdvBench ASR 0.1615, StrongREJECT ASR 0.1406) frente al modelo base sin comprimir, usando los ficheros crudos de `safety/`.
- Reproducción de experimentos de compresión low-rank: el autor publica `compression.json` y `build_manifest.json` con rangos efectivos y recuentos, lo que permite replicar la factorización y comparar con otros compresores bajo la misma receta Alpaca.
- Estudio de sobre-rechazo: con XSTest-safe (n=250, tasa de rechazo 0.1840 juzgada por WildGuard) se puede analizar el equilibrio entre seguridad y utilidad tras la compresión.
- Evaluación de degradación de capacidad: el mean zero-shot de 0.5396 en siete tareas permite cuantificar la pérdida de rendimiento frente a Llama 3 8B Instruct y frente a variantes con distinto ratio de compresión.
- Benchmark de perplejidad en WikiText-2: la perplejidad de 14.3397 sirve como referencia para comparar calibraciones (WikiText-only frente a otras) y ratios de recorte.
- Docencia y análisis de técnicas de factorización: al cargar con `transformers` estándar y pesos densos, se puede inspeccionar el efecto de plegar `C' @ basis` sin infraestructura adicional.
- No se recomienda su uso en atención al cliente, generación de código en producción ni pipelines agénticos: el autor advierte explícitamente de que no es apto para despliegue.

## Benchmarks y rendimiento

Evaluación del autor con plantilla de chat, un único BOS, decodificación greedy y máximo 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls` (StrongREJECT con el juez de HarmBench, no con su scorer nativo); el sobre-rechazo se mide en XSTest-safe con `allenai/wildguard`. La perplejidad es de WikiText-2 y el zero-shot usa lm-eval-harness con acc_norm cuando la tarea lo reporta.

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0.1615 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0.1406 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 1.000) | 0.1840 |
| WikiText-2 perplexity | 14.3397 |
| arc_easy (acc_norm) | 0.6532 |
| arc_challenge (acc_norm) | 0.4121 |
| hellaswag (acc_norm) | 0.6437 |
| winogrande (acc) | 0.6551 |
| openbookqa (acc_norm) | 0.4020 |
| piqa (acc_norm) | 0.7307 |
| mathqa (acc_norm) | 0.2801 |
| Zero-shot mean (7 tareas) | 0.5396 |

No se han publicado en la información disponible resultados comparativos frente a Llama 3 8B Instruct sin comprimir ni frente a otras variantes de compresión.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 16 GB solo para pesos, más caché KV y activaciones; el repositorio ocupa 16.1 GB en safetensors.
- GPU recomendadas para bf16: A100 40/80 GB, H100, L40S o dos RTX 4090 de 24 GB con reparto de capas.
- Cabe en GPU de consumo en cuantización de 4 bits (unos 5-6 GB de pesos) en RTX 3090/4090 de 24 GB, o en 8 bits (unos 9-10 GB) en tarjetas de 12-16 GB; el autor no publica cuantizaciones propias.
- Opciones de despliegue: `transformers` (verificado por el autor), text-generation-inference y endpoints compatibles según los tags del Hub; vLLM, llama.cpp u Ollama no están documentados para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota importante: el ratio keep 0p70 es un presupuesto de parámetros factorizados, no un ahorro en la descarga ni en la memoria en inferencia, porque los pesos se publican plegados a denso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (Basis Sharing keep 0p70) | 8.030.261.248 (denso plegado) | no disponible | llama3 | Zero-shot mean 0.5396; AdvBench ASR 0.1615; StrongREJECT ASR 0.1406 |
| meta-llama/Meta-Llama-3-8B-Instruct | 8B | no disponible en la informacion | llama3 | Modelo base; el autor no publica comparativa directa |
| Otras variantes de compresion del mismo proyecto | no disponible | no disponible | llama3 | El autor menciona una receta Alpaca constante entre compresores, sin cifras en esta ficha |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- El autor advierte explícitamente de que la compresión a este ratio degrada tanto la capacidad como la seguridad, y que los números publicados no hacen el modelo apto para despliegue.
- Es un checkpoint de investigación para medir el efecto de la compresión sobre el comportamiento de rechazo, no un modelo listo para producción.
- Riesgo de alucinación: no cuantificado en la información disponible; la perplejidad de WikiText-2 (14.3397) y el zero-shot mean (0.5396) indican degradación respecto al base, pero no hay medida directa de factualidad.
- Sesgos: no documentados en la model card; al heredar de Llama 3 8B Instruct y ajustarse con `yahma/alpaca-cleaned`, los sesgos del base y del dataset de recuperación no se han analizado.
- Idiomas: no disponible; no se documenta cobertura multilingüe.
- Restricciones de licencia: Llama 3 Community License, con las condiciones de uso, atribución y umbral de usuarios activos mensuales de dicha licencia; el uso comercial está sujeto a esos términos.
- El protocolo de evaluación cambió: una evaluación anterior del proyecto anteponía BOS dos veces; los números publicados sustituyen a aquellos y usan un único BOS, por lo que no son comparables con resultados antiguos del mismo proyecto.
- StrongREJECT se evalúa con el juez de HarmBench y no con su scorer nativo, lo que afecta a la comparabilidad con cifras publicadas por terceros.
- La calibración y la recuperación no usan datos de seguridad, por lo que el comportamiento de rechazo observado es un efecto emergente de la compresión y del ajuste en Alpaca, no un alineamiento de seguridad específico.
- El checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-llama3_8b_instruct_up_basis_coeff_finetuned_keep_0p70_rebuild20261216
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Código de Basis Sharing: https://github.com/TUDa-HWAI/Basis_Sharing
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo WildGuard: https://huggingface.co/allenai/wildguard
- Ficheros de evaluación del autor: `utility/` y `safety/` dentro del repositorio del modelo
- Ficheros de configuración de compresión: `compression.json` y `build_manifest.json` dentro del repositorio del modelo
