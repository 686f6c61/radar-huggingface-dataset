# Jakevin/luroufan-tts

## Resumen
luroufan-tts es un modelo de síntesis de voz (text-to-speech) bilingüe chino-INGLÉS desarrollado por Jakevin, especializado en mandarín con acento de Taiwán. La versión actual v4.5 combina un tronco bilingüe congelado derivado de `kevinzhow/mili-tts` (v0.3.0, cuantizado en Q8_0, 4,83 MiB) con adaptadores FiLM específicos de voz (femenina y masculina) de solo 125 KiB cada uno, lo que permite cambiar de voz en tiempo de ejecución sin recargar el modelo base.

El modelo está diseñado para ejecución en navegador mediante WebAssembly, con un peso total de primera carga de 7,57 MiB en bruto (6,98 MiB gzip) incluyendo la voz femenina. Incluye un frontend neuronal nativo de Taiwán (`luroufan-yomi` v2.1) que convierte texto hanzi en fonemas y tonos con precisión del 99,07% en sílabas y 98,26% en tonos sobre un conjunto de prueba difícil.

Su relevancia radica en la combinación de tamaño extremadamente reducido (compatible con carga web inmediata), licencia Apache-2.0 permisiva y calidad medida con métricas objetivas (CER del 3,80% en zh y WER del 3,42% en inglés con la voz femenina), lo que lo convierte en una opción viable para aplicaciones web sin backend de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con tronco bilingüe congelado (mili-tts v0.3.0) + adaptadores FiLM; frontend `luroufan-yomi` v2.1 (Transformer RoPE de 6 capas, 2,15M parámetros) |
| Parametros totales | No disponible (el alcance del recuento de parámetros no está verificado; el repo ocupa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (tronco y adaptadores v4.5), Q4_1, Q2_QAT, Q2_LM, Q2_MIXED (v3.1 y legacy) |
| Idiomas soportados | Chino (mandarín de Taiwán) e inglés (bilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, safetensors (checkpoint PyTorch `pytorch/luroufan_girl_v3_1/`) |

## Arquitectura y entrenamiento
La arquitectura de v4.5 se basa en un tronco bilingüe congelado (`mili-tts v0.3.0`, Q8_0, 4,83 MiB) que no se modifica durante el entrenamiento de los adaptadores; el estado de PyTorch se verificó sin cambios antes y después del entrenamiento (hash `d8f5bd0be100`). Sobre este tronco se entrenan adaptadores FiLM de 125 KiB para voces femenina y masculina, con anclas de inglés igualadas en F0 para reducir la brecha de tono fundamental entre idiomas de 24,3 Hz a 9,5 Hz (femenina) y 4,2 Hz (masculina). El audio de mandarín de Taiwán se remasterizó con presencia de estudio (EQ) para eliminar el refuerzo de medios-graves de versiones anteriores.

La versión v3.1 se entrenó desde cero con audio de Taiwán (CC0-1.0) de los 50 hablantes más limpios de Common Voice 25 zh-TW (36.740 clips de entrenamiento, 794 de validación, 399 de prueba). Se aplicó destilación QAT de 2 bits en 400 pasos con `imatrix` y repack sin pérdida, logrando equivalencia estadística con Q4_1 (±0,03, p_TOST = 5,19×10⁻⁴). El frontend `luroufan-yomi` v2.1 es un Transformer RoPE de 6 capas y 2,15M parámetros con vocabulario de 4.340 caracteres, que añade guardas de frontera de palabra, supresión de enclíticos y umbral `p_break >= 0,78` para reducir rupturas prosódicas intra-palabra (`#1`) de 18 a 8 en `zh_0`.

## Capacidades
- Síntesis de voz en mandarín de Taiwán con acento nativo (probabilidad media de acento taiwanés de 0,7742–0,8042 en v4.5).
- Síntesis de voz en inglés con prosodia natural preservada del tronco base.
- Cambio de voz en tiempo de ejecución entre femenina y masculina mediante intercambio de adaptadores FiLM de 125 KiB.
- Ejecución en navegador vía WebAssembly con velocidad de 67,8–70,9× tiempo real en modo `relaxed` (V8, Apple M4 Pro).
- Frontend neuronal de conversión texto-a-fonema con predicción de tonos y fronteras prosódicas.
- Soporte de cuantización agresiva (Q2_QAT) con pérdida despreciable respecto a 4 bits.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso (es un modelo TTS puro).
- No dispone de capacidades de visión ni audio de entrada.

## Casos de uso
- **Lectura de contenido web en navegador**: el modelo se carga en 7,57 MiB (6,98 MiB gzip) y sintetiza a 70,9× tiempo real, lo que permite leer artículos o notificaciones en mandarín de Taiwán sin backend ni coste de servidor.
- **Accesibilidad para usuarios taiwaneses**: conversión de texto a voz con acento local para lectores de pantalla y aplicaciones de accesibilidad, con cambio de voz masculina/femenina según preferencia del usuario.
- **Aprendizaje de idiomas**: práctica de pronunciación de mandarín de Taiwán e inglés con voz natural y prosodia calibrada (brecha F0 de 9,5 Hz entre idiomas en la voz femenina).
- **Narración de contenido bilingüe**: generación de audio para vídeos o podcasts que alternan frases en chino e inglés, con transiciones de voz coherentes gracias a las anclas F0 igualadas.
- **Aplicaciones de mensajería y chatbots**: respuestas de voz en tiempo real en conversaciones de texto, con latencia mínima al ejecutarse localmente en el cliente.
- **Prototipado de interfaces de voz**: integración en demos web mediante Cloudflare Pages o GitHub Pages sin infraestructura de inferencia, usando el modo `relaxed` de WebAssembly.
- **Generación de audio en dispositivos con recursos limitados**: la cuantización Q2_QAT (1,62 MiB) permite ejecución en entornos con memoria muy restringida manteniendo un CER de 2,71% en chino.

## Benchmarks y rendimiento

Benchmarks v4.5 (N=30 zh, N=10 en, N=8 code-switching, 0 clips):

| Adaptador de voz | Tamaño (bruto / gzip) | zh_cer | en_wer | zh_tw_prob | zh_f0 / en_f0 (brecha) | zh_hf_flat / en_hf_flat | Velocidad WASM `relaxed` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `luroufan-v4_5-girl-q8_0.film.gguf` | 125 KiB / 118 KiB | 3,80% | 3,42% | 0,7742 | 245,0 / 235,4 Hz (9,5 Hz) | 0,4292 / 0,4118 | 70,9× RT |
| `luroufan-v4_5-boy-q8_0.film.gguf` | 125 KiB / 118 KiB | 5,29% | 2,56% | 0,8042 | 103,8 / 99,6 Hz (4,2 Hz) | 0,4748 / 0,4258 | 67,8× RT |

Benchmarks v3.1 (N=30, mismo frontend `luroufan-yomi` v2.1):

| Modelo | Tamaño (bruto / gzip) | TW Prob (N=30) | Whisper CER (Todos / ZH) | clip | flat_4.5_10k | Velocidad (V8 M4 Pro) |
|---|---:|---:|---:|---:|---:|---:|
| `luroufan-girl-v3_1-q2_qat.gguf` | 1,62 MiB / 1,56 MiB | 0,9077 | 3,66% / 2,71% | 0 | 0,4883 | 76,0× RT |
| `luroufan-girl-v3_1-q2_lm.gguf` (PTQ) | 1,63 MiB / 1,56 MiB | 0,7804 | 3,66% / 3,25% | 0 | 0,4620 | 73,8× RT |
| `luroufan-girl-v3_1-q2_mixed.gguf` | 2,26 MiB / 2,18 MiB | 0,8667 | 3,26% / 2,53% | 0 | 0,4653 | 83,9× RT |
| `luroufan-girl-v3_1-q4_1.gguf` | 2,96 MiB / 2,88 MiB | 0,9015 | 3,39% / 2,71% | 0 | 0,4791 | 91,2× RT |
| `luroufan-girl-v3_1-q8_0.gguf` | 4,82 MiB / 4,68 MiB | — | — | — | — | — |

Frontend `luroufan-yomi` v2.1 sobre conjunto de prueba difícil (42 frases, 862 hanzi): sílabas 99,07%, tonos 98,26%, ambos 98,26%, fronteras 94,29% (726/770), `spurious_#2` = 0.

## Requisitos de hardware
- VRAM estimada: no aplica en sentido tradicional, ya que los modelos GGUF van de 1,62 MiB (Q2_QAT) a 4,83 MiB (tronco Q8_0), con adaptadores FiLM de 125 KiB. La primera carga web completa son 7,57 MiB en bruto.
- GPU recomendadas: no requiere GPU dedicada; el modelo se ejecuta en CPU mediante WebAssembly (medido en Apple M4 Pro) y también en nodos con Node.js V8.
- Cabe en cualquier GPU de consumo (y en dispositivos sin GPU) por el tamaño extremadamente reducido de los pesos.
- Opciones de despliegue: WebAssembly en navegador (Cloudflare Pages, GitHub Pages), Node.js V8; los archivos GGUF son compatibles con el ecosistema llama.cpp.
- Latencia y throughput: 70,9× tiempo real (voz femenina v4.5) y 67,8× (voz masculina) en modo `relaxed` con V8 en Apple M4 Pro; 76,0× con Q2_QAT v3.1.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| luroufan-tts v4.5 | 7,57 MiB carga web total; adaptadores 125 KiB | zh-TW, en | Apache-2.0 | GGUF, safetensors | Ejecución en navegador vía WASM |
| mili-tts v0.3.0 (modelo base) | 4,83 MiB (tronco Q8_0) | zh, en | Apache-2.0 | GGUF | Tronco congelado reutilizado por luroufan-tts |
| luroufan-tts v3.1 | 1,62 MiB (Q2_QAT) | zh-TW | Apache-2.0 | GGUF, safetensors | Solo chino, entrenado desde cero |
| Otros modelos TTS comparables | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas equivalentes en la información disponible |

## Limitaciones y advertencias
- El modelo solo cubre chino (mandarín de Taiwán) e inglés; no soporta otros idiomas ni variantes dialectales del chino.
- El CER en chino de la voz masculina (5,29%) es notablemente superior al de la voz femenina (3,80%); la voz femenina es la opción por defecto en la web.
- La longitud máxima de contexto no está documentada, lo que limita la síntesis de textos muy largos en una sola pasada.
- El tronco subyacente (`mili-tts v0.3.0`) está congelado; mejoras en prosodia o calidad del tronco no se incorporan a los adaptadores sin reentrenamiento.
- Riesgo de errores de pronunciación en palabras poco frecuentes o fuera del vocabulario del frontend (4.340 caracteres).
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo base `mili-tts` debe verificarse por separado en cuanto a sus propias condiciones.
- El rendimiento medido (70,9× RT) corresponde a V8 en Apple M4 Pro; en dispositivos más lentos la velocidad en tiempo real puede degradarse.
- No se han publicado métricas de naturalidad subjetiva (MOS) en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Jakevin/luroufan-tts
- Demo online (Cloudflare Pages): https://luroufan-tts.jakevin.uk/
- Mirror en GitHub Pages: https://jakevin.github.io/luroufan-tts/
- Repositorio GitHub: https://github.com/Jakevin/luroufan-tts
- Paper (PDF): https://huggingface.co/Jakevin/luroufan-tts/resolve/main/paper/luroufan_tts_workshop.pdf
- Modelo base: https://huggingface.co/kevinzhow/mili-tts
- Dataset Common Voice 25 zh-TW (Taiwan accent): https://huggingface.co/datasets/JacobLinCool/common_voice_25_zh-TW_taiwan_accent
