# crimeacs/PhaseHunter-Coda

## Resumen
PhaseHunter-Coda es un modelo de bioacústica para la detección de eventos acústicos de cachalote (Physeter macrocephalus) en grabaciones de hidrófono de banda ancha. Desarrollado por el usuario crimeacs como parte del esfuerzo open-science whales2human, adapta la arquitectura PhaseHunter 1.0 para localizar con precisión sub-milisegundo el inicio de clicks, el comienzo de codas y el final de codas.

El modelo tiene 2,67 millones de parámetros (11 MB) y procesa ventanas de 3,0 segundos a 1.000 Hz sobre tres bandas de frecuencia (2-5, 5-12 y 12-24 kHz). Devuelve probabilidades calibradas por muestra, logits densos multi-click, una probabilidad explícita de ausencia de llegada (no_arrival) invariante a la longitud de ventana y picos parabólicos de precisión sub-milisegundo.

Su relevancia radica en que ofrece una alternativa ligera y de código abierto (Apache 2.0) a detectores DSP clásicos y CNN genéricas, con un rendimiento validado en un bake-off congelado de 3 semillas frente a Bermant-CNN, TKEO-DSP y PAMGuard-Energy en benchmarks de cachalotes anotados por humanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 1D con self-attention relativa RoPE (position-unbiased) |
| Parametros totales | 2,67 M (11 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 3,0 s a 1.000 Hz (3.000 muestras); requiere hidrófono >= 32 kHz |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), 3 checkpoints (seed 42, 137, 2026) |

## Arquitectura y entrenamiento
PhaseHunter-Coda v3 es una U-Net 1D con self-attention relativa basada en RoPE (Rotary Position Embedding), diseñada para ser insensible a la posición dentro de la ventana. Procesa envolventes extraídas con el método Hilbert sobre tres bandas (2-5, 5-12 y 12-24 kHz) a partir de audio de hidrófono de banda ancha (>= 32 kHz). La entrada es un tensor de forma (3, 3000) correspondiente a 3,0 s a 1.000 Hz.

El entrenamiento se realizó con un presupuesto idéntico de 2.400 pasos para todos los modelos neuronales comparados, sobre splits agrupados estrictamente por fecha, etiqueta y hash. Los datos incluyen 14 archivos de S04 (Dominica, mayo, sw140b) con 498 codas anotadas por humanos, negativos de ruido de S07 WhAM y MBARI MARS a 256 kHz (yn_audit=0), pings de instrumento de OOI a 64 kHz (1,2235 s) y negativos sintéticos de ecolocalización. Se entrenaron tres semillas (42, 137 y 2026); el checkpoint principal (seed 137) se seleccionó por menor pérdida de validación (2,2216).

## Capacidades
- Detección de inicios de click de cachalote con precisión sub-milisegundo (MAE de 0,48 ms en media de 3 semillas).
- Detección de inicio y fin de coda con probabilidades calibradas por muestra.
- Probabilidad explícita de ausencia de llegada (no_arrival) invariante a la longitud de ventana.
- Salida de logits densos multi-click y picos parabólicos para picks de llegada.
- Rechazo de pings de instrumento OOI (100,0% en ventanas no vistas) y de ruido MBARI.
- Procesamiento por canal individual para preservar TDOA en arrays multi-canal.
- No soporta detección de clicks en OBS (Ocean Bottom Seismometers) con Nyquist < 100 Hz; rechaza entradas < 32 kHz con ValueError.

## Casos de uso
- Monitoreo acústico pasivo de cachalotes: el modelo procesa ventanas de 3,0 s de hidrófonos de banda ancha y devuelve probabilidades de inicio de click y coda, permitiendo conteo automatizado de codas en campañas de campo con miles de horas de audio.
- Anotación asistida de datasets: los picos parabólicos sub-milisegundo (MAE 0,48 ms) sirven como pre-anotación para analistas humanos, reduciendo el tiempo de etiquetado en proyectos como S04 o S07.
- Detección en tiempo casi real a bordo: con solo 2,67 M de parámetros (11 MB), el modelo cabe en CPU o GPU de consumo y puede ejecutarse en sistemas embarcados o estaciones de monitoreo remoto.
- Filtrado de falsos positivos en pipelines existentes: la probabilidad no_arrival y el rechazo del 100% de pings OOI permiten eliminar detecciones espurias antes de un análisis posterior con PAMGuard u otros detectores.
- Localización TDOA en arrays multi-hidrófono: al procesar cada canal por separado y preservar la coherencia temporal (0,108 ms de consistencia Top↔A en S09), el modelo alimenta algoritmos de localización de fuente.
- Investigación en coherencia tetraédrica: en grabaciones WhaleSonic S09 a 100 kHz, el modelo logra 79,3-80,0% de coherencia, útil para validar hipótesis sobre estructura de codas en poblaciones noruegas.
- Clasificación de eventos acústicos en estudios de comportamiento: la distinción entre inicio de click, inicio de coda y fin de coda permite segmentar secuencias de ecolocalización y codas para análisis etológicos.

## Benchmarks y rendimiento

| Modelo | S04 Coda-Start F1 | S04 Coda-Start MAE | S04 Click F1 | S04 All-Clicks Capture | S04 >=80%-Clicks Capture | S07 Dedup Coda-Start F1 | S07 Dedup Click F1 | Rechazo OOI+MBARI+Echo | S09 Tetra \|dt\| |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| PhaseHunter-Coda v3 (media 3 semillas) | 0,7664 (0,760-0,778) | 0,48 ms (0,39-0,55) | 0,9552 (0,948-0,962) | 90,87% (88,2-93,4%) | 93,56% (90,8-96,8%) | 0,7613 (0,745-0,773) | 0,9391 (0,933-0,948) | 100,0% | 0,108 ms (79,7% coh) |
| PhaseHunter-Coda v3 (seed 137, mejor val) | 0,7781 | 0,55 ms | 0,9615 | 91,07% | 93,08% | 0,7613 | 0,9481 | 100,0% | 0,113 ms (79,3% coh) |
| Bermant-CNN (2.400 pasos, mismos splits) | 0,4141 | 9,04 ms | 0,9371 | 94,2% (alto FP) | 96,5% (alto FP) | 0,3843 | 0,9177 | 100,0% | 0,000 ms (44,4% coh) |
| TKEO-DSP (3-20 kHz + TKEO + MAD) | 0,1404 | 0,64 ms (al 14% R) | 0,4105 | 38,9% | 46,7% | 0,0602 | 0,3319 | 100,0% | 0,052 ms (84,8% coh) |
| PAMGuard-Energy (SNR + ICI) | 0,1895 | 17,71 ms | 0,4332 | 98,9% (alto FP) | 100,0% (alto FP) | 0,1436 | 0,3981 | — | (89,5% coh) |
| CETI Coda-detector (Gubnitsky et al. 2025, ref. lit.) | — | — | — | ~70% | 80-90% | — | — | — | — |

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en FP32 (modelo de 11 MB); en la práctica, la memoria dominada por el audio de entrada y los tensores intermedios de la U-Net, del orden de decenas de MB.
- GPU recomendadas: cualquier GPU con soporte PyTorch (RTX 3060, RTX 4090, A100, H100); el modelo es lo suficientemente pequeño para ejecutarse en CPU con latencia aceptable.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (carga directa del checkpoint .pt), huggingface_hub para descarga; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a modelos de audio de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhaseHunter-Coda v3 | 2,67 M | 3,0 s @ 1.000 Hz | S04 Coda-Start F1 0,7664; MAE 0,48 ms | Apache 2.0 | Hugging Face (crimeacs/PhaseHunter-Coda) |
| Bermant-CNN | no disponible | no disponible | S04 Coda-Start F1 0,4141; MAE 9,04 ms | no disponible | no disponible |
| TKEO-DSP | no aplica (DSP) | no disponible | S04 Coda-Start F1 0,1404 | no disponible | no disponible |
| PAMGuard-Energy | no aplica (DSP) | no disponible | S04 Coda-Start F1 0,1895 | no disponible | PAMGuard (software) |
| CETI Coda-detector (Gubnitsky et al. 2025) | no disponible | no disponible | ~70% all-clicks capture; 80-90% >=80%-clicks | no disponible | referencia literaria |

## Limitaciones y advertencias
- No detecta clicks en OBS (Ocean Bottom Seismometers) con Nyquist de 100 Hz: rechaza entradas < 32 kHz con ValueError.
- La coherencia tetraédrica en S09 (79,3-80,0%) es ligeramente inferior a PAMGuard-Energy (89,5%), aunque este último dispara en todos los clicks de ecolocalización.
- El checkpoint principal se seleccionó por pérdida de validación, no por métrica de test; se incluyen las tres semillas para verificar la variabilidad entre ejecuciones.
- Requiere hidrófonos de banda ancha (>= 32 kHz) y ventanas de 3,0 s a 1.000 Hz; no se documenta comportamiento con otras tasas de muestreo o duraciones.
- Riesgo de alucinación no aplica (modelo de audio), pero sí riesgo de falsos positivos en entornos con ruido no representado en el entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento provienen de archivos de campo con licencias propias (CC-BY-4.0 en S07, MBARI y S09); el modelo no redistribuye audio crudo.
- No se documentan sesgos por población, región o tipo de hidrófono más allá de los benchmarks S04, S07 y S09.

## Enlaces
- Hugging Face: https://huggingface.co/crimeacs/PhaseHunter-Coda
- PhaseHunter 1.0 (modelo base): https://huggingface.co/crimeacs/PhaseHunter
- Repositorio PhaseHunter: https://github.com/crimeacs/PhaseHunter
- Proyecto whales2human: https://github.com/DenisSergeevitch/whales2human
- Dataset orrp/DSWP (S07): https://huggingface.co/datasets/orrp/DSWP
- MBARI MARS pacific-sound-256khz: https://huggingface.co/datasets/MBARI/pacific-sound-256khz
- Referencia CETI Coda-detector (Gubnitsky et al., Sci Rep 2025): no disponible como enlace directo en la información proporcionada
- WhaleSonic S09 (ETH Zurich): no disponible como enlace directo en la información proporcionada
