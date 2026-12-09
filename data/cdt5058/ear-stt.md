# CDT5058/ear-stt

## Resumen

Ear (ear-stt) es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por el usuario CDT5058, diseñado específicamente para inferencia en dispositivo (on-device) con un tamaño extremadamente reducido. Se trata de un TinyConformer-CTC de 15,58 millones de parámetros que, cuantizado a int8, ocupa tan solo 15,08 MB, lo que lo convierte en una opción viable para entornos con recursos muy limitados como microcontroladores, navegadores o aplicaciones móviles.

El modelo prioriza explícitamente la miniaturización sobre la precisión bruta: emplea un alfabeto de 29 símbolos (sin BPE ni fichero de vocabulario), un frontend mel implementado en el host, decodificación CTC voraz y un runtime basado en `onnxruntime` y `numpy`, sin dependencia de PyTorch en inferencia. Está entrenado sobre LibriSpeech train-clean-460 (460 horas) y declara un WER del 8,6 % en test-clean tanto en fp32 como en int8, lo que indica una cuantización int8 sin pérdida.

Su relevancia actual radica en la creciente demanda de transcripción local, privada y de baja latencia en dispositivos edge, donde modelos como Whisper resultan excesivos. Ear ofrece un artefacto de 15 MB con licencia Apache 2.0 y latencias declaradas de 3,2 ms por utterance en GPU y un RTF inferior a 0,02 en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TinyConformer-CTC (9 bloques, d=256, 4 cabezas, kernel convolucional 15, FFN 4x) |
| Parámetros totales | 15,58 M (fp32) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de utterance; ventana mel de 25 ms / hop 10 ms) |
| Tipos de cuantización | fp32, int8 (artefacto principal, 15,08 MB), int4 groupwise (experimental, grupo=64, 9,66 MB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`stt.onnx` + `stt.onnx.data`), binario int8/int4 propio (`stt_int8.bin`, `stt_int4.bin`), checkpoint PyTorch fp32 (`.pt`) |
| Alfabeto | 29 símbolos: blank, espacio, a-z, apóstrofo (sin BPE, sin fichero de vocabulario) |
| Datos de entrenamiento | LibriSpeech train-clean-460 (100 h + 360 h, CC-BY-4.0) |
| Runtime de inferencia | `onnxruntime` + `numpy` (sin PyTorch) |
| Tamaño del repo | 0,4 GB |

## Arquitectura y entrenamiento

Ear sigue una arquitectura TinyConformer-CTC. La señal de 16 kHz se transforma en el host en un espectrograma log-mel de 80 dimensiones con ventana de 25 ms y hop de 10 ms; una convolución 2D aplica un subsampling de factor 4 para producir tramas de 40 ms. A continuación, 9 bloques Conformer Pre-LN (dimensión 256, 4 cabezas de atención, convolución depthwise de kernel 15, FFN con ratio 4x) procesan la secuencia, y una capa lineal final proyecta a 29 clases CTC que se decodifican de forma voraz en el host, devolviendo texto y una puntuación de confianza.

Entre las decisiones de diseño destacadas, la model card menciona el uso de capas QKV lineales manuales en lugar de `nn.MultiheadAttention`, de modo que todas las matmuls grandes sean cuantizables a int8, y la fusión de BatchNorm en las convoluciones depthwise antes de la exportación. El modelo se entrena exclusivamente sobre LibriSpeech train-clean-460. No se detalla en la información disponible si hubo RLHF, DPO u otras etapas de alineación, ni el número exacto de tokens o épocas de entrenamiento.

## Capacidades

- Transcripción de voz a texto en inglés a partir de audio mono a 16 kHz.
- Decodificación CTC voraz con umbral de confianza configurable (por defecto 0,35), que devuelve la etiqueta `[uncertain]` cuando la confianza media cae por debajo del umbral.
- Cuantización int8 sin pérdida declarada (mismo WER que fp32) y variante int4 experimental con coste de 1,1 pp de WER.
- Inferencia sin PyTorch, únicamente con `onnxruntime` y `numpy`.
- Carga del artefacto int8 binario en cualquier host con unas 30 líneas de código (cabecera JSON + blob de pesos).
- Checkpoint PyTorch fp32 incluido para fine-tuning.
- No soporta tool calling, function calling, agentes, visión, audio de entrada más allá de ASR ni modo de razonamiento extendido, según la información disponible.

## Casos de uso

- Transcripción local en aplicaciones móviles: con 15,08 MB en int8 y runtime ONNX, el modelo puede empaquetarse dentro de una app iOS o Android para dictado offline sin enviar audio a la nube, preservando la privacidad del usuario.
- Subtitulado en tiempo real en el navegador: al ejecutarse con `onnxruntime-web` y un frontend mel en JavaScript, permite generar subtítulos de reuniones o vídeos sin infraestructura de servidor, con RTF inferior a 0,02 en CPU según el objetivo declarado.
- Asistentes de voz embebidos: integrado en dispositivos IoT o Raspberry Pi, el modelo transcribe comandos cortos en inglés con una latencia de milisegundos, adecuado para activación por voz y control por comandos.
- Pipeline de transcripción por lotes de bajo coste: para grandes volúmenes de audio en inglés donde el coste por hora de GPU es crítico, la variante int8 ofrece un throughput alto en CPU y elimina la dependencia de GPUs.
- Prototipado e investigación en ASR eficiente: el checkpoint fp32 y el formato binario documentado permiten experimentar con fine-tuning sobre dominios específicos (por ejemplo, vocabulario técnico) partiendo de un modelo de 15 M de parámetros.
- Filtrado y enrutamiento de audio en sistemas de atención al cliente: el modelo puede transcribir utterances cortas para clasificar intenciones o detectar palabras clave antes de derivar a un modelo mayor, actuando como primera etapa de un pipeline en cascada.
- Aplicaciones de accesibilidad: transcripción en tiempo real de conversaciones presenciales en un dispositivo de bajo consumo para personas con dificultades auditivas, sin conexión a internet.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Métrica | fp32 greedy | int8 greedy | int4 groupwise greedy |
|---|---|---|---|---|
| LibriSpeech test-clean | WER (%) | 8,6 | 8,6 | 9,7 |
| LibriSpeech test-clean | CER (%) | 2,6 | 2,7 | 3,0 |
| LibriSpeech test-clean (≤3 s) | WER (%) | 12,5 | no disponible | no disponible |

Latencia declarada: 3,2 ms por utterance en GPU; RTF objetivo inferior a 0,02 en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (pesos de ~60 MB más activaciones); unos 20 MB en int8. Cabe en cualquier GPU consumer e incluso en CPU sin GPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU moderna (RTX 4090, A100, H100) ejecuta el modelo con latencias de milisegundos, pero su uso típico es CPU o edge.
- Cabe en GPU consumer: sí, en todas; también en Raspberry Pi, móviles y navegador.
- Opciones de despliegue: `onnxruntime` (CPUExecutionProvider), `onnxruntime-web` para navegador, carga manual del binario int8 con `numpy`, y PyTorch para fine-tuning con el checkpoint `.pt`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 3,2 ms/utterance en GPU y RTF < 0,02 en CPU según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER test-clean | Licencia | Formato |
|---|---|---|---|---|---|
| Ear (este modelo) | 15,58 M | utterance (no disponible) | 8,6 % (int8) | Apache 2.0 | ONNX, binario int8/int4 |
| Whisper tiny | 39 M | 30 s | ~7,6 % (referencia pública) | MIT | PyTorch, ONNX, GGML |
| Whisper base | 74 M | 30 s | ~5,0 % (referencia pública) | MIT | PyTorch, ONNX, GGML |
| wav2vec2 base | 95 M | utterance | ~3,4 % (referencia pública) | Apache 2.0 | PyTorch |

Nota: los valores de WER de los modelos comparativos son referencias públicas ampliamente citadas y no proceden de la información proporcionada; se incluyen únicamente como orientación. Ear sacrifica precisión frente a Whisper tiny y base a cambio de un tamaño 2,5-5 veces menor y un runtime sin PyTorch.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- Entrenado exclusivamente con LibriSpeech (audio de lectura limpio); el rendimiento en audio con ruido, acentos no nativos o habla espontánea probablemente degrade de forma significativa, aunque no se publican métricas al respecto.
- WER del 12,5 % en utterances de 3 segundos o menos, lo que limita su uso en comandos muy cortos.
- Alfabeto de 29 símbolos sin BPE: no maneja dígitos, mayúsculas ni signos de puntuación más allá del apóstrofo, lo que requiere post-procesado para muchos casos de uso.
- Riesgo de alucinación y errores en nombres propios, siglas y terminología técnica fuera del dominio de LibriSpeech.
- La decodificación voraz con umbral de confianza puede descartar transcripciones válidas (etiqueta `[uncertain]`) en audio de baja calidad.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- La variante int4 es experimental y añade 1,1 pp de WER.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece soporte.
- El frontend mel debe replicarse exactamente con el filterbank de torchaudio incluido; cualquier desviación en las constantes degrada la precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CDT5058/ear-stt
- Dataset de entrenamiento (LibriSpeech): https://huggingface.co/datasets/openslr/librispeech_asr
- Repositorio de ONNX Runtime: https://github.com/microsoft/onnxruntime
- No se han encontrado en la información disponible papers, blogs, repositorios propios ni demos adicionales del autor.
