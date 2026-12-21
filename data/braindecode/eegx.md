# braindecode/EEGX

## Resumen

EEGX (variante `EEGX-v2-d8w64-TUAB`) es un modelo fundacional de electroencefalografía (EEG) desarrollado por el proyecto Braindecode, entrenado desde cero sobre el corpus clínico TUH Abnormal EEG Corpus (TUAB). Su objetivo es proporcionar un codificador (*encoder*) auto-supervisado capaz de extraer representaciones generales de señales EEG que puedan reutilizarse en tareas downstream de clasificación neurológica, como la detección de patología o la identificación de potenciales evocados P300.

A diferencia de los checkpoints de investigación de Emotiv, estos pesos se entrenaron de forma independiente y se publican bajo licencia BSD-3-Clause, lo que permite uso académico, open source y comercial sin restricciones. El modelo emplea una arquitectura híbrida (`eegx_hybrid_v2`) que combina un tokenizador de señal cruda con una rama de FFT enventanada con Hann, seguida de un transformer de 8 capas con post-RMSNorm. Con 402.258 parámetros en el codificador y un tamaño de 1,7 MB en `model.safetensors`, está pensado para ser ligero y desplegable en entornos de investigación con recursos limitados.

La relevancia actual radica en que cubre un nicho poco poblado: modelos fundacionales de EEG con licencia permisiva, código de entrenamiento reproducible y evaluación sobre benchmarks públicos (TUAB y NeuralBench P3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `eegx_hybrid_v2` (`d8w64`): tokenizador híbrido de señal cruda + rFFT ortogonal enventanada con Hann, transformer de 8 capas con post-RMSNorm, Q/K-RMSNorm y escalares residuales aprendidos |
| Parametros totales | 402.258 (codificador); 424.354 según metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto textual; ventana de entrada de 10 s a 128 Hz (1.280 muestras), 40 parches × 19 canales = 760 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de señal, no de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | `safetensors` (`model.safetensors`, 1,7 MB) |
| Dimensiones internas | `embed_dim=64`, `n_layers=8`, `n_heads=8`, `hidden_dim=256`, `patch_size=32`, `drop_prob=0.1` |
| Frecuencia de muestreo | 128 Hz (`patch_size=32` = 0,25 s por parche) |
| Filtrado | Paso banda FIR Hamming de fase cero `0.5–45.0 Hz` (`firwin`) |
| Normalizacion | z-score por grabación y por canal, recortado a `[-15, 15]` |
| Montaje de preentrenamiento | 19 canales TUH en orden `colin27_1005`: Fp1 Fp2 F3 F4 C3 C4 P3 P4 O1 O2 F7 F8 T7 T8 P7 P8 Fz Cz Pz |
| Codificacion espacial | Coordenadas 3D normalizadas a esfera unitaria de MNE `colin27_1005` (343 sitios) con frecuencias sin/cos espaciadas logarítmicamente |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida de tipo transformer con un tokenizador específico para EEG. Cada ventana de señal se procesa por dos vías: una rama de señal cruda y una rama de rFFT ortogonal enventanada con Hann. Esta doble representación busca capturar tanto la morfología temporal como el contenido espectral de la señal. El transformer tiene 8 capas con post-RMSNorm, Q/K-RMSNorm y escalares residuales aprendidos, con `embed_dim=64` y 8 cabezas de atención. La codificación espacial de los electrodos se realiza mediante coordenadas 3D normalizadas a esfera unitaria extraídas de MNE `colin27_1005`, con frecuencias sin/cos espaciadas logarítmicamente, lo que permite generalizar a montajes de 10-05 arbitrarios.

El preentrenamiento se realizó sobre el split `train` de TUAB (2.717 grabaciones, 2.076 sujetos únicos, ~930 horas de EEG clínico), con una división por sujeto 90/10 sin fuga de datos (335.863 ventanas de entrenamiento y 36.647 de validación). El split oficial `TUAB/eval` (276 grabaciones) se mantuvo estrictamente fuera del preentrenamiento. El objetivo es un autoencoder enmascarado asimétrico con 75 % de tokens enmascarados aleatoriamente, codificador visible, predictor de 1 capa con atención cruzada y decodificador de 4 capas. La pérdida combina `L_raw_mse` y `L_SoftDiCT` con peso unitario (`kernels=(9, 15)`, `dilations=(1, 2, 4, 8, 16)`, `G=8` grupos, `K=32` kernels por grupo, `tau=1.0`).

La optimización usó `StableAdamW` (`lr=2.4e-4`, `betas=(0.9, 0.95)`, `eps=1e-9`, `weight_decay=0.01`), warmup lineal de 10 épocas y decaimiento coseno hasta `1e-5`, clipping de gradiente 5.0, batch global 256 (`32 × 8` HPUs Intel Gaudi2), precisión `bf16-mixed` y 100 épocas (12 h 22 min, sin NaN). El código de entrenamiento completo, la configuración y los logs por época están incluidos en el repositorio (`train/`).

## Capacidades

- Extracción de características de EEG: produce tokens (`features`, forma `(batch, 760, 64)`) y una representación global (`embedding`, forma `(batch, 64)`) mediante mean-pooling.
- Clasificación downstream mediante `reset_head(n_outputs=N)` para añadir una cabeza de clasificación nueva y ajustar el modelo a tareas específicas.
- Detección de patología en EEG (tarea TUAB): clasificación binaria de normalidad/anormalidad a nivel de grabación y de ventana.
- Detección de potenciales evocados P300 (tarea NeuralBench P3).
- Generalización a montajes 10-05 arbitrarios: el banco de codificación espacial cubre los 343 electrodos de `colin27_1005`, incluidos alias heredados `T3/T4/T5/T6`, y permite alinear canales mediante `chs_info` o adaptadores de montaje.
- Procesamiento de señales con requisitos de preprocesado definidos: filtrado 0,5–45 Hz y normalización z-score por grabación y canal.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio o lenguaje).

## Casos de uso

- Detección de patología neurológica en EEG clínico: el modelo se ajusta con `reset_head(n_outputs=2)` sobre grabaciones TUAB y clasifica normalidad/anormalidad a nivel de grabación (AUROC 0,8616 en el split eval) y de ventana (AUROC 0,8071), lo que permite triaje automático de estudios EEG.
- Investigación en interfaces cerebro-computador (BCI): las representaciones `embedding` de 64 dimensiones sirven como características para clasificadores ligeros en tareas de imaginación motora o detección de eventos, evitando entrenar codificadores desde cero con datasets pequeños.
- Detección de potenciales evocados P300: el modelo se evalúa en NeuralBench P3 (balanced accuracy 0,5997, AUROC 0,664) y puede integrarse en pipelines de paradigmas oddball para investigación cognitiva.
- Extracción de características para clustering y análisis exploratorio: los tokens `(760, 64)` por ventana de 10 s permiten agrupar segmentos de EEG por similitud en estudios de sueño, epilepsia o estados cognitivos.
- Ajuste fino con datasets propios de montaje reducido: gracias a la codificación espacial de 343 sitios, un laboratorio con un subconjunto de canales puede alinear su montaje a `colin27_1005` y reutilizar los pesos preentrenados sin reentrenar el codificador.
- Prototipado rápido en entornos con recursos limitados: con 1,7 MB de pesos y 402.258 parámetros, el modelo cabe en CPU y en GPU consumer, lo que facilita experimentos de validación antes de escalar a modelos mayores.
- Educación y reproducción científica: el repositorio incluye el script de preentrenamiento, la configuración exacta y el historial de 100 épocas, lo que permite reproducir el entrenamiento en 8 HPUs Gaudi2 o adaptarlo a otros aceleradores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Pathology Detection (TUAB) | TUH Abnormal EEG Corpus (TUAB eval) | Recording Balanced Accuracy | 0,7887 |
| Pathology Detection (TUAB) | TUH Abnormal EEG Corpus (TUAB eval) | Recording AUROC | 0,8616 |
| Pathology Detection (TUAB) | TUH Abnormal EEG Corpus (TUAB eval) | Recording Accuracy | 0,7947 |
| Pathology Detection (TUAB) | TUH Abnormal EEG Corpus (TUAB eval) | Window Balanced Accuracy | 0,7389 |
| Pathology Detection (TUAB) | TUH Abnormal EEG Corpus (TUAB eval) | Window AUROC | 0,8071 |
| P300 ERP Detection (NeuralBench) | NeuralBench EEG P3 | Balanced Accuracy | 0,5997 |
| P300 ERP Detection (NeuralBench) | NeuralBench EEG P3 | AUROC | 0,664 |

No se han publicado en la información disponible resultados de benchmarks adicionales ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el codificador de 402.258 parámetros y una ventana de 10 s (entrada `(batch, 19, 1280)`); el tamaño real depende del batch y de las activaciones intermedias del transformer de 8 capas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo se entrenó en 8 HPUs Intel Gaudi2, pero la inferencia no requiere hardware especializado.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: librería `braindecode` (carga mediante `EEGX.from_pretrained("braindecode/EEGX")`), PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento TUAB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EEGX v2 (`d8w64`, este modelo) | 402.258 (codificador) | 10 s a 128 Hz, 760 tokens | Recording AUROC 0,8616 | BSD-3-Clause | Hugging Face (`braindecode/EEGX`) |
| Checkpoints de investigación de Emotiv (referenciados en la model card) | No disponible | No disponible | No disponible | Solo investigación | No disponible en la información |
| Otros modelos fundacionales de EEG | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card menciona explícitamente los checkpoints de investigación de Emotiv como referencia previa, pero no se proporcionan sus especificaciones ni resultados en la información disponible. No se dispone de datos suficientes para una comparativa numérica con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el modelo se entrenó únicamente con datos de TUAB, un corpus clínico con posible sesgo de población y de adquisición.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y negativos en la clasificación de patología; los resultados de P300 (balanced accuracy 0,5997) indican un rendimiento moderado que debe interpretarse con cautela.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni idiomas. La ventana de entrada está fijada a 10 s a 128 Hz y requiere el preprocesado exacto (filtrado 0,5–45 Hz y z-score por grabación y canal recortado a `[-15, 15]`).
- Restricciones de licencia: BSD-3-Clause permite uso comercial, académico y open source, pero exige mantener el aviso de copyright y la cláusula de no respaldo.
- Caveats para producción: los resultados de benchmarks están marcados como `verified: false` en el `model-index`; el modelo es un codificador de características y requiere una cabeza de clasificación ajustada para cada tarea downstream; los pesos están entrenados con 19 canales concretos y cualquier otro montaje debe alinearse a `colin27_1005`; el repositorio tiene 0,0 GB de tamaño reportado y 24 descargas, lo que sugiere una adopción todavía muy limitada.
- El modelo no incluye cuantizaciones publicadas ni soporte documentado para despliegue en motores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/EEGX
- Paper de referencia (EEG-X): https://arxiv.org/abs/2511.08861
- Braindecode: https://braindecode.org
- Repositorio de entrenamiento incluido en el modelo: `./train/eegx_pretrain.py`, `./train/eegx_v2_tuab_hpu.yaml`, `./train/history.csv` (rutas relativas al repositorio de Hugging Face)
- SHA-256 de los pesos: `d16c74377f2830b7b4080096a55c61e932148a8f2e83dcaab2c998ee613186f6`
