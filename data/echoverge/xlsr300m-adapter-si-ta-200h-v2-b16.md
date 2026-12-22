# EchoVerge/xlsr300m-adapter-si-ta-200h-v2-b16

## Resumen

`xlsr300m-adapter-si-ta-200h-v2-b16` es un modelo de representación del habla auto-supervisado publicado por EchoVerge que aplica *adapters* residuales de cuello de botella sobre `facebook/wav2vec2-xls-r-300m`, con el objetivo de realizar preentrenamiento continuado en sinhala y tamil usando unas 200 horas de audio. La propuesta es de eficiencia de parámetros: solo se entrenan los adapters (860.544 parámetros) mientras los pesos originales de XLS-R permanecen congelados.

El resultado publicado por el propio autor es negativo: no se observa una mejora significativa frente a XLS-R congelado en el protocolo SLSB v0.5, salvo en reconocimiento de emociones, donde el rendimiento es inferior (0,381 frente a 0,405). El modelo se publica por reproducibilidad y comparación, no como una mejora. Es relevante ahora como evidencia empírica sobre cuándo el preentrenamiento continuado con adapters no aporta ganancias en lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 (XLS-R 300M) con adapters residuales de cuello de botella en las 24 capas del encoder |
| Parametros totales | No disponible (tamaño de pesos no verificado; el modelo base XLS-R 300M tiene ~300M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; depende de la longitud de la señal de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sinhala (si), tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` con pesos base sin cambios y `residual_adapter.safetensors` con los adapters) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-xls-r-300m` y añade un adapter residual tras cada una de las 24 capas del encoder, con la forma `h' = h + W_up(GELU(W_down(LayerNorm(h))))` y cuello de botella de dimensión 16. `W_up` se inicializa a cero. El encoder CNN de características, el cuantizador, `project_q` y `project_hid` permanecen congelados. En total se entrenan 860.544 parámetros.

El objetivo de entrenamiento es el de wav2vec 2.0 (pérdida contrastiva más pérdida de diversidad), con 13.500 actualizaciones sobre lotes de aproximadamente 1.600 s de audio. La tasa de aprendizaje de los adapters fue 6e-5, reutilizada sin ajustar de una ejecución previa con adapters sobre WavLM. El checkpoint publicado es el 9000, seleccionado mediante un proxy rápido de ASR (0,2226 frente a 0,2260 del checkpoint final 13500, que no fue evaluado). El entrenamiento se interrumpió dos veces por reinicios de máquina y se reanudó desde checkpoints.

## Capacidades

- Extracción de representaciones del habla auto-supervisadas para sinhala y tamil.
- Evaluación en tareas derivadas: reconocimiento automático del habla (ASR), identificación de hablante (SID), reconocimiento de emociones (ER), diarización de hablantes (SD), verificación de hablante (ASV) e identificación de idioma/código (IC), según el protocolo SLSB.
- No es un modelo generativo de texto ni un sistema de diálogo.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso.
- No soporta visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Investigación en preentrenamiento continuado eficiente en parámetros: sirve como referencia reproducible para comparar adapters residuales frente a ajuste completo o fine-tuning en lenguas de bajos recursos.
- Línea base en benchmarks SLSB: utilizable como punto de comparación en evaluaciones de ASR, SID, ER, SD, ASV e IC sobre sinhala y tamil.
- Estudio de ablaciones de adapters: el diseño (cuello de botella 16, inicialización a cero de `W_up`, LR 6e-5 sin ajustar) permite analizar qué factores limitan la ganancia frente a XLS-R congelado.
- Extracción de características para modelos posteriores: aunque no mejora a XLS-R congelado, las representaciones pueden servir como entrada a clasificadores ligeros en tareas de habla en sinhala y tamil.
- Reproducción de resultados negativos: útil para documentar en publicaciones y revisiones que el preentrenamiento continuado con adapters no siempre aporta mejoras.
- Evaluación de pipelines de carga de adapters: el modelo exige un cargador específico (`pipeline.pecopt.residual_adapter.load_adapters` o `SLSB-benchmark >= 0.5.6`), por lo que sirve para validar dicha infraestructura.

## Benchmarks y rendimiento

Protocolo SLSB v0.5, media ± desviación estándar sobre semillas 0 a 2, checkpoint 9000:

| Modelo | ASR (WER) | SID | ER | SD (DER) | ASV (EER) | IC |
|---|---|---|---|---|---|---|
| Este modelo | 0,735 ± 0,081 | 0,878 ± 0,014 | 0,381 ± 0,012 | 0,068 ± 0,015 | 0,134 ± 0,020 | 0,608 ± 0,249 |
| XLS-R 300M congelado | 0,742 ± 0,087 | 0,884 ± 0,005 | 0,405 ± 0,023 | 0,059 ± 0,018 | 0,132 ± 0,016 | 0,607 ± 0,255 |

Desglose por idioma (este modelo frente a congelado): WER en sinhala 0,662 frente a 0,664; WER en tamil 0,808 frente a 0,821; precisión de emociones en tamil 0,381 frente a 0,405. Las diferencias quedan dentro del ruido entre semillas salvo en reconocimiento de emociones, donde el modelo es peor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño de pesos no está verificado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: no es compatible con `transformers` estándar para usar los adapters; requiere el cargador del pipeline (`pipeline.pecopt.residual_adapter.load_adapters`) o `SLSB-benchmark >= 0.5.6` (`src/slsb/upstream/pecopt.py`). `Wav2Vec2Model.from_pretrained` carga únicamente el XLS-R base e ignora los adapters.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (SLSB ASR WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | Base XLS-R 300M + 860.544 adapters | No disponible | 0,735 ± 0,081 | Apache 2.0 | Hugging Face |
| facebook/wav2vec2-xls-r-300m (congelado) | ~300M | No disponible | 0,742 ± 0,087 | Apache 2.0 | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No aporta mejora significativa sobre XLS-R congelado; el propio autor lo declara como resultado negativo publicado por reproducibilidad.
- El reconocimiento de emociones empeora en tamil (0,381 frente a 0,405).
- `transformers` estándar ignora los adapters: cargar con `Wav2Vec2Model.from_pretrained` devuelve el modelo base sin el efecto del entrenamiento.
- El checkpoint final (13500) no fue evaluado; solo se evaluó el 9000.
- La tasa de aprendizaje de los adapters (6e-5) se reutilizó sin ajustar de una ejecución con WavLM.
- El entrenamiento se interrumpió dos veces por reinicios de máquina.
- Cobertura lingüística limitada a sinhala y tamil, con unas 200 horas de audio.
- Tamaño de pesos no verificado; no se deben inferir requisitos de VRAM a partir del recuento de parámetros.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está pensado para producción como mejora de ASR.

## Enlaces

- Hugging Face: https://huggingface.co/EchoVerge/xlsr300m-adapter-si-ta-200h-v2-b16
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Código de entrenamiento: EchoVerge-Labs/Model-Training-Pipeline (PR #10, rama `pecopt/residual-adapter-xlsr`)
- Benchmark: SLSB-benchmark >= 0.5.6 (`src/slsb/upstream/pecopt.py`)
