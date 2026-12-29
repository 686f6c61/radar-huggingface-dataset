# cstr/marblenet-vad-GGUF

## Resumen

MarbleNet VAD GGUF es la conversión a formato GGUF del modelo `nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0`, un detector de actividad de voz (VAD) desarrollado originalmente por NVIDIA dentro del ecosistema NeMo. La conversión la mantiene el usuario cstr y está pensada para su uso con el motor CrispASR. El modelo resuelve la tarea de segmentar audio en tramos con y sin habla a nivel de frame, con una resolución de 20 ms por frame y una ventana de entrada de 80 bins de mel espectrograma a 16 kHz.

Arquitectónicamente es una CNN 1D separable en tiempo y canal (time-channel separable), con 6 bloques Jasper compuestos por convolución depthwise, convolución pointwise, BatchNorm y ReLU. Con solo 91,5K parámetros (el archivo GGUF ocupa 439 KB en F32), es uno de los VAD más pequeños disponibles, lo que lo hace adecuado para preprocesado de audio en pipelines de reconocimiento de voz, diarización o detección de turnos en entornos con recursos limitados.

Su relevancia actual radica en que ofrece detección de voz multilingüe (chino, inglés, francés, alemán, ruso y español) con una latencia estimada de ~30 ms y un tamaño inferior al de alternativas como Silero VAD v5 (0,9 MB), todo bajo licencia NVIDIA Open Model License que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarbleNet: CNN 1D time-channel separable (6 bloques Jasper: depthwise conv + pointwise conv + BN + ReLU) |
| Parametros totales | 91,5K (metadatos del Hub: 111.378) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por frame: 80 bins de mel espectrograma, ventana 25 ms, stride 10 ms; salida cada 20 ms) |
| Tipos de cuantizacion | no aplica; el modelo se distribuye en F32 sin cuantizar (439 KB) |
| Idiomas soportados | en, de, fr, es, ru, zh |
| Licencia | NVIDIA Open Model License (uso comercial permitido) |
| Formato de pesos | GGUF (F32, BatchNorm fusionada en los pesos de convolución; 36 tensores frente a 84 originales) |

## Arquitectura y entrenamiento

El modelo es una red convolucional 1D separable en tiempo y canal, basada en la arquitectura MarbleNet de NVIDIA NeMo. Consta de 6 bloques Jasper, cada uno con convolución depthwise, convolución pointwise, normalización por lotes y activación ReLU. La entrada es un espectrograma mel de 80 bins calculado a 16 kHz con FFT de 512 puntos, ventana de 25 ms y stride de 10 ms; la salida es una probabilidad de habla por frame con resolución de 20 ms.

Según la model card, el entrenamiento utilizó 2.600 horas de audio real, 1.000 horas de audio sintético y 330 horas de ruido. No se detalla en la información disponible si hubo fases de ajuste fino con RLHF/DPO ni la composición exacta del dataset por idioma. La conversión a GGUF fusiona las capas BatchNorm en los pesos de convolución en tiempo de conversión, reduciendo el número de tensores de 84 a 36. La model card advierte que una primera conversión (`marblenet-vad.gguf`) usó un epsilon de BatchNorm de 1e-5 en lugar del 1e-3 de NeMo y detectaba muy poco habla; la variante correcta es `marblenet-vad-r2.gguf`, cuyas probabilidades coinciden con el original en PyTorch con un margen de 0,01.

## Capacidades

- Detección de actividad de voz (VAD) a nivel de frame con resolución de 20 ms.
- Salida de probabilidad de habla por frame, apta para segmentación fina de audio.
- Soporte multilingüe en seis idiomas: chino, inglés, francés, alemán, ruso y español.
- Entrada de espectrograma mel de 80 bins a 16 kHz (FFT 512, ventana 25 ms, stride 10 ms).
- Integración con el motor CrispASR para preprocesado de audio antes de ASR.
- No dispone de generación de texto, tool calling, capacidades de agente ni multimodalidad más allá del audio de entrada.

## Casos de uso

- Preprocesado de pipelines ASR: el modelo segmenta el audio en tramos con habla antes de pasarlo a un motor de reconocimiento (Whisper, Parakeet), reduciendo el cómputo en silencios y mejorando la precisión en grabaciones con pausas largas.
- Detección de turnos en sistemas de atención al cliente: con resolución de 20 ms por frame y ~30 ms de latencia, permite detectar cuándo el usuario empieza y termina de hablar en conversaciones telefónicas o VoIP.
- Diarización y separación de hablantes: como etapa previa a un sistema de diarización, filtra los segmentos sin voz para que el modelo de clustering solo procese tramos con habla real.
- Grabación activada por voz en dispositivos embebidos: con 439 KB en F32 y 91,5K parámetros, cabe en microcontroladores o dispositivos de bajo consumo para activar la grabación solo cuando hay voz.
- Transcripción de reuniones multilingües: al cubrir seis idiomas, sirve para segmentar audio de reuniones con participantes que hablan en distintos idiomas antes de enviarlo a un ASR multilingüe.
- Filtrado de ruido en datasets de entrenamiento: permite descartar automáticamente clips sin habla al construir corpus de audio para entrenar o evaluar modelos de voz.
- Control de calidad en centros de llamadas: detecta silencios prolongados o ausencia de voz en grabaciones para auditar la calidad de las llamadas.

## Benchmarks y rendimiento

Datos de ROC-AUC publicados por NVIDIA en la model card:

| Dataset | ROC-AUC |
|---|---:|
| VoxConverse-test | 96,65 |
| VoxConverse-dev | 97,59 |
| AMI-test | 96,25 |
| Earnings21 | 97,11 |

Comparativa de VAD dentro del ecosistema CrispASR (según la model card):

| Modelo VAD | Tamano | Latencia | Idiomas |
|---|---:|---:|---|
| Silero VAD v5 | 0,9 MB | ~60 ms | Multilingue |
| MarbleNet | 0,4 MB | ~30 ms | 6 idiomas |
| FireRedVAD | 2,4 MB | ~50 ms | 100+ (recomendado) |
| Whisper-VAD-ASMR | 22 MB | ~1000 ms | Experimental |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en F32 (439 KB); el consumo real depende del buffer de audio y del espectrograma mel, del orden de unos pocos MB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU sin problema. Cualquier GPU consumer (RTX 4090, RTX 3060, etc.) o incluso iGPU es sobrada.
- Cabe en cualquier GPU consumer y en dispositivos embebidos con pocos cientos de KB de memoria libre.
- Opciones de despliegue: CrispASR (integración nativa con `--vad -vm marblenet`), y en general cualquier runtime compatible con GGUF/ggml. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: ~30 ms de latencia según la comparativa de CrispASR; no se proporcionan cifras de throughput (frames por segundo) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros / Tamano | Idiomas | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarbleNet VAD GGUF | 91,5K / 439 KB (F32) | 6 | ~30 ms | NVIDIA Open Model License | GGUF en Hugging Face; integrado en CrispASR |
| Silero VAD v5 | no disponible / 0,9 MB | Multilingue | ~60 ms | no disponible en la informacion | Ampliamente distribuido en ecosistemas de audio |
| FireRedVAD | no disponible / 2,4 MB | 100+ | ~50 ms | no disponible en la informacion | Disponible en CrispASR |
| Whisper-VAD-ASMR | no disponible / 22 MB | Experimental | ~1000 ms | no disponible en la informacion | Disponible en CrispASR |

MarbleNet destaca por ser el más pequeño y el de menor latencia de la comparativa, aunque FireRedVAD cubre más idiomas (100+) a cambio de un tamaño seis veces mayor.

## Limitaciones y advertencias

- La primera conversión (`marblenet-vad.gguf`) era incorrecta por un epsilon de BatchNorm erróneo (1e-5 frente a 1e-3 en NeMo); debe usarse `marblenet-vad-r2.gguf` y una versión de CrispASR posterior a 0.8.61.
- El modelo está entrenado y validado para seis idiomas; el rendimiento en otros idiomas no está documentado.
- Es un detector de voz, no un modelo de reconocimiento: no transcribe ni entiende contenido semántico.
- Riesgo de falsos positivos o negativos en entornos con ruido extremo o música; la model card no detalla métricas específicas por condición de ruido.
- La licencia NVIDIA Open Model License permite uso comercial, pero conviene revisar sus términos completos antes de redistribuir el modelo o sus derivados.
- No se publican datos de sesgo por idioma, género o acento en la información disponible.
- El número de descargas (65) y likes (3) es bajo, lo que indica una adopción limitada y menos validación comunitaria que alternativas como Silero VAD.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/marblenet-vad-GGUF
- Modelo base: https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0
- Motor CrispASR: https://github.com/CrispStrobe/CrispASR
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license
