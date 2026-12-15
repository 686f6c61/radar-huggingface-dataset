# giannis00/phasmanet-gw-snr

## Resumen

ΦasmaNet es un modelo surrogado de regresión tabular desarrollado por Ioannis Tsioulis, Anastasios Tefas y Nikolaos Stergioulas que predice la relación señal-ruido (SNR) óptima promediada en fase de una señal de agujero negro binario en un único detector, sin necesidad de generar formas de onda ni gestionar densidades espectrales de potencia (PSD). El modelo mapea los parámetros del sistema binario (masa de chirp, ratio de masas, inclinación, espines y patrones de antena) directamente a log10(SNR) a una distancia de referencia de 1000 Mpc.

Con 733.953 parámetros y una arquitectura denominada ΦasmaNet con refinamiento espectral por etapas, el modelo está diseñado para estudios de efectos de selección que requieren evaluar la SNR de millones de binarios simulados. En una RTX 4080 alcanza aproximadamente 1,2 × 10^5 evaluaciones de SNR por segundo con tamaño de lote 1024, lo que permite procesar un catálogo de 10^6 inyecciones en unos 8,3 segundos. Su relevancia radica en que sustituye el coste computacional de generar formas de onda IMRPhenomXPHM para cada binario por una inferencia de red neuronal de milisegundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ΦasmaNet: staged spectral token-refinement, hidden size 128, 8 tokens, 3 Φ-Stages con Φ-Refractor, 2 iteraciones Φ-Feedback, 4 cabezas de atención |
| Parametros totales | 733.953 (733.979 según metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (regresión tabular sobre 13 slots de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo numérico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors y checkpoint PyTorch (.pt) |

## Arquitectura y entrenamiento

ΦasmaNet es una red neuronal de refinamiento espectral por etapas con tamaño oculto de 128, 8 tokens, 3 Φ-Stages con un módulo Φ-Refractor, 2 iteraciones de Φ-Feedback y 4 cabezas de atención. El modelo liberado tiene 13 slots de entrada: las 11 características del sistema binario (log10 de masa de chirp, log10 del ratio de masas, cos(inclinación), dos vectores de espín cartesianos, F+ y Fx) más la distancia de luminosidad y el tiempo de coalescencia, que fueron constantes en los datos de entrenamiento y que el paquete fija en 1000 Mpc y 0. Los 2.048 pesos del tokenizador de estos dos slots explican la diferencia entre los 733.953 parámetros liberados y los aproximadamente 732k del modelo de 11 entradas descrito en el artículo.

El entrenamiento utilizó aproximadamente 10^6 binarios simulados (70% entrenamiento, 15% validación, 15% test) con masas de componente entre 3 y 170 masas solares en el marco del detector, magnitudes de espín uniformes en [0, 0.99], ángulos de inclinación uniformes en [0, π], ángulos azimutales uniformes en [0, 2π), cos(inclinación) uniforme en [−1, 1] y SNR inferior a 200 a 1000 Mpc. Se aplicó una calibración monótona PCHIP ajustada sobre el conjunto de validación, activada por defecto.

## Capacidades

- Predicción de SNR óptima promediada en fase para señales de agujero negro binario en un único detector (LIGO Hanford, H1) con curva de ruido Advanced LIGO zero-detuned high-power.
- Evaluación rápida de millones de binarios simulados sin generar formas de onda ni gestionar PSD.
- Aplicación analítica de la distancia de luminosidad, ya que la SNR óptima escala exactamente como 1/dL.
- Calibración monótona PCHIP integrada que mejora la precisión de las predicciones.
- Regresión tabular sobre 13 slots de entrada con soporte de lotes vectorizados.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modalidades de visión o audio.

## Casos de uso

- Estudios de efectos de selección en catálogos de ondas gravitacionales: el modelo permite calcular la SNR de millones de binarios simulados en segundos, sustituyendo la generación de formas de onda IMRPhenomXPHM que resultaría prohibitiva computacionalmente.
- Generación de catálogos de inyecciones sintéticas: con 1,2 × 10^5 evaluaciones por segundo en una RTX 4080, un catálogo de 10^6 inyecciones se completa en aproximadamente 8,3 segundos, lo que facilita estudios de sensibilidad y calibración de pipelines de detección.
- Análisis de poblaciones de agujeros negros binarios: al evaluar rápidamente la SNR para rangos amplios de masas (3 a 170 masas solares) y espines, el modelo permite explorar distribuciones poblacionales y sus implicaciones observacionales.
- Validación de pipelines de detección: los valores de SNR predichos pueden usarse como referencia rápida para comprobar el comportamiento de algoritmos de búsqueda o de umbrales de detección en escenarios simulados.
- Integración en flujos de trabajo de astrofísica computacional: el paquete `phasmanet` expone `SNRSurrogate` y `optimal_snr(...)` con los mismos pesos, lo que permite incorporar la predicción en scripts de análisis existentes sin descargas adicionales.
- Estudios de extrapolación controlada: el modelo advierte cuando las entradas quedan fuera de los rangos de entrenamiento, lo que permite identificar y documentar regiones de extrapolación en estudios de sensibilidad.

## Benchmarks y rendimiento

Resultados en el conjunto de test reservado (149.999 binarios):

| Métrica | Valor |
|---|---|
| 100 − MAPE, salida cruda | 98,73% |
| 100 − MAPE, tras calibración PCHIP | 99,29% |
| 100 − MAPE, subconjunto ρ_true > 8 a 1000 Mpc (96.047 binarios), cruda / calibrada | 98,71% / 99,39% |
| Throughput en RTX 4080 (lote 1024, extremo a extremo) | ~1,2 × 10^5 evaluaciones de SNR por segundo |
| Tiempo para catálogo de 10^6 inyecciones | ~8,3 s |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB, dado que el modelo tiene 733.953 parámetros y opera sobre lotes tabulares; no se han publicado cifras exactas de VRAM.
- GPU recomendadas: RTX 4080 (rendimiento reportado de ~1,2 × 10^5 evaluaciones/s con lote 1024); cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU con soporte CUDA; también puede ejecutarse en CPU para lotes pequeños.
- Opciones de despliegue: paquete Python `phasmanet` (con `SNRSurrogate` y `optimal_snr`), checkpoint PyTorch `.pt` y `model.safetensors`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: ~1,2 × 10^5 evaluaciones/s en RTX 4080 con lote 1024, extremo a extremo incluyendo carga de datos y calibración.

## Comparativa con modelos similares

No se han publicado comparativas con modelos surrogados equivalentes en la información disponible. El modelo se presenta como alternativa a la generación directa de formas de onda IMRPhenomXPHM, pero no se proporcionan métricas comparativas frente a otros surrogados de SNR.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ΦasmaNet (giannis00/phasmanet-gw-snr) | 733.953 | no aplica | 100 − MAPE 99,29% calibrado | MIT | Hugging Face, PyPI, GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado para un único detector (LIGO Hanford, H1), una única curva de ruido (Advanced LIGO zero-detuned high-power) y una única familia de formas de onda (IMRPhenomXPHM con f_low = 10 Hz); otros detectores, runs de observación o modelos de forma de onda requieren un nuevo surrogado.
- Las entradas fuera de los rangos de entrenamiento generan una advertencia en el paquete, pero las predicciones en esa región son extrapolaciones.
- El entrenamiento solo incluyó binarios con SNR inferior a 200 a 1000 Mpc, por lo que las SNR de referencia predichas superiores a 200 son extrapolaciones y el paquete no advierte sobre ellas.
- Para señales cortas de agujero negro binario, la SNR de red es la suma en cuadratura de los valores de un solo detector, cada uno con su propia PSD y patrón de antena en un tiempo GPS común, por lo que una red necesita un surrogado por configuración de detector.
- No se han documentado sesgos específicos más allá de las restricciones de dominio anteriores.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de extrapolación silenciosa fuera de los rangos de entrenamiento.
- Licencia MIT: permite uso comercial sin restricciones significativas, siempre que se conserve el aviso de copyright.

## Enlaces

- Hugging Face: https://huggingface.co/giannis00/phasmanet-gw-snr
- Artículo (arXiv): https://arxiv.org/abs/2611.05309
- Paquete PyPI: https://pypi.org/project/phasmanet/
- Código en GitHub: https://github.com/giannis00/phasmanet
- Documentación: https://giannis00.github.io/phasmanet/
