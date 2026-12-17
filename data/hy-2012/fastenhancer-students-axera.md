# HY-2012/fastenhancer-students.AXERA

## Resumen

FastEnhancer-students.AXERA es un paquete de 12 modelos de mejora de voz en streaming (reducción de ruido, desreverberación y separación de hablantes) compilados para la NPU del chip AX650N de Axera. Deriva del proyecto upstream `hernan-lc/fastenhancer-students` y lo publica el usuario HY-2012 como modelos precompilados en formato `.axmodel` junto con SDK en C++ y Python. Los modelos operan a 48 kHz en mono, con tamaños que van de 28K a 516K parámetros y ficheros `.axmodel` de entre 138 KB y 903 KB.

La relevancia de esta ficha es de despliegue en el borde: no es un modelo de lenguaje, sino una familia de redes neuronales pequeñas de audio-a-audio optimizadas para ejecutarse íntegramente en NPU (sin fallback a CPU) con latencia muy baja. El autor reporta RTF de 0,045 a 0,123 en C++ y de 0,197 a 0,458 en Python sobre AX650N, con una precisión frente al ONNX FP32 original de coseno ≥ 0,9983. Incluye caché de estado por frame para procesamiento streaming y garantiza salida estrictamente a cero con entrada de silencio digital.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de audio-a-audio en streaming (STFT/ISTFT en host + núcleo en NPU); arquitectura interna no detallada en la información disponible |
| Parametros totales | 28K (`tiny`), 101K (`base`), 207K (`small`) y 516K (resto de variantes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (procesamiento por frames con caché de estado; ventana exacta no disponible) |
| Tipos de cuantizacion | Compilación Pulsar2 8.0 con calibración sobre voz real; precisión numérica exacta no disponible |
| Idiomas soportados | No disponible (procesamiento de señal de voz independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | `.axmodel` (formato propietario de Axera para NPU AX650N) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (tipo de capas, diseño del encoder/decoder o si emplea convoluciones, atención o estructuras recurrentes). Sí se especifica el flujo de inferencia: el host realiza STFT/ISTFT y la NPU ejecuta el núcleo del modelo, con soporte de caché de estado por frame para streaming continuo. Los modelos se compilan con Pulsar2 8.0 tras un proceso de división de ONNX y calibración con voz real, y se ejecutan en un único núcleo de NPU (NPU1) del AX650N.

No se publican datos sobre el conjunto de entrenamiento, número de tokens o frames, composición del dataset ni si hubo etapas de ajuste fino o refuerzo. El modelo base declarado es `hernan-lc/fastenhancer-students`, cuyo repositorio upstream se enlaza como fuente de los pesos originales.

## Capacidades

- Mejora de voz en streaming a 48 kHz mono con salida en WAV PCM16.
- Reducción de ruido (variantes `tiny`, `base`, `small`, `tono9`).
- Desreverberación (variantes `rts`, `dry`, `mix90`, `sala75`).
- Separación de hablantes en escenarios con varias voces simultáneas (`duo/i10`, `duo/rb50`, `duo/rc05`).
- Preservación de voz seca con distinto grado de agresividad según variante (`medium-speech-v9` maximiza retención de voz, `dry` maximiza supresión).
- Caché de estado por frame para procesamiento continuo sin cortes.
- Garantía de salida estrictamente nula ante silencio digital y determinismo bit a bit entre ejecuciones.
- SDK dual en C++ y Python (numpy + pyaxengine) para integración en aplicaciones de borde.

## Casos de uso

- **Atención al cliente en dispositivos de borde**: integrar `tono9` en terminales con AX650N para limpiar audio de micrófono antes de enviarlo a un ASR o a un motor de diálogo, reduciendo ruido de fondo y reverberación en tiempo real con RTF inferior a 0,13 en C++.
- **Videoconferencia y salas multiusuario**: usar `duo/i10` para separar hablantes cuando varias personas hablan a la vez, mejorando la inteligibilidad antes de la codificación o del reconocimiento de voz.
- **Grabación en entornos reverberantes**: emplear `rts` o `dry` en aulas, salas de reuniones o vehículos para suprimir cola reverberante y obtener una señal más seca antes de almacenar o transcribir.
- **Sistemas de megafonía y intercomunicación**: desplegar `tiny` (28K parámetros, 138 KB) en canales múltiples concurrentes donde el presupuesto de NPU es limitado y se necesita baja latencia.
- **Preprocesado para pipelines de ASR**: colocar `medium-speech-v9` o `sala75` delante de un reconocedor para conservar el habla con mínima distorsión en escenarios de bajo ruido.
- **Auriculares y dispositivos vestibles con NPU**: ejecutar la mejora de voz localmente sin nube, aprovechando el consumo reducido y la ausencia de dependencia de red.
- **Telefonía VoIP en hardware embebido**: aplicar `duo/rb50` cuando el objetivo prioritario es reducir la tasa de error de palabra (WER) con un nivel de ruido de fondo más bajo.

## Benchmarks y rendimiento

Resultados medidos en placa AX650N (Pulsar2 8.0, sin simulación) frente al ONNX FP32 en streaming original:

| Modelo | Coseno mínimo | SNR mínimo | SI-SDR noise10 (FP32 → placa) | SI-SDR noise5 (FP32 → placa) |
|---|---:|---:|---:|---:|
| `tiny` | 0,9996 | 27,8 dB | 14,43 → 14,46 dB | 9,75 → 9,76 dB |
| `base` | 1,0000 | 40,0 dB | 15,02 → 14,98 dB | 11,01 → 10,96 dB |
| `small` | 0,9999 | 37,0 dB | 15,38 → 15,33 dB | 11,91 → 11,87 dB |
| `tono9` | 0,9999 | 39,3 dB | 15,97 → 15,98 dB | 12,94 → 12,94 dB |
| `duo/i10` | 1,0000 | 40,2 dB | 15,88 → 15,91 dB | 12,92 → 12,93 dB |
| `duo/rb50` | 0,9999 | 39,7 dB | 15,89 → 15,88 dB | 12,91 → 12,89 dB |
| `duo/rc05` | 0,9999 | 39,3 dB | 15,89 → 15,88 dB | 12,91 → 12,90 dB |
| `sala75` | 1,0000 | 40,2 dB | 15,98 → 15,97 dB | 12,92 → 12,92 dB |
| `mix90` | 0,9999 | 39,5 dB | 16,07 → 16,07 dB | 12,97 → 12,96 dB |
| `medium-speech-v9` | 0,9999 | 37,2 dB | 16,02 → 15,99 dB | 12,90 → 12,86 dB |
| `rts` | 0,9999 | 35,6 dB | 15,49 → 15,47 dB | 12,63 → 12,60 dB |
| `dry` | 0,9983 | 23,6 dB | 13,69 → 13,47 dB | 10,56 → 10,47 dB |

Rendimiento temporal reportado: RTF de 0,045 a 0,123 en C++ y de 0,197 a 0,458 en Python. Los SI-SDR se calculan sobre dos mezclas reales de 48 kHz (`t000_noise10` y `t000_noise5`) respecto a la señal limpia de referencia.

## Requisitos de hardware

- **Acelerador**: NPU del chip AX650N de Axera (un núcleo, NPU1).
- **VRAM/DRAM**: no se especifica; los `.axmodel` ocupan entre 138 KB y 903 KB, por lo que el consumo de memoria es mínimo.
- **GPU**: no aplica; el despliegue está orientado exclusivamente a la NPU AX650N.
- **Compatibilidad con GPU de consumo**: no aplica en el formato publicado; los pesos originales en ONNX del repositorio upstream podrían ejecutarse en CPU/GPU, pero no se documenta en esta ficha.
- **Opciones de despliegue**: binario C++ `bin/fastenhancer_ax650` (aarch64) y SDK Python con `pyaxengine`; scripts `setup.sh` y `run_ax650.sh` para puesta en marcha.
- **Latencia y throughput**: RTF 0,045–0,123 (C++) y 0,197–0,458 (Python) sobre AX650N; el RTF inferior a 1 implica procesamiento más rápido que tiempo real.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos de mejora de voz o separación de hablantes (por ejemplo, DeepFilterNet, RNNoise o Demucs). Los únicos puntos de referencia son las propias variantes de la familia:

| Variante | Parámetros | Tamaño `.axmodel` | Enfoque | Licencia |
|---|---:|---:|---|---|
| `tiny` | 28K | 138 KB | Reducción de ruido ligera, multipista | MIT |
| `base` | 101K | 277 KB | Equilibrio general | MIT |
| `small` | 207K | 370 KB | Reducción de ruido fuerte | MIT |
| `tono9` | 516K | 903 KB | Recomendada: ruido + desreverberación | MIT |
| `duo/i10` | 516K | 903 KB | Separación de hablantes | MIT |
| `sala75` | 516K | 903 KB | Baja reverberación, preserva voz seca | MIT |

## Limitaciones y advertencias

- **Dependencia de hardware**: los `.axmodel` solo se ejecutan en la NPU del AX650N; no son portables a GPU, CPU ni a otras NPU sin reconversión.
- **Formato de entrada restringido**: la entrada debe ser WAV mono a 48 kHz; otras frecuencias de muestreo o canales requieren remuestreo previo.
- **Arquitectura no documentada**: no se detallan capas, ventana de contexto ni tamaño exacto del estado de streaming, lo que dificulta evaluar el comportamiento en flujos muy largos.
- **Sesgos y dominio**: no hay información sobre la composición del dataset de entrenamiento ni sobre su cobertura de idiomas, acentos o condiciones acústicas; el rendimiento fuera de las condiciones de calibración puede degradarse.
- **Riesgo de artefactos**: las variantes más agresivas (`dry`, `rts`) presentan menor SNR mínimo (23,6 dB y 35,6 dB) y menor SI-SDR, con posible supresión excesiva de voz en pasajes débiles.
- **Licencia MIT**: permisiva para uso comercial, pero conviene revisar el fichero NOTICE y la licencia del modelo upstream `hernan-lc/fastenhancer-students`.
- **Ausencia de benchmarks públicos externos**: las cifras reportadas son mediciones propias del autor; no hay validación independiente ni comparación con estándares de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/HY-2012/fastenhancer-students.AXERA
- GitHub (código, scripts de conversión y C++): https://github.com/ZY-2012/fastenhancer-students.AXERA
- Modelo upstream: https://github.com/hernan-lc/fastenhancer-students
