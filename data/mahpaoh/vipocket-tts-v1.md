# mahpaoh/ViPocket-TTS-v1

## Resumen

ViPocket-TTS v1 es un modelo de síntesis de voz (text-to-speech) bilingüe vietnamita-inglés de código abierto, desarrollado por el usuario de Hugging Face mahpaoh. Está construido sobre la arquitectura MB-iSTFT-VITS (multi-band iSTFT-VITS) y se distribuye exclusivamente en formato ONNX, con el objetivo declarado de ofrecer inferencia ligera y rápida en CPU para dispositivos móviles y de escritorio.

Con aproximadamente 10,4 millones de parámetros y una frecuencia de muestreo de 24 kHz, el modelo está diseñado para escenarios de despliegue en el borde (on-device), con un factor de tiempo real (RTF) declarado de entre 0,020 y 0,033 en CPU de 4 hilos, lo que equivale a más de 30 veces el tiempo real. Su relevancia radica en cubrir el hueco de TTS vietnamita-inglés de tamaño reducido y licencia Apache 2.0, con variantes cuantizadas que caben en 12-40 MB.

El modelo se entrenó sobre un conjunto de datos de 15.273 enunciados (15,33 horas) que incluye vietnamita puro, inglés puro y enunciados con cambio de código (code-switching) bilingüe. La versión actual es un refresco del checkpoint v1 original, afinado con 635 clips adicionales de enunciados cortos y pausas de puntuación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MB-iSTFT-VITS (4-band PQMF + Conv1d iSTFT) |
| Parametros totales | 10.403.432 (≈10,4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16 (pesos FP16 con cómputo FP32), INT8 dinámico híbrido + FP16 |
| Idiomas soportados | Vietnamita (vi), inglés (en), con soporte bilingüe code-switched |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17) |

Detalles adicionales de las variantes ONNX:

| Variante | Fichero | Tamano | RTF CPU 4 hilos |
|---|---|---:|---:|
| Weight-FP16 (recomendada) | `onnx/vipocket_tts_v1_fp16.onnx` | 20,22 MB | 0,0335 |
| Hybrid INT8 + FP16 | `onnx/vipocket_tts_v1_int8_fp16.onnx` | 12,27 MB | 0,0374 |
| FP32 | `onnx/vipocket_tts_v1_fp32.onnx` | 40,01 MB | 0,0364 |

## Arquitectura y entrenamiento

El modelo emplea MB-iSTFT-VITS, una variante de VITS que sustituye la generación de forma de onda mediante iSTFT completa por un banco de filtros PQMF de 4 bandas combinado con una iSTFT implementada con convoluciones 1D. Esta decisión de diseño elimina operadores complejos, STFT/DFT, bucles y condicionales del grafo ONNX (opset 17), lo que permite inferencia portable en CPU sin dependencias de operadores especializados. El vocabulario de fonemas es `vipocket-v1`, con 84 tokens IPA y `add_blank = true`.

El entrenamiento se realizó desde cero hasta el paso 150.000 (305 épocas) con `batch_size = 32`, precisión mixta FP16 + TF32, decaimiento `ExponentialLR` de 0,999875 y muestreo estratificado por cubos con proporción 55 % vietnamita, 30 % inglés y 15 % bilingüe sobre 14.241 enunciados de entrenamiento. Posteriormente se afinó durante 20.000 pasos adicionales (hasta el paso 170.000, 343 épocas) con tasa de aprendizaje 1e-4 para generador y discriminador, añadiendo 635 clips de enunciados cortos (1-3 palabras en vietnamita, preguntas/exclamaciones, pausas de puntuación, inglés corto y bilingüe corto) con preservación de onset (110 ms de cabeza, 180 ms de cola, puerta de -48 dB). El checkpoint final reporta `val_mel_l1 = 0.3942` y `val_short_mel_l1 = 0.3651`, frente al mejor valor de la ejecución base de 0.3934 en el paso 160.000.

El conjunto de datos total comprende 15.273 enunciados (15,33 horas de audio mono a 24 kHz, normalizado a -23 LUFS): 8.759 enunciados de vietnamita puro (8,85 h), 4.579 de inglés puro (4,68 h) y 1.538 bilingües con cambio de código (1,45 h). La validación consta de 250 enunciados, el holdout de enunciados cortos de 47 y el conjunto de test de 100.

## Capacidades

- Síntesis de voz en vietnamita e inglés a 24 kHz, con salida en PCM16 o Float32.
- Soporte de texto bilingüe con cambio de código dentro de una misma frase.
- Fonemización G2P bilingüe mediante el paquete `vipocket-phonemizer`, disponible como crate de Rust y como CLI en TypeScript para Node 22+, con paridad verificada en 66 casos de prueba.
- Control de prosodia mediante los parámetros `scales`: `noise_scale = 0.667`, `length_scale = 1.0`, `noise_scale_w = 0.45` (valores recomendados).
- Inferencia en CPU sin GPU, con grafos ONNX sin operadores complejos ni flujo de control.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente: es un modelo puramente TTS.
- No soporta visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz en aplicaciones móviles vietnamitas: el modelo cabe en 12-20 MB en formato cuantizado y se ejecuta en CPU ARM64, lo que permite integrar lectura de notificaciones, navegación o respuestas de un chatbot sin depender de servicios en la nube.
- Lectura de contenidos en inglés para usuarios vietnamitas: la capacidad bilingüe con cambio de código permite narrar interfaces o documentación que mezclan términos técnicos en inglés dentro de frases en vietnamita.
- Sistemas de megafonía o anuncios en comercios y transporte: el RTF inferior a 0,04 en CPU de 4 hilos permite generar avisos pregrabados o dinámicos en tiempo real en hardware de bajo coste.
- Integración en pipelines de accesibilidad: lectura de pantalla para personas con discapacidad visual en aplicaciones de escritorio, usando el runtime de ONNX en Windows, Linux o macOS sin requisitos de GPU.
- Generación de audiolibros o pódcast de bajo coste: el modelo procesa texto por fragmentos mediante `phonemize_chunks`, adecuado para narrar documentos largos por lotes en servidores sin acelerador.
- Prototipado de interfaces conversacionales: al ser Apache-2.0 y ejecutarse en local, sirve para validar flujos de voz en desarrollo antes de migrar a un modelo comercial de mayor calidad.
- Educación de idiomas: la pronunciación controlada por fonemas IPA y el ajuste de `length_scale` permiten generar ejemplos de pronunciación a distintas velocidades para ejercicios de escucha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MOS, MCD, WER de ASR) en la información disponible. Los únicos datos cuantitativos proporcionados por el autor son métricas de entrenamiento y de eficiencia:

| Metrica | Valor |
|---|---|
| `val_mel_l1` (checkpoint final, paso 170k) | 0,3942 |
| `val_short_mel_l1` (checkpoint final) | 0,3651 |
| Mejor `val_mel_l1` de la ejecución base (paso 160k) | 0,3934 |
| `val_mel_l1` del release inicial (paso 150k) | 0,3995 |
| RTF en CPU de 4 hilos (FP16) | 0,0335 (≈30× tiempo real) |
| RTF en CPU de 4 hilos (INT8+FP16) | 0,0374 |
| RTF en CPU de 4 hilos (FP32) | 0,0364 |

## Requisitos de hardware

- VRAM: no aplica en el caso principal, ya que el modelo está pensado para inferencia en CPU. En caso de ejecutarse con proveedor CUDA de ONNX Runtime, el consumo de memoria es inferior a 1 GB (pesos de 12-40 MB más buffers de activación).
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime CUDA sirve, aunque el diseño no la requiere.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores o móviles con 20-40 MB de almacenamiento libre.
- Opciones de despliegue: ONNX Runtime (CPU, ARM64, x86), con ejemplos en Python; el fonemizador se distribuye como crate de Rust y CLI de TypeScript para Node 22+.
- Latencia y throughput: RTF de 0,020-0,033 en CPU de 4 hilos según el autor, es decir, más de 30 veces el tiempo real; no se proporcionan cifras de latencia absoluta ni de throughput en GPU.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, los modelos TTS vietnamitas de código abierto habituales (por ejemplo, variantes de VITS o FastSpeech2 entrenadas para vietnamita) suelen tener tamaños de decenas de millones de parámetros y licencias diversas, pero no se dispone de cifras verificadas para establecer una comparación rigurosa en parámetros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViPocket-TTS v1 | 10,4 M | No aplica | RTF 0,0335 en CPU 4 hilos | Apache-2.0 | ONNX en Hugging Face |
| Alternativas vietnamitas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo es un TTS puro: no genera texto, no razona y no admite instrucciones en lenguaje natural; cualquier uso fuera de síntesis de voz requiere un pipeline externo.
- La calidad de la voz depende de la fonemización previa: es obligatorio usar el fonemizador `vipocket-phonemizer` con el vocabulario `vipocket-v1` (84 tokens IPA) y el diccionario `sea_g2p.bin`; un vocabulario distinto produce salidas incorrectas.
- El conjunto de entrenamiento es reducido (15,33 horas), por lo que la cobertura de vocabulario, nombres propios, números y siglas puede ser limitada y provocar errores de pronunciación.
- Solo cubre vietnamita e inglés; no hay soporte para otras lenguas.
- Riesgo de artefactos en enunciados muy largos o con puntuación atípica; el autor añadió específicamente clips cortos y pausas de puntuación en el refresco, lo que sugiere que eran un punto débil de la versión inicial.
- No se han publicado evaluaciones subjetivas (MOS) ni comparativas con sistemas comerciales, por lo que la calidad percibida no está verificada de forma independiente.
- La licencia Apache-2.0 permite uso comercial, pero el diccionario `sea_g2p.bin` proviene del proyecto `pnnbao97/sea-g2p` (también Apache-2.0) y debe descargarse por separado; conviene verificar su licencia y condiciones en el repositorio upstream.
- El modelo se publicó en diciembre de 2026 según los metadatos del repositorio; las fechas deben tratarse con cautela.
- No se especifican sesgos de género, acento o hablante; el modelo parece entrenado con una o pocas voces y no ofrece control de identidad de hablante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahpaoh/ViPocket-TTS-v1
- Repositorio del fonemizador: https://github.com/HoaPham98/vipocket-phonemizer
- Diccionario `sea_g2p.bin` (release v0.11.0): https://github.com/pnnbao97/sea-g2p/releases/tag/v0.11.0
- Repositorio upstream de sea-g2p: https://github.com/pnnbao97/sea-g2p
