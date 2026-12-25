# Lazm0/Marrow-1.5-30B-EXL3-4.0bpw-H6-V16

## Resumen

Marrow-1.5-30B-EXL3-4.0bpw-H6-V16 es una cuantización en formato EXL3 (ExLlamaV3) del modelo multimodal denso meepen/Marrow-1.5-30B, publicada por el usuario Lazm0 el 22 de diciembre de 2026. El modelo base es un post-entrenamiento en tres etapas, anclado por divergencia KL, sobre meta-models/Muse-Glimmer-1.5-30B, con 29,6B parámetros densos, arquitectura híbrida con atención de ventana deslizante (SWA) de 4096 tokens y 13 capas de atención completa sin codificación posicional (NoPE), contexto nativo de 1M tokens y un codificador de visión ViT-G/14 de 50 capas.

La receta de cuantización busca ejecutar el modelo en una única GPU de 24 GB con margen para el escritorio, manteniendo contexto largo (256K–512K), visión en BF16 sin cuantizar, embeddings en BF16 transmitidos desde disco y decodificación especulativa DFlash-2 de forma simultánea. Para ello aplica 4,00 bpw al decodificador, 6,00 bpw a la proyección de salida (lm_head) y mantiene en 16,00 bpw el torreón de visión y los embeddings.

Es relevante para desarrolladores que despliegan modelos multimodales de ~30B en hardware de consumo o en una sola GPU de centro de datos pequeña, y que necesitan conservar fidelidad de OCR y estabilidad en contexto largo sin incurrir en el coste de VRAM de un BF16 completo. El repositorio incluye además un borrador (drafter) DFlash-2 cuantizado a 2,99 bpw para acelerar la decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido con sliding window attention (SWA) de 4096 tokens y 13 capas de atención completa NoPE; codificador de visión ViT-G/14 de 50 capas |
| Parametros totales | 29,6B (pesos completos en el Hub: 10.070.229.888; 52 capas de decodificador) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M nativo en el modelo base; la receta apunta a 256K–512K en 24 GB |
| Tipos de cuantizacion | EXL3 (ExLlamaV3 v1.7.5+, codebook mul1): decodificador 4,00 bpw, lm_head 6,00 bpw, visión y embeddings 16,00 bpw (BF16 sin cuantizar); drafter incluido a 2,99 bpw |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (3 shards para el modelo principal, 18,76 GiB totales) + safetensors para el drafter (1,29 GiB) |

## Arquitectura y entrenamiento

El modelo base, meepen/Marrow-1.5-30B, es un post-entrenamiento en tres etapas del modelo meta-models/Muse-Glimmer-1.5-30B, descrito como no-heretic y anclado con divergencia KL. La arquitectura es un transformer denso híbrido: 52 capas de decodificador combinando atención de ventana deslizante con ventana de 2048 tokens en origen (ampliada a 4096 en la etapa Stage 0) y 13 capas de atención completa sin RoPE (NoPE), con contexto nativo de 1M tokens. El vocabulario está desacoplado (untied) con 202.048 entradas y dimensión de embedding de 6656. La parte multimodal es un codificador ViT-G/14 de 50 capas con adaptador y proyección, 809 tensores en total.

La cuantización se realizó con ExLlamaV3 v1.7.5 (commit 4a6d9e22, codebook mul1 y escalas automáticas con LDLQ de Hessian escalada) sobre el commit BF16 9ce6d2dddea4, en 45,9 minutos (2753 s). Los detalles de calidad por capa: SQNR por capa entre 30,16 dB y 37,32 dB (mediana 33,02 dB) y lm_head a 6,00 bpw con 46,37 dB de SQNR (rfn 0,004718, cos 0,000021). La calibración usó 250 muestras de 2048 tokens del corpus multi-dominio incluido en ExLlamaV3 v1.7.5 (512.000 tokens). El repositorio incluye un borrador DFlash-2 a 2,99 bpw del modelo assistant (meepen/Marrow-1.5-30B-assistant, commit 27e76f8b73df), con asignación mixta de bits (fc=4, q/o=4, k/v=5, dynconv=16, mlp=3,0/2,5), para decodificación especulativa.

## Capacidades

- Generación de texto, prosa creativa y escritura de rol (roleplay), campos con los que está etiquetado el modelo.
- Capacidad multimodal imagen-texto-a-texto mediante el codificador ViT-G/14 de 50 capas, con fidelidad de OCR conservada al mantener la visión en BF16.
- Conversación multi-turno en inglés con soporte de contexto largo (1M nativo en base, 256K–512K en la receta).
- Razonamiento y escritura asistida en un modelo "no-heretic" orientado a seguir el estilo del autor sin negativas por defecto.
- Decodificación especulativa DFlash-2 mediante el borrador assistant incluido (1,29 GiB, 2,99 bpw).
- Streaming de embeddings desde disco (`embed_stream_from_disk`) y descarga de la torre de visión a RAM del sistema (`vision_offload`).
- Compatible con ExLlamaV3 v1.7.5+ (CUDA o ROCm/HIP) y TabbyAPI respaldado por ExLlamaV3 v1.7.5+.
- Soporte de tool calling no confirmado de forma explícita en la información disponible; la model card advierte sobre problemas de tool calling en prompts largos (>~4k tokens) si se mantiene `sliding_window: 4096`.

## Casos de uso

- Atención al cliente multimodal automatizada: el modelo recibe imágenes y texto en inglés y puede mantener conversaciones multi-turno con ventanas de 256K–512K tokens, adecuado para hilos largos con adjuntos de capturas, facturas o formularios.
- Generación de prosa y narrativa de rol: los tags `roleplay`, `creative-writing` y `prose` indican que fue ajustado para seguir estilos de escritura persistentes en conversaciones largas, uso típico en plataformas de personajes o asistentes narrativos.
- OCR y extracción de datos de documentos: la visión en BF16 (16,00 bpw) evita el recorte de caracteres finos que ocurre con visión cuantizada a 6 bits, lo que resulta útil para digitalizar tickets, contratos o capturas de pantalla.
- Descripción y etiquetado de imágenes en inglés: el pipeline image-text-to-text permite generar descripciones, alt-text y metadatos de catálogo, con la ventaja de que la torre de visión puede residir en RAM del sistema sin consumir VRAM cuando no se usa.
- Despliegue en una GPU de 24 GB para prototipos y entornos de investigación: la combinación de 4,00 bpw en el decodificador y el borrador especulativo a 2,99 bpw permite correr el modelo con contexto largo en tarjetas de consumo tipo RTX 4090 o en A5000/A6000, sin necesitar A100/H100.
- Servidores de chat con TabbyAPI: el repo está preparado para servir mediante TabbyAPI sobre ExLlamaV3 v1.7.5+, con opciones de offload de visión y streaming de embeddings desde disco que reducen el pico de VRAM.
- Generación especulativa para aceleración de respuestas: el drafter DFlash-2 incluido se usa junto al modelo principal para reducir la latencia de generación en cargas de prosa y chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de calidad reportada es el SQNR de cuantización por capa (30,16–37,32 dB, mediana 33,02 dB) y 46,37 dB para lm_head a 6,00 bpw.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,8–13,0 GiB activos en GPU con `embed_stream_from_disk: true` y `vision_offload: true`; los shards del modelo suman 18,76 GiB en disco. El drafter DFlash-2 añade 1,29 GiB en disco.
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) para el objetivo declarado; GPUs profesionales de una sola tarjeta de 24 GB (A5000/A6000) también caben; A100/H100 permiten más margen y contexto.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como RTX 4090, RTX 3090 o RTX 4080 Super (16 GB no alcanzan el objetivo de contexto largo completo, ya que el pico activo es ~13 GiB y se necesita margen para KV cache).
- Opciones de despliegue: ExLlamaV3 v1.7.5+ (CUDA o ROCm/HIP) y TabbyAPI respaldado por ExLlamaV3 v1.7.5+. No es compatible con llama.cpp, Ollama ni TGI en el formato EXL3.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el borrador DFlash-2 está pensado para acelerar la decodificación especulativa, pero no se publican cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Marrow-1.5-30B-EXL3-4.0bpw-H6-V16 | 29,6B (total) | 1M nativo; 256K–512K en 24 GB | Apache 2.0 | EXL3 en Hugging Face (90 descargas) | Visión BF16, drafter DFlash-2 incluido |
| meepen/Marrow-1.5-30B (original) | 29,6B | 1M nativo | Apache 2.0 | Safetensors BF16 | Requiere ~60 GB en BF16, no cabe en 24 GB a contexto largo |
| meepen/Marrow-1.5-30B-assistant | no disponible | no disponible | Apache 2.0 | Safetensors | Modelo assistant usado como borrador; cuantizado a 2,99 bpw en este repo |
| meta-models/Muse-Glimmer-1.5-30B | 29,6B | 1M nativo | no disponible | Safetensors | Modelo base de Muse-Glimmer; sin post-entrenamiento KL de Marrow |

No se dispone de datos de modelos comparables de otros fabricantes con benchmarks verificados en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no se garantiza calidad en otros idiomas.
- Requiere ExLlamaV3 v1.7.5+ o TabbyAPI con ExLlamaV3 v1.7.5+; no se puede cargar en motores que no soporten el formato EXL3.
- La model card advierte que, con `sliding_window: 4096`, los prompts largos de agentes (>~4k tokens) pueden perder llamadas a herramientas o entrar en bucle sobre el cierre `</atem:parameter>`. La solución propuesta es editar `text_config.sliding_window` a 3072 o 2048 en una copia local de `config.json`; los pesos no cambian.
- Para mantener la fidelidad de OCR no se aconseja cuantizar la torre de visión a 6 bits; con 16,00 bpw ocupa VRAM si no se activa `vision_offload`.
- El modelo base es "no-heretic", lo que implica un comportamiento de seguimiento de estilo e instrucciones sin negativas por defecto; en producción deben añadirse salvaguardas externas para contenido sensible.
- Riesgo de alucinación estándar en modelos de 30B con atención NoPE; no hay benchmarks publicados en la información disponible que cuantifiquen su precisión en tareas factuales.
- La cuantización introduce pérdida medida por SQNR (30,16–37,32 dB por capa); la fidelidad respecto al BF16 no es exacta, aunque la receta se describe como cercana a BF16.
- El borrador DFlash-2 incluido es opcional; su uso y sus tasas de aceptación no se han documentado en la información disponible.
- El repositorio gana 90 descargas y 1 like en el momento de la consulta, por lo que la validación por la comunidad es todavía muy limitada.

## Enlaces

- [Modelo en Hugging Face: Lazm0/Marrow-1.5-30B-EXL3-4.0bpw-H6-V16](https://huggingface.co/Lazm0/Marrow-1.5-30B-EXL3-4.0bpw-H6-V16)
- [Modelo base: meepen/Marrow-1.5-30B](https://huggingface.co/meepen/Marrow-1.5-30B)
- [Commit BF16 de referencia del modelo base](https://huggingface.co/meepen/Marrow-1.5-30B/commit/9ce6d2dddea496cc5b4b78dcdc0580baca35ade6)
- [Modelo assistant: meepen/Marrow-1.5-30B-assistant](https://huggingface.co/meepen/Marrow-1.5-30B-assistant)
- [Modelo base de la familia: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [ExLlamaV3 (repositorio)](https://github.com/turboderp-org/exllamav3)
- [TabbyAPI (repositorio)](https://github.com/theroyallab/tabbyAPI/)
