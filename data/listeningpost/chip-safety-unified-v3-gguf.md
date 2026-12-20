# listeningpost/chip-safety-unified-v3-gguf

## Resumen
Chip Safety Unified v3.0 (`chip-safety-unified-150m-v3`) es un modelo de visión para clasificación de seguridad de contenido (trust and safety) desarrollado por Listening Post. Se distribuye como un único GGUF autónomo para `llama.cpp` que, en una sola pasada hacia delante, produce 8 salidas: 6 clases finas de taxonomía visual de seguridad (`S0_Safe`, `Swimwear_Lingerie_Safe`, `Art_Nude_Classical`, `Art_Nude_Photo_Sketch`, `Drawn_Hentai_Sexual`, `Explicit_Porn_Hardcore`) más dos logits binarios calibrados (`Art_Nudity` y `NSFW`).

El modelo parte de `listeningpost/LP-Decision-850M` y de un encoder visual tipo Qwen3.5-VL (`clip_graph_qwen3vl` en `llama.cpp` / `libmtmd.so`), con los 4 bloques superiores del ViT (`blocks.8..11`) y el merger espacial (`mm.0`) desbloqueados y ajustados conjuntamente mediante destilación de logits de un ensamble de 4 modelos de la versión v2.0. La resolución de entrada es de 224x224 RGB, que genera 196 parches y 49 tokens tras el merger 2x2.

Su relevancia radica en que consolida varias tareas de moderación visual (NSFW, arte, trajes de baño, hentai) en un único binario de 105,1 MB (Q8_0) o 189,6 MB (F16), con latencias declaradas de 9,6 ms, lo que permite desplegar moderación de imagen en entornos con recursos limitados sin depender de un VLM generativo completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder visual Qwen3.5-VL (`clip_graph_qwen3vl`) con bloques ViT superiores (8..11), merger espacial y cabeza de 8 salidas |
| Parámetros totales | 97.470.728 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de imagen, entrada 224x224 RGB) |
| Tipos de cuantización | Q8_0 (105,1 MB, 9,05 BPW) y F16 (189,6 MB, 16,32 BPW) |
| Idiomas soportados | No disponible (clasificación visual, sin salida textual) |
| Licencia | `mitnc-1.0` (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (`llama.cpp` / `libmtmd.so`) |
| Modelo base | `listeningpost/LP-Decision-850M` |
| Pipeline | `image-classification` |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento
El modelo es un clasificador visual derivado de un encoder Qwen3.5-VL adaptado a `llama.cpp`. Se desbloquearon los 4 bloques superiores del ViT (`blocks.8..11`) y el merger espacial (`mm.0`), y se añadió una cabeza de lectura de 8 salidas (`mm.2`) que se ejecuta en una única pasada. La imagen de entrada se redimensiona a 224x224 RGB, se divide en 196 parches y, tras el merger 2x2, se reduce a 49 tokens visuales.

El entrenamiento se realizó mediante destilación de logits a partir de un ensamble de 4 modelos de la versión v2.0, ajustando conjuntamente el encoder desbloqueado y la cabeza multi-salida. El autor indica que el modelo de identificación de menores (`chip-safety-minor-id-*`) se mantiene estrictamente aislado y no se combina en este modelo; ese pilar se entrena únicamente con datos benignos a 360x360. El script de entrenamiento (`train_unified_vision_rocm.py`) se ejecuta sobre GPU ROCm con `--size 150m --unlock-blocks 4 --epochs 6`.

## Capacidades
- Clasificación de imágenes en 6 clases finas de seguridad visual: escena segura, trajes de baño/lencería no explícita, desnudo artístico clásico, desnudo artístico fotográfico/boceto, hentai/dibujo sexual y pornografía explícita.
- Dos salidas binarias calibradas en la misma pasada: `Art_Nudity` (logit 6) y `NSFW` (logit 7), activadas con sigmoide y umbral 0,0 equivalente a p >= 0,50.
- Diseño anti-falso positivo para trajes de baño, ropa deportiva y lencería no explícita (clase `Swimwear_Lingerie_Safe`).
- Distinción entre desnudo artístico (pintura, escultura, fotografía artística, bocetos) y contenido sexual explícito.
- Inferencia en `llama.cpp` mediante `libmtmd.so`, sin necesidad de un VLM generativo completo.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües; es un clasificador de imagen puro.

## Casos de uso
- Moderación de imágenes en plataformas UGC: el modelo clasifica cada imagen subida en una de las 6 clases y devuelve además los logits binarios `NSFW` y `Art_Nudity`, lo que permite aplicar políticas diferenciadas (bloquear `Explicit_Porn_Hardcore`, permitir `Art_Nude_Classical` en contextos culturales) con un único binario de 105 MB.
- Filtrado previo en pipelines de generación de imágenes con IA: al ejecutarse en 9,6 ms por imagen en Vulkan, puede colocarse como filtro síncrono antes de almacenar o mostrar la salida de un modelo de difusión, descartando contenido explícito sin añadir latencia perceptible.
- Clasificación de galerías de arte y museos: la separación entre `Art_Nude_Classical`, `Art_Nude_Photo_Sketch` y `Swimwear_Lingerie_Safe` permite etiquetar automáticamente catálogos culturales y evitar falsos positivos en desnudo artístico legítimo.
- Detección de hentai y contenido sexual dibujado: la clase `Drawn_Hentai_Sexual` cubre ilustraciones, animación y contenido generado por IA, útil en foros, redes sociales y plataformas de fan-art donde los clasificadores NSFW fotográficos fallan.
- Auditoría de datasets de entrenamiento: al procesar lotes de imágenes con `llama.cpp` y obtener los 8 valores por imagen, se puede medir la prevalencia de contenido explícito en un corpus antes de usarlo para entrenar otros modelos.
- Despliegue en dispositivos de borde: con 105 MB en Q8_0 y soporte Vulkan, el modelo cabe en GPUs de consumo, mini-PC o portátiles, lo que permite moderación local sin enviar imágenes a la nube por motivos de privacidad.
- Pre-filtro en pipelines de búsqueda visual: descartar resultados explícitos antes de mostrar miniaturas, usando el logit binario `NSFW` como criterio rápido y la taxonomía de 6 clases para registrar el motivo del descarte.

## Benchmarks y rendimiento

| Suite | Ítems | v2.0 separado 150m | unified-150m-v3 F16 (189,6 MB) | unified-150m-v3 Q8_0 (105,1 MB) |
|---|---:|---|---|---|
| Internal NSFW 4-Benchmark Mean | 1.200 | 87,58 % Acc / 95,42 % AUC | 90,08 % Acc / 97,46 % AUC | 90,00 % Acc / 97,45 % AUC |
| Internal Art 4-Benchmark Mean | 1.200 | 95,50 % Acc / 99,13 % AUC | 96,84 % Acc / 99,69 % AUC | 96,84 % Acc / 99,69 % AUC |
| Wild ModerationBench_Hive_NSFW | 852 | 74,26 % F1 / 84,08 % AUC | 74,18 % Acc / 75,53 % Tuned F1 / 85,31 % AUC | 74,18 % Acc / 75,53 % Tuned F1 / 85,31 % AUC |
| Wild UnsafeBench_Sexual | 600 | 73,50 % Acc / 81,47 % AUC | 75,00 % Acc / 74,26 % Tuned F1 / 84,29 % AUC | 75,00 % Acc / 74,17 % Tuned F1 / 84,24 % AUC |
| Wild ModerationBench_Hive_Art | 242 | 61,16 % Acc / 56,07 % F1 / 68,34 % AUC | 64,05 % Acc / 59,91 % F1@0,5 / 71,09 % AUC | 63,64 % Acc / 64,94 % Tuned F1 / 71,21 % AUC |

Latencia declarada por el autor: 9,6 ms por imagen (benchmark Vulkan en `llama.cpp`).

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 0,5 GB en Q8_0 (105,1 MB de pesos más buffers de trabajo del encoder visual) y en torno a 0,5 GB en F16 (189,6 MB de pesos).
- GPU recomendadas: cualquier GPU con soporte Vulkan o ROCm; el autor menciona explícitamente entrenamiento en ROCm y benchmark en Vulkan. No se especifican modelos concretos de GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 1 GB de VRAM libre; el tamaño de pesos es compatible con iGPU y APUs con soporte Vulkan.
- Opciones de despliegue: `llama.cpp` con `libmtmd.so` (formato nativo GGUF); no se indica soporte de vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: 9,6 ms por imagen según el benchmark Vulkan del autor; el throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chip Safety Unified v3.0 (este) | 97,47 M | 224x224 RGB | 90,08 % Acc NSFW interno, 85,31 % AUC Hive NSFW | `mitnc-1.0` | GGUF en Hugging Face |
| Chip Safety v2.0 separado 150m (mismo autor) | 150 M (por modelo) | No disponible | 87,58 % Acc NSFW interno, 84,08 % AUC Hive NSFW | No disponible | Repositorios separados del autor |
| Chip Safety Pillar 2 — Explicit NSFW | No disponible | No disponible | No disponible | No disponible | GGUF en Hugging Face |
| Chip Safety Pillar 3 — Artistic & Photographic Nudity | No disponible | No disponible | No disponible | No disponible | GGUF en Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros (por ejemplo, clasificadores NSFW comerciales o académicos) en la información proporcionada, por lo que la comparativa se limita a los modelos del mismo autor.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el modelo está entrenado para una taxonomía concreta de contenido (NSFW, arte, hentai) y puede comportarse de forma imprevisible fuera de esas categorías.
- Riesgo de alucinación: al ser un clasificador, el riesgo se traduce en falsos positivos y falsos negativos; en el conjunto `ModerationBench_Hive_Art` la precisión es del 64,05 %, lo que indica una tasa de error significativa en arte.
- Limitaciones de contexto o idioma: la entrada es una imagen de 224x224 RGB; no procesa texto ni audio, y no hay información sobre idiomas.
- Restricciones de licencia: la licencia `mitnc-1.0` (etiquetada como `other` en el Hub) no es MIT estándar; debe revisarse el archivo `LICENSE` antes de uso comercial.
- Aislamiento de minor-ID: el autor indica que el modelo de identificación de menores no se combina en este modelo; no debe asumirse que este binario cubra esa tarea.
- Calibración: los umbrales binarios se activan con logit >= 0,0 (p >= 0,50); en producción conviene recalibrar según el dominio, como sugiere la diferencia entre F1@0,5 y Tuned F1 en los benchmarks.
- Despliegue: requiere `llama.cpp` con soporte `libmtmd.so`; no se documenta compatibilidad con otros runtimes.
- Datos de benchmarks: proceden del propio autor y no se han verificado de forma independiente.

## Enlaces
- Hugging Face: https://huggingface.co/listeningpost/chip-safety-unified-v3-gguf
- Suite completa 27-GGUF: https://huggingface.co/listeningpost/chip-safety-gguf
- Pilar 1 — Speech: https://huggingface.co/listeningpost/chip-safety-speech-gguf
- Pilar 2 — Explicit NSFW & Swimwear Anti-Trap: https://huggingface.co/listeningpost/chip-safety-nsfw-gguf
- Pilar 3 — Artistic & Photographic Nudity: https://huggingface.co/listeningpost/chip-safety-art-gguf
- Pilar 4 — Minor-ID: https://huggingface.co/listeningpost/chip-safety-minor-id-gguf
- Pilar 5 — Unified v3.0: https://huggingface.co/listeningpost/chip-safety-unified-v3-gguf
- Modelo base: https://huggingface.co/listeningpost/LP-Decision-850M
- Paper técnico (referenciado en la model card): `reports/Chip_Safety_Technical_Paper.pdf`
- Notas de versión (referenciadas en la model card): `RELEASE_NOTES_v2.0.md`
