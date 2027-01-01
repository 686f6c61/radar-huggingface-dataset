# happyalex12/OpenSkydive-9B-v0.2-Q4_K-GGUF

## Resumen
OpenSkydive-9B v0.2 Q4_K GGUF es una cuantización comunitaria del checkpoint OpenSkydive-9B-preview de Approximate Labs, publicada por el usuario happyalex12. Se trata de un modelo multimodal de tipo image-text-to-text orientado a computer use: actúa como política visual de escritorio que, a partir de una captura de pantalla y una instrucción, predice secuencias cortas de acciones de ratón y teclado mediante un protocolo propio de "motor".

El modelo base es un transformer denso de 8.953.803.264 parámetros (aproximadamente 9B) con arquitectura Qwen3.5 híbrida, que combina bloques GatedDeltaNet con bloques Full GQA. Esta conversión elimina el cabezal MTP del modelo original y separa el decodificador BF16 y el proyector de visión en dos ficheros GGUF, cuantizados con Q4_K_S uniforme.

Su relevancia práctica radica en que permite ejecutar el modelo en hardware Intel (Arc iGPU con Vulkan y NPU con OpenVINO) sobre Windows, con utilidades, runners y mediciones publicadas por el autor de la conversión. El propio autor advierte de que no se han validado tasas de acierto generales, por lo que su uso en producción debe plantearse en entornos aislados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, Qwen3.5 híbrido (24 bloques GatedDeltaNet + 8 bloques Full GQA; 32 capas de decodificador) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_S uniforme (202 matrices Q4_K, 177 tensores F32); proyector de visión BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (research-preview-upstream-lumine2-ccby4-mit) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El decodificador es un transformer denso de 32 capas que mezcla dos tipos de bloque: 24 capas GatedDeltaNet (atención con estado recurrente) y 8 capas Full GQA (atención completa con Query-Key-Value agrupado). A la salida de cada bloque se añaden 32 FFN SwiGLU y un LM Head, lo que da un total de 8.953.803.264 parámetros. El componente multimodal incluye un codificador ViT de 27 bloques con SDPA y un módulo de fusión espacial que genera los tokens visuales a partir de las imágenes.

Esta conversión no ha implicado entrenamiento adicional. El autor exportó el decodificador BF16 sin MTP y el proyector de visión BF16 por separado, copió literalmente las tablas de embedding y salida del modelo BF16 antes de cuantizar, y aplicó `llama-quantize` con `--pure --max-buffer-size 192` y Q4_K_S. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo base.

## Capacidades
- Comprensión de imagen (capturas de pantalla de escritorio) combinada con instrucciones en texto.
- Predicción de acciones de control de escritorio: movimiento relativo del puntero y seis grupos de teclas, mediante el protocolo del proyecto OpenSkydive.
- Respuesta a señales de imagen-texto con salida formateada con el literal `<|action_start|>` al comienzo de la respuesta del asistente.
- Soporte de decodificación multimodal en llama.cpp mediante el proyector `mmproj-*.gguf`.
- Ejecución en varios backends: CPU, Vulkan (Intel Arc iGPU), OpenVINO GPU para el ViT y NPU Intel de forma standalone.
- Modo "instant" opcional con poda del vocabulario del LM Head a 220 tokens válidos de acción (padded a 256), reducción de 1.127,6x en el tamaño del LM Head (545,1 MB a 0,562 MB).
- Generación de texto conversacional (pipeline `conversational` en metadatos), aunque la función principal del checkpoint es la política de motor visual.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Automatización de escritorio en entornos aislados: el modelo recibe capturas de pantalla y produce acciones concretas de ratón y teclado, adecuado para prototipos de agentes de UI siempre que las predicciones se revisen antes de ejecutarse.
- Piloto de agentes computer use sobre Windows 11 con Intel Arc iGPU: el pipeline OpenVINO GPU ViT + Vulkan LLM alcanza 9,3–10,7 s por paso en caché, suficiente para demos y validaciones iterativas.
- Evaluación académica de políticas visuales de motor: el protocolo upstream define movimiento relativo y seis grupos de teclas, lo que permite construir benchmarks reproducibles de tareas cortas.
- Prototipos en hardware Intel NPU sin GPU discreta: el runner 100% NPU con OpenVINO 2026.5.1 permite ejecutar inferencia íntegra en NPU.0 (aunque a 0,125 tok/s, no apto para tiempo real).
- Ajuste fino QLoRA en Windows con UI coreana: el repositorio incluye un pipeline de fine-tuning que facilita adaptar la política a nuevos entornos o idiomas sin reentrenar desde cero.
- Investigación sobre cuantización agresiva de modelos de computer use: la conversión Q4_K_S con tablas copiadas byte a byte y validación 15/15 y 12/12 de coincidencia de tokens con CPU sirve como referencia metodológica para cuantizar modelos multimodales de 9B.
- Integración en herramientas de inspección de UI: pasando por `--action-vocab` se reduce el LM Head a 0,562 MB, lo que hace viable empaquetar el modelo en utilidades pequeñas de escritorio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni similares) en la información disponible. El autor publica en su lugar mediciones de backend en Intel Core Ultra 7 155H (16 GB RAM, Intel Arc iGPU + AI Boost NPU 3720) a resolución máxima por defecto (image_max_tokens=880, 1216x704 -> 836 tokens visuales):

| Runner / backend | Latencia en caché (close / hold) | ViT Encode | Decode | Coincidencia Q4_K vs CPU |
|---|---:|---:|---:|---|
| OpenVINO GPU ViT + Vulkan LLM | 9,3–10,7 s | 2,50 s (mín. 2,29 s) | 12,3–12,8 tok/s | 15/15, 12/12 (100%) |
| Vulkan iGPU sesión persistente | 16,2–21,5 s | 8,57–11,30 s | 10,1–13,0 tok/s | 15/15, 12/12 (100%) |
| Intel NPU standalone (NPU.0) | 154,0–177,7 s | 12,0–12,1 s | 0,125 tok/s | 15/15, 12/12 (100%) |
| CPU llama.cpp (8 hilos, single-shot) | 187,2–204,0 s | — | 0,19–2,75 tok/s | baseline |

Además, en una prueba puntual en CPU, la predicción greedy de un paso sobre dos frame de demostración upstream produjo acciones válidas: la posición del puntero difería del BF16 en un píxel horizontal (11 -278 0 frente a 10 -278 0); en la prueba `hold` ambos modelos permanecieron quietos (0 0 0). El propio autor señala que estos dos ejemplos no permiten inferir precisión general ni rendimiento en tiempo real.

## Requisitos de hardware
- VRAM/RAM: el decodificador en Q4_K ocupa 5,05 GB y, junto con el codificador de visión y el proyector, aproximadamente 5,97 GB en disco. El modelo cabe en 16 GB de RAM/VRAM siempre que se gestione la longitud de contexto.
- GPU recomendadas: Intel Arc Xe-LPG (iGPU Arc de Core Ultra 7 155H) mediante Vulkan o OpenVINO GPU para el ViT; el modelo cabe también en GPUs consumer con al menos ~8–12 GB de VRAM (RTX 4090, A100/H100 no son requisito).
- Intel NPU: ejecución íntegra en NPU.0 con OpenVINO 2026.5.1 (48 gráficos estáticos, EXECUTION_DEVICES == ['NPU.0']), con latencias de 154–178 s por paso.
- CPU: llama.cpp con 8 hilos, 187–204 s por paso single-shot; adecuado solo para pruebas.
- Opciones de despliegue: llama.cpp b13801 (obligatorio para la conversión), llama-mtmd-cli con proyector `mmproj-*.gguf`, runners propios `evaluate_gpu_session.exe`, `standalone/` (NPU) y `tools/bench_ov_gpu_vision.py`.
- Consideración de Windows: en Windows 11 con Arc Xe-LPG (`0x7D55`), el valor por defecto `max_nodes_per_submit=100` puede provocar TDR de 2 s durante la codificación de 27 bloques ViT; se recomienda fijar `GGML_VK_MAX_NODES_PER_SUBMIT=12`.
- Ajuste Opcional: `tools/build_action_vocab.py` reduce el LM Head de 545,1 MB a 0,562 MB (1.127,6x) para bajar consumo en modo instant.
- Throughput y latencia: como referencia, 9,3–10,7 s por paso con OpenVINO GPU ViT + Vulkan LLM y 12,3–12,8 tok/s de decodificación; el backend NPU queda en 0,125 tok/s, no apto para tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (en la info) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| OpenSkydive-9B v0.2 Q4_K (este) | ~8,95B | no disponible | 9,3–10,7 s/paso en Intel Core Ultra 7 155H | research-preview-upstream-lumine2-ccby4-mit | GGUF en HF |
| approximatelabs/OpenSkydive-9B-preview (BF16) | ~8,95B | no disponible | diferencia de 1 píxel respecto al Q4_K en dos frames | la misma | checkpoint BF16 en HF |
| Otros modelos computer use 9B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El autor advierte expresamente de que el checkpoint es una política visual de motor y que debe probarse en entornos supervisados y aislados, revisando las predicciones antes de aplicar acciones.
- No se han publicado métricas de precisión de tareas generales; las pruebas de validación se limitan a dos frames y a coincidencia de tokens con el resultado en CPU.
- Riesgo de alucinación de acciones no relacionado con los datos disponibles; en cualquier caso, el modelo predice acciones de escritorio, por lo que las salidas deben pasar por una capa de validación y sandboxing.
- La licencia `other` remite a `research-preview-upstream-lumine2-ccby4-mit`: mezcla condiciones de investigación con componentes CC-BY 4.0 y MIT del proyecto upstream, por lo que el uso comercial requiere revisar la licencia original del modelo base antes de desplegar.
- Los idiomas soportados no están declarados; la UI del pipeline de fine-tuning es coreana, pero no hay garantía de cobertura multilingüe del modelo.
- Requiere un prompt de sistema upstream específico y el protocolo de motor (definido en `openskydive/protocol.py`); no incluye agentes de escritorio, routers ni cabezal MTP en esta conversión.
- En Windows con Arc Xe-LPG hay que aplicar la variable `GGML_VK_MAX_NODES_PER_SUBMIT=12` para evitar TDR durante la codificación ViT.
- El backend 100% NPU, aunque funcional, ofrece 0,125 tok/s, insuficiente para tiempo real.
- No se especifican la longitud de contexto, la composición del dataset de entrenamiento ni los datos de alineación del modelo base en la información disponible.

## Enlaces
- Repositorio de la model card: https://huggingface.co/happyalex12/OpenSkydive-9B-v0.2-Q4_K-GGUF
- Modelo base: https://huggingface.co/approximatelabs/OpenSkydive-9B-preview
- Modelo base (revisión concreta referenciada): https://huggingface.co/approximatelabs/OpenSkydive-9B-preview/blob/b2e17e2f6a38ff170c890735a62c8dfd49213a22/README.md
- Prompt de motor upstream: https://github.com/approximatelabs/OpenSkydive/blob/2f2d22dba34b67c223f39684430e4adb90030dfb/openskydive/system_prompt.txt
- Protocolo de motor: https://github.com/approximatelabs/OpenSkydive/blob/2f2d22dba34b67c223f39684430e4adb90030dfb/openskydive/protocol.py
- Release de llama.cpp b13801 utilizado: https://github.com/ggml-org/llama.cpp/releases/tag/b13801
- Issue de llama.cpp sobre TDR Vulkan con Arc: https://github.com/ggml-org/llama.cpp/issues/36322
- Runner 100% NPU: https://huggingface.co/happyalex12/OpenSkydive-9B-v0.2-Q4_K-GGUF/blob/main/standalone/README.md
- Script de poda del LM Head: https://huggingface.co/happyalex12/OpenSkydive-9B-v0.2-Q4_K-GGUF/blob/main/tools/build_action_vocab.py
- Bench ViT en OpenVINO GPU: https://huggingface.co/happyalex12/OpenSkydive-9B-v0.2-Q4_K-GGUF/blob/main/tools/bench_ov_gpu_vision.py
- Runner Vulkan: https://huggingface.co/happyalex12/OpenSkydive-9B-v0.2-Q4_K-GGUF/blob/main/tools/evaluate_gpu_session.cpp
- Benchmark Vulkan: https://huggingface.co/happyalex12/OpenSkydive-9B-v0.2-Q4_K-GGUF/blob/main/tools/bench_vulkan_session.py
- Evaluador CPU: https://huggingface.co/happyalex12/OpenSkydive-9B-v0.2-Q4_K-GGUF/blob/main/evaluate.cpp
