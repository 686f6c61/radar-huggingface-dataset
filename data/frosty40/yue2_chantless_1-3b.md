# Frosty40/YUE2_chantless_1.3B

## Resumen

YUE2_chantless_1.3B es un modelo de generación de música instrumental pura a 48 kHz, desarrollado por el usuario Frosty40 como una compresión del modelo YuE2-3B de m-a-p. El modelo parte de los pesos originales de YuE2-3B (arquitectura autorregresiva más no autorregresiva, AR+NAR) y aplica técnicas de extracción de capacidades y cuantización inspiradas en el framework Chantless de TokenBender para eliminar la capacidad vocal y reducir el tamaño del checkpoint de 6,76 GiB a 1,29 GiB (una reducción del 80,9 % en los pesos AR+NAR).

El objetivo del modelo es ofrecer un generador de música instrumental local, rápido y de calidad de estudio, que evite los artefactos típicos de las cuantizaciones agresivas (ruidos de 2 bits, retumbes de subgraves) manteniendo la anchura completa de 6144 en las 56 capas AR+NAR. Según la model card, el modelo rinde a velocidad superior a 2,4 veces el tiempo real en una Intel Arc Pro B70 con SYCL, generando una pista estéreo de 58 segundos a 48 kHz en unos 24 segundos.

La relevancia actual del modelo reside en su enfoque de compresión extrema sin pérdida musical perceptible, con un paquete desplegable completo de 1,54 GiB que incluye el VAE y los sidecars. Está publicado bajo licencia Apache 2.0 y se distribuye en formato GGUF, lo que facilita su ejecución en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (AR) + no autorregresivo (NAR) sobre YuE2-3B, con VAE de audio |
| Parámetros totales | 2.992.625.728 (según safetensors) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q8_0 (referencia acústica), Q4_K e IQ3_S en el checkpoint final; sin capas de 2 bits ni IQ3_XXS |
| Idiomas soportados | No disponible (modelo de audio instrumental, sin texto multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (yue2-3b-q8_0.gguf), safetensors en el repo original |

## Arquitectura y entrenamiento

El modelo se construye sobre YuE2-3B, que combina un módulo autorregresivo (AR) de 28 capas y anchura 6144 con un módulo no autorregresivo (NAR) también de 28 capas y anchura 6144, más un VAE de audio que opera a 48 kHz estéreo. La compresión aplicada en YUE2_chantless_1.3B mantiene la anchura completa de 6144 sin poda, usando cuantización Q4_K en las 28 capas de atención del AR y Q4_K/IQ3_S en las MLP, e IQ3_S en todas las capas del NAR. El VAE se mantiene en FP16 con sidecars, reduciendo su tamaño a 0,2471 GiB frente a los 0,494 GiB del VAE F32 original.

El entrenamiento parte de los pesos de YuE2-3B y aplica técnicas de extracción de capacidades y conmutación de neuronas en capas tardías (L12–L27, denominado "Body-Modulate-Brush") para eliminar la generación vocal y mejorar la modulación armónica. Se incorporan 4.414 filas de ablación vocal quirúrgica en las capas L20–L27, lo que garantiza un suelo instrumental puro (por ejemplo, -49,9 dB en guitarra, -61,0 dB en cuerdas). No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset original de YuE2-3B en la información proporcionada.

## Capacidades

- Generación de música instrumental pura a 48 kHz estéreo, sin voces.
- Estilos musicales específicos: jazz, lofi, guitarra hollow-body, trompeta, piano, cuerdas, trance, bajo y vibráfono.
- Modulación armónica real y progresión musical (supera la trampa de repetición de 2 compases).
- Percusión con escobillas ("brushed percussion") integrada naturalmente en el ritmo.
- Generación de pistas de hasta 58 segundos (según los ejemplos de la model card).
- Inferencia rápida: aproximadamente 2,4 veces el tiempo real en Intel Arc Pro B70 SYCL.
- No se menciona soporte de tool calling, function calling, agentes ni multi-step reasoning.
- No se menciona soporte multilingüe de texto; el modelo es de texto-a-audio instrumental.

## Casos de uso

- Producción musical local: generar pistas instrumentales de jazz o lofi de 58 segundos en menos de 25 segundos en una GPU Intel Arc, ideal para maquetas rápidas y prototipado creativo.
- Bandas sonoras para vídeo y podcasts: crear fondos musicales instrumentales sin voces que no interfieran con la narración, gracias al suelo vocal de -49,9 dB.
- Generación de loops y samples: producir fragmentos de guitarra hollow-body, piano o trompeta para bibliotecas de samples, con modulación armónica natural que evita la repetición mecánica.
- Música de ambiente para entornos comerciales: generar pistas de jazz o lofi para tiendas, cafeterías o espacios de trabajo, con licencia Apache 2.0 que permite uso comercial.
- Investigación en compresión de modelos de audio: servir como caso de estudio de cuantización extrema (Q4_K/IQ3_S) sin pérdida perceptible, con métricas verificables (MR-STFT, CLAP, Hi-BandCorr).
- Despliegue en hardware de consumo: ejecutar el modelo en GPUs de gama media o en CPU con llama.cpp/audiocpp_cli, al caber en 1,54 GiB de paquete completo.
- Prototipado de bandas sonoras para videojuegos: generar música instrumental dinámica en tiempo de ejecución con latencia baja (2,4× tiempo real) en hardware modesto.

## Benchmarks y rendimiento

| Métrica | YuE2-3B original 16-bit (6,76G / 7,26G) | Q8_0 referencia acústica (3,97G) | YUE2_chantless_1.3B (1,29G / 1,54G) |
|---|---:|---:|---:|
| Tamaño vs. original 16-bit (AR+NAR / All-In) | 1,00× / 1,00× | 1,70× / 1,72× | 5,25× (-80,9 %) / 4,72× (-78,8 %) |
| G1 Paired-6 MR-STFT ↓ | — | 0,00 dB (ref) | 3,49 dB |
| G1 Hi-BandCorr / CLAP A2A ↑ | — | 1,000 / 1,000 | 0,997 / 0,9980 |
| G2 Free-12 AudioBox PQ / CE / CU ↑ | — | — | No disponible en el extracto |
| Gate 11 Rule-of-Three modulación | — | 2/12 (Q8_0) | 8/12 Free-12, 7/9 Jazz-9 |
| CLAP Brush-vs-Tap | — | — | 0,306 / 0,318 |
| Velocidad | — | — | ~2,4× tiempo real (Intel Arc Pro B70 SYCL) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5–2 GiB para el paquete completo (1,54 GiB) en FP16/GGUF; el checkpoint AR+NAR Q8_0 ocupa 1,29 GiB.
- GPU recomendadas: Intel Arc Pro B70 (probado con SYCL), NVIDIA A100/H100 para mayor throughput, RTX 4090 para uso de consumo.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2–4 GiB de VRAM (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: audiocpp_cli (nativo, usado en la model card), llama.cpp para GGUF, y potencialmente Ollama si se adapta el pipeline de audio.
- Latencia y throughput: ~24 segundos para una pista de 58 segundos a 48 kHz estéreo en Intel Arc Pro B70 SYCL (~2,4× tiempo real). No se dispone de datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YUE2_chantless_1.3B | 2.992.625.728 (comprimido a 1,29 GiB) | No disponible | 1,29 GiB AR+NAR / 1,54 GiB all-in | Apache 2.0 | Hugging Face (GGUF) |
| m-a-p/YuE2-3B (original) | 3B (6,76 GiB AR+NAR) | No disponible | 6,76 GiB / 7,26 GiB all-in | No disponible en la información | Hugging Face |
| TokenBender/Chantless | No disponible | No disponible | No disponible | No disponible | Hugging Face / GitHub |

No se dispone de datos de benchmarks comparativos con otros modelos de generación musical en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para música instrumental; no genera voces (capacidad eliminada deliberadamente).
- La longitud de las pistas generadas está limitada a unos 58 segundos según los ejemplos; no se especifica si puede generar pistas más largas.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación musical o limitaciones de idioma (el modelo no procesa texto multilingüe).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los pesos originales de YuE2-3B y las condiciones de su licencia upstream.
- El modelo se distribuye principalmente como GGUF cuantizado (Q4_K/IQ3_S); la calidad puede degradarse en cuantizaciones más agresivas no probadas.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de audio; las métricas disponibles son específicas de audio (MR-STFT, CLAP, Hi-BandCorr).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un lanzamiento muy reciente y sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Frosty40/YUE2_chantless_1.3B
- GitHub del proyecto: https://github.com/newjordan/YUE2_chantless_1.3B
- Modelo original YuE2-3B: https://huggingface.co/m-a-p/YuE2-3B
- VAE original YuE2-Vae: https://huggingface.co/m-a-p/YuE2-Vae
- Framework Chantless (GitHub): https://github.com/DeusExperiments/chantless
- Chantless en Hugging Face: https://huggingface.co/TokenBender/Chantless
- Post de investigación de Chantless: https://deusexperiments.com/research/how-do-models-lose-weight-without-crying/
- Muestra de audio (guitarra): https://huggingface.co/Frosty40/YUE2_chantless_1.3B/resolve/main/samples/guitar_v68.mp3
- Muestra de audio (trompeta): https://huggingface.co/Frosty40/YUE2_chantless_1.3B/resolve/main/samples/miles_v68.mp3
