# Hippo0x0/MNN-Pocket-0.3B-VL

## Resumen

MNN-Pocket-0.3B-VL es un modelo de visión-lenguaje (VLM) de 413,7 millones de parámetros (399,3 millones fusionados) desarrollado por Hippo0x0 como adaptación multimodal del modelo de texto taobao-mnn/MNN-Pocket-0.3B (310,0 M de parámetros). Combina un codificador visual SigLIP2-NaFlex completamente descongelado (85,84 M), un proyector NaFlexPixelShuffleProjector (3,56 M) y un adaptador LoRA sobre el backbone Qwen3 congelado, todo bajo licencia Apache-2.0 y soporte bilingüe chino-inglés.

El modelo está diseñado para inferencia en dispositivo (edge AI), con especial énfasis en despliegue offline en iOS mediante MNN 3.6.2. La versión v1.0 escala el corpus multimodal a 1.498.539 muestras auditadas y aplica un Model Soup FP32 sobre cuatro checkpoints, logrando mejoras de hasta +9,83 puntos porcentuales en DocVQA respecto a la versión preview. Incluye pesos en safetensors y GGUF, además de paquetes MNN cuantizados en int8 e int4 listos para ejecutarse en iPhone.

Su relevancia actual radica en ofrecer capacidades multimodales reales (OCR, comprensión de documentos, razonamiento sobre diagramas) en un tamaño que cabe en memoria de móvil, con licencia permisiva y artefactos de despliegue listos para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM hibrido: codificador visual SigLIP2-NaFlex (12 capas, relacion de aspecto nativa) + proyector NaFlexPixelShuffleProjector (shuffle 2x2, MLP GELU de 2 capas, RMSNorm, tokens image_newline y tile_sep) + backbone Qwen3 (28 capas, dimension 896) con LoRA |
| Parametros totales | 413,7 M sin fusionar (399,3 M fusionados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (backbone Qwen3) |
| Tipos de cuantizacion | int8 (paquete MNN de 512 px, ~401 MB), int4 (paquete MNN de 384 px, ~258 MB), GGUF Q4_K_M (223 MB) + mmproj Q8_0 (92 MB), safetensors FP32 |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (sin fusionar 198 MB y fusionado 860 MB), GGUF, MNN (int8 e int4) |

## Arquitectura y entrenamiento

El modelo se compone de tres bloques. El codificador visual es google/siglip2-base-patch16-naflex (85,84 M), entrenado íntegramente (12 de 12 capas, maestro en FP32) y con soporte de relación de aspecto nativa. El proyector NaFlexPixelShuffleProjector (3,56 M) reduce la secuencia visual mediante un shuffle 2x2 seguido de una MLP GELU de dos capas con RMSNorm y tokens especiales 2D image_newline y tile_sep. El backbone de lenguaje taobao-mnn/MNN-Pocket-0.3B (Qwen3 de 28 capas × 896 dimensiones, contexto de 32K) permanece 100% congelado; solo se entrenan adaptadores LoRA (r=32, α=32, dropout=0,05) sobre las proyecciones q/k/v/o/gate/up/down en 196 capas, que suman 14,34 M de parámetros.

El entrenamiento v1.0 emplea 1.498.539 muestras multimodales estrictamente deduplicadas y auditadas, frente a las 590K de la versión preview. Se aplica un Model Soup FP32 de cuatro checkpoints sobre los pasos 10.500 a 11.250, con 45 descensos monótonos consecutivos de val_loss (de 1,7580 a 1,1670) y cero valores NaN. Una innovación práctica destacable es la posibilidad de desactivar dinámicamente LoRA (vlm.set_lora_enabled(False)) en turnos puramente de texto, lo que elimina la degradación del rendimiento textual (0,00%). La versión fusionada (model_merged.safetensors), en cambio, degrada la generación libre de texto al plegar el LoRA visual en un backbone de solo 0,3B.

## Capacidades

- Generación de texto e imágenes a texto (image-text-to-text) con pipeline conversacional.
- Comprensión de documentos y OCR: DocVQA, OCRBench y TextVQA confirman lectura de texto en imágenes.
- Razonamiento visual sobre diagramas científicos y esquemáticos (AI2D).
- Capacidades bilingües chino-inglés, incluyendo MMBench-CN.
- Evaluación de objetos alucinados mediante POPE (F1 macro de 79,40).
- Turnos conversacionales multi-turno con contexto de 32K tokens.
- Inferencia offline en iOS mediante MNN 3.6.2 con cliente Xcode MNNLLMChat (sin parches).
- Soporte de imagen con relación de aspecto dinámica (SigLIP2-NaFlex).
- Razonamiento de un paso por turno; no se documentan tool calling ni function calling.

## Casos de uso

- Asistente de OCR en móvil sin conexión: el paquete MNN int8_512 (~401 MB) permite extraer texto de documentos, carteles o recibos directamente en un iPhone 17 Pro, sin enviar imágenes a la nube, gracias al codificador SigLIP2-NaFlex con resolución dinámica.
- Digitalización de recibos y facturas en apps de finanzas personales: la ventana de 32K tokens y las capacidades de OCR (OCRBench 34,30%) permiten procesar múltiples documentos en una sola conversación y mantener el contexto entre ellos.
- Chat multimodal bilingüe en apps de mensajería: el soporte chino-inglés y la desactivación selectiva de LoRA garantizan calidad de texto intacta en turnos sin imagen dentro de conversaciones mixtas, con baja huella de memoria.
- Aplicaciones de accesibilidad (descripción de escenas): un modelo de 399,3 M fusionados ocupa menos de 500 MB en int8, por lo que puede ejecutarse en tiempo real en dispositivos de gama alta para describir imágenes a personas con discapacidad visual.
- Asistente embebido en aplicaciones de campo (inspección industrial, sanidad): el despliegue offline con MNN 3.6.2 permite funciona en entornos sin conectividad, analizando fotografías y respondiendo en chino o inglés sin depender de servicios externos.
- Integración en pipelines de escritorio con llama.cpp: la versión GGUF Q4_K_M (223 MB) más el mmproj Q8_0 (92 MB) permite análisis de imágenes locales en equipos sin GPU dedicada mediante el fork con soporte libmtmd.
- Evaluación de investigaciones sobre VLM compactos: al ser Apache-2.0 y tener pesos en safetensors sin fusionar, es utilizable como línea base para experimentos de adaptación LoRA en modelos de menos de 0,5B.

## Benchmarks y rendimiento

Evaluaciones sobre el 100% de los splits oficiales, en Apple Silicon MPS con bfloat16 y decodificación greedy.

| Benchmark | Tamano del split | Metrica oficial | v1.0-preview (590K) | v1.0 (1,50M Soup) | Ganancia |
|---|---|---|---|---|---|
| DocVQA (val) | 5.349 | ANLS oficial ICDAR (puntuacion raw) | 32,88 % (26,84 %) | 42,71 % (35,92 %) | +9,83 % |
| MMBench-CN (dev) | 4.329 | Gen Acc (4x CircularEval / LP) | 39,34 % (13,60 %) | 47,24 % (23,75 % / 32,34 %) | +7,90 % (+10,15 % circ) |
| OCRBench (test) | 1.000 | Subtask-Aware (pts) | 27,30 % (273) | 34,30 % (343) | +7,00 % |
| AI2D (test) | 3.088 | Gen / LP Acc | ~28,0 % (n=100) | 34,07 % / 28,50 % | +6,07 % |
| TextVQA (val) | 5.000 | EvalAI 10 anotadores LOO | 39,63 % | 43,56 % | +3,93 % |
| POPE | no disponible | F1 macro | 78,25 | 79,40 | +1,15 |

Los benchmarks multimodales suman 34.567 elementos. Existen además 5 benchmarks de texto puro (7.194 elementos) evaluados con eval_llm_retention.py --full, pero sus resultados numéricos no aparecen en la información disponible. No se han publicado comparaciones directas con otros modelos en la información proporcionada.

## Requisitos de hardware

- Inferencia con safetensors sin fusionar (198 MB en disco): requiere cargar el backbone de 310 M por separado; perfil de memoria aproximado de 1-2 GB en FP32 y menos de 1 GB en bfloat16.
- Paquete MNN int8_512 (~401 MB): recomendado para iOS; validado en iPhone 17 Pro con MNN 3.6.2 y 9 turnos continuos sin conexión.
- Paquete MNN int4_384 (~258 MB): opción ultracompacta con cuatro buckets visuales para dispositivos con menos memoria.
- GGUF Q4_K_M (223 MB) + mmproj Q8_0 (92 MB): cabe en cualquier equipo x86 o Apple Silicon con más de 1 GB de memoria; el soporte de imagen requiere el fork Hippo0x0/llama.cpp@feature/pocket-vl-mtmd o aplicar el parche llama_cpp_pocketvl.patch.
- GPU de servidor (A100, H100): no ha sido evaluado con esos aceleradores en la información disponible.
- Probado en Apple Silicon con MPS y bfloat16 (PyTorch 2.16.0, sin glitches de MPS).
- Latencia y throughput: no disponibles; el vídeo demo de 9 turnos en iPhone 17 Pro dura 61,7 s con el paquete int8_512, lo que da una referencia cualitativa de uso interactivo, aunque no se documenta el throughput por token.
- Opciones de despliegue: MNN 3.6.2 (iOS), llama.cpp (fork con libmtmd), Gradio Web UI local con PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue edge | Notas |
|---|---|---|---|---|---|
| MNN-Pocket-0.3B-VL | 413,7 M (399,3 M fusionados) | 32K | Apache-2.0 | MNN iOS, GGUF | Bilingue zh/en, OCR y DocVQA |
| MNN-Pocket-0.3B (base) | 310,0 M | 32K | Apache-2.0 | MNN | Solo texto; no es multimodal |
| Otros VLM <0,5B | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

No hay en la información proporcionada benchmarks comparativos frente a alternativas de la misma categoría (p. ej. otros VLM por debajo de 500 M); se recomienda verificar directamente contra PaliGemma, SmolVLM o MobileVLM antes de decidir en producción.

## Limitaciones y advertencias

- Tamaño reducido: 399,3 M de parámetros implica un techo de rendimiento objetivo (DocVQA 42,71%, OCRBench 34,30%), insuficiente para tareas de precisión documental exigente.
- El Model Soup y el dataset de 1,50 M de muestras con control estricto de deduplicación reducen pero no eliminan el riesgo de alucinación; POPE F1 de 79,40 indica una tasa de falsos positivos no despreciable.
- Fusionar el LoRA visual (model_merged.safetensors) degrada la generación libre de texto: traducción, formato estricto y chat multi-turno puramente textual. Para ese uso hay que mantener los pesos sin fusionar con vlm.set_lora_enabled(False) en turnos de texto.
- La inferencia de imagen con llama.cpp estándar no funciona; requiere el fork parcheado o aplicar llama_cpp_pocketvl.patch.
- Idiomas limitados a chino e inglés; no se documenta soporte de castellano ni otros idiomas.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad del dato ni sobre cumplimiento legal en dominios regulados.
- Contexto de 32K anunciado para el backbone; el comportamiento real del VLM con imágenes grandes y muchos turnos no está documentado en la información disponible.
- Los paquetes MNN requieren MNN 3.6.2 o superior y, para int4_384, aceptar cuatro buckets visuales fijos que pueden penalizar imágenes de aspecto minoritario.

## Enlaces

- Hugging Face: https://huggingface.co/Hippo0x0/MNN-Pocket-0.3B-VL
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Repositorio GitHub: https://github.com/Hippo0x0/MNN-Pocket-0.3B-VL
- Guia de build iOS: https://github.com/Hippo0x0/MNN-Pocket-0.3B-VL/blob/main/ios/README.md
- Guia de inicio rapido (PyTorch/Gradio/iOS): https://github.com/Hippo0x0/MNN-Pocket-0.3B-VL#quickstart-pytorch-gradio--ios
- Fork de llama.cpp con soporte multimodal: https://github.com/Hippo0x0/llama.cpp/tree/feature/pocket-vl-mtmd
- Parche GGUF: https://huggingface.co/Hippo0x0/MNN-Pocket-0.3B-VL/blob/main/gguf/llama_cpp_pocketvl.patch
- Guia GGUF: https://huggingface.co/Hippo0x0/MNN-Pocket-0.3B-VL/blob/main/gguf/README.md
- Guia MNN: https://huggingface.co/Hippo0x0/MNN-Pocket-0.3B-VL/blob/main/mnn/README.md
- Demo en video iPhone 17 Pro: https://huggingface.co/Hippo0x0/MNN-Pocket-0.3B-VL/resolve/main/Pocket-VL-v1.0-iPhone17Pro-9Turns.mp4
- Codificador visual: https://huggingface.co/google/siglip2-base-patch16-naflex
