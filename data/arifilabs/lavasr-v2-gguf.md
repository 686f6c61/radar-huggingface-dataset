# ArifiLabs/LavaSR-v2-GGUF

## Resumen

LavaSR v2 es un modelo de restauracion de voz (speech restoration) centrado en la extension de ancho de banda y la regeneracion de frecuencias altas en audio de 48 kHz. Lo desarrolla originalmente YatharthS y esta ficha describe la conversion a GGUF publicada por ArifiLabs bajo el identificador `ArifiLabs/LavaSR-v2-GGUF`, pensada para el motor en C++ `llama-voice.cpp` (a partir de v0.6.0). El modelo resuelve un problema concreto: las tecnicas agresivas de supresion de ruido eliminan ruido de fondo, pero dejan las voces apagadas o con timbre metalico por encima de 4 kHz; LavaSR v2 regenera ese aire vocal y los armonicos perdidos.

Se trata de un modelo pequeno, de solo 14.071.378 parametros (unos 14,95 MiB en cuantizacion Q8_0 y 27,13 MiB en F16), construido sobre una arquitectura Vocos ConvNeXt con cabecera ISTFTHead y un crossover Linkwitz-Riley `FastLRMerge` dentro del propio STFT. Su relevancia practica esta en el rendimiento: procesa 3 segundos de audio en 9,65 ms en Vulkan (310,9x tiempo real) y en 19,50 ms en CPU AVX-512 pura (153,8x tiempo real), con una correlacion de 0,99968 respecto a la referencia en Q8_0. La licencia es Apache-2.0 y el pipeline declarado es audio-to-audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vocos ConvNeXt + ISTFTHead + crossover Linkwitz-Riley `FastLRMerge` en el STFT |
| Parametros totales | 14.071.378 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, procesa ventanas de audio; el benchmark usa 3,0 s a 48 kHz) |
| Tipos de cuantizacion | Q8_0 y F16 (ficheros GGUF incluidos) |
| Idiomas soportados | no disponible (modelo de restauracion de voz, no de texto; no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`lavasr-v2-q8_0.gguf`, `lavasr-v2-f16.gguf`) |

## Arquitectura y entrenamiento

El modelo se basa en Vocos, una arquitectura de sintesis y restauracion de audio que combina un backbone ConvNeXt con una cabecera ISTFTHead que genera la forma de onda directamente en el dominio de la frecuencia de corto plazo. Sobre esa base, LavaSR v2 incorpora un crossover Linkwitz-Riley implementado dentro del propio STFT (`FastLRMerge`), lo que permite separar y recombinar bandas de frecuencia para regenerar la parte alta del espectro sin artefactos de cruce. El modelo opera a 48 kHz y esta disenado para acoplarse en cascada tras un supresor de ruido como DPDFNet-8 en modo Natural v3.

No se dispone de informacion sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de audio de este tipo). La model card unicamente referencia el paper de Vocos (arXiv:2306.00814) como base arquitectonica y el modelo original `YatharthS/LavaSR`. La innovacion destacable es la eficiencia: la conversion GGUF permite inferencia en C++20 con `ggml`, con soporte Vulkan y CPU AVX-512, sin necesidad de VRAM en el caso de CPU.

## Capacidades

- Restauracion de voz y extension de ancho de banda: regenera frecuencias altas (por encima de 4 kHz) y armonicos vocales perdidos tras una supresion de ruido agresiva.
- Superresolucion de audio: reconstruye detalle espectral en senales de 48 kHz a partir de entradas degradadas.
- Mejora de audio (audio enhancement) en cascada con denoisers, concretamente con DPDFNet-8 48 kHz Natural Mode v3.
- Procesamiento audio-to-audio: entrada WAV, salida WAV a 48 kHz.
- Integracion en CLI (`llama-voice-cli`) y en endpoint HTTP (`/v1/audio/restore`).
- Ejecucion en GPU via Vulkan o en CPU pura (AVX-512) sin consumo de VRAM.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto: es un modelo puramente de audio.

## Casos de uso

- Restauracion de grabaciones telefonicas: una llamada a 16 kHz se puede pasar por el endpoint HTTP `/v1/audio/restore` para obtener una salida a 48 kHz con aire vocal regenerado, util en archivos de atencion al cliente o transcripcion posterior.
- Postproduccion de podcast y video: tras aplicar un denoiser agresivo que deja la voz apagada, LavaSR v2 devuelve el brillo y los armonicos por encima de 4 kHz, mejorando la inteligibilidad percibida sin recurrir a un DAW.
- Limpieza de audio para reuniones y videoconferencia: en un pipeline `DPDFNet-8 -> LavaSR v2`, el ruido de ventiladores o eco de sala se elimina y la voz se reconstruye a calidad de estudio, con latencia de milisegundos.
- Preprocesado para reconocimiento automatico del habla (ASR): mejorar la relacion senal-ruido y la banda alta antes de transcribir reduce errores en entornos ruidosos; el coste computacional es minimo (0 MiB de VRAM en CPU).
- Restauracion de archivos historicos o de baja calidad: grabaciones con ancho de banda limitado se pueden realzar a 48 kHz para archivo o reedicion.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU AVX-512 a 153,8x tiempo real, permite restaurar horas de audio en minutos en un servidor convencional.
- Integracion en pipelines de produccion de contenido: el endpoint HTTP permite encadenar denoise y restauracion dentro de flujos automatizados de publicacion de audio.

## Benchmarks y rendimiento

Resultados verificados en un SER7 con audio de 3,0 s a 48 kHz (segun la model card):

| Cuantizacion / backend | Latencia (3,0 s) | Velocidad tiempo real | Paridad con referencia | VRAM |
|---|---|---|---|---|
| `lavasr-v2-q8_0.gguf` (Vulkan0) | 9,65 ms | 310,9x RT | corr = 0,99968 | ~15 MiB |
| `lavasr-v2-f16.gguf` (Vulkan0) | 10,80 ms | 277,8x RT | corr = 0,99985 | ~27 MiB |
| `lavasr-v2-q8_0.gguf` (CPU AVX-512) | 19,50 ms | 153,8x RT | corr = 0,99968 | 0 MiB |

Prueba extrema con ventilador a 0 dB en cascada `DPDFNet-8 -> LavaSR v2`:

| Metrica | Antes | Despues |
|---|---|---|
| Bark-LSD | 14,09 | 9,95 |
| DNSMOS OVRL (dialogo ruidoso) | 2,44 | 2,90 |
| DNSMOS SIG / BAK / OVRL (+5 dB fan) | no disponible | 3,49 / 4,21 / 3,29 |

En el ejemplo de audio con ventilador de cocina a +5 dB, la entrada ruidosa parte de un DNSMOS OVRL de 1,08, DPDFNet-8 solo alcanza 3,28 y la cascada con LavaSR v2 llega a 3,29.

## Requisitos de hardware

- VRAM estimada: ~15 MiB en Q8_0 y ~27 MiB en F16 cuando se ejecuta en GPU; 0 MiB en CPU.
- GPU recomendadas: cualquier GPU compatible con Vulkan; el benchmark usa una iGPU (SER7). No requiere A100, H100 ni RTX 4090.
- Cabe holgadamente en cualquier GPU consumer, incluida una iGPU, y en CPU sin GPU.
- Opciones de despliegue: `llama-voice.cpp` v0.6.0 o superior (CLI `llama-voice-cli` y servidor HTTP con endpoint `/v1/audio/restore`); soporte Vulkan y CPU AVX-512.
- Latencia y throughput: 9,65 ms por cada 3 s de audio en Vulkan (310,9x RT) y 19,50 ms en CPU AVX-512 (153,8x RT).

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| LavaSR v2 (esta ficha) | 14,07 M | Restauracion de voz 48 kHz | Apache-2.0 | GGUF, llama-voice.cpp | 310,9x RT en Vulkan, 0 MiB VRAM en CPU |
| YatharthS/LavaSR (original) | 14,07 M | Restauracion de voz 48 kHz | Apache-2.0 | Pesos originales (no GGUF) | Modelo base del que deriva esta conversion |
| DPDFNet-8 48 kHz Natural Mode v3 | no disponible | Supresion de ruido | no disponible | GGUF, llama-voice.cpp | Denoiser complementario; no regenera banda alta |
| Vocos | no disponible | Sintesis y restauracion de audio | no disponible | Pesos originales | Base arquitectonica (arXiv:2306.00814) |

No se dispone de datos de benchmarks comparativos frente a otros modelos de restauracion de voz en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de audio, no de texto: no genera lenguaje, no soporta tool calling ni agentes.
- No declara idiomas soportados; su comportamiento puede variar segun el idioma y el tipo de voz.
- Riesgo de artefactos o sobre-restauracion en senales muy degradadas o con musica de fondo, ya que regenera contenido espectral que no estaba presente.
- La mejora medida en DNSMOS es marginal en algunos casos (de 3,28 a 3,29 en el ejemplo de +5 dB), por lo que el beneficio depende del material de entrada.
- Requiere el motor `llama-voice.cpp` v0.6.0 o superior; no es compatible con otros runtimes GGUF de audio sin adaptacion.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la atribucion al modelo original `YatharthS/LavaSR` y al paper de Vocos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria amplia.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluacion en dominios distintos al de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/LavaSR-v2-GGUF
- Modelo base: https://huggingface.co/YatharthS/LavaSR
- Motor: https://github.com/ArifiLabs/llama-voice.cpp
- Denoiser complementario: https://huggingface.co/ArifiLabs/DPDFNet-GGUF
- Coleccion completa: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Paper de Vocos: https://arxiv.org/abs/2306.00814
