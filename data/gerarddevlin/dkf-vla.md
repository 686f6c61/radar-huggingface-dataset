# GerardDevlin/dkf-vla

## Resumen

DKF-VLA es una colección de checkpoints preentrenados que implementa **Decoupled KV Folding (DKF)**, una técnica de compresión de la caché KV para políticas Vision-Language-Action (VLA) congeladas evaluadas sobre el benchmark **LIBERO**. El modelo no es una VLA completa entrenada desde cero, sino un adaptador ligero que se acopla sobre backbones VLA congelados (OpenVLA-OFT, π₀ y π₀.₅) para reducir drásticamente el coste computacional de la inferencia sin degradar apenas la precisión. Lo desarrolla GerardDevlin y se publica junto al repositorio de código `github.com/Gerard-Devlin/dkf-vla`.

La innovación central consiste en conservar K=64 tokens visuales de anclaje en el flujo residual congelado y plegar los N−K parches visuales restantes en las claves, valores y sesgos de masa logarítmica conservada de esos anclajes mediante un estado sombra de K ranuras. Para las políticas de flow matching (π₀ y π₀.₅), el mismo pase de destilación co-destila la caché KV plegada con un corrector de velocidad de 0,01 M de parámetros hacia S=2 pasos de denoising Euler.

El resultado son ficheros `best.pt` que contienen únicamente los pesos entrenables del adaptador DKF (43,4 MiB para π₀/π₀.₅ y 88,1 MiB para OpenVLA-OFT), que se cargan sobre el checkpoint base congelado correspondiente. La relevancia actual reside en que permite acelerar el "trunk" de políticas VLA de robótica entre 1,87× y 9,49× manteniendo una precisión relativa del 99,19 % al 100,52 % en LIBERO, un aspecto crítico para el despliegue en tiempo real sobre hardware embarcado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador DKF sobre VLA transformer congelada (OpenVLA-OFT, π₀, π₀.₅); flow matching en π₀/π₀.₅ |
| Parametros totales | 23,07 M (OpenVLA-OFT) / 11,35 M (π₀ y π₀.₅) solo del adaptador DKF |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del backbone VLA base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch `state_dict` (`best.pt`, cargado con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

DKF opera sobre la caché KV de la torre visual de una VLA congelada. Mantiene K=64 tokens de anclaje visual en el flujo residual y pliega los N−K parches omitidos en las claves, valores y sesgos de masa logarítmica conservada de esos anclajes, empleando un estado sombra de K ranuras. El adaptador resultante es un módulo ligero entrenable (11,35 M o 23,07 M de parámetros según backbone) que se carga sobre el checkpoint base sin modificarlo.

En las políticas de flow matching (π₀ y π₀.₅) el mismo pase de destilación co-destila la caché KV plegada junto a un corrector de velocidad de 0,01 M de parámetros, reduciendo el bucle de denoising a S=2 pasos Euler. El entrenamiento se realiza sobre el benchmark LIBERO (10 tareas × 50 estados iniciales oficiales = 500 episodios por suite) y cada checkpoint incluye un `protocol.json` con la configuración de arquitectura y entrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Control robótico visomotor de extremo a extremo sobre tareas de manipulación del benchmark LIBERO (spatial, object, goal y long-horizon).
- Compresión de la caché KV visual con plegado de parches en tokens de anclaje (K=64).
- Aceleración del trunk de inferencia entre 1,87× y 9,49× según backbone y modo (graph/eager).
- Reducción del bucle de denoising a S=2 pasos Euler en políticas de flow matching (π₀, π₀.₅).
- Compatibilidad con tres backbones VLA distintos: OpenVLA-OFT, π₀ y π₀.₅.
- Integración con el runtime OpenPI (para π₀/π₀.₅) y OpenVLA-OFT, y con el entorno LIBERO.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo thinking.

## Casos de uso

- **Evaluación reproducible en LIBERO**: ejecutar las 500 episodios oficiales por suite con `--trained ./checkpoints/<backbone>/<suite>` para replicar exactamente las tasas de éxito publicadas (por ejemplo, 97,25 % de media en π₀.₅).
- **Despliegue de VLA en robótica de tiempo real**: el adaptador reduce el coste del trunk hasta 9,49× frente a la versión nativa en π₀, lo que permite cumplir ciclos de control estrictos en brazos manipuladores sin reentrenar la política base.
- **Investigación en compresión de caché KV**: servir como referencia reproducible para comparar técnicas de plegado de tokens visuales (K=64 anclajes + estado sombra) frente a poda o cuantización de KV.
- **Ajuste fino ligero sobre backbones congelados**: el reducido tamaño del adaptador (11,35 M–23,07 M de parámetros) permite iterar sobre nuevas suites o dominios sin almacenar copias completas de la VLA.
- **Benchmarking de latencia y throughput**: los scripts `benchmark_openpi.py` y `benchmark_oft.py` permiten medir la aceleración graph/eager sobre hardware concreto antes de decidir el despliegue.
- **Pipeline de evaluación en CI**: los `protocol.json` incluidos y la estructura por suite facilitan la automatización de pruebas de regresión de precisión tras cambios en el runtime.
- **Estudio de destilación de flow matching**: el corrector de velocidad de 0,01 M y la reducción a S=2 pasos Euler sirven como caso de estudio para comprimir políticas de difusión/flow en robótica.

## Benchmarks y rendimiento

Resultados sobre LIBERO, 500 episodios oficiales por suite (10 tareas × 50 estados iniciales):

| Backbone | Presupuesto | Params DKF | Tam. ckpt | Spatial | Object | Goal | Long | Media | Prec. rel. | Aceleración trunk (Graph / Eager) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| OpenVLA-OFT | K=64 | 23,07 M | 88,12 MiB | 98,60 | 98,60 | 97,40 | 92,80 | **96,85** | 99,90 % | 1,87× / 1,96× |
| π₀ | K=64, S=2 | 11,35 M | 43,38 MiB | 96,40 | 98,40 | 92,80 | 81,80 | **92,35** | 99,19 % | 3,34× / 3,27× (9,49× vs. nativo) |
| π₀.₅ | K=64, S=2 | 11,35 M | 43,38 MiB | 98,60 | 99,20 | 97,80 | 93,40 | **97,25** | 100,52 % | 2,70× / 3,42× (7,92× vs. nativo) |

Desglose por suite (tasa de éxito, episodios correctos sobre 500):

| Suite | OpenVLA-OFT | π₀ | π₀.₅ |
|---|---:|---:|---:|
| libero_spatial | 98,60 % (493/500) | 96,40 % (482/500) | 98,60 % (493/500) |
| libero_object | 98,60 % (493/500) | 98,40 % (492/500) | 99,20 % (496/500) |
| libero_goal | 97,40 % (487/500) | 92,80 % (464/500) | 97,80 % (489/500) |
| libero_10 | 92,80 % (464/500) | 81,80 % (409/500) | 93,40 % (467/500) |

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada; depende del backbone VLA base congelado (OpenVLA-OFT, π₀ o π₀.₅), que no se especifica. El adaptador DKF en sí ocupa 43,38 MiB (π₀/π₀.₅) u 88,12 MiB (OpenVLA-OFT) en disco.
- **GPU recomendadas**: no disponible. La información no detalla el hardware empleado en las evaluaciones de LIBERO.
- **Consumer GPU**: no confirmado; el adaptador es muy pequeño, pero el requisito real lo marca la VLA base congelada.
- **Opciones de despliegue**: runtime OpenPI (para π₀ y π₀.₅) y OpenVLA-OFT, con scripts `eval_openpi.py`, `eval_oft.py`, `benchmark_openpi.py` y `benchmark_oft.py`; requiere LIBERO en `PYTHONPATH`.
- **Latencia y throughput**: solo se publican aceleraciones relativas del trunk (1,87×–9,49×); no se aportan valores absolutos de latencia ni de episodios por segundo.

## Comparativa con modelos similares

La información disponible no incluye comparaciones con otras técnicas de compresión de KV ni con otras VLA de la misma categoría. La comparativa interna entre backbones con DKF aplicado es la siguiente:

| Backbone | Params DKF | Media LIBERO | Prec. rel. | Aceleración trunk |
|---|---:|---:|---:|---|
| OpenVLA-OFT + DKF | 23,07 M | 96,85 | 99,90 % | 1,87× / 1,96× |
| π₀ + DKF | 11,35 M | 92,35 | 99,19 % | 3,34× / 3,27× (9,49× vs. nativo) |
| π₀.₅ + DKF | 11,35 M | 97,25 | 100,52 % | 2,70× / 3,42× (7,92× vs. nativo) |

Comparativa con alternativas externas: no disponible.

## Limitaciones y advertencias

- **No es un modelo autónomo**: requiere el checkpoint base VLA congelado correspondiente (OpenVLA-OFT o π₀/π₀.₅ finetuneados en LIBERO); sin él el adaptador no es funcional.
- **Licencia no disponible**: no se especifica licencia, por lo que el uso comercial no está garantizado y debe consultarse con el autor antes de producción.
- **Alcance limitado a LIBERO**: los checkpoints están entrenados y evaluados exclusivamente en las cuatro suites de LIBERO; no hay evidencia de generalización a otros dominios robóticos.
- **Idiomas no disponibles**: no se documenta el soporte multilingüe de las instrucciones de la política base.
- **Riesgo de alucinación**: no evaluado en la información disponible; en robótica se traduce en acciones incorrectas o inseguras ante estados fuera de distribución.
- **Sesgos**: no documentados; heredables del backbone congelado y del dataset LIBERO.
- **Madurez**: repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día; sin validación externa conocida.
- **Dependencias frágiles**: la reproducción exige versiones concretas de LIBERO, OpenPI u OpenVLA-OFT en `PYTHONPATH`, lo que puede complicar el despliegue en producción.
- **Sin datos de cuantización ni de hardware**: no se puede estimar el coste real de inferencia en GPU consumer a partir de la información publicada.

## Enlaces

- Hugging Face: https://huggingface.co/GerardDevlin/dkf-vla
- Repositorio de código: https://github.com/Gerard-Devlin/dkf-vla
- LIBERO benchmark: https://github.com/Lifelong-Robot-Learning/LIBERO
