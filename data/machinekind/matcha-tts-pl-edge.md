# machinekind/Matcha-TTS-PL-Edge

## Resumen

Matcha-TTS-PL-Edge es un modelo de síntesis de voz (text-to-speech) para polaco, derivado de Matcha-TTS-PL y empaquetado en formato ONNX para inferencia en CPU. Lo desarrolla el usuario machinekind y su objetivo es llevar la síntesis de voz en polaco a dispositivos de clase Raspberry Pi y Jetson, con grafos fp32 e int8 pre-cuantizados, un vocoder 15 veces más pequeño y soporte de streaming con primer audio en torno a 80 ms en un núcleo de clase Pi.

El modelo emplea la arquitectura Matcha-TTS, basada en flow matching sobre representaciones mel, con un vocoder HiFi-GAN V2, y se distribuye con un script de inferencia (`tts.py`) que depende únicamente de onnxruntime y numpy. Incluye cuatro voces sintéticas (`male_voxcpm_2`, `female_voxcpm_2`, `male_voxcpm_3`, `male_voxcpm_4`) generadas con VoxCPM2 a partir de descripciones textuales, no clones de personas reales.

Es relevante ahora porque cubre un nicho poco atendido: TTS polaco de baja latencia en hardware de borde sin GPU, con cuantización int8 lista para usar, streaming por chunks de mel y métricas de tiempo hasta el primer audio medidas sobre núcleos Cortex-A725 y Cortex-X925. El repositorio ocupa 1,0 GB e incluye pesos ONNX, checkpoint PyTorch para fine-tuning y el frontend fonemizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (flow matching sobre mel) con vocoder HiFi-GAN V2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa por frases; chunk de mel por defecto de 43 frames, 0,5 s) |
| Tipos de cuantizacion | fp32, int8 (encoder y decoder), fp16 (vocoder) |
| Idiomas soportados | polaco (pl), con palabras inglesas pronunciadas en inglés |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | ONNX (encoder, decoder, vocoder) y checkpoint PyTorch en `pytorch/` |

## Arquitectura y entrenamiento

El modelo sigue la familia Matcha-TTS: un encoder de texto que procesa la frase completa para planificar la entonación, un decoder de flow matching que genera marcos mel en chunks (con contexto `ode_ctx` a cada lado) y un vocoder HiFi-GAN V2 que convierte cada fragmento de mel en audio a 22 050 Hz mono. La variante Edge sustituye el vocoder grande por uno 15 veces más pequeño y ofrece grafos ONNX separados por precisión y número de pasos ODE (`decoder_t2`, `decoder_t4`).

Los datos de entrenamiento proceden del dataset `machinekind/polish-synthetic-speech-voxcpm2`, de voz sintética generada con VoxCPM2 a partir de descripciones textuales. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es el pipeline de streaming: división por frases, decoder por chunks de mel con contexto solapado y vocoder incremental, con parámetros por defecto (`chunk` 43, `ode_ctx` 16, `voc_ctx` 12) elegidos tras un barrido de 210 configuraciones.

## Capacidades

- Síntesis de voz en polaco moderno con cuatro voces sintéticas (dos masculinas adicionales y una femenina, además de `male_voxcpm_2`).
- Pronunciación de palabras inglesas intercaladas en inglés dentro de frases polacas.
- Streaming de audio: primer audio en torno a 80 ms en un núcleo de clase Pi con int8 y 2 pasos.
- Inferencia en CPU pura mediante onnxruntime y numpy, sin GPU.
- Dos modos de precisión (fp32 e int8) y dos números de pasos ODE (2 y 4), con compromiso calidad/latencia configurable.
- Fonemización mediante phonemizer con backend espeak-ng.
- Checkpoint PyTorch incluido para fine-tuning.
- No se documentan tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz embebidos en Raspberry Pi 5 o Jetson: el modelo corre en CPU con int8 y 2 pasos, con primer audio de 53 a 84 ms según núcleo e hilos, adecuado para respuestas conversacionales de baja latencia.
- Anuncios y avisos en dispositivos domóticos o industriales: la síntesis por frases permite reproducir mensajes cortos en polaco sin conexión a internet.
- Lectura de notificaciones y correos en aplicaciones de accesibilidad: el streaming reduce la espera percibida al empezar a sonar antes de completar la frase.
- Kioscos interactivos y terminales de información en polaco: el vocoder pequeño y los grafos int8 permiten desplegar en hardware de bajo coste sin GPU dedicada.
- Pruebas de integración continua de pipelines de voz: el script `tts.py` con onnxruntime y numpy facilita tests reproducibles de latencia y calidad en CPU.
- Generación de audiolibros o contenido largo por lotes: el modo de frase completa con fp32 y 4 pasos ofrece la mejor calidad en CPU de escritorio o servidor.
- Prototipado de productos de voz en polaco antes de invertir en GPU: el checkpoint PyTorch permite ajustar las voces y luego exportar a ONNX.

## Benchmarks y rendimiento

Tiempos hasta el primer audio (entrada corta / entrada larga) publicados en la model card:

| Configuracion | Cortex-A725, 1 hilo | Cortex-A725, 4 hilos | Cortex-X925, 4 hilos |
|---|---|---|---|
| int8 · 2 pasos · streaming | 84 / 174 ms | 53 / 86 ms | 30 / 48 ms |
| int8 · 2 pasos · frase completa | 230 / 1518 ms | 96 / 554 ms | 58 / 314 ms |
| int8 · 4 pasos · streaming | 104 / 196 ms | 66 / 99 ms | 38 / 56 ms |
| int8 · 4 pasos · frase completa | 273 / 1791 ms | 122 / 656 ms | 75 / 361 ms |
| fp32 · 2 pasos · streaming | 151 / 418 ms | 54 / 132 ms | 27 / 58 ms |
| fp32 · 2 pasos · frase completa | 357 / 2352 ms | 115 / 694 ms | 54 / 278 ms |
| fp32 · 4 pasos · streaming | 194 / 464 ms | 72 / 150 ms | 38 / 67 ms |
| fp32 · 4 pasos · frase completa | 460 / 3034 ms | 153 / 913 ms | 70 / 367 ms |

La entrada corta es una frase de 7 palabras y 1,8 s de audio; la larga, tres frases de 30 palabras y 11,5 s de audio. No se han publicado resultados de benchmarks estándar (MOS, WER, MCD) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU con onnxruntime; no requiere GPU.
- VRAM: no aplica; el consumo es de RAM del sistema (repositorio de 1,0 GB con todos los pesos, descarga selectiva por voz).
- Hardware objetivo: Raspberry Pi 5 (Cortex-A725) y Jetson; también CPU de escritorio o servidor para la variante fp32.
- Cabe en cualquier equipo de consumo, incluidos SBC de gama baja, usando los grafos int8 y el vocoder fp16.
- Despliegue: onnxruntime con el script `tts.py`; también existe una demo Space que ejecuta estos grafos en el navegador con streaming.
- Latencia: primer audio de 30 a 84 ms en streaming según núcleo e hilos; frase completa de 230 a 3034 ms según configuración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Matcha-TTS-PL-Edge | no disponible | por frases, streaming por chunks | cc-by-sa-4.0 | ONNX en HF, CPU |
| Matcha-TTS-PL | no disponible | por frases, vocoder grande | cc-by-sa-4.0 | HF, orientado a GPU/escritorio |
| Matcha-TTS-PL-Edge-v2 | no disponible | versión más reciente de esta ficha | cc-by-sa-4.0 | HF |
| Matcha-TTS-PL-Pretrain | no disponible | base para fine-tuning | cc-by-sa-4.0 | HF |

No se dispone de datos de benchmarks comparativos con otras familias de TTS en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta polaco; el multilingüismo se limita a palabras inglesas sueltas.
- Las voces son sintéticas, generadas con VoxCPM2; no son clones de personas reales y pueden presentar artefactos propios de la síntesis.
- El dataset de entrenamiento es sintético, lo que puede introducir sesgos y limitar la naturalidad frente a grabaciones humanas.
- Riesgo de pronunciación incorrecta en nombres propios, siglas y términos técnicos no cubiertos por el fonemizador.
- La licencia cc-by-sa-4.0 exige atribución y compartir igual las obras derivadas; conviene revisar su compatibilidad con uso comercial.
- Los chunks pequeños de streaming pueden provocar cortes de reproducción en CPU lentas; los valores por defecto están ajustados a hardware de clase Pi.
- Frases de menos de 40 caracteres se fusionan con la siguiente porque las entradas muy cortas sintetizan con menos estabilidad.
- Requiere espeak-ng instalado como backend del fonemizador.
- Existe una versión más reciente (Matcha-TTS-PL-Edge-v2) que el autor recomienda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/machinekind/Matcha-TTS-PL-Edge
- Versión más reciente: https://huggingface.co/machinekind/Matcha-TTS-PL-Edge-v2
- Modelo base: https://huggingface.co/machinekind/Matcha-TTS-PL
- Modelo para fine-tuning: https://huggingface.co/machinekind/Matcha-TTS-PL-Pretrain
- Dataset: https://huggingface.co/datasets/machinekind/polish-synthetic-speech-voxcpm2
- Demo Space: https://huggingface.co/spaces/machinekind/matcha-tts-pl
