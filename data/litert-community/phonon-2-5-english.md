# litert-community/Phonon-2.5-English

## Resumen
Phonon-2.5-English para LiteRT es una conversión optimizada del modelo de reconocimiento automático de voz (ASR) FermionResearch/Phonon-2.5-English, orientada a la ejecución en dispositivos Android mediante LiteRT (antes TensorFlow Lite). Lo publica la comunidad litert-community y se apoya en la arquitectura Parakeet TDT (transducer con decodificación temporal) con tokenizador heredado de nvidia/parakeet-tdt-0.6b-v3.

El interés principal de esta versión es la eficiencia en hardware móvil: el autor reporta una transcripción 179 veces más rápida que el tiempo real en la NPU Hexagon de un Galaxy S26, además de 51 veces en GPU y 57 veces en CPU, con un WER de 1,647 % en LibriSpeech test-clean (frente al 1,655 % de la referencia en PyTorch float32). El paquete incluye grafos separados para encoder (float16 para GPU, int8 para CPU, float16 compilado para NPU SM8850), front-end log-mel, red de predicción y red conjunta del decoder TDT, y un runner de línea de comandos para Android.

Es relevante para desarrolladores que necesitan ASR en inglés de alta precisión dentro de una app Android sin depender de la nube, con un total de descarga de en torno a 1,4–1,5 GB por backend y una licencia CC BY 4.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder TDT (transducer) estilo Parakeet; encoder con capas lineales, convoluciones depthwise, convoluciones 1×1 de subsampling, LayerNorm y 24 tablas de posición relativa; decoder con red de predicción y red conjunta |
| Parametros totales | No disponible de forma explícita; el encoder float16 ocupa 1.450.788.816 bytes y el int8 902.202.176 bytes; el decoder int8 ocupa 17.866.768 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 5, 7,5, 10, 15, 20, 25 y 30 s (479.840 muestras = 30 s máximo por ventana) |
| Tipos de cuantizacion | Float16 (encoder GPU/NPU), int8 por canal en salida para lineales y conv 1×1 (encoder y decoder CPU); convoluciones depthwise y tablas de posición relativa en float32 |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | TFLite (LiteRT); tokenizer en JSON; runner en C++ |

## Arquitectura y entrenamiento
El modelo es una conversión a LiteRT del ASR Phonon-2.5-English de FermionResearch, que sigue la arquitectura Parakeet TDT: un encoder convolucional y de atención con subsampling (factor 8 en tiempo), un front-end log-mel de 128 bins Slaney, un tokenizador heredado de nvidia/parakeet-tdt-0.6b-v3 y una decodificación greedy TDT con predicción de duración. La entrada es audio mono a 16 kHz que se trocea en ventanas consecutivas de hasta 30 s; cada ventana se procesa independientemente y los textos se unen con un espacio.

La conversión se realizó con litert-torch 0.9.4 para LiteRT 2.3.0. Se han generado grafos especializados por longitud de ventana (`enc5` a `enc30`), de modo que se ejecuta solo el tramo necesario para cada ventana. El encoder float16 incluye reescalado de entradas de LayerNorm para evitar desbordamientos en aritmética float16 y comparte una única copia de los pesos entre las siete firmas. El fichero NPU se compiló anticipadamente para la NPU Hexagon del SM8850 (Snapdragon), con QAIRT 2.50. El decoder mantiene estado recurrente (h, c de 640 dimensiones) y una matriz conjunta con 8.198 logits (8.193 tokens, con 8.192 como blank, más 5 duraciones de 0 a 4 frames).

No hay detalle en la información disponible sobre el dataset de entrenamiento del modelo base, el número de tokens vistos ni si hubo RLHF o DPO; esos datos corresponden a la ficha original de FermionResearch, no a esta conversión.

## Capacidades
- Reconocimiento automático de voz en inglés con salida de texto, mediante decodificación greedy TDT.
- Procesamiento de audio en streaming por ventanas de 5 a 30 s, con selección automática de la ventana más pequeña que contiene la entrada.
- Ejecución acelerada en NPU Hexagon SM8850, GPU y CPU, seleccionando el fichero correspondiente al backend.
- Pipelining en el runner de Android (front-end mel, encoder y decoder en hilos separados) con profundidad de cola configurable, tanto dentro de un fichero como entre ficheros.
- Incluye un runner de línea de comandos (`ultra_asr_runner_p7.cc`) y un script de compilación (`build_android.sh`) para integrarlo en apps Android mediante la API C de LiteRT.
- Utilidades de host: `tokenizer.json` y `tdt_text.py` para convertir los IDs de tokens en texto.
- No dispone de tool calling, capacidades de agente, razonamiento multietapa, visión ni audio de salida.

## Casos de uso
- Transcripción en directo en apps Android: el grafo NPU del SM8850 procesa audio 179 veces más rápido que el tiempo real, por lo que se puede transcribir dictado o reuniones sin salir del dispositivo.
- Subtitulado de vídeo en tiempo real en móviles de gama alta: usando ventanas de 5 a 10 s y el encoder f16 en GPU, se puede alimentar audio por bloques y unir las transcripciones con baja latencia.
- Asistente de voz offline: integrar el decoder TDT y el front-end mel en un servicio foreground de Android permite dictado continuo sin conexión y sin datos que salgan del terminal.
- Notas de reuniones en dispositivos de gama alta: el pipelining con dos ventanas encoladas oculta la latencia entre la extracción de características y la decodificación, adecuado para grabaciones largas en fichero.
- Pipelines de accesibilidad: transcripción de audio a texto en aplicaciones de lectura de pantalla o transcripción instantánea para personas con discapacidad auditiva, aprovechando la licencia CC BY 4.0 para uso comercial.
- Procesamiento por lotes en escritorio: el encoder int8 se ejecuta también en CPU de escritorio desde Python, por lo que sirve para transcribir corpus en inglés en un ordenador sin GPU.
- Módulo de ASR dentro de un asistente local en Android: el runner permite sustituir el reconocimiento en la nube por un componente LiteRT en el mismo proceso, reduciendo latencia y costes de infraestructura.
- Evaluación de calidad en producción: el WER reportado (1,647 % en LibriSpeech test-clean) facilita estimar el margen de error esperado en escenarios de habla clara en inglés.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| LibriSpeech test-clean (WER, NPU Galaxy S26) | 1,647 % |
| LibriSpeech test-clean (WER, PyTorch float32 de referencia) | 1,655 % |
| Velocidad de transcripción en NPU Galaxy S26 | 179× tiempo real |
| Velocidad de transcripción en GPU Galaxy S26 | 51× tiempo real |
| Velocidad de transcripción en CPU Galaxy S26 | 57× tiempo real |
| Consistencia de tokens (float32 ventanas cortas vs. referencia PyTorch) | Idénticos en las 83 ventanas de un subconjunto de 82 enunciados |
| Consistencia de tokens (pipelining vs. monohilo, int8) | Idénticos en las 658 ventanas de un subconjunto de 655 enunciados de LibriSpeech |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo es exclusivamente de ASR.

## Requisitos de hardware
- VRAM/RAM estimada: 1,63 GB de pico en la NPU del Galaxy S26 (12 GB), 3,63 GB en GPU y 6,09 GB en CPU durante el mismo test; en el Pixel 11 Pro (16 GB) no se cerraron apps en segundo plano, mientras que en el Galaxy S26 Android cerró 20 apps en la ejecución por CPU.
- Tamaño de descarga por backend: 1,44 GB con NPU, 1,48 GB con GPU y 0,94 GB con CPU, incluyendo mel, decoder y tokenizador.
- GPU/NPU recomendadas: NPU Hexagon del Qualcomm SM8850 (Snapdragon de Galaxy S26) para el fichero `sm8850`; GPU móviles compatibles con LiteRT para el encoder f16; CPU para el encoder int8.
- Cabe en dispositivos de gama alta con 12–16 GB de RAM; no hay datos para gamas medias o inferiores.
- Despliegue: LiteRT C API en Android mediante el runner incluido o embebido en una app; ejecución en CPU de escritorio desde Python.
- Latencia/throughput: 179× tiempo real en NPU, 57× en CPU y 51× en GPU del Galaxy S26; las cifras concretas de latencia por ventana no están publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| litert-community/Phonon-2.5-English | No disponible (encoder f16 1,45 GB, i8 0,90 GB; decoder i8 17,9 MB) | Ventanas de 5 a 30 s | CC BY 4.0 | Hugging Face, LiteRT (Android NPU/GPU/CPU) |
| FermionResearch/Phonon-2.5-English (base) | No disponible | Ventanas de hasta 30 s | CC BY 4.0 | Hugging Face, PyTorch |
| nvidia/parakeet-tdt-0.6b-v3 (tokenizador heredado) | 0,6 B | No disponible en la información | No disponible en la información | Hugging Face |

No hay datos suficientes en la información proporcionada para comparar rendimiento numérico con alternativas; el único dato de rendimiento es el WER en LibriSpeech test-clean reportado por el autor.

## Limitaciones y advertencias
- Solo soporta inglés; no hay capacidades multilingües.
- El troceado en ventanas fijas de 30 s puede partir palabras: en un clip de VoxPopuli de 38 s se pierden las 13 palabras cercanas al corte a 30 s, tanto en la referencia PyTorch como en los grafos NPU y GPU.
- Las ventanas de menos de 320 muestras (dos frames mel) se descartan y no producen texto.
- Los grafos específicos (`enc5` a `enc30`) solo omiten trabajo de relleno; no cambian la calidad de la salida, pero obligan a gestionar siete firmas.
- El fichero NPU está compilado exclusivamente para la NPU Hexagon del SM8850; en otros SoCs hay que usar los ficheros f16 o i8.
- El decoder espera el token 3 (`<|endoftext|>`) como fin de ventana, pero ese token no está marcado como especial en `tokenizer.json`, por lo que una ventana que termine en él puede imprimir el literal si no se maneja en el host.
- El pipelining no aporta mejora con una sola ventana; el beneficio aparece con varios ficheros o ventanas.
- El uso en CPU puede provocar gestión agresiva de memoria del sistema Android (se cerraron 20 apps en segundo plano en el Galaxy S26).
- Licencia CC BY 4.0: exige atribución en usos comerciales y derivados.
- No se ha publicado información sobre sesgos del modelo base, composición del dataset de entrenamiento ni riesgos de alucinación más allá de los propios errores de transcripción.

## Enlaces
- Hugging Face (conversión LiteRT): https://huggingface.co/litert-community/Phonon-2.5-English
- Modelo base: https://huggingface.co/FermionResearch/Phonon-2.5-English
- Tokenizador de referencia: nvidia/parakeet-tdt-0.6b-v3 (disponible en Hugging Face)
