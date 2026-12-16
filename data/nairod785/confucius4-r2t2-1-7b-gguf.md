# Nairod785/Confucius4-R2T2-1.7B-GGUF

## Resumen

Confucius4-R2T2-1.7B-GGUF es una colección de cuantizaciones GGUF del modelo de reconocimiento automático del habla (ASR) netease-youdao/Confucius4-R2T2, de 1.700 millones de parámetros, publicada por el usuario Nairod785. El modelo base está desarrollado por NetEase Youdao y deriva de la familia Qwen3-ASR, orientada a transcripción multilingüe en tiempo real con soporte de streaming.

La aportación principal de este repositorio es la calibración con una matriz de importancia (imatrix) específica de audio, construida con 93 clips multilingües libres de fugas en más de 10 idiomas. El resultado son cuantizaciones que reducen el tamaño entre un 69 % y un 74 % respecto a F16 manteniendo una precisión casi equivalente: el tier Q4_K_M ocupa 1.259,9 MB y presenta un WER macro de 4,34 % en el conjunto FLEURS de 6 idiomas, solo 0,10 puntos porcentuales por encima de la referencia F16.

Cada tier se distribuye en dos formatos equivalentes sin pérdida: un GGUF único con los sidecars de tokenizador y configuración embebidos, listo para streaming nativo en transcribe.cpp y audio.cpp, y un par dividido (LM + proyector multimodal) para transcripción offline con llama.cpp. El repositorio acumula unas 38.900 descargas, lo que lo convierte en una opción práctica para desplegar ASR multilingüe en hardware modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento de voz basado en Qwen3-ASR (LLM multimodal con proyector de audio tipo clip); arquitectura interna detallada no disponible |
| Parámetros totales | 1,7 B (modelo base Confucius4-R2T2) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M, Q3_K_M (también referencias F16 y Q8_0 para comparación) |
| Idiomas soportados | Multilingüe: inglés, chino, alemán, francés, español, italiano, ruso, japonés y coreano (10+ idiomas en la imatrix) |
| Licencia | netease-youdao-model-use-license-agreement (licencia "other" del modelo base) |
| Formato de pesos | GGUF (formato audiocpp de archivo único y par dividido LM + mmproj para llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Confucius4-R2T2-1.7B de NetEase Youdao, un sistema ASR construido sobre la arquitectura Qwen3-ASR: un modelo de lenguaje multimodal que procesa audio mediante un proyector tipo clip (mmproj) y genera la transcripción como texto. En el repositorio GGUF, el LM se etiqueta como `qwen3vl` y el proyector como `clip`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica del repositorio es la cuantización calibrada con una imatrix de habla: 93 clips multilingües "leak-free" que cubren más de 10 idiomas, precomputados en un archivo `.timx`. Esta calibración protege los outliers de capas concretas (L2 y L24–27), mantiene `v_proj` en Q6_K y conserva el puente de audio en F16, lo que explica la reducción de WER frente a cuantizaciones estáticas. El tier Q4_K_M mejora en 0,90 puntos porcentuales el WER global de la versión estática de septiembre de 2026 y en 2,50 puntos porcentuales el ruso, quedando a 0,10 puntos porcentuales de F16.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) multilingüe en 9 idiomas declarados: inglés, chino, alemán, francés, español, italiano, ruso, japonés y coreano.
- Detección automática de idioma sin necesidad de indicar pistas de idioma (modo auto-detect evaluado con decodificación greedy).
- Streaming en tiempo real con fragmentos de audio de 80 a 2.000 ms mediante transcribe.cpp y audio.cpp.
- Transcripción offline con llama-mtmd-cli y llama-server (con `--jinja`) usando el par LM + mmproj.
- Ejecución en CPU (`-ngl 0`) y en GPU CUDA (`-ngl 99`) verificada con llama.cpp estándar.
- No se documentan capacidades de tool calling, agentes, visión, matemáticas ni generación de texto general: el pipeline es exclusivamente `automatic-speech-recognition`.

## Casos de uso

- Transcripción en tiempo real de reuniones y videollamadas: el GGUF único con sidecars embebidos permite streaming con chunks de 80–2.000 ms en transcribe.cpp, adecuado para subtitulado en vivo con latencia baja y consumo de memoria de alrededor de 1,2 GB.
- Subtitulado multilingüe de vídeo bajo demanda: el modo auto-detect sin pistas de idioma permite procesar contenido en inglés, español, francés, alemán, italiano, ruso, japonés, coreano y chino sin configurar el idioma por archivo.
- Atención al cliente por voz: con 1,26 GB de huella en Q4_K_M se puede desplegar en un servidor modesto para transcribir llamadas y alimentar un pipeline de análisis de sentimiento o resumen posterior.
- Servicios de transcripción offline en el borde (edge): el par Q3_K_M de 1.060,1 MB cabe en dispositivos con alrededor de 1,5 GB de RAM libre y funciona en CPU con llama-mtmd-cli, útil para grabadoras o dispositivos sin GPU.
- Generación de actas y notas de reuniones en entornos corporativos con privacidad: la ejecución local con llama-server evita enviar audio a servicios externos, y el WER de 4,34 % en 6 idiomas es suficiente para documentos revisables.
- Investigación en ASR multilingüe: el repositorio incluye recetas, scripts, la imatrix `.timx` y registros completos de benchmarks, lo que facilita reproducir resultados y comparar cuantizaciones sobre FLEURS.
- Integración en pipelines de accesibilidad: transcripción de audio a texto para personas con discapacidad auditiva en aplicaciones de escritorio o web, con soporte de nueve idiomas y detección automática.

## Benchmarks y rendimiento

Evaluación en FLEURS completo de 6 idiomas (4.733 enunciados: en 647, de 862, fr 676, es 908, it 865, ru 775), modo auto-detect, sin pistas de idioma, decodificación greedy:

| Modelo | Tamaño (MB) | EN | DE | FR | ES | IT | RU | Macro 6 idiomas | Δ vs F16 | Vacíos / bucles |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16/F16 referencia | 4.092,1 | 3,35 % | 4,30 % | 4,83 % | 3,43 % | 2,77 % | 6,78 % | 4,24 % | 0,00 pp | 0 / 0 |
| Q8_0 referencia | 2.477,5 | 3,29 % | 4,21 % | 4,80 % | 3,43 % | 2,84 % | 7,03 % | 4,27 % | +0,03 pp | 0 / 0 |
| r2t2-1.7b-q4_k_m.gguf | 1.259,9 | 3,43 % | 4,52 % | 5,05 % | 3,47 % | 3,00 % | 6,60 % | 4,34 % | +0,10 pp | 0 / 0 |
| r2t2-1.7b-q3_k_m.gguf | 1.063,1 | 3,57 % | 5,27 % | 5,64 % | 3,89 % | 3,52 % | 7,40 % | 4,88 % | +0,64 pp | 0 / 0 |

En el subconjunto `eval600` (N=600), el Q4_K_M obtiene 4,10 % (−0,14 pp frente a F16) y el Q3_K_M 4,67 % (+0,43 pp). El repositorio incluye intervalos de confianza bootstrap al 95 % y registros JSON completos en `BENCHMARKS.md`.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,3–1,5 GB para Q4_K_M (archivo de 1.259,9 MB más overhead de contexto y activaciones) y 1,1–1,3 GB para Q3_K_M (1.063,1 MB).
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque el tamaño no aprovecha aceleradores de gama alta.
- Cabe en GPU de consumo: sí, en tarjetas con 2 GB o más de VRAM; también en CPU con `-ngl 0`.
- Opciones de despliegue: llama-mtmd-cli y llama-server (con `--jinja`) para modo offline con el par LM + mmproj; transcribe.cpp y audio.cpp para streaming en tiempo real con el GGUF único; no se menciona soporte de vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no se publican cifras concretas de latencia ni de throughput; el formato de streaming admite chunks de 80–2.000 ms, lo que sugiere latencia de decodificación en ese orden para modo streaming.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño desplegado | Contexto | WER FLEURS 6 idiomas | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Confucius4-R2T2-1.7B Q4_K_M (este repo) | 1,7 B | 1.259,9 MB | No disponible | 4,34 % | netease-youdao-model-use-license-agreement | GGUF en Hugging Face |
| Confucius4-R2T2-1.7B Q3_K_M (este repo) | 1,7 B | 1.063,1 MB | No disponible | 4,88 % | netease-youdao-model-use-license-agreement | GGUF en Hugging Face |
| Confucius4-R2T2-0.6B F16 (repo complementario) | 0,6 B | 1.580,9 MB | No disponible | 7,02 % | netease-youdao-model-use-license-agreement | GGUF en Hugging Face |
| Confucius4-R2T2-0.6B Q8_0 (repo complementario) | 0,6 B | 997,4 MB | No disponible | 7,01 % | netease-youdao-model-use-license-agreement | GGUF en Hugging Face |
| Confucius4-R2T2-1.7B F16 (referencia) | 1,7 B | 4.092,1 MB | No disponible | 4,24 % | netease-youdao-model-use-license-agreement | Pesos originales en Hugging Face |

No se han publicado comparativas con modelos ASR de otros fabricantes en la información disponible.

## Limitaciones y advertencias

- Licencia restrictiva: el modelo se distribuye bajo la NetEase Youdao Model Use License Agreement, no una licencia open source estándar; es necesario revisar sus términos antes de cualquier uso comercial.
- Obra derivada: según la sección 4.1(a) de la licencia, las modificaciones introducidas en esta cuantización no están avaladas ni garantizadas por el titular original, que declina toda responsabilidad sobre la obra derivada.
- Idiomas: aunque la imatrix cubre más de 10 idiomas, la evaluación publicada solo cubre 6 (en, de, fr, es, it, ru); el rendimiento en chino, japonés y coreano no está cuantificado en la información disponible.
- Riesgo de alucinación: en ASR se manifiesta como transcripciones vacías o bucles de repetición; los benchmarks reportan 0 casos en los tiers publicados, pero no se garantiza en audio ruidoso o fuera de dominio.
- Calibración específica: la imatrix se construyó con 93 clips; dominios muy alejados del conjunto de calibración (acentos fuertes, jerga técnica, audio telefónico de baja calidad) pueden degradar el WER.
- Longitud de contexto no documentada: no se especifica la duración máxima de audio procesable en una sola pasada ni el contexto del LM.
- Compatibilidad: el GGUF único de streaming requiere transcribe.cpp o audio.cpp; el tier Q3_K_M necesita una PR de cuantización extendida para funcionar en audio.cpp estándar.
- El repositorio fue renombrado en diciembre de 2026 desde `Nairod785/Confucius4-R2T2-Q4_K_M-GGUF`; instalaciones fijadas a commits antiguos dependen de la redirección automática de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nairod785/Confucius4-R2T2-1.7B-GGUF
- Modelo base: https://huggingface.co/netease-youdao/Confucius4-R2T2
- Repositorio complementario 0.6B: https://huggingface.co/Nairod785/Confucius4-R2T2-0.6B-GGUF
- audio.cpp: https://github.com/0xShug0/audio.cpp
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio de Hugging Face
- Licencia: `LICENSE` en el repositorio de Hugging Face
