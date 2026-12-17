# lemoncmd/duo-scaling-wd0.1-tiny

## Resumen

`lemoncmd/duo-scaling-wd0.1-tiny` es un repositorio de checkpoints de un estudio de leyes de escalado (scaling laws) sobre modelos de difusion discreta de lenguaje. El autor, `lemoncmd`, entrena cinco modelos de difusion discreta de estado uniforme ("Duo", algoritmo `duo_base`) con backbone DiT de configuracion `tiny` (33.789.010 parametros en el backbone), identicos salvo por la fraccion del conjunto de entrenamiento utilizada: subconjuntos anidados de OpenWebText con el 10%, 25%, 50%, 75% y 100% de los bloques de entrenamiento.

El objetivo no es publicar un modelo listo para produccion, sino permitir el analisis de la trayectoria completa de entrenamiento: perdida de validacion frente a norma de pesos, complejidad espectral de Bartlett, etc. El entrenamiento sigue en curso (objetivo de 1.000.000 de pasos) y el repositorio es una copia de seguridad de los checkpoints de la rejilla alcanzados hasta la fecha, con 35 checkpoints por modelo a 1M de pasos.

Es relevante para investigadores que estudian scaling laws, difusion discreta para texto y el efecto del weight decay en la dinamica de entrenamiento. No es un modelo de chat ni de instrucciones: es un artefacto de investigacion con checkpoints completos (pesos crudos, pesos EMA, estado del optimizador y estado del sampler).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), difusion discreta de estado uniforme (`duo_base`) |
| Parametros totales | 33.789.010 (backbone, config `tiny`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (checkpoints en PyTorch, sin versiones cuantizadas publicadas) |
| Idiomas soportados | No disponible (entrenado sobre OpenWebText, principalmente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints de PyTorch Lightning (`.ckpt`), con pesos crudos, EMA, estado del optimizador y estado del sampler |
| Tokenizador | GPT-2 (vocabulario 50.258), embeddings no atados |
| Tamano del repositorio | 90,5 GB |

## Arquitectura y entrenamiento

El modelo usa un backbone DiT (Diffusion Transformer) de configuracion `tiny`, con 33.789.010 parametros, contexto de 1.024 tokens, tokenizador GPT-2 de 50.258 entradas y embeddings no atados. El algoritmo es `duo_base`: difusion discreta de estado uniforme entrenada con el NELBO exacto y un schedule de ruido log-lineal, sin curriculum ni destilacion.

El entrenamiento usa AdamW con learning rate 3e-4 constante tras 2.500 pasos de warm-up, weight decay 0.1 desacoplado en un unico grupo de parametros (por lo que tambien se aplica a sesgos, pesos de LayerNorm y embeddings), clipping de gradiente 1.0, EMA con decaimiento 0.9999, precision mixta bf16, batch global de 512 secuencias de 1.024 tokens, 1.000.000 de pasos objetivo y semilla 1. Los datos son OpenWebText (`Skylion007/openwebtext`, revision `79d93d7`), tokenizado con GPT-2 y empaquetado en bloques de 1.024 tokens: 8.730.942 bloques de entrenamiento y 100.000 documentos como split de validacion. Cada fraccion usa el prefijo de una permutacion fija (semilla 20250927), de modo que los subconjuntos son anidados y comparables con el estudio de weight decay 0 (`duo-scaling-tiny`).

El codigo es una version modificada de `s-sahoo/duo` (rama de scaling-study, commit `7ac5b2294c36`). El repositorio incluye, por cada fraccion, checkpoints en los pasos 0, 100, 200, 400, 700, 1k, 1.5k, 2.5k, 4k, 6k, 10k, 15k, 20k, 25k, 50k, 75k, 100k y cada 50k hasta 1M (35 checkpoints a 1M), ademas de metricas de entrenamiento y validacion, normas de pesos cada 500 pasos (crudas y EMA) y metadatos de ejecucion.

## Capacidades

- Generacion de texto mediante muestreo por difusion discreta (no es un modelo autorregresivo).
- Modelado de lenguaje y calculo del NELBO exacto, util para evaluacion de perdida por token.
- No dispone de modo de instrucciones, chat ni ajuste por RLHF/DPO.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el entrenamiento se realizo sobre OpenWebText, mayoritariamente en ingles.
- No hay capacidades de vision, audio ni modo de razonamiento extendido.
- Los checkpoints permiten reanudar el entrenamiento de forma exacta (orden de datos, ruido y learning rate dependen solo del paso).

## Casos de uso

- Investigacion de scaling laws: comparar la perdida de validacion (NELBO) frente al tamano del conjunto de datos entre las cinco fracciones (10%, 25%, 50%, 75%, 100%) para ajustar leyes de escalado en modelos de difusion discreta.
- Analisis de la dinamica de pesos: usar los ficheros `norms/*.jsonl` (normas espectrales, Frobenius, L1, normas (2,1) por fila y columna, complejidad espectral de Bartlett `log_R`) para estudiar la relacion entre norma de pesos y perdida de test, en la linea de D'Amico, Bocchi y Negri.
- Estudio del efecto del weight decay: comparar este repositorio (wd 0.1) con `duo-scaling-tiny` (wd 0), que comparte permutacion de datos, para aislar el efecto del weight decay en la trayectoria de entrenamiento.
- Reproduccion y extension de experimentos: reanudar desde cualquier checkpoint (incluye estado del optimizador y del sampler) para continuar el entrenamiento o lanzar variantes con cambios controlados.
- Evaluacion de metodos de difusion discreta: usar los modelos como linea base `duo_base` con NELBO exacto para comparar con variantes con curriculum, destilacion u otros schedules de ruido.
- Analisis de eficiencia de entrenamiento: los ficheros `segments.jsonl` y `index.csv` registran horas de reloj por segmento y tipo de GPU (H100 y H200), utiles para estudiar coste computacional por paso y por fraccion de datos.
- Docencia y experimentacion en difusion discreta: el modelo `tiny` de 33,8M de parametros y contexto de 1.024 tokens es manejable para estudiar el funcionamiento interno de la difusion discreta en texto.

## Benchmarks y rendimiento

Los unicos resultados publicados son los valores de NELBO de validacion (nats/token) con pesos EMA sobre el split completo de validacion de OpenWebText (110.464 bloques), con ruido fijo, evaluados cada 5.000 pasos:

| Fraccion | Bloques de entrenamiento | Paso | Epocas | Val NELBO (nats/token) | Horas de entrenamiento |
|---|---|---|---|---|---|
| 0.1 | 873.094 | 800.000 | 469 | 3,9984 | 118 |
| 0.25 | 2.182.736 | 800.000 | 188 | 4,0077 | 117 |
| 0.5 | 4.365.471 | 1.000.000 | 117 | 3,9860 | 156 |
| 0.75 | 6.548.207 | 1.000.000 | 78 | 3,9524 | 129 |
| 1.0 | 8.730.942 | 1.000.000 | 59 | 4,0084 | 129 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 33,8M de parametros en el backbone, la inferencia en precision completa (fp32) requeriria aproximadamente 135 MB solo para pesos; en bf16, unos 68 MB, mas el estado de activaciones y del sampler de difusion.
- GPU recomendadas: no disponible. El entrenamiento se realizo en H100 y H200 (segun `segments.jsonl`).
- Compatibilidad con GPU de consumo: previsiblemente si en cualquier GPU moderna con al menos unos pocos GB de VRAM, dado el tamano del modelo, aunque no hay datos publicados de despliegue.
- Opciones de despliegue: no disponible. Los checkpoints son de PyTorch Lightning y no se han publicado conversiones a GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El repositorio no publica mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lemoncmd/duo-scaling-wd0.1-tiny` | 33,8M (backbone) | 1.024 | Difusion discreta (DiT, `duo_base`) | Apache 2.0 | Hugging Face, checkpoints de investigacion |
| `duo-scaling-tiny` (mismo autor, wd 0) | 33,8M (backbone, presumiblemente) | 1.024 | Difusion discreta (DiT, `duo_base`) | No disponible | Hugging Face, mismo estudio con weight decay 0 |
| Modelos autorregresivos tipo GPT-2 small | ~124M | 1.024 | Transformer autorregresivo | MIT (GPT-2) | Ampliamente disponible |

La comparativa con modelos de produccion no es directa: este repositorio contiene checkpoints de investigacion sin ajuste de instrucciones, y su proposito es el analisis de scaling laws, no la inferencia en aplicaciones. No se dispone de datos de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Es un artefacto de investigacion: no es un modelo de chat ni de instrucciones, y no se ha ajustado con RLHF/DPO.
- El entrenamiento esta en curso (objetivo de 1.000.000 de pasos); los resultados pueden cambiar en futuras actualizaciones del repositorio.
- El tiempo de reloj (`train_hours`) mezcla segmentos en H100 y H200; para comparaciones temporales conviene usar pasos o normalizar por tipo de GPU.
- `trainer/loss` en las metricas corresponde a un micro-batch en una GPU y depende del reparto de GPU; para comparar ejecuciones debe usarse `val/nll`.
- `frac_0.10` comenzo como piloto y se incorporo al estudio sin cambios; su configuracion resuelta coincide con el resto salvo los nombres de wandb.
- El modelo esta entrenado sobre OpenWebText, mayoritariamente en ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de sesgos y de alucinacion: no evaluado en la informacion disponible; al ser un modelo de difusion discreta sin ajuste, la calidad de generacion de texto libre no esta caracterizada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no esta pensado ni validado para produccion.
- El repositorio ocupa 90,5 GB debido a los checkpoints completos con estado del optimizador; el almacenamiento y la descarga son costosos.

## Enlaces

- Hugging Face: https://huggingface.co/lemoncmd/duo-scaling-wd0.1-tiny
- Codigo base (version modificada): https://github.com/s-sahoo/duo
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
- Estudio relacionado (weight decay 0): `duo-scaling-tiny` en la misma cuenta de Hugging Face
