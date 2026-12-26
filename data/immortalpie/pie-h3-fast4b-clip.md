# ImmortalPie/Pie-H3-Fast4B-CLIP

## Resumen

Pie-H3-Fast4B-CLIP es un codificador de texto multimodal (CLIP) en un único archivo safetensors destinado a ComfyUI, diseñado para sustituir a los encoders de la familia MiniMax H3 en flujos de generación de vídeo y audio. Lo desarrolla ImmortalPie y se apoya en una columna vertebral Qwen3-VL-4B-Instruct con un módulo `TextConnector` de 5 capas (`p-h3-image_text_encoder`), destilada conjuntamente frente al encoder de 32B (`qwen3vl_32b_minimax_h3_int8_convrot`) sobre datos de MiniMax H3 Video, diálogo/audio, cámara/acción y material real I2V/Ref2V.

Su relevancia práctica es de ingeniería de memoria: con 4,77 GiB en INT8 `convrot` (o 3,29 GiB en NVFP4 de Blackwell), el encoder convive con un DiT de 18,81 GiB en GPUs de 32 GB sin desalojarlo, lo que reduce el tiempo extremo a extremo de 93,70–99,84 s a 41,68 s en caliente con un RTX 5090 (2,25×–2,40× más rápido, 52–58 s por clip). El autor reporta que incluso en NVFP4 supera al `p-h3-image_text_encoder_int8_convrot` de serie en todas las particiones estrictamente reservadas.

Se carga directamente en el nodo nativo Load CLIP de ComfyUI (`type: minimax`) sin nodos personalizados. La licencia es la MiniMax H3 Community License, no Apache ni MIT, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de texto multimodal tipo transformer con backbone Qwen3-VL-4B-Instruct + `TextConnector` de 5 capas (arquitectura `p-h3-image_text_encoder`), destilado desde el encoder de 32B de MiniMax H3 |
| Parametros totales | Derivados de Qwen3-VL-4B (aproximadamente 4B); el autor no publica el recuento exacto del conjunto destilado |
| Parametros activos | No disponible (no es un modelo MoE según la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 `convrot` (safetensors de 4,77 GiB) y NVFP4 (safetensors de 3,29 GiB); el maestro de 32B usa ademas INT8 `convrot` y NVFP4 AWQ |
| Idiomas soportados | No disponibles de forma explícita; hereda las capacidades multilingües de Qwen3-VL |
| Licencia | MiniMax H3 Community License Agreement (`other`) |
| Formato de pesos | safetensors (un único archivo por variante, compatible con ComfyUI) |

## Arquitectura y entrenamiento

El modelo combina el backbone de Qwen3-VL-4B-Instruct con un conector de texto de 5 capas que adapta las representaciones al espacio latente de MiniMax H3. La destilación se realizó de forma conjunta contra el encoder maestro `qwen3vl_32b_minimax_h3_int8_convrot` empleando datos de MiniMax H3 Video, diálogo y audio, cámara y acción, además de material real I2V/Ref2V con marcadores `<Picture>`, `<Audio>` y `<Video>`. La cuantización se implementa mediante `comfy_kitchen`, con dos variantes nativas: `int8_convrot` para GPUs NVIDIA SM ≥ 7,5 (Turing y posteriores) y `nvfp4` para SM ≥ 10,0 (Blackwell, serie RTX 50).

El entrenamiento busca alinear los límites de tokens de visión y texto que una destilación ingenua degrada. Los datos publicados muestran mejoras de coseno sobre el encoder 4B de serie en particiones no vistas: alineación en `<|vision_start|>` de 0,7352 a 0,9737 (+0,2385) y en `<|vision_end|>` de 0,9069 a 0,9653 (Rel-L2 de 0,445 a 0,262). En Ref2V con material real no visto, el texto posterior a visión pasa de 0,9264 a 0,9681 y los parches de visión de 0,8656 a 0,8859. En texto T2V, diálogo y acción escritos a mano se obtiene 0,9400 → 0,9459 (0,9473 → 0,9538 en la suite Stage 0.5), sin pérdida de cuantización frente a la validación en BF16.

## Capacidades

- Codificación de prompts de texto y multimodal (imagen `Picture`, audio `Audio`, vídeo `Video`) para MiniMax H3 en modos T2V, I2V y Ref2V.
- Alineación precisa de los marcadores de frontera de visión (`<|vision_start|>` y `<|vision_end|>`), reforzada durante la destilación.
- Codificación de prompt positivo y negativo en un solo nodo Load CLIP con `type: minimax`, sin nodos personalizados.
- Text encode en caliente de 0,053 s y encode Ref2V en caliente de 0,158 s en RTX 5090 según el autor.
- Contexto multimodal heredado de Qwen3-VL (comprensión de imagen y vídeo); no se documentan capacidades de tool calling ni de agentes.
- Cuantización nativa INT8 `convrot` con soporte universal de Tensor Cores INT8 y NVFP4 con requisito de SM ≥ 10,0.
- Compatibilidad con el encoder maestro de 32B en cuanto a espacio de salida, lo que permite sustituirlo sin cambiar el flujo.

## Casos de uso

- Sustituir el CLIP de 32B en flujos ComfyUI de MiniMax H3 con 32 GB de VRAM: al ocupar 4,77 GiB el encoder no expulsa al DiT de 18,81 GiB, y el tiempo extremo a extremo baja de 93,70–99,84 s a 41,68 s en caliente, lo que permite iterar más rápido en producción.
- Generación de vídeo de 124 fotogramas a 1 MP con 4 pasos y LoRA DMAD: el encoder más el DiT y el VAE `Pie-H3-Fast24-MT-Crisp` se ejecutan en un RTX 5090 con pico de 26,0 GB sobre 31,8 GB (82 %), lo que deja margen para audio VAE en FP32 y offload automático.
- Ref2V con material real (producto, escena) en pipelines de publicidad: el modelo codifica los parches de imagen y el texto posterior en 0,158 s en caliente, con coseno de 0,8859 y 0,9681 frente al maestro en particiones no vistas, por lo que los prompts basados en fotos mantienen fidelidad.
- Generación de diálogo con varias voces y sincronía labial: en la prueba fijada de semilla 02, el encoder reproduce dos interlocutores, el cartel `"ROAST & CO."` y la ambientación sin alucinar un guitarrista físico, a diferencia del encoder 4B de serie.
- Despliegue en GPUs Turing (RTX 20/30 series) o Ampere con Tensor Cores INT8: la variante `pie_h3_fast4b_clip_int8_convrot.safetensors` es la única usable sin exigir SM ≥ 10,0, y mantiene la alineación de marcadores de visión sin pérdida cuantitativa frente a BF16.
- Inferencia en Blackwell con margen de VRAM mínimo: la variante NVFP4 ocupa 3,29 GiB y 3,85 GB reservados (7,1× menos que el encoder de 32B INT8 en 27,40 GB), apta para RTX 5070 Ti o 5080 de 16 GB con DiT cuantizado.
- Desactivar Auto-offload CLIP en GPUs de 32 GB al usar esta variante: evita la descarga y recarga entre los nodos de prompt positivo y negativo, con un ahorro adicional de unos 3–4 s por generación según el autor.

## Benchmarks y rendimiento

| Metrica | Encoder 4B de serie (`p-h3-image`) | Pie-H3-Fast4B-CLIP | Maestro 32B INT8 |
|---|---|---|---|
| Coseno `<|vision_start|>` | 0,7352 | 0,9737 (+0,2385) | Referencia |
| Coseno `<|vision_end|>` | 0,9069 | 0,9653 | Referencia |
| Rel-L2 `<|vision_end|>` | 0,445 | 0,262 | Referencia |
| Coseno Ref2V texto post-visión (material real no visto) | 0,9264 | 0,9681 (-8,1 % Rel-L2) | Referencia |
| Coseno Ref2V parches de visión (material real no visto) | 0,8656 | 0,8859 | Referencia |
| Coseno texto T2V/Diálogo/Acción no visto | 0,9400 | 0,9459 | Referencia |
| Coseno Stage 0.5 suite | 0,9473 | 0,9538 | Referencia |

| Rendimiento en flujo real (RTX 5090, 124 fotogramas, 4 pasos DMAD, DiT 18,81 GB INT8) | Peso | Expulsa DiT | Fase CLIP (pos+neg) | Pico de VRAM | Tiempo extremo a extremo |
|---|---|---|---|---|---|
| `qwen3vl_32b_minimax_h3_int8_convrot` (maestro) | 25,28 GiB | Sí (+3,5 s recarga DiT) | ~49,9 s | 29,5 / 31,8 GB | 93,70–99,84 s |
| `p-h3-image_text_encoder_int8_convrot` (4B de serie) | 4,77 GiB | No | ~5,8 s parcial | 26,1 / 31,8 GB | 55,89–60,68 s parcial |
| `pie_h3_fast4b_clip_int8_convrot` | 4,77 GiB | No | ~2,78 s en caliente | 26,0 / 31,8 GB | 41,68 s en caliente (56,5–57,2 s parcial) |

No se han publicado resultados en benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son de evaluación interna del autor. Para referencia, sugiere el maestro NVFP4 AWQ de 32B (`14,61 GiB`) con 99,67 % de coseno de texto y 98,48 % de visión frente al 32B INT8.

## Requisitos de hardware

- VRAM de inferencia: 5,03 GB asignados y 5,10 GB reservados en INT8; 3,55 GB asignados y 3,85 GB reservados en NVFP4.
- GPU mínimas: SM ≥ 7,5 (Turing, RTX 20 series en adelante) para INT8; SM ≥ 10,0 (Blackwell, RTX 50 series) para NVFP4.
- Consumidor: cabe en GPUs de 12 GB y superiores en solitario, y convive con DiT de 18,81 GiB en tarjetas de 32 GB; el autor probó en RTX 5090 con pico total de 26,0 GB sobre 31,8 GB.
- Opciones de despliegue: nodo nativo Load CLIP de ComfyUI (`type: minimax`) cargando el safetensors; no requiere vLLM, llama.cpp, Ollama ni TGI, y no se documentan rutas fuera de ComfyUI.
- Latencia: 0,053 s de encode de texto en caliente y 0,158 s de encode Ref2V en caliente en RTX 5090; fase CLIP completa de prompt positivo y negativo de ~2,78 s en caliente, con 41,68 s de extremo a extremo en el flujo de 124 fotogramas.
- Rendimiento relativo: 2,25×–2,40× más rápido de extremo a extremo que el encoder de 32B INT8, y 52–58 s ahorrados por clip en RTX 5090.
- Ajuste: desactivar Auto-offload CLIP en GPUs de 32 GB ahorra ~3–4 s adicionales por generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pie-H3-Fast4B-CLIP (este) | ~4B | No disponible | Supera al 4B de serie en todos los splits; ~2,3× más rápido que 32B INT8 | MiniMax H3 Community License | 8,7 GB, dos safetensors, ComfyUI nativo |
| `p-h3-image_text_encoder_int8_convrot` (4B de serie) | ~4B | No disponible | Inferior en alineación de visión y en Ref2V | MiniMax H3 Community License | Comfy-Org/MiniMax-H3, ComfyUI nativo |
| `qwen3vl_32b_minimax_h3_int8_convrot` (maestro) | ~32B | No disponible | Referencia de calidad; expulsa DiT y casi duplica el tiempo | MiniMax H3 Community License | Comfy-Org/MiniMax-H3, 25,28 GiB |
| `qwen3vl_32b_minimax_h3_nvfp4_awq` | ~32B | No disponible | 99,67 % texto / 98,48 % visión frente al 32B INT8 | MiniMax H3 Community License | Comfy-Org/MiniMax-H3, 14,61 GiB |

## Limitaciones y advertencias

- Licencia MiniMax H3 Community License: no es de código abierto permisivo; revisar los términos de uso comercial antes de desplegar.
- Riesgo de alucinación en descripciones de concepto abstracto: el autor documenta que el 4B de serie interpretó literalmente "faint acoustic guitar music" y añadió un guitarrista físico; este modelo lo corrige, pero la clase de fallo permanece en la familia.
- Variante NVFP4 restringida a SM ≥ 10,0; no funciona en Ampere, Ada, Turing ni praga anterior.
- El prompt multimodal y la adherencia a guiones largos y densos son inferiores a los del maestro de 32B; para esos casos el autor recomienda los 32B cuantizados a costa de más VRAM y más tiempo.
- La cuantización INT8 declarada sin pérdida se valida solo mediante cosenos y datos internos del autor; no hay tercera parte independiente que replique las cifras.
- Los datos de idiomas soportados, contexto y parámetros exactos no están publicados; cualquier plan de internacionalización requiere validación propia.
- El repositorio tiene 0 descargas y 0 likes con fecha de creación de 2026-12-26, por lo que no hay evidencia comunitaria de estabilidad ni de compatibilidad de versiones de ComfyUI.
- El rendimiento medido depende del flujo concreto (124 fotogramas, 1 MP, 4 pasos, LoRA DMAD y VAE específico); otros ajustes alteran el reparto de memoria y el tiempo.
- La compatibilidad con librerías distintas de ComfyUI (`minimax-h3`) no está documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ImmortalPie/Pie-H3-Fast4B-CLIP
- Modelo base en Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
- Licencia y familia MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Backbone Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Backbone maestro Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
