# litert-community/CMGAN-LiteRT

## Resumen

CMGAN-LiteRT es una reimplementación en LiteRT (`.tflite`) del modelo CMGAN (*Conformer-Based Metric-GAN for Monaural Speech Enhancement*, Interspeech 2022 / TASLP 2024) orientada a la supresión de ruido y la mejora de voz en dispositivos *edge*. El modelo original lo desarrolla Ruizhe Cao y su grupo, con licencia MIT y entrenamiento sobre el conjunto VoiceBank-DEMAND; el repositorio `litert-community/CMGAN-LiteRT` lo re-autoriza como grafo GPU-nativo para LiteRT.

Técnicamente es un conformer de doble ruta (*dual-path*) con 1,83 millones de parámetros y 4 bloques tiempo+frecuencia que procesa fragmentos de 2 segundos a 16 kHz (32 000 muestras). Toda la parte de procesado de señal crítica —la STFT (una DFT con ventana Hamming implementada como una única Conv1d) y la compresión de potencia `mag^0.3`— se ejecuta dentro del grafo, de modo que el *host* solo hace *reflect-padding*, descompresión, iSTFT y *overlap-add*. El paquete pesa 4,2 MB en FP16.

Su relevancia práctica está en que permite inferencia de supresión de ruido de calidad de investigación en móviles y placas como Raspberry Pi 5, con latencias de 376 ms p50 en un Galaxy S26 con GPU (ML Drift) y 115 ms p50 en un navegador con WebGPU sobre un M4 Max. La diferencia con la referencia en PyTorch es pequeña: correlación de forma de onda de 0,999999 en escritorio y +7,2 dB de SI-SNR en un altavoz Pixel 8a frente a +9,6 dB de la referencia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer de doble ruta (dual-path), 4 bloques tiempo+frecuencia, STFT y compresión de potencia integradas en el grafo |
| Parametros totales | 1,83 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Fragmentos fijos de 2 s a 16 kHz (32 000 muestras; entrada con padding de 32 400) |
| Tipos de cuantizacion | FP16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | TFLite (`.tflite`), una variante FP16 de 4,2 MB |
| Libreria / runtime | LiteRT (lib `litert`, `ai_edge_litert`) |
| Pipeline | audio-to-audio |
| Entrada | `[1, 32400]` float32, RMS-normalizada y con reflect-padding de 200 muestras por lado |
| Salida | `[1, 1, 321, 201]` × 2 (parte real e imaginaria), espectrograma complejo comprimido en dominio `mag^0.3` |
| Repositorio | 0,0 GB |

## Arquitectura y entrenamiento

CMGAN es un conformer de doble ruta que opera sobre representaciones tiempo-frecuencia: 4 bloques que alternan modelado en el eje temporal y en el eje frecuencial sobre un espectrograma STFT de `n_fft=400`, `hop=100` y ventana Hamming. La reimplementación en LiteRT conserva la equivalencia numérica del original pero elimina operaciones problemáticas para el delegado GPU: la ruta de fase se cancela algebraicamente (`mask·mag·cos(∠x) ≡ mask·x_r`, sin `atan2`, `cos` ni `sin` en el grafo), el *embedding* posicional relativo de Shaw se fija como constante y se aplica con una `FULLY_CONNECTED` 2D más una realineación *skew*, los *batch* plegados del conformer pasan a tensores 4D con dimensión de lote 1, las LayerNorm por canal se resuelven con Linear como convolución 1×1, las Conv1d *depthwise* como Conv2d `(1,k)`, y las cabezas de atención se pliegan en el lote de la BMM 3D con factor `1/√d` en las Q. La potencia `mag^0.3` se escribe como `exp(0.3·ln(·))` porque `POW` está prohibido en el delegado; `SPConvTranspose2d` con vista 5D se sustituye por una cadena de *reshapes* 4D exacta; InstanceNorm pasa a *safe spatial norm* y BatchNorm en modo eval se convierte en escala y desplazamiento constantes. Todos los épsilon de normalización son ≥ 1e-4 por el mínimo normal FP16 del delegado.

El entrenamiento corresponde al modelo upstream: CMGAN entrenado sobre VoiceBank-DEMAND, con la GAN métrica que da nombre al modelo. No se dispone de más detalles sobre composición del dataset, número de tokens o etapas de RLHF/DPO en la información proporcionada. La conversión es una re-autorización numéricamente equivalente y no un reentrenamiento: la correlación FP16 entre el tflite y PyTorch en escritorio es 0,999999.

## Capacidades

- Supresión de ruido y mejora de voz mono en *audio-to-audio*, en fragmentos de 2 s a 16 kHz.
- STFT y compresión de potencia incluidas en el grafo, lo que reduce la lógica del *host*.
- Ejecución en dispositivo con aceleración GPU (LiteRT CompiledModel / `LITERT_CL`, ML Drift), NPU (QNN/HTP) y CPU/XNNPACK.
- Ejecución en navegador vía LiteRT.js con WebGPU.
- Inferencia por lotes de fragmentos con *overlap-add* para audio de mayor duración.
- Salida en espectrograma complejo comprimido que el *host* descomprime e invierte con iSTFT.
- No incluye generación de texto, *tool calling*, capacidades agénticas, visión ni matemáticas: es un modelo de audio puro.

## Casos de uso

- Llamadas VoIP en móvil: el modelo procesa fragmentos de 2 s a 16 kHz con 376 ms p50 en GPU de un Galaxy S26, encajable en un pipeline de captura con *overlap-add*. Permite limpiar la señal antes de codificarla sin enviar audio al servidor.
- Limpieza de audio en *dock* o placa embebida: en Raspberry Pi 5 con CPU/XNNPACK y 4 hilos la latencia es de 7769 ms p50 por fragmento, suficiente para procesado asíncrono de grabaciones o transcripción diferida, no para tiempo real.
- Aplicaciones web de grabación y transcripción: con LiteRT.js y WebGPU en Chromium 151 (115 ms p50 en M4 Max) se puede denoising en el cliente antes de enviar el audio a un ASR, reduciendo ancho de banda y ruido de fondo. Conviene validar la salida porque difiere de CPU (diferencia relativa máxima 1e+04 reportada).
- *Front-end* de reconocimiento de voz: al elevar el SI-SNR en unos 7,2 dB en hardware real, se puede colocar antes de un ASR en dispositivos con micrófonos lejanos o en entornos ruidosos.
- Grabación de voz para notas de reunión o dictado: limpieza en tiempo de captura en aplicaciones Android mediante `CompiledModel` con acelerador GPU.
- Post-procesado de *datasets* de audio: procesado por lotes en CPU de grabaciones cortas para reducir ruido de fondo antes de entrenar otros modelos de voz.
- Telefonía y dispositivos de intercomunicación: ruta de audio embebida con presupuesto de memoria de 4,2 MB de pesos FP16, compatible con SoCs modestos.
- Evaluación comparativa de aceleradores: el propio modelo sirve como banco de pruebas de delegados LiteRT (GPU, NPU, CPU, WebGPU), ya que el repositorio `edge-compat` publica resultados por dispositivo.

## Benchmarks y rendimiento

| Entorno | Runtime / backend | Resultado |
|---|---|---|
| Pixel 8a (Tensor G3, Android 16) | LiteRT CompiledModel, GPU `LITERT_CL` | 1651 / 1651 nodos en GPU, residencia completa, 1 partición; SI-SNR +7,2 dB sobre muestra con 6,6 dB (referencia PyTorch +9,6 dB); correlación de onda dispositivo-PyTorch 0,997 |
| Escritorio | tflite FP16 vs PyTorch | correlación 0,999999 |
| Galaxy S26 | LiteRT 2.2.0, GPU (ML Drift) | 376 ms p50 (2026-08-26) |
| Galaxy S26 | LiteRT 2.2.0, NPU (QNN/HTP) | no ejecuta: *process_crashed* (2026-08-25) |
| Raspberry Pi 5 | LiteRT 2.2.0.dev20260804, CPU/XNNPACK, 4 hilos | 7769 ms p50 (2026-08-31) |
| Navegador Chromium 151, M4 Max | LiteRT.js 2.5.3, WebGPU | 115 ms p50; salida distinta de CPU (max rel diff 1e+04) (2026-08-11) |
| Pixel 8a | TFLite `benchmark_model` con `TfLiteGpuDelegateV2` (OpenCL) | no ejecuta sin modificar; con 352/1651 nodos en GPU sí ejecuta; XNNPACK rechaza el grafo FP16 |

No se han publicado resultados de benchmarks estándar (PESQ, STOI, DNSMOS) en la información disponible; los únicos datos numéricos reportados son los de SI-SNR y latencia anteriores.

## Requisitos de hardware

- VRAM/peso de pesos: 4,2 MB en FP16, despreciable frente a cualquier GPU móvil o de escritorio.
- GPU de móvil: verificado en Pixel 8a (Tensor G3) con residencia completa en `LITERT_CL`; Galaxy S26 con ML Drift a 376 ms p50.
- NPU: la ruta QNN/HTP no ejecuta actualmente (proceso abortado en Galaxy S26).
- CPU: Raspberry Pi 5 con XNNPACK y 4 hilos a 7769 ms p50; XNNPACK rechaza los grafos FP16, por lo que no es la ruta recomendada.
- Escritorio / navegador: WebGPU en LiteRT.js funciona a 115 ms p50 en M4 Max, aunque la salida diverge de la de CPU.
- Despliegue: LiteRT (`ai_edge_litert.interpreter.Interpreter`), LiteRT CompiledModel para Android (dependencia `com.google.ai.edge.litert:litert`), LiteRT.js en navegador; no hay soporte confirmado para vLLM, llama.cpp, Ollama ni TGI, que son runtimes de LLM.
- Latencia: entre 115 ms y 376 ms por fragmento de 2 s en GPU/WebGPU, 7769 ms en Raspberry Pi 5 en CPU.
- Memoria adicional: el *host* debe alojar tensores de espectrograma de `[201, 321]` en complejo más el búfer de audio de 32 400 muestras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CMGAN-LiteRT (este) | 1,83 M | 2 s @ 16 kHz | LiteRT (GPU, CPU, WebGPU) | MIT | Hugging Face, 60 descargas |
| CMGAN original (ruizhecao96) | 1,83 M | 2 s @ 16 kHz | PyTorch | MIT | GitHub |
| Alternativas de supresión de ruido en TFLite | No disponible | No disponible | TFLite / LiteRT | No disponible | No disponible |

La única comparación con datos concretos es frente al CMGAN original en PyTorch: misma arquitectura y mismos pesos efectivos, con calidad ligeramente inferior en dispositivo (SI-SNR +7,2 dB frente a +9,6 dB en la muestra de referencia) pero con portabilidad a GPU móvil. No se dispone de comparación con otras familias de supresión de ruido (por ejemplo, modelos RNNoise o DeepFilterNet) en la información proporcionada.

## Limitaciones y advertencias

- El modelo es de audio: no genera texto, no soporta *tool calling* ni razonamiento multi-paso.
- La salida web (WebGPU) difiere significativamente de la de CPU (diferencia relativa máxima 1e+04); no usar la ruta WebGPU sin validación propia.
- XNNPACK rechaza los grafos FP16; la ruta CPU puede no funcionar en runtimes que solo ofrezcan XNNPACK.
- La ruta NPU (QNN/HTP) provoca un cierre del proceso en Galaxy S26.
- Requiere procesamiento por fragmentos fijos de 32 000 muestras con *reflect-padding* de 200 muestras y RMS-normalización; un uso incorrecto de la entrada degrada la salida.
- El *host* debe implementar la descompresión `(r²+i²)^(7/6)` y la iSTFT con parámetros exactos (`n_fft=400`, `hop=100`, ventana Hamming periódica, recorte del padding central); errores aquí se traducen en artefactos.
- Ventana de contexto fija de 2 s: audio más largo requiere *overlap-add* por parte del *host*.
- Riesgo de artefactos y de sobre-suprimir componentes de voz en entornos con ruido no visto durante el entrenamiento (VoiceBank-DEMAND).
- No hay información sobre sesgos por idioma, acento o tipo de voz en la documentación proporcionada.
- Licencia MIT: uso comercial permitido, pero manteniendo el aviso de copyright y la atribución; se pide citar a Cao et al. cuando se use el modelo.
- El repositorio indica 0,0 GB y 60 descargas, lo que sugiere baja adopción; conviene verificar la integridad de los artefactos antes de integrarlo en producción.
- El modelo es una re-autorización; diferencias numéricas con el original son esperables (correlación 0,997 en dispositivo frente a 0,999999 en escritorio).

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/CMGAN-LiteRT
- Repositorio upstream (código y pesos CMGAN, MIT): https://github.com/ruizhecao96/CMGAN
- Ficha de resultados edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/cmgan/CARD.md
- Herramienta de medida LiteRT `benchmark_model`: https://ai.google.dev/edge/litert/models/measurement
- Paper de referencia: Cao et al., *CMGAN: Conformer-Based Metric-GAN for Monaural Speech Enhancement* (Interspeech 2022 / TASLP 2024)
