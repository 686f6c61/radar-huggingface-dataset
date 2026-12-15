# autara-ai/Autara-OF

## Resumen

Autara-OF v2 (Autara-Omni) es un modelo fundacional omni-modal de fisiología desarrollado por Autara Research Labs que decodifica de forma conjunta señales de EEG (actividad eléctrica cerebral), fNIRS (hemodinámica cerebral, HbO/HbR) y ECG (actividad cardiaca autonómica) en tiempo real. A diferencia de los clasificadores BCI de tarea única, acepta cualquier subconjunto no vacío de sensores en inferencia (EEG+fNIRS+ECG, EEG+fNIRS, EEG+ECG, fNIRS+ECG, o cada modalidad por separado) y produce cinco señales clínicas simultáneas.

El modelo está implementado en Rust puro sobre el framework `burn`, con un núcleo `#![no_std]`, lo que facilita su despliegue en entornos embebidos y de baja latencia. Se entrenó sobre OpenNeuro `ds007554` (CMx7-MM: 30 sujetos, 3 sesiones, 7 tareas) y se evaluó en modo zero-shot sobre sujetos no vistos (`sub-025..030`), con latencias de inferencia de entre 5,2 y 6,4 ms en una RTX 3070.

Su relevancia radica en la fusión de tres modalidades fisiológicas heterogéneas mediante un cuello de botella Perceiver con compuerta dinámica de fiabilidad por sensor, lo que permite degradar con elegancia cuando un sensor se desconecta. La licencia MIT y la ausencia de dependencias pesadas lo hacen adecuado para investigación en BCI, neuroergonomía y monitorización wearable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con encoders específicos por modalidad (filter banks multi-escala + patch tokenizer) y fusión Perceiver con 8 queries latentes y 3 bloques Transformer con SwiGLU |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana fija de 5 s por modalidad: 640 muestras EEG a 128 Hz, 50 muestras fNIRS a 10 Hz, 1250 muestras ECG a 250 Hz |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas y documentación) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,0 GB; el modelo se distribuye como código Rust con `burn`) |

## Arquitectura y entrenamiento

El modelo combina tres encoders independientes con un módulo de fusión. El encoder de EEG procesa 16 canales anatómicos (FP1, FP2, F3, Fz, F4, FC3, FC4, C3, C1, Cz, C2, C4, CP1, CP2, P3, P4) a 128 Hz mediante un banco de filtros temporales paralelos (k = 7, 15, 31, cubriendo Beta/Gamma, Alpha/Mu y Delta/Theta), mezcla espacial de montaje y un tokenizador de parches de 250 ms que produce 20 tokens. El encoder de fNIRS procesa 32 canales (16 HbR + 16 HbO) derivados de la ley de Beer-Lambert modificada a 10 Hz, con filtros lentos (k = 5, 11, 21), mezcla de optodos y parches de 0,5 s (10 tokens), alineados con la respuesta hemodinámica (+4,0 s de desfase). El encoder de ECG procesa 1 derivación a 250 Hz con filtros cardiacos (k = 9, 25, 63, cubriendo QRS, ondas P/T y ritmo R-R) y compresión jerárquica a 25 tokens.

La fusión se realiza mediante un Perceiver: embeddings posicionales temporales y de identidad de modalidad, una compuerta dinámica de fiabilidad que produce pesos de confianza por sensor y enmascara sensores desconectados, y 8 queries latentes neuro-autonómicas que hacen cross-attention sobre los flujos activos. Tras 3 bloques Transformer con Pre-LayerNorm y SwiGLU y un pooling latente atento, se emiten cinco cabezas simultáneas: clasificación de estado cognitivo-motor (7 clases), carga cognitiva continua (0-1), intención motora BCI (3 clases), fatiga/alertamiento (escala KSS 0-1), embedding latente de 128 dimensiones y confianza por modalidad.

El entrenamiento usó 29.465 ventanas de `sub-001..024` y 9.462 ventanas de test estrictamente no vistas de `sub-025..030`, con pérdida multi-tarea y Omni Modality Dropout para robustez ante sensores ausentes. La v2.1 introdujo normalización por sesión que preserva ERD Mu/Beta, mejorando la detección de imaginería motora en sujetos no vistos de 6,6% a 43,8% y reduciendo el gap de sobreajuste biométrico de 67,6% a 34,1%.

## Capacidades

- Decodificación conjunta de EEG, fNIRS y ECG, y de cualquier subconjunto no vacío de las tres modalidades.
- Clasificación de estado cognitivo-motor en 7 clases (aritmética mental, N-Back, imaginería motora, motor pasivo, motor activo, doble tarea N-Back+aritmética, doble tarea completa).
- Regresión continua de carga cognitiva subjetiva (escala 1-9 mapeada a 0-1).
- Clasificación de intención motora BCI en 3 clases (no motor, imaginería motora, motor activo/físico).
- Regresión de fatiga/alertamiento mediante escala Karolinska Sleepiness Scale (KSS).
- Generación de un embedding latente de 128 dimensiones como representación universal del bio-estado neuro-fisiológico.
- Salida de pesos de confianza normalizados por modalidad (`[EEG, fNIRS, ECG]`) para monitorización de calidad de señal.
- Enmascaramiento limpio de sensores desconectados en inferencia.
- Ejecución en Rust puro con `#![no_std]` en el núcleo, orientado a despliegue embebido y de baja latencia.

## Casos de uso

- Interfaces cerebro-computadora (BCI) para control de prótesis o cursores: el modelo clasifica intención motora en 3 clases con hasta 50,7% de precisión en sujetos no vistos, suficiente para selección discreta de comandos con calibración reducida.
- Monitorización de carga cognitiva en puestos de trabajo de alta demanda (controladores aéreos, operadores de planta): la cabeza `cognitive_load` emite un valor continuo 0-1 que puede alimentar alertas cuando se supera un umbral.
- Detección de fatiga en conducción o turnos: la cabeza `fatigue_score` (KSS) permite sistemas de alerta temprana con solo un smartwatch ECG (modo watch-only, MAE 1,08 sobre 9).
- Neuroergonomía y evaluación de interfaces: el embedding de 128 dimensiones sirve como representación de bio-estado para comparar condiciones experimentales o entrenar clasificadores downstream.
- Investigación clínica y neurociencia: la fusión EEG+fNIRS+ECG con salida de fiabilidad por sensor facilita estudios multimodales donde la calidad de señal varía entre sujetos y sesiones.
- Sistemas wearables de bajo consumo: el modo ECG-only con latencia de 5,2 ms en RTX 3070 y la implementación `no_std` permiten portar la inferencia a dispositivos con recursos limitados.
- Telemetría en tiempo real para rehabilitación: el modo BCI (EEG+fNIRS) con 45,2% de precisión en motor-3 y 6,0 ms de latencia es adecuado para bucles de feedback en sesiones de rehabilitación motora.

## Benchmarks y rendimiento

Resultados zero-shot en sujetos no vistos (`sub-025..030`):

| Modo de hardware | v2.0 7-Cls | v2.1 7-Cls | v2.1 Motor-3 | v2.1 KSS MAE (/9) | Latencia RTX 3070 |
|---|---:|---:|---:|---:|---:|
| Full Omni (EEG + fNIRS + ECG) | 23,4% | 22,4% | 44,4% (pico 50,7%) | 1,18 (pico 0,73) | ~6,4 ms |
| Hybrid BCI (EEG + fNIRS) | 24,0% | 23,5% | 45,2% | 1,12 | ~6,0 ms |
| Optical-Cardiac (fNIRS + ECG) | 17,2% | 22,0% (+4,8%) | 44,3% | 1,22 | ~5,8 ms |
| fNIRS-Only (Butterworth IIR) | 20,1% | 22,2% (+2,1%) | 48,0% | 0,88 | ~5,5 ms |
| Wearable (EEG + ECG) | 20,0% | 18,1% | 43,2% | 1,14 | ~6,2 ms |
| EEG-Only | 20,9% | 17,9% | 44,3% | 1,22 | ~5,8 ms |
| ECG-Only (Watch Mode) | 13,7% | 15,9% (+2,2%) | 41,9% | 1,08 (-0,23) | ~5,2 ms |

Ablaciones controladas v2.0 → v2.1:
- Imaginería motora en sujetos no vistos: 6,6% → 43,8% (+37,2%, salto de 6,6×).
- Motor activo en sujetos no vistos: 43,1% → 53,7% (+10,6%, 3,8× sobre azar).
- Gap de sobreajuste biométrico train-test: 67,6% → 34,1% (-33,5%), con confianza de sensores balanceada `[33,2 / 33,5 / 33,3%]`.

## Requisitos de hardware

- VRAM estimada: no disponible (el repositorio ocupa 0,0 GB y no se publican pesos ni tamaño de parámetros).
- GPU recomendadas: RTX 3070 suficiente para latencias de 5,2-6,4 ms en los siete modos de hardware evaluados; el modelo usa `burn` con backend WGPU.
- Cabe en GPU consumer: sí, según los benchmarks publicados en RTX 3070.
- Opciones de despliegue: binarios Rust del repositorio (`cargo run --release --bin infer -- --mode omni|bci|wearable|ecg`), entrenamiento con `cargo run --release --bin train`; soporte WGPU verificado en tests.
- Latencia: 5,2 ms (ECG-only) a 6,4 ms (Full Omni) en RTX 3070 en régimen estable. Throughput no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los benchmarks publicados (clasificación de estado cognitivo en 7 clases, motor-3, KSS) no incluyen referencias a otros modelos fundacionales fisiológicos, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Precisión moderada en clasificación de 7 clases (entre 15,9% y 24,0% en sujetos no vistos), muy por encima del azar (14,3%) pero lejos de uso clínico directo sin fine-tuning.
- El gap de sobreajuste biométrico train-test sigue siendo de 34,1% en v2.1, lo que indica que el modelo puede aprovechar características identificativas del sujeto.
- Entrenado exclusivamente con sujetos de OpenNeuro `ds007554`; la generalización a otras poblaciones, patologías o montajes de sensores no está validada.
- Idioma: solo inglés en etiquetas y documentación.
- Licencia MIT permite uso comercial, pero el modelo se distribuye como código (repo de 0,0 GB) sin pesos preentrenados publicados, lo que obliga a reentrenar con el dataset de OpenNeuro.
- La alineación hemodinámica asume un desfase HRF fijo de +4,0 s; variaciones individuales del HRF pueden degradar la fusión.
- Riesgo de alucinación no aplica en el sentido habitual (no es un modelo generativo de texto), pero las salidas continuas (carga cognitiva, fatiga) deben tratarse como estimaciones probabilísticas, no como medidas clínicas.
- No se han publicado resultados de benchmarks en la información disponible más allá de los reportados en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/autara-ai/Autara-OF
- Paper: `paper/autara_omni_paper.pdf` (referenciado en la model card, no accesible como URL directa)
- Dataset: OpenNeuro `ds007554` (CMx7-MM)
