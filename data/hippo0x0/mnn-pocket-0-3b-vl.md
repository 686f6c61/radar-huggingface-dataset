# Hippo0x0/MNN-Pocket-0.3B-VL

## Resumen

MNN-Pocket-0.3B-VL es un modelo de visión-lenguaje (image-text-to-text) desarrollado por el usuario Hippo0x0, resultado de un ajuste fino multimodal sobre el modelo de lenguaje taobao-mnn/MNN-Pocket-0.3B (310,0 M de parámetros, 28 capas × 896 dimensiones, contexto de 32K). Acopla un codificador visual completamente descongelado google/siglip2-base-patch16-naflex (85,84 M de parámetros, 12 capas, relación de aspecto nativa) y un proyector NaFlexPixelShuffleProjector (3,56 M) a un backbone de lenguaje congelado al que se le añade un adaptador LoRA de 14,34 M de parámetros (rango 32, alpha 32, dropout 0,05) sobre las proyecciones q/k/v/o/gate/up/down.

El modelo está orientado a IA en el borde (edge-ai) y despliegue en dispositivos móviles, con paquetes cuantizados listos para MNN 3.6.2 e inferencia offline demostrada en un iPhone 17 Pro. Es bilingüe (chino e inglés), se distribuye bajo licencia Apache-2.0 y su corpus de entrenamiento se escaló en la versión 1.0 hasta 1.498.539 muestras multimodales deduplicadas y auditadas.

Su relevancia actual radica en que demuestra que un VLM de menos de 400 M de parámetros puede ejecutarse íntegramente en un teléfono sin conexión con calidad razonable en tareas de OCR, documentos y razonamiento visual, manteniendo además degradación cero en texto puro al poder desactivar dinámicamente el LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM multimodal: codificador SigLIP2-NaFlex + proyector NaFlexPixelShuffle + backbone Qwen3 con LoRA |
| Parametros totales | 413,7 M sin fusionar; 399,3 M fusionado (según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (heredada del backbone Qwen3) |
| Tipos de cuantizacion | int8 (paquete mnn/int8_512), int4 (paquete mnn/int4_384), Q4_K_M + mmproj Q8_0 (GGUF) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (sin fusionar y fusionado), GGUF, paquetes MNN |

Desglose de componentes: codificador visual 85,84 M (12/12 capas entrenadas, FP32 master), proyector 3,56 M (entrenado), backbone LLM 310,0 M (100% congelado), LoRA 14,34 M (196 capas, r=32, α=32, dropout=0,05).

## Arquitectura y entrenamiento

El modelo combina tres bloques. El codificador visual es google/siglip2-base-patch16-naflex, que procesa la imagen manteniendo la relación de aspecto nativa (NaFlex), con 12 capas completamente descongeladas. El proyector NaFlexPixelShuffleProjector aplica un pixel shuffle 2×2 seguido de un MLP GELU de 2 capas con RMSNorm y tokens especiales 2D (`image_newline`, `tile_sep`) para preservar la geometría espacial. El backbone de lenguaje es taobao-mnn/MNN-Pocket-0.3B (arquitectura Qwen3, 28 capas, 896 dimensiones, contexto de 32K), mantenido congelado al 100 %, sobre el que se inserta un adaptador LoRA en las proyecciones q/k/v/o/gate/up/down.

En la versión 1.0 el corpus multimodal pasó de 590K a 1.498.539 muestras estrictamente deduplicadas y auditadas. El entrenamiento finalizó con un Model Soup FP32 de 4 checkpoints (pasos 10.500 a 11.250) tras 45 reducciones monotónicas consecutivas de val_loss de 1,7580 a 1,1670, sin valores NaN. No se indica en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multimodal en chino e inglés (pipeline image-text-to-text).
- Comprensión de imágenes con procesamiento de relación de aspecto nativa mediante SigLIP2-NaFlex.
- OCR y lectura de documentos: los benchmarks incluyen DocVQA, OCRBench, TextVQA e InfoVQA.
- Razonamiento visual y diagramas: evaluado en AI2D y MMBench-CN.
- Descripción y conteo de objetos con mitigación de alucinaciones evaluada en POPE.
- Modo dinámico de activación de LoRA (`vlm.set_lora_enabled(False)`) para turnos de texto puro con degradación del 0,00 % según el autor.
- Despliegue en iOS mediante MNNLLMChat y cliente Xcode sin parches.
- Soporte de GGUF para llama.cpp (texto) y visión mediante fork con parche.

## Casos de uso

- Asistente visual offline en móvil: la ejecución íntegra en un iPhone 17 Pro con el paquete int8_512 (401 MB) permite conversaciones multi-turno sin conexión (9 turnos continuos demostrados), adecuado para aplicaciones donde la privacidad impide enviar imágenes a la nube.
- Lectura y extracción de campo de formularios o facturas: DocVQA con ANLS de 42,71 % inidca capacidad razonable de respuesta a preguntas sobre documentos escaneados, útil en aplicaciones de digitalización local en móvil.
- Accesibilidad para personas con discapacidad visual: el modelo puede describir escenas y responder preguntas sobre imágenes capturadas en tiempo real con la cámara del dispositivo, con latencias aptas para hardware móvil.
- Revisión de etiquetas y carteles en inglés y chino: el entrenamiento bilingüe y el OCR (OCRBench 34,30 %) permiten transcripción y traducción de texto en imágenes en aplicaciones de traducción in situ.
- Control de calidad de fotos en aplicaciones de comercio electrónico: generación de descripciones automáticas y detección de correspondencia entre imagen y texto en pipelines locales sin coste de API.
- Integración en pipelines GGUF con llama.cpp: despliegue en entornos de escritorio o Raspberry Pi mediante el fork con parche de visión para tareas de descripción de imágenes y preguntas visuales en borde.
- Punto de partida para ajuste fino: el LoRA desacoplado del bloque congelado permite adaptar el modelo a dominios verticales (médico, industrial) con recursos reducidos.

## Benchmarks y rendimiento

Evaluados sobre splits completos oficiales en Apple Silicon MPS bfloat16 con decodificación greedy (34.567 ítems multimodales):

| Benchmark | Tamaño split | Métrica | v1.0-preview (590K) | v1.0 (1,50M Soup) | Ganancia |
|---|---:|---|---:|---:|---:|
| DocVQA (val) | 5.349 | ANLS oficial | 32,88 % | 42,71 % | +9,83 |
| MMBench-CN (dev) | 4.329 | Gen Acc (CircularEval 4×) | 39,34 % (13,60 %) | 47,24 % (23,75 %) | +7,90 (+10,15 circ) |
| OCRBench (test) | 1.000 | Subtask-aware (pts) | 27,30 % | 34,30 % | +7,00 |
| AI2D (test) | 3.088 | Gen / LP Acc | ~28,0 % (n=100) | 34,07 % / 28,50 % | +6,07 |
| TextVQA (val) | 5.000 | EvalAI 10-anotadores LOO | 39,63 % | 43,56 % | +3,93 |
| MMStar (val) | 1.500 | MCQ bilingüe | 29,07 % | 30,53 % | +1,46 |
| InfoVQA (val) | 2.801 | ANLS oficial | ~12,8 % (n=100) | 14,10 % | no disponible |
| POPE | no disponible | Macro F1 | no disponible | 79,40 | +1,15 |

Se mencionan también 5 benchmarks de texto puro con 7.194 ítems evaluados con `eval_llm_retention.py --full`, pero no se publican las cifras en la información disponible.

## Requisitos de hardware

- Tamaño de repositorio: 3,8 GB (incluye todos los artefactos).
- Inferencia PyTorch con `model.safetensors` (198 MB, sin fusionar LoRA): cabe en GPU de consumo con VRAM muy reducida (menos de 2 GB para pesos en bf16, más activaciones y KV cache para secuencias largas).
- `model_merged.safetensors` (860 MB): ligeramente mayor, con los mismos requisitos de VRAM base.
- Paquetes MNN para móvil: int8_512 (~401 MB) e int4_384 (~258 MB), ambos ejecutados en iPhone 17 Pro en la demostración publicada.
- GGUF: Q4_K_M (223 MB) + mmproj Q8_0 (92 MB), total ~315 MB, ejecutable con llama.cpp (texto con versión estándar; visión requiere fork con parche).
- Despliegue: MNN ≥ 3.6.2 para móvil, llama.cpp con fork para visión, PyTorch con Gradio web UI para escritorio.
- Latencia y throughput: no disponible en la información disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de comparación con modelos de la misma categoría (VLM sub-400M para borde). Se indica que el backbone procede de taobao-mnn/MNN-Pocket-0.3B (310 M, 28 capas, 32K de contexto) sin datos comparativos adicionales.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en chino e inglés; no se garantiza rendimiento en otros idiomas.
- Las métricas de benchmarks multimodales son propias del autor y evaluadas en MPS bfloat16 con decodificación greedy; pueden no ser directamente comparables con otras evaluaciones.
- El rendimiento en MMBench-CN con CircularEval 4× (23,75 %) e InfoVQA (14,10 %) indica capacidades limitadas en razonamiento visual complejo y preguntas sobre infografía, supuestas áreas de mejora.
- Riesgo de alucinación inherente a modelos de este tamaño; aunque se reporta POPE Macro F1 de 79,40, no se dispone de otras evaluaciones de fidelidad.
- La inferencia de visión con GGUF en llama.cpp estándar no funciona: requiere el fork Hippo0x0/llama.cpp@feature/pocket-vl-mtmd o aplicar el parche `gguf/llama_cpp_pocketvl.patch`.
- La versión de MNN debe ser 3.6.2 o superior para los paquetes cuantizados.
- El uso comercial está permitido por la licencia Apache-2.0 y la cadena de modelos base (MNN-Pocket-0.3B y SigLIP2-NaFlex) usa la misma licencia según la información disponible; verificar las condiciones exactas del repositorio base.
- No se dispone de evaluaciones de sesgos; el modelo hereda sesgos potenciales del corpus multilingüe de entrenamiento y del codificador SigLIP2.
- No se proporcionan datos de latencia y throughput por dispositivo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Hippo0x0/MNN-Pocket-0.3B-VL
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Codificador visual: https://huggingface.co/google/siglip2-base-patch16-naflex
- Repositorio GitHub: https://github.com/Hippo0x0/MNN-Pocket-0.3B-VL
- Fork de llama.cpp para visión: https://github.com/Hippo0x0/llama.cpp/tree/feature/pocket-vl-mtmd
- Parche de llama.cpp: gguf/llama_cpp_pocketvl.patch (en el repositorio del modelo)
- README de iOS: https://github.com/Hippo0x0/MNN-Pocket-0.3B-VL/blob/main/ios/README.md
- Documentación MNN: mnn/README.md y gguf/README.md (en el repositorio del modelo)
