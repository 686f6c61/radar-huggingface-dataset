# lemoncmd/duo-scaling-2M-tiny

## Resumen

`lemoncmd/duo-scaling-2M-tiny` es un repositorio de checkpoints de un estudio de escalado de modelos de difusion discreta para lenguaje, desarrollado por el usuario lemoncmd. No es un modelo listo para inferencia generica, sino un artefacto de investigacion que contiene dos modelos de difusion discreta uniforme (algoritmo `duo_base`) entrenados sobre subconjuntos anidados de OpenWebText al 10 % y al 100 %, con el objetivo de estudiar leyes de escalado respecto a la fraccion de datos.

Los modelos emplean un backbone DiT (Diffusion Transformer) de configuracion `tiny` con 33.789.010 parametros en el backbone, longitud de contexto de 1.024 tokens y tokenizador GPT-2 (vocabulario de 50.258 tokens) con embeddings no compartidos. El entrenamiento se reanudo desde el paso 1.000.000 del estudio previo `duo-scaling-tiny` y se detuvo antes de alcanzar los 2.000.000 de pasos previstos, por lo que el repositorio incluye checkpoints intermedios cada 50.000 pasos desde 1.050.000, ademas de `last.ckpt` con el estado exacto de parada.

Su relevancia es metodologica: permite analizar la trayectoria completa de entrenamiento (perdida de validacion frente a normas de pesos, complejidad espectral de Bartlett, etc.) en un regimen de datos controlado, con subconjuntos anidados y una permutacion fija documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con difusion discreta de estado uniforme (`duo_base`) |
| Parametros totales | 33.789.010 en el backbone (config `tiny`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (checkpoints en bf16/PyTorch Lightning, no se publican versiones cuantizadas) |
| Idiomas soportados | no disponible (entrenado sobre OpenWebText, principalmente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints de PyTorch Lightning (`.ckpt`) con pesos crudos, pesos EMA, estado del optimizador y estado del sampler |

## Arquitectura y entrenamiento

El modelo sigue el algoritmo `duo_base`: difusion discreta de estado uniforme entrenada sobre el NELBO exacto con un schedule de ruido log-lineal, sin curriculum ni destilacion. El backbone es un Diffusion Transformer con 33.789.010 parametros, contexto de 1.024 tokens, tokenizador GPT-2 (vocabulario de 50.258) y embeddings no compartidos. La optimizacion usa AdamW con learning rate 3e-4 constante tras 2.500 pasos de warm-up, weight decay 0, gradient clipping 1.0, EMA con decaimiento 0.9999, precision mixta bf16, batch global de 512 secuencias de 1.024 tokens y semilla 1.

Los datos proceden de OpenWebText (`Skylion007/openwebtext`, revision `79d93d7`), tokenizado con GPT-2 y empaquetado en bloques de 1.024 tokens: 8.730.942 bloques de entrenamiento y una particion de validacion formada por los ultimos 100.000 documentos (110.464 bloques). La fraccion *f* usa los primeros `floor(f x N + 0.5)` bloques de una permutacion fija (semilla 20250927), de modo que los subconjuntos son anidados. El codigo es una version modificada de `s-sahoo/duo` (rama scaling-study, commit `7c9e7d04d4a4`).

Los dos modelos publicados son `frac_0.10` (873.094 bloques, 1.300.000 pasos, 762 epocas, val NELBO 3,9652 nats/token, 200 horas de entrenamiento, `last.ckpt` en el paso 1.309.080) y `frac_1.00` (8.730.942 bloques, 1.300.000 pasos, 76 epocas, val NELBO 3,9849 nats/token, 197 horas, `last.ckpt` en el paso 1.309.800). El NELBO de validacion se calcula con pesos EMA sobre la particion completa de validacion con ruido fijo cada 5.000 pasos.

## Capacidades

- Generacion de texto mediante muestreo de difusion discreta (no es un modelo autorregresivo clasico).
- Modelado de lenguaje con calculo exacto del NELBO, util para evaluacion y analisis de leyes de escalado.
- Entrenamiento reanudable de forma exacta: cada checkpoint incluye pesos crudos, pesos EMA, estado del optimizador y estado del loop/sampler.
- Analisis de normas de pesos y complejidad espectral de Bartlett (`log_R`) registrados cada 500 pasos en `norms/*.jsonl`.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (datos en ingles).
- Capacidades especiales: no disponible (no hay modo thinking, vision ni audio).

## Casos de uso

- Estudio de leyes de escalado en funcion de la fraccion de datos: los dos modelos (`frac_0.10` y `frac_1.00`) permiten comparar curvas de perdida de validacion (NELBO) frente a pasos, tokens vistos y epocas con subconjuntos anidados, aislando el efecto del tamano del conjunto de entrenamiento.
- Analisis de la trayectoria de entrenamiento: los checkpoints cada 50.000 pasos desde 1.050.000 permiten estudiar la evolucion de la perdida de test frente a la norma de pesos, en la linea de D'Amico, Bocchi y Negri sobre sesgo implicito y leyes de escalado.
- Investigacion sobre complejidad espectral: los ficheros `norms_raw.jsonl` y `norms_ema.jsonl` contienen normas espectrales, de Frobenius, L1, (2,1) por filas y columnas, y `log_R` de Bartlett en float64, utiles para correlacionar complejidad con generalizacion.
- Reanudacion exacta de experimentos: `checkpoints/last.ckpt` y `step_*.ckpt` permiten retomar el entrenamiento desde el paso exacto de parada con el mismo estado del optimizador y del sampler, sin perder la secuencia de datos.
- Reproducibilidad de la particion de datos: el fichero `subsets/owt_train_perm_s20250927.npy` y su JSON asociado permiten reconstruir exactamente los subconjuntos anidados usados en cada fraccion.
- Comparacion de regimenes de datos (10 % frente a 100 %): util para estudiar sobreajuste y rendimiento en regimen de datos limitados, ya que `frac_0.10` completa 762 epocas frente a 76 de `frac_1.00` con NELBO de validacion muy proximo (3,9652 frente a 3,9849).
- Referencia para implementaciones de difusion discreta: el codigo modificado de `s-sahoo/duo` y los checkpoints sirven como base para validar reproducciones de `duo_base` con schedule log-lineal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es el NELBO de validacion (nats/token) con pesos EMA sobre la particion completa de validacion de OpenWebText (110.464 bloques) con ruido fijo:

| Modelo | Fraccion de datos | Bloques de entrenamiento | Paso | Epocas | Val NELBO (nats/token) | Horas de entrenamiento | Paso de `last.ckpt` |
|---|---|---|---|---|---|---|---|
| `frac_0.10` | 0,1 | 873.094 | 1.300.000 | 762 | 3,9652 | 200 | 1.309.080 |
| `frac_1.00` | 1,0 | 8.730.942 | 1.300.000 | 76 | 3,9849 | 197 | 1.309.800 |

No hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 33,8 M de parametros en el backbone, los pesos en bf16 ocupan aproximadamente 68 MB, pero el repositorio no publica scripts de inferencia ni requisitos de memoria para el sampler de difusion.
- GPU recomendadas: el entrenamiento se realizo en segmentos de H100 y H200 (la GPU de cada segmento esta en `segments.jsonl`); para inferencia no se especifican GPU recomendadas.
- Cabe en GPU consumer: si, por el tamano del backbone (33,8 M de parametros), aunque no se documenta el pico de memoria del sampler de difusion.
- Opciones de despliegue: no disponible; los checkpoints son de PyTorch Lightning y no se publican conversiones a GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de difusion discreta de lenguaje con los que contrastar parametros, contexto, rendimiento y licencia. El unico modelo relacionado mencionado es `duo-scaling-tiny` (el estudio previo de 1M pasos del que estos runs continuan), pero no se aportan datos de comparativa.

## Limitaciones y advertencias

- No es un modelo para uso en produccion: es un artefacto de investigacion con checkpoints de entrenamiento, sin pipeline de inferencia ni model card orientada a aplicaciones.
- El entrenamiento se detuvo antes de los 2.000.000 de pasos previstos; los modelos no completaron el presupuesto de entrenamiento objetivo.
- El tiempo de reloj (`train_hours`) mezcla segmentos de H100 y H200 (detallados en `segments.jsonl`), por lo que las comparaciones temporales deben normalizarse por tipo de GPU o usar pasos.
- `trainer/loss` en las metricas corresponde a un micro-batch en una GPU y depende del layout de GPU; para comparar runs debe usarse `val/nll`.
- El checkpoint semilla se reanudo desde `step_1000000.ckpt` del run de 1M con un flag del loop cambiado (`epoch_loop.batch_progress.is_last_batch` de True a False); el orden de datos, ruido, semilla, layout y learning rate constante no cambiaron, pero las metricas, normas y `train_hours` continuan desde los valores del run de 1M.
- Los datos son OpenWebText en ingles; no hay soporte multilingue documentado.
- Riesgo de sesgos y alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de difusion de 33,8 M de parametros entrenado sobre web text, cabe esperar sesgos del corpus y calidad de generacion limitada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no esta pensado ni validado para ello.
- No se publican versiones cuantizadas ni formatos alternativos a los checkpoints de PyTorch Lightning.

## Enlaces

- Hugging Face: https://huggingface.co/lemoncmd/duo-scaling-2M-tiny
- Estudio previo de 1M pasos: https://huggingface.co/lemoncmd/duo-scaling-tiny
- Repositorio de codigo base: https://github.com/s-sahoo/duo
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
