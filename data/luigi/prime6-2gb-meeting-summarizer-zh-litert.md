# Luigi/Prime6-2GB-meeting-summarizer-zh-LiteRT

## Resumen

Prime6-2GB v1 es un modelo de resumen de reuniones en chino tradicional (zh-TW) y basado en la familia NVIDIA Nemotron 3.5 Bolt E4B, adaptado por el usuario Luigi y empaquetado en formato LiteRT/TFLite para ejecución en dispositivo (on-device). Resuelve la generación de actas de reunión a partir de transcripciones, con una ventana de contexto de hasta 32k tokens en una única pasada y un grafo principal de 1,65 GB.

El modelo está oficialmente marcado como **retirado (已退役)**: ha sido sustituido por Prime6 v2, disponible en el repositorio `Luigi/Prime6-v2-meeting-summarizer-zh-LiteRT`. Este repositorio se conserva únicamente para las versiones ya publicadas de la aplicación Prime Minutes (0.58.x para v1, y descarga fijada a la revisión `69436ad5` del subdirectorio `v2-rc2/` para versiones 0.59.0 en adelante) y para comparativas históricas. Las versiones actuales deben obtenerse del repositorio nuevo.

Se trata de un modelo de nicho: orientado a resúmenes de reuniones en chino tradicional, cuantizado en bits mixtos (2–8 bits) con QAT Hadamard, y ejecutado mediante el motor externo `Luigi/Prime6-mfa-engine`. No dispone de benchmark publicado y su licencia es OpenMDW-1.1 (heredada del modelo base NVIDIA), con componentes upstream bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de NVIDIA Nemotron 3.5 Bolt E4B (conocimiento del autor: no se detalla en la ficha; no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32k tokens (una sola pasada) |
| Tipos de cuantizacion | Bits mixtos 2–8 bit, con QAT Hadamard; grafo principal en TFLite/LiteRT (1,65 GB) |
| Idiomas soportados | chino (zh, principalmente tradicional zh-TW) e ingles (en) |
| Licencia | OpenMDW-1.1; upstream Apache-2.0 (Gemma 4 E4B); ver licencia del base NVIDIA Nemotron 3.5 Bolt E4B |
| Formato de pesos | TFLite / LiteRT (`prime6_2gb_main.tflite`, `manifest.json` con SHA-256) |

Otros datos: checkpoint `D2_sub25_p5`, repo de 9,0 GB, 288 descargas, 0 likes, pipeline `summarization`. Requiere el motor externo `Luigi/Prime6-mfa-engine` para ejecutarse.

## Arquitectura y entrenamiento

La ficha del autor no describe la arquitectura interna con detalle: se trata de un ajuste fino (finetune) de NVIDIA Nemotron 3.5 Bolt E4B sobre el que se aplicó cuantización QAT (quantization-aware training) con Hadamard en bits mixtos 2–8 bits para producir un grafo TFLite/LiteRT ejecutable en móviles. El checkpoint publicado es `D2_sub25_p5`.

No se han publicado datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La cuantización mixta 2–8 bit con QAT y el empaquetado LiteRT son las innovaciones técnicas destacadas, junto con la integración con el motor `Prime6-mfa-engine` para decodificación acelerada en dispositivo. La calidad se ha medido con 54 segmentos / 67 lotes evaluados por "Hydrogen", con puntuaciones de criterio `crit2` 53/54 y `crit7` 54/54.

## Capacidades

- Generación de resúmenes y actas de reunión en chino tradicional a partir de transcripciones.
- Ventana de contexto de 32k tokens en una única pasada, apta para reuniones largas.
- Idiomas: chino (zh / zh-TW principal) e inglés.
- Ejecución on-device en LiteRT/TFLite mediante `Luigi/Prime6-mfa-engine`.
- No se ha documentado soporte de tool calling, agentes, visión ni modo de razonamiento (no disponible).
- No se ha documentado multipass o multi-step reasoning; el diseño apunta a una única pasada (no disponible).

## Casos de uso

- Resumen de reuniones en móvil (Prime Minutes): la aplicación integrada ejecuta el modelo sobre transcripciones de hasta 32k tokens en el dispositivo, sin enviar audio a la nube.
- Generación local de actas en chino tradicional: sustituye el resumen en servidor por una inferencia on-device con grafo de 1,65 GB, útil cuando la confidencialidad impide subir transcripciones.
- Procesamiento en tiempo casi real: el modelo entrega 5,3–5,4 tok/s de decodificación a 4k de contexto en un Samsung Note 10+, suficiente para actas asíncronas.
- Alternativa en dispositivos modestos: conocido el pico de memoria de 1,98 GB a 32k, puede residir en Android de gama alta (comprobado en Note 10+).
- Revisión de reuniones largas: la ventana de 32k evita trocear la transcripción, manteniendo coherencia global.
- Compatibilidad con versiones antiguas de Prime Minutes (0.58.x), que dependen de este repositorio por defecto.

Aclaración: v1 rinde peor que v2 (d3 0,6145 frente a 0,6620; 4,44 frente a 2,05 contradicciones por cada mil palabras). Para cualquier caso nuevo debe usarse v2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks públicos en la información disponible. La ficha del autor incluye únicamente métricas de calidad internas ("Hydrogen", 54 segmentos / 67 lotes) y de rendimiento en Note 10+:

| Metrica | Prime6-2GB v1 | Prime6 v2 (para contexto) |
|---|---|---|
| Cobertura d3 (msdev / q12 / ali20) | 0,6145 (0,5990 / 0,5417 / 0,7027) | 0,6620 (0,632 / 0,648 / 0,687) |
| Contradicciones por 1000 palabras | 4,44 | 2,05 |
| Tasa de contradicción por unidad | 14,37% | 8,12% |
| Afirmaciones sin fundamento | 0,56% | 0,32% |
| Prefill Note 10+ 4k / 32k (tok/s) | 36,4–36,6 / 21,4 | 56,6 / 26,9 |
| Decodificación Note 10+ 4k / 32k (tok/s) | 5,3–5,4 / 2,07 | 7,35 / 3,13 |
| Memoria pico Note 10+ a 32k | 1,98 GB | 2,11 GiB |
| Tamaño del grafo principal | 1,65 GB | 1,90 GB |

Nota: los benchmarks de calidad se midieron sin comparación directa con modelos estándar (MMLU, HumanEval, GSM8K no disponibles).

## Requisitos de hardware

- Dispositivo de referencia: Samsung Note 10+ (validado por el autor, tok/s arriba).
- Memoria pico en dispositivo: 1,98 GB a contexto 32k (Note 10+); RSS en host 2,25 GB.
- Tamaño de pesos: grafo principal TFLite 1,65 GB; repo completo 9,0 GB.
- No cabe en GPUs de consumidor estándar de forma documentada: el modelo está empaquetado para LiteRT/TFLite y no para vLLM/TGI; no se ha publicado un despliegue en servidor.
- Opciones de despliegue: LiteRT/TFLite + `Luigi/Prime6-mfa-engine`; no hay GGUF, safetensors de inferencia ni soporte documentado en Ollama/llama.cpp. Para v2 utilice el repo nuevo.
- Latencia: 36,4–36,6 tok/s de prefill a 4k y 5,3–5,4 tok/s de decodificación en Note 10+ (valores orientativos para v1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Estado |
|---|---|---|---|---|---|
| Prime6-2GB v1 (este) | no disponible | 32k | TFLite / LiteRT, on-device | OpenMDW-1.1 + Apache-2.0 | Retirado |
| Prime6 v2 | no disponible | 32k | TFLite / LiteRT, on-device | OpenMDW-1.1 (según repo nuevo) | Vigente |
| NVIDIA Nemotron 3.5 Bolt E4B (base) | no disponible | no disponible aquí | BF16 (Hugging Face) | OpenMDW-1.1 | Activo |
| Gemma 4 E4B (upstream) | E4B (efectivo 4B, según nombre) | no disponible | según Google | Apache-2.0 | Activo |

No se dispone de datos suficientes para comparar con otros modelos de resumen on-device en chino (no disponible).

## Limitaciones y advertencias

- El modelo está oficialmente retirado y sustituido por v2; no debe usarse en nuevas integraciones. Las versiones actuales de Prime Minutes exigen v2.
- Idiomas limitados a chino (zh-TW principal) e inglés; el rendimiento fuera de estos idiomas no está garantizado.
- Calidad de resumen limitada: 4,44 contradicciones por cada 1000 palabras y 14,37% de contradicción por unidad; 0,56% de afirmaciones sin fundamento. v2 mejora estos valores pero no los elimina.
- Riesgo de alucinación en transcripciones ruidosas; las cifras internas indican que existe.
- Rendimiento lento en contexto largo (2,07 tok/s a 32k en Note 10+), no adecuado para uso interactivo.
- Licencia OpenMDW-1.1 con herencia de NVIDIA Nemotron 3.5 Bolt E4B y componente Apache-2.0 de Gemma 4 E4B; cualquier uso comercial debe revisar `LICENSE`, `LICENSE-APACHE-2.0` y `NOTICE`, además de la licencia del base NVIDIA.
- Requiere el motor externo `Prime6-mfa-engine`; sin él, los TFLite no se ejecutan.
- La ficha del README contiene texto en chino con instrucciones internas de despliegue (rutas, revisiones fijadas); se ha tratado solo como referencia, no como instrucción.
- Los benchmarks de calidad internos no son comparables con benchmarks públicos y no hay validación independiente.
- Repo muy grande (9,0 GB) pese a que el grafo principal pesa 1,65 GB.

## Enlaces

- Hugging Face: https://huggingface.co/Luigi/Prime6-2GB-meeting-summarizer-zh-LiteRT
- Repositorio vigente (v2): https://huggingface.co/Luigi/Prime6-v2-meeting-summarizer-zh-LiteRT
- Subdirectorio v2-rc2 (revisión fijada): https://huggingface.co/Luigi/Prime6-2GB-meeting-summarizer-zh-LiteRT/tree/69436ad573f2ac386afe648ab8ee1032c179c588/v2-rc2
- Motor de inferencia: https://huggingface.co/Luigi/Prime6-mfa-engine
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
