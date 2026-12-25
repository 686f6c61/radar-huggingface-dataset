# litert-community/ZONOS3-Mini

## Resumen
ZONOS3-Mini para LiteRT es la conversión del modelo de texto a voz Zyphra/ZONOS3-Mini-hf (desarrollado por Zyphra) a tres grafos LiteRT en formato `.tflite` float32 para ejecución en CPU. El paquete lo mantiene la organización litert-community en Hugging Face y añade un runner precompilado para Android arm64, un script de escritorio en Python que usa los ficheros originales de Zyphra y una librería runtime LiteRT 2.3.0.

El objetivo es permitir la síntesis de voz en dispositivos móviles sin GPU: en un Galaxy S26 con Snapdragon (SM8850) cada una de las seis frases preparadas tarda entre 3,2 y 5,1 s en generar un WAV a 44,1 kHz desde el CPU, incluyendo la carga de los grafos. La ficha resulta relevante ahora porque muestra una ruta reproducible para llevar modelos TTS multi-parte (LM, códec y encoder de hablante) a Android mediante LiteRT, aunque todavía no hay front-end de texto en dispositivo y las frases quedan limitadas a entradas preparadas.

El repo ocupa 8,1 GB (la descarga completa son unos 4,7 GB) y la licencia es Apache-2.0, lo que permite uso comercial y redistribución.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS de tres etapas: grafo LM (`graphs/lm_step_p768.tflite`), decoder de códec (`codec_dec_f150.tflite`) y encoder de hablante (`spk_enc_t998.tflite`), todos en LiteRT/TFLite float32 para CPU |
| Parametros totales | no disponible (tamaños de fichero: LM 3,34 GB, códec 572 MB, encoder 45 MB) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (en el encoder de hablante se leen los primeros 10 s de audio; el modelo original de Zyphra lee hasta 60 s) |
| Tipos de cuantizacion | solo float32 en los grafos publicados |
| Idiomas soportados | inglés (tag `en`); una de las frases preparadas (`s05`) es japonesa escrita en `request.json` |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT `.tflite` (float32); el modelo base `Zyphra/ZONOS3-Mini-hf` se carga en PyTorch para el script de escritorio |

Datos de salida: audio mono 16-bit a 44,1 kHz (`waveform.wav`), `waveform.f32` en float32 y `codes.i32` con diez códigos por frame. El LM está preparado para prefijo 768 (`lm_step_p768`) y el decoder para 150 (`codec_dec_f150`).

## Arquitectura y entrenamiento
El modelo original `Zyphra/ZONOS3-Mini-hf` se convierte en tres grafos encadenados: un modelo de lenguaje autoregresivo que emite códigos de audio, un decoder de códec que transforma esos códigos en filas espectrales y un encoder de hablante que obtiene un embedding de voz a partir de una grabación (usado solo por el script de escritorio). La model card no detalla arquitectura interna (transformer, SSM, híbrida), número exacto de parámetros, tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO; esos datos no están disponibles en la documentación proporcionada.

La innovación práctica del paquete LiteRT es la ejecución en CPU y la paridad de salida con el modelo PyTorch de Zyphra: en un Mac, los grafos generaron los mismos códigos que el modelo original en 60 de 60 ejecuciones; en Pixel 11 Pro y Galaxy S26 (Snapdragon, SM8850) las seis frases preparadas coincidieron frame a frame con las del Mac. El grafo LM fue sustituido posteriormente por uno más rápido con las mismas entradas y salidas, manteniendo la misma salida en los mismos dispositivos. La model card indica que, ejecutando en GPU, no se comprobó que la salida coincidiera, y recomienda CPU.

## Capacidades
- Síntesis de voz (texto a audio) en inglés con la voz Savannah, con salida a 44,1 kHz.
- Sampling determinista mediante semilla (`--seed`, por defecto 1000) en el script de escritorio.
- Clonación/estilización de voz mediante `--speaker-wav` en escritorio, usando los primeros 10 s de la grabación.
- Compartición de un prompt cache (`prefix.bin`) entre las seis frases preparadas para evitar recalcular el prefijo.
- Ejecución en Android arm64-v8a (API level 28 o superior) sin GPU, mediante el runner `android/zonos_host`.
- Ejecución en escritorio Mac con ai-edge-litert 2.3.0 sobre 4 hilos de CPU.
- No hay front-end de texto en Android: el runner solo admite las seis frases preparadas de `kit/`.
- No hay soporte de tool calling, agentes, visión, audio de entrada general ni capacidades multilingües documentadas más allá de las frases preparadas.

## Casos de uso
- Síntesis en dispositivo en Android sin GPU: integrar `android/zonos_host` o los grafos en una app para leer en voz alta mensajes predefinidos (por ejemplo, avisos de pedido como `s04`) en hardware de gama media-alta, usando CPU y sin depender de la nube.
- Evaluación de paridad de conversión: usar las seis frases de `kit/` como banco de regresión para comprobar que futuras versiones de LiteRT o nuevos grafos LM producen los mismos códigos y WAV que la referencia PyTorch en Mac.
- Generación offline en escritorio: `desktop/speak.py` permite sintetizar frases inglesas arbitrarias en un Mac con 4 hilos de CPU, útil para prototipos de accesibilidad o generación de narración para contenidos.
- Personalización de voz en prototipos: con `--speaker-wav`, evaluar cómo suena la voz de una grabación concreta (primeros 10 s) antes de llevar la voz a producción.
- Investigación de TTS en edge: medir latencia end-to-end (3,2–5,1 s por frase en Galaxy S26) y tiempos de preparación de prompt cache (3,2–3,7 s) en distintos SoC Android para dimensionar experiencias conversacionales.
- Base para portar otros modelos TTS de Zyphra a LiteRT: reutilizar el patrón de tres grafos (LM, códec, encoder) y el runner en C++ para adaptar el modelo a nuevos dominios o idiomas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la documentación disponible; solo hay métricas de latencia y paridad de salida.

| Métrica | Valor |
|---|---|
| Latencia por frase en Galaxy S26 (CPU, con carga de grafos) | 3,2–5,1 s (frases de 3,8–5,1 s de audio) |
| Preparación de prompt cache en Galaxy S26 | 3,2–3,7 s |
| Paridad de códigos con PyTorch en Mac | 60/60 ejecuciones |
| Paridad de códigos en Pixel 11 Pro y Galaxy S26 | 6/6 frases idénticas frame a frame al Mac |
| Paridad de salida con GPU | no comprobada (ejecutar en CPU) |

## Requisitos de hardware
- Inferencia solo en CPU: la model card indica explícitamente que en GPU no se comprobó la coincidencia de salida.
- Almacenamiento: unos 4,7 GB de descarga; unos 4,8 GB libres en el teléfono para desplegar en `/data/local/tmp/zonos3`.
- Android: teléfono arm64 con USB debugging, `adb` y API level 28 o superior (runner compilado para arm64-v8a).
- Escritorio: Python 3.12, `trust_remote_code`, ai-edge-litert 2.3.0 y los ficheros del modelo base `Zyphra/ZONOS3-Mini-hf` en el commit `e39d30df` (2,39 GB adicionales).
- Memoria: no se documenta un requisito mínimo de RAM; los grafos suman unos 3,9 GB en float32.
- Despliegue: LiteRT 2.3.0 (`com.google.ai.edge.litert:litert:2.3.0`), runner Android en C++ (`host/` e `include/`) y script Python `desktop/speak.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS en `.tflite`).
- Latencia: 3,2–5,1 s por frase preparada en Galaxy S26; un paso de preparación de 3,2–3,7 s la primera vez. El throughput no se reporta.
- Cabe en dispositivos móviles consumer (Pixel 11 Pro, Galaxy S26) y en CPU de Mac; no se documentan requisitos para RTX 4090, A100 o H100.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño / formato | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiteRT ZONOS3-Mini (este) | TTS en CPU para Android y Mac | 3 grafos `.tflite` (3,34 GB + 572 MB + 45 MB) | inglés | Apache-2.0 | Hugging Face (`litert-community/ZONOS3-Mini`) |
| `Zyphra/ZONOS3-Mini-hf` | Modelo original TTS (referencia) | pesos PyTorch, 2,39 GB en el commit `e39d30df` | inglés | no disponible en la información proporcionada | Hugging Face |
| Otros modelos TTS edge comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es la paridad de salida frente al modelo original de Zyphra; no se dispone de datos de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias
- El runner Android no acepta texto libre: solo reproduce las seis frases preparadas de `kit/`; la síntesis de frases nuevas en Android no está soportada.
- En escritorio, el encoder de hablante lee solo los primeros 10 s de una grabación, mientras que el modelo de Zyphra lee hasta 60 s; puede haber pérdida de fidelidad en voces largas.
- El paquete está pensado para CPU; en GPU no se ha verificado que la salida coincida.
- Los grafos son float32, sin cuantizaciones más ligeras publicadas; el consumo de memoria y almacenamiento es elevado para un modelo "Mini".
- Idiomas: inglés documentado; una frase preparada es japonesa, pero no se garantiza soporte multilingüe general.
- No se detallan datos de entrenamiento, sesgos, riesgo de alucinación de voz o calidad perceptual (MOS), por lo que no pueden evaluarse.
- La latencia por frase (3,2–5,1 s) se ha medido en dispositivos concretos; en hardware inferior puede ser mayor. El estado del proyecto es temprano (0 likes, 140 descargas) y la velocidad "sigue ajustándose" según la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse con Zyphra; no están detalladas en la información proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/litert-community/ZONOS3-Mini
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini-hf/tree/e39d30df560125d9c434acd5cb0e83e4c2d64e0d
- LiteRT en Google Maven: `com.google.ai.edge.litert:litert:2.3.0`
- No se proporcionan papers, blogs, repos ni demos adicionales en la información disponible.
