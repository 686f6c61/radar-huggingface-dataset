# HectorRguez/ZONOS3-Small-TTS-Pruned-42B-NVFP4

## Resumen

ZONOS3-Small-TTS-Pruned-42B-NVFP4 es un derivado del modelo Zyphra/ZONOS3-Small, un transformer MoE de 61.000 millones de parámetros totales (3.900 millones activos) orientado originalmente a tareas omni (chat, ASR, TTS y captioning), podado físicamente por HectorRguez para conservar únicamente la capacidad de síntesis de voz con clonación. El resultado es un checkpoint de 42.500 millones de parámetros totales y 3.900 millones activos cuya misión es exclusivamente text-to-speech, con 8.272 de los 12.032 expertos enrutados retenidos.

La poda se ha realizado mediante interpretabilidad mecanística, identificando los subconjuntos de expertos que participan en la fase de prefill de texto y en la fase de decodificación acústica, y eliminando los dedicados a chat, ASR y captioning. Se preserva la cuantización NVFP4 de entrenamiento (QAT) bit a bit en todos los expertos retenidos, y los pesos densos `lm_dense` se mantienen en BF16 salvo la eliminación de la cabeza de lenguaje de texto `head.text`.

El tamaño total de pesos LM se reduce de 34,68 GiB a 24,80 GiB, y los pesos completos con el decodificador ZAC-1 `keep2` ocupan unos 25,25 GiB, lo que permite despliegue en GPUs de 32 GB de VRAM con batching. La relevancia inmediata radica en que este tipo de poda demuestra que es posible convertir un modelo omni grande en un TTS especializado mucho más ligero sin pérdida medible de calidad en los conjuntos de evaluación del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capas GDN y atención; derivado de Zyphra/ZONOS3-Small |
| Parámetros totales | 42.500 millones (42.5B) |
| Parámetros activos | 3.900 millones (3.9B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 en expertos (`lm_experts_nvfp4`), BF16 en capas densas (`lm_dense`), decodificador ZAC-1 en fp16 |
| Idiomas soportados | en, es, fr, de, it, pt, ja, zh, ko, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (archivos: `lm_experts_nvfp4.safetensors`, `lm_dense.safetensors`, decodificador ZAC-1) |

## Arquitectura y entrenamiento

El modelo base ZONOS3-Small es un transformer Mixture-of-Experts con 47 capas MoE, cada una con 256 expertos enrutados (12.032 expertos totales), que combina capas GDN (Gated Delta Network) y capas de atención. Fue entrenado por Zyphra con cuantización NVFP4 (quantization-aware training), de modo que los expertos se almacenan ya en formato NVFP4 (códigos e2m1 empaquetados con escalas de bloque FP8 E4M3 y escalas globales FP32).

La poda realizada por HectorRguez se apoyó en el sondeo de los 12.032 expertos a través de 8 regímenes (prefill de prefijo TTS, prefill de texto TTS en inglés, español y multilingüe, decode TTS en 8 idiomas, chat de texto y comprensión ASR). Se detectó que la similitud coseno entre el enrutamiento de prefill de texto y el de decode acústico es de 0,001–0,06 en 41 de las 47 capas, lo que justifica separar el subconsorcio de lectura de texto del de síntesis acústica. Se eliminaron 2.739 expertos estrictamente no-TTS (1.257 de la espina de generación de texto chat+ASR, 823 de chat puro, 348 de ASR puro y 311 inactivos en los 8 regímenes).

La asignación de expertos retenidos por capa es variable (`K_l` entre 119 y 247, media de 176,0), y se preserva la selección top-8 del enrutador sin distorsión mediante `router_bias[pruned] = 1e9`. Las cabezas GDN y de atención se mantienen íntegras (su ablación degradaba la similitud de hablante de 97,98 a 95,90 y el WER de 3,25% a 4,76%).

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en 10 idiomas.
- Clonación de voz (voice cloning) con referencia de actor.
- Soporte de etiquetas expresivas: `[laughs]`, `[sighs]`, `[whispering]`, `[chuckles]`.
- Manejo de números y texto conversacional en inglés y español.
- Capacidad multilingüe en en, es, fr, de, it, pt, ja, zh, ko, ru.
- Decodificación acústica mediante el decodificador ZAC-1 (`keep2`).
- No soporta chat de texto, ASR, captioning de audio ni continuación de texto puro (capacidades deshabilitadas en esta poda).
- Soporte de batched inference en GPUs de 32 GB de VRAM.

## Casos de uso

- Narración de audiolibros multilingüe: el modelo puede generar capítulos completos de audio con voces clonadas en cualquiera de los 10 idiomas soportados, manteniendo coherencia de timbre a lo largo de pasajes largos (evaluado con 361 pasajes de Moby-Dick y fragmentos de Don Quijote).
- Asistentes de voz para atención al cliente: integración en sistemas IVR donde el modelo sintetiza respuestas dinámicas con etiquetas expresivas (`[whispering]`, `[laughs]`) para ajustar el tono según la interacción.
- Accesibilidad y lectura por voz: generación de contenido hablado a partir de texto para personas con discapacidad visual, con clonación de voz para conservar la identidad del locutor original.
- Doblaje y localización de contenidos: clonación de la voz de un actor en un idioma y síntesis del mismo guion en los 9 idiomas restantes sin cambiar el timbre del personaje.
- Generación de contenido con voz personalizada: creación de podcasts, anuncios y demos de producto con voces sintéticas reproducibles a partir de unas pocas muestras de referencia.
- Investigación en TTS y poda de MoE: este checkpoint sirve como caso de estudio reproducible de poda guiada por interpretabilidad mecanística sobre modelos omni, con utilidades de remapeo (`kept_experts`, `expert_remap`) para analizar el enrutamiento.
- Batching en producción en GPU de 32 GB: el tamaño de ~25,25 GiB permite servir múltiples peticiones simultáneas en una única GPU como A100 40 GB, RTX 6000 Ada o similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. La model card reporta métricas de calidad del autor sobre el checkpoint podado (evaluación con Whi... truncada en la información disponible):

- Similitud de hablante base: 97,98; tras ablación del 10% de cabezas GDN: 95,90.
- WER base: 3,25%; tras ablación del 10% de cabezas GDN: 4,76%.
- UTMOS de referencia para el fallo de poda ingenua por decode: 4,40 con WER 18%–86%.
- Reducción de tamaño: `lm_experts_nvfp4.safetensors` de 30,98 GiB a 21,30 GiB (−31,25% / −9,68 GiB); pesos LM totales de 34,68 GiB a 24,80 GiB; con ZAC-1: ~25,25 GiB.
- Expertos retenidos: 8.272 de 12.032; media 176,0 expertos/capa; rango 119–247.
- Similitud coseno prefill vs decode: 0,001–0,06 en 41 de 47 capas.
- Normas de contribución de expertos: variación de hasta 25,8× sobre la mediana, correlación r = 0,195 con frecuencia.

No se proporcionan datos de benchmarcks estándar como MMLU, HumanEval o GSM8K (no aplicables a un modelo TTS).

## Requisitos de hardware

- VRAM estimada para inferencia: ~25,25 GiB para pesos (expertos NVFP4 + densos BF16 + decodificador ZAC-1 fp16), más overhead de activaciones y estado GDN.
- Permite despliegue con batching en GPUs de 32 GB de VRAM (según el autor).
- GPUs recomendadas: NVIDIA A100 40 GB, H100, RTX 6000 Ada (48 GB), L40S.
- No cabe en GPUs consumer con menos de 32 GB; en RTX 4090 (24 GB) requeriría descargar componentes o usar cuantización adicional no incluida en este checkpoint.
- Compatibilidad de despliegue: `zonos3-small-batch` (repositorio del autor, mencionado en la model card). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ZONOS3-Small-TTS-Pruned-42B-NVFP4 (este) | 42,5B total / 3,9B activos | No disponible | Apache-2.0 | Hugging Face | Solo TTS + clonación, 10 idiomas |
| Zyphra/ZONOS3-Small (base) | 61B total / 3,9B activos | No disponible | Apache-2.0 | Hugging Face | Modelo omni: chat, ASR, TTS, caption |
| LilDozi/ZONOS3-Small-ASR-56-NVFP4 | No disponible | No disponible | No disponible | Hugging Face | Poda previa solo para ASR en inglés (56 expertos/capa) |

No se dispone de más alternativas técnicas comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está limitado a TTS con clonación: chat, ASR, captioning y continuación de texto han sido deshabilitados; no debe usarse para esas tareas.
- Riesgo de alucinación prosódica o errores de pronunciación en texto fuera de dominio (números, símbolos, lenguas mixtas) no evaluado exhaustivamente.
- Calidad dependiente de la voz de referencia: la clonación puede verse afectada por la calidad y el idioma de las muestras de audio.
- No se dispone de evaluación independiente de la poda: las métricas provienen del propio autor, sobre conjuntos de evaluación propios.
- Idiomas: se declaran 10, pero el calibrador de poda se centró en inglés y español; el rendimiento en el resto de idiomas (fr, de, it, pt, ja, zh, ko, ru) es menos validado.
- Licencia Apache-2.0 heredada del modelo base, pero al ser un derivado de terceros verificar los términos del repo base Zyphra/ZONOS3-Small antes de uso comercial.
- La cuantización NVFP4 requiere GPUs NVIDIA con soporte FP4 (Ada o posterior) para aprovechar el formato; en hardware anterior se requiere de-cuantización o recolocación.
- Sesgos de habla y voz: el modelo puede reproducir sesgos de género, acento o idioma aprendidos de los datos de entrenamiento.
- No es posible usarlo para transcripción de audio ni para tareas de razonamiento textual: la eliminación de `head.text` y de los expertos de chat hace que esas salidas sean inoperativas.

## Enlaces

- Repo Hugging Face: https://huggingface.co/HectorRguez/ZONOS3-Small-TTS-Pruned-42B-NVFP4
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Small
- Repositorio de inferencia del autor: https://github.com/HectorRguez/zonos3-small-batch
- Poda ASR previa: https://huggingface.co/LilDozi/ZONOS3-Small-ASR-56-NVFP4
