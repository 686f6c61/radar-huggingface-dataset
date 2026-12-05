# braindecode/mtrenirs-pretrained

## Resumen

MtReNIRS es un codificador (encoder) preentrenado para señales de espectroscopía funcional del infrarrojo cercano (fNIRS), desarrollado por Chae, Avramidis, Emmanouilidou y Tashev en Microsoft Research, y publicado en el artículo arXiv 2610.36159 (2026). No es un modelo de lenguaje: es un modelo fundacional auto-supervisado que aprende representaciones transferibles de la actividad neurovascular (concentraciones de hemoglobina oxigenada HbO y desoxigenada HbR) para su uso en tareas de decodificación de actividad cerebral.

El repositorio de Hugging Face, mantenido por el proyecto braindecode, contiene únicamente el codificador convertido al formato de la librería `braindecode`, con 1.226.368 parámetros en `model.safetensors`. La cabeza de clasificación no se incluye, porque su anchura de entrada depende del montaje de canales del usuario; `from_pretrained` la construye a partir de `chs_info` y `n_outputs`.

Su relevancia es práctica: ofrece a la comunidad de neuroimagen una inicialización preentrenada para fNIRS en lugar de entrenar desde cero con datasets pequeños, y una conversión verificada bit a bit contra los pesos originales de Microsoft, con licencia MIT. La ventana de entrada es de 10 segundos a 10 Hz (100 muestras) por canal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer con tokenización signal + spatial (MtReNIRS) |
| Parametros totales | 1.226.368 (codificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 100 muestras (10 s a 10 Hz) por ventana; se ha verificado también con 300 muestras |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no aplica (señales fNIRS, no texto) |
| Licencia | MIT (Copyright Microsoft Corporation) |
| Formato de pesos | safetensors (mas `mtrenirs_10s.pt` original en PyTorch) |

## Arquitectura y entrenamiento

El modelo es un codificador transformer que procesa señales fNIRS multicanales. La entrada son ventanas de 10 s a 10 Hz (100 muestras) de HbO/HbR, cada canal estandarizado (z-score) sobre su registro y recortado a ±6, con las posiciones de los canales en el espacio estándar 10-05. El codificador consta de dos módulos de embedding: una proyección de señal (`embed.signal_proj`) y un MLP espacial (`embed.spatial_mlp`) que incorpora la geometría del montaje, seguidos del cuerpo transformer. El checkpoint tiene 104 tensores.

El preentrenamiento es auto-supervisado (self-supervised), según el título del artículo, sobre una colección de 12 datasets públicos de fNIRS: on007554, Chen2023, Defenderfer2019, on004541, on007420, Hudak2017, on005935, on007473, Shin2018, Spape2023, on007738 y on004973. La información disponible no detalla el número de tokens ni si hubo ajuste por RLHF o DPO (no aplica a un modelo de señales). La conversión a braindecode renombra 6 claves de embedding sin alterar ningún valor: los 104 tensores son idénticos bit a bit al `mtrenirs_10s.pt` original (sha256 `0960d02f…`).

## Capacidades

- Extracción de representaciones (features) de señales fNIRS de HbO/HbR para transferencia a tareas downstream.
- Clasificación mediante una cabeza construida por `from_pretrained` según `chs_info` y `n_outputs` (fine-tuning o linear probing).
- Soporte de pooling configurable: `channel_temporal_mean`, `flatten`, y pooling con máscara de canales (`ch_mask`).
- Manejo de montajes variables: la cabeza se adapta a la geometría de canales del usuario.
- Acepta coordenadas explícitas de canales en el espacio 10-05.
- No soporta tool calling, agentes, generación de texto, visión ni audio: es un modelo de señales neurovasculares.

## Casos de uso

- Decodificación de estados cognitivos (carga mental, atención) en interfaces cerebro-ordenador: se usa el codificador como extractor de features y se entrena una cabeza lineal sobre las representaciones de ventanas de 10 s.
- Detección de respuestas hemodinámicas en estudios de neuroimagen: aprovechar la inicialización preentrenada para datasets pequeños donde entrenar desde cero llevaría a sobreajuste.
- Clasificación de tareas motoras o cognitivas en experimentos fNIRS: fine-tuning del codificador con la cabeza adaptada al montaje concreto del laboratorio.
- Preprocesado inteligente y control de calidad de señales: usar las features para detectar ventanas con artefactos o canales degradados (con `ch_mask`).
- Investigación clínica en neurodesarrollo y envejecimiento: transferencia a cohortes con pocos sujetos gracias a la representación preentrenada sobre 12 datasets.
- Benchmarking reproducible en braindecode: servir de baseline preentrenado frente a modelos entrenados desde cero en pipelines de evaluación de BCI.
- Aplicaciones de neuroergonomía en entornos reales: monitorización de carga de trabajo con ventanas cortas de 10 s, adecuadas para inferencia en tiempo casi real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la verificación de equivalencia numérica de la conversión: 60 de 60 comparaciones bit a bit iguales (diferencia absoluta máxima 0,0) entre `from_pretrained` y el `MtReNIRS` original, en float32 y float64, con entrada fija a 100 y 300 muestras, distintos modos de pooling y máscaras de canal.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float32, dado el tamaño de 1,2 M de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM; no requiere A100 ni H100. CPU es suficiente para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3050, RTX 4090, etc.), y también en CPU.
- Opciones de despliegue: PyTorch nativo con la librería braindecode; los pesos son safetensors y se cargan con `MtReNIRS.from_pretrained`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un coste despreciable frente al preprocesado de la señal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MtReNIRS (este) | 1,23 M | 100 muestras (10 s) | fNIRS (HbO/HbR) | MIT | Hugging Face (braindecode) |
| Alternativas fNIRS preentrenadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (modelos fundacionales preentrenados para fNIRS) con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de propósito general: solo procesa señales fNIRS en el formato esperado (10 Hz, HbO/HbR, ventanas de 100 muestras, z-score por registro, recorte a ±6).
- Requiere las posiciones de canal en el espacio estándar 10-05 en `loc[:3]`; montajes fuera de ese espacio pueden degradar el rendimiento.
- La cabeza de clasificación no está incluida: es obligatorio fine-tuning o linear probing antes de usar el modelo en una tarea concreta.
- Riesgo de sobreajuste y de transferencia limitada si el dataset downstream difiere de la distribución de los 12 datasets de preentrenamiento (población, dispositivo, paradigma).
- No hay benchmarks publicados que permitan estimar el rendimiento esperado en tareas concretas.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datasets públicos de investigación, la representación puede estar sesgada hacia las poblaciones y protocolos de esos estudios.
- Licencia MIT permite uso comercial, pero el modelo no está validado para uso clínico ni diagnóstico; debe tratarse como herramienta de investigación.
- La conversión está verificada bit a bit, pero cualquier cambio en versiones de braindecode posteriores a `32850d0b` podría alterar el comportamiento de carga.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/mtrenirs-pretrained
- Repositorio original: https://github.com/microsoft/MtReNIRS
- Model card del autor: https://github.com/microsoft/MtReNIRS/blob/main/MODEL_CARD.md
- Commit de referencia: https://github.com/microsoft/MtReNIRS/tree/16c3082747b689233f123519d2590b88631afb2d
- Documentación de `braindecode.models.MtReNIRS`: https://braindecode.org/stable/generated/braindecode.models.MtReNIRS.html
- Artículo: arXiv 2610.36159 (Chae et al., 2026)
