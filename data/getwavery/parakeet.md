# getwavery/parakeet

## Resumen

Parakeet es un modelo de reconocimiento automático del habla (ASR) publicado por el usuario `getwavery` en Hugging Face en formato GGUF para `transcribe.cpp` y en formato Core ML. Se trata de una conversión y cuantización de dos modelos base: NVIDIA Parakeet TDT 0.6B v3 y Moondream Parakeet Ultra (este último, un post-entrenamiento del primero). El paquete incluye tres ficheros: `parakeet-tdt-0.6b-v3-Q4_K_M.gguf`, `parakeet-ultra-Q4_K_M.gguf` y un tarball Core ML de Parakeet Ultra.

El modelo resuelve transcripción de voz a texto en 25 idiomas europeos (búlgaro, croata, checo, danés, neerlandés, inglés, estonio, finés, francés, alemán, griego, húngaro, italiano, letón, lituano, maltés, polaco, portugués, rumano, ruso, eslovaco, esloveno, español, sueco y ucraniano) con un tamaño de 627 millones de parámetros, lo que permite ejecución local en hardware de consumo. Su relevancia radica en ofrecer una alternativa ligera, cuantizada a 4 bits y compatible con runtimes locales (`transcribe.cpp`) y con el ecosistema Apple vía Core ML.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR Parakeet TDT; detalles de bloques no publicados en la información) |
| Parámetros totales | 627.052.166 |
| Parámetros activos | no aplicable |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF); Core ML (tarball) |
| Idiomas soportados | bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF, Core ML |

## Arquitectura y entrenamiento

Los modelos base son Parakeet TDT 0.6B v3 (NVIDIA Corporation) y Parakeet Ultra (Moondream, post-entrenado a partir de Parakeet TDT 0.6B v3). La información disponible no detalla la composición interna de la arquitectura, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. El nombre del modelo base (`parakeet-tdt-0.6b-v3`) indica el uso de la variante TDT (Token-and-Duration Transducer) de la familia Parakeet.

La aportación técnica de esta ficha es la conversión y cuantización: `handy-computer` convirtió los pesos originales a GGUF y los cuantizó a 4 bits (`Q4_K_M`), mientras que `FluidInference` generó los ficheros Core ML. El autor advierte explícitamente de que los pesos convertidos pueden transcribir de forma distinta a los originales. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos.
- Transcripción de audio monouso a texto con el pipeline `automatic-speech-recognition`.
- Ejecución local mediante `transcribe.cpp` (ficheros GGUF cuantizados a 4 bits).
- Ejecución en dispositivos Apple mediante Core ML (versión Parakeet Ultra).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio-to-audio.

## Casos de uso

- Subtitulado local de audio en directo: integración de `parakeet-tdt-0.6b-v3-Q4_K_M.gguf` en un pipeline de captura de micrófono con `transcribe.cpp` para generar transcripciones en tiempo real sin servicios externos.
- Transcripción de reuniones multilingües: los 25 idiomas europeos cubiertos permiten procesar audios de equipos con participantes de distintos países sin cambiar de modelo.
- Dictado en aplicaciones de escritorio: el tamaño de 627 millones de parámetros y la cuantización a 4 bits permiten incrustar el modelo en un cliente local para dictado privado.
- Procesado de audio en dispositivos Apple: el tarball Core ML de Parakeet Ultra habilita transcripción en macOS/iOS aprovechando aceleración nativa.
- Archivado y accesibilidad: transcripción offline de grabaciones históricas para generar índices de búsqueda y subtítulos accesibles.
- Pipelines de atención al cliente: transcripción de llamadas para análisis posterior y generación de resúmenes, manteniendo los datos en infraestructura local.
- Generación de datasets: conversión de colecciones de audio a texto para entrenar o evaluar sistemas downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 627 millones de parámetros en Q4_K_M, se estima aproximadamente 0.5-1 GB de memoria para pesos, sin contar overhead del runtime (no se publikó cifra oficial).
- GPU recomendadas: no disponible. Por tamaño, el modelo cabe en GPUs de consumo como RTX 3060/4060/4090 y en Apple Silicon.
- Cabe en consumer GPU: sí, por su tamaño reducido, aunque no se publican requisitos verificados.
- Opciones de despliegue: `transcribe.cpp` (GGUF) y Core ML (Apple). No se indica soporte directo para vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.
- Tamaño de repo: 1.5 GB, repartido entre los tres ficheros (los GGUF Q4_K_M son mucho más pequeños que el tarball Core ML).

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada (parámetros de alternativas, contexto y rendimiento). La información solo identifica a los modelos base:

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| getwavery/parakeet (esta ficha) | 627.052.166 | no disponible | 25 europeos | cc-by-4.0 | Hugging Face (GGUF + Core ML) |
| nvidia/parakeet-tdt-0.6b-v3 | no disponible | no disponible | no disponible | cc-by-4.0 (según el autor) | Hugging Face |
| moondream/parakeet-ultra | no disponible | no disponible | no disponible | cc-by-4.0 (según el autor) | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinación: no se documenta, pero como todo sistema ASR puede producir transcripciones erróneas en audio ruidoso o con acentos no cubiertos.
- Los pesos convertidos pueden transcribir de forma distinta a los originales; el autor lo advierte explícitamente en `NOTICE`.
- La cuantización a 4 bits (`Q4_K_M`) puede introducir degradación en la precisión de la transcripción frente a los pesos originales.
- Idiomas: cobertura limitada a 25 idiomas europeos; otros idiomas no están soportados según la model card.
- Licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario conservar la atribución a NVIDIA y Moondream y el texto de `LICENSE`.
- Longitud de contexto: no publicada, lo que dificulta planificar la transcripción de audios largos (posible fragmentación).
- Sin benchmarks publicados: no es posible validar el rendimiento frente a alternativas antes de desplegar en producción.
- Sin datos de sesgo ni evaluación de robustez en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/getwavery/parakeet
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo base Moondream: https://huggingface.co/moondream/parakeet-ultra
- Repositorio `transcribe.cpp`: https://github.com/handy-computer/transcribe.cpp
- Conversión GGUF TDT 0.6B v3: https://huggingface.co/handy-computer/parakeet-tdt-0.6b-v3-gguf/tree/d8d8c32cb2017c57e5307767343e97870f8a7f53
- Conversión GGUF Parakeet Ultra: https://huggingface.co/handy-computer/parakeet-ultra-gguf
- Conversión Core ML Parakeet Ultra: https://huggingface.co/FluidInference/parakeet-ultra-coreml/tree/95eaa59a39d4394f047a4dc5cce480388a60d1b6
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
