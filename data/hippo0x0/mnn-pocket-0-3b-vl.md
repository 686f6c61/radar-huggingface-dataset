# Hippo0x0/MNN-Pocket-0.3B-VL

## Resumen

MNN-Pocket-0.3B-VL es un modelo de vision-lenguaje (VLM) de 0,3B orientado a dispositivos edge, desarrollado por el usuario Hippo0x0 como adaptación multimodal del modelo de texto taobao-mnn/MNN-Pocket-0.3B (310,0M parámetros). Combina un encoder de visión SigLIP2-NaFlex completamente descongelado, un proyector NaFlexPixelShuffleProjector y el LLM base congelado, al que se le añade un adaptador LoRA de 14,34M parámetros.

El modelo resuelve la necesidad de capacidades de imagen-texto en entornos de cómputo reducido: móviles (iOS), dispositivos embebidos y despliegue offline en el propio terminal, con paquetes MNN listos para ejecutar y una versión GGUF compatible con llama.cpp. El contexto del LLM subyacente es de 32.000 tokens.

Es relevante ahora porque su versión v1.0 (pública general, 25 de diciembre de 2026) escala el entrenamiento a 1.498.539 muestras multimodales bilingües chino-inglés y mejora los nueve benchmarks multimodales evaluados frente a la versión preview, manteniendo licencia Apache-2.0 al 100 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: encoder SigLIP2-NaFlex (12 capas) + proyector NaFlexPixelShuffleProjector + LLM Qwen3 (28 capas, dimensión 896) con LoRA |
| Parametros totales | 413,7M sin fusionar / 399,3M fusionado (encoder de visión 85,84M, proyector 3,56M, LLM 310,0M, LoRA 14,34M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens (contexto del LLM base) |
| Tipos de cuantizacion | INT8 e INT4 en paquetes MNN; Q4_K_M y Q8_0 en GGUF |
| Idiomas soportados | Chino (zh) e inglés (en), bilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (sin fusionar y fusionado), GGUF, paquetes MNN (INT8/INT4) |

## Arquitectura y entrenamiento

El modelo sigue un esquema estándar de VLM: un encoder de visión google/siglip2-base-patch16-naflex de 12 capas y 85,84M parámetros, entrenado por completo con maestro en FP32, que preserva la relación de aspecto nativa de la imagen; un proyector NaFlexPixelShuffleProjector de 3,56M parámetros que aplica un shuffle 2×2, un MLP GELU de 2 capas con RMSNorm y tokens espaciales 2D (image_newline y tile_sep); y el LLM base MNN-Pocket-0.3B (Qwen3 de 28 capas, dimensión 896, 32K de contexto) que permanece congelado al 100 %.

Sobre el LLM se aplica LoRA en las capas de atención y MLP (q/k/v/o/gate/up/down) con rango 32, alpha 32 y dropout 0,05, lo que suma 14,34M parámetros entrenables. El entrenamiento de la versión v1.0 utilizó 1.498.539 muestras multimodales estrictamente deduplicadas y auditadas (frente a 590.000 de la preview), con un Model Soup en FP32 sobre cuatro checkpoints (pasos 10.500–11.250), 45 descensos monotónicos consecutivos de val_loss de 1,7580 a 1,1670 y 0 valores NaN.

La arquitectura permite además desactivar dinámicamente el LoRA en turnos de solo texto (set_lora_enabled(False)), de modo que el modelo recupera exactamente el comportamiento de texto del LLM base sin degradación (0,00 %).

## Capacidades

- Generación de texto y comprensión de imágenes (pipeline image-text-to-text).
- Preguntas y respuestas sobre documentos, OCR y extracción de texto en imágenes.
- Comprensión de gráficos e infografías (ChartQA, InfoVQA, DocVQA).
- Razonamiento visual y respuesta a preguntas de diagramas científicos (AI2D).
- Capacidades multilingües bilingües chino e inglés.
- Conversación multi-turno (probada en demo de 9 turnos continuos offline en iPhone 17 Pro).
- Modo de solo texto con degradación nula respecto al LLM base al desactivar LoRA.
- Soporte nativo de relación de aspecto dinámica en imágenes mediante SigLIP2-NaFlex.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Lectura de documentos en móvil: extracción y respuesta a preguntas sobre documentos capturados con la cámara del iPhone, aprovechando la ventana de 32.000 tokens y el despliegue MNN INT8 de ~401 MB offline.
- Asistente de accesibilidad en dispositivos: describir escenas u objetos leídos de la cámara mediante la inferencia local con MNN INT4 de ~258 MB, sin conexión a red.
- Procesamiento OCR en edge: extracción de texto en recibos, etiquetas o formularios en inglés y chino (OCRBench 34,30 %), cuantificado a INT4 para dispositivos con poca memoria.
- Automatización del hogar con imágenes: integración en aplicaciones iOS que envían capturas a un servidor local llama.cpp (GGUF Q4_K_M + mmproj Q8_0) para clasificar situaciones visuales.
- Soporte en aplicaciones de mensajería: responder a preguntas sobre imágenes recibidas en un chat bilingüe zh/en con el modelo fusionado (399,3M) desplegado en una GPU consumer.
- Análisis de gráficos en cuadros de mando: interpretación de gráficos y tablas para resumir información (ChartQA 43,80 % en modo relajado), usando el paquete MNN INT8 en un dispositivo montado en cabina o kiosco.
- Penalización de falsas alucinaciones sobre objetos: verificación de la presencia de objetos en imágenes (POPE Macro F1 79,40), útil en sistemas de control de inventario con cámaras fijas.

## Benchmarks y rendimiento

Evaluaciones realizadas sobre splits completos oficiales con Apple Silicon MPS en bfloat16 y decodificación greedy (34.567 elementos multimodales y 7.194 de texto puro). Comparativa entre la versión preview (590K muestras) y v1.0 (1,50M con soup):

| Benchmark | Tamano split | Metrica oficial | v1.0-preview | v1.0 |
|---|---|---|---|---|
| DocVQA (val) | 5.349 | ANLS oficial (bruto) | 32,88 % (26,84 %) | 42,71 % (35,92 %) |
| MMBench-CN (dev) | 4.329 | Gen Acc (4× CircularEval / LP) | 39,34 % (13,60 %) | 47,24 % (23,75 % / 32,34 %) |
| OCRBench (test) | 1.000 | Subtask-aware (pts) | 27,30 % (273) | 34,30 % (343) |
| AI2D (test) | 3.088 | Gen / LP Acc | ~28,0 % (n=100) | 34,07 % / 28,50 % |
| TextVQA (val) | 5.000 | EvalAI 10 anotadores LOO | 39,63 % | 43,56 % |
| MMStar (val) | 1.500 | MCQ bilingüe (Gen / LP) | 29,07 % / 27,07 % | 30,53 % / 27,47 % |
| InfoVQA (val) | 2.801 | ANLS oficial (bruto) | ~12,8 % (n=100) | 14,10 % (9,69 %) |
| ChartQA (test) | 2.500 | Relaxed @5 % (Aug / Human) | 43,12 % (62,6 % / 23,6 %) | 43,80 % (64,8 % / 22,8 %) |
| POPE (3 splits) | 9.000 | Macro Gen / Macro F1 | 76,82 % / 78,25 | 75,92 % / 79,40 |

Desglose parcial de OCRBench (343/1000): Regular Text 78,0 % (+12 %), Artistic Text 68,0 % (el resto no consta en la información disponible).

## Requisitos de hardware

- VRAM estimada para inferencia: los tamaños de artefacto publicados son 401 MB (MNN INT8), 258 MB (MNN INT4), 315 MB (GGUF Q4_K_M + mmproj Q8_0), 198 MB (safetensors sin fusionar) y 860 MB (safetensors fusionado). Evaluación del modelo completa (399,3M) en bfloat16 en torno a 0,8 GB de pesos; no se especifican picos de VRAM.
- GPU recomendadas: no disponibles explícitamente. La evaluación se realizó en Apple Silicon MPS; el despliegue móvil probado es en iPhone 17 Pro con MNN 3.6.2.
- Cabida en GPU consumer: sí; por tamaño (0,3–0,4B parámetros) cualquier GPU con 2–4 GB de memoria puede ejecutarlo, pero no hay datos específicos de rendimiento en RTX 4090 u otras.
- Opciones de despliegue: MNN (>=3.6.2) para iOS, llama.cpp (libmtmd) con GGUF, PyTorch con safetensors. vLLM, Ollama y TGI: no disponibles en la información proporcionada.
- Latencia y throughput: no disponibles; la demo en iPhone 17 Pro muestra 9 turnos continuos en 61,7 s de vídeo sin métricas publicadas.

## Comparativa con modelos similares

| Modelo | Arquitectura / materiales | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MNN-Pocket-0.3B-VL | SigLIP2-NaFlex + Qwen3 28L + LoRA | 413,7M sin fusionar / 399,3M fusionado | 32.000 | Apache-2.0 | Modelo evaluado; benchmarks de tabla de arriba |
| MNN-Pocket-0.3B (base) | Qwen3 28L×896 | 310,0M | 32.000 | No disponible en la información | LLM base; solo texto |
| Alternativas de 0,3B VLM | No disponible | No disponible | No disponible | No disponible | No constan modelos comparables en la información proporcionada |

No se dispone de modelos comparables de la misma categoría (VLM edge de ~0,3B) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no disponibles explícitamente; la ductilidad bilingüe zh/en puede producir respuestas en un idioma distinto al esperado y los sesgos del corpus se trasladan.
- Riesgo de alucinación: POPE presenta 75,92 % de precisión Generativa y Macro F1 79,40, lo que indica que un 20 % de falsos positivos/negativos en detección de objetos; en OCRBench la puntuación global es 34,30 %, lejos de alta fiabilidad.
- Limitación de idioma: solo chino e inglés; castellano y otras lenguas no constan como soportadas.
- Limitación de hardware: el tamaño reducido (0,3B) implica un rendimiento bajo en razonamiento complejo y matemáticas visuales (AI2D 34,07 %).
- Licencia: Apache-2.0 permite uso comercial sin restricciones adicionales; sin embargo, el modelo base taobao-mnn/MNN-Pocket-0.3B debe verificarse su licencia y la del encoder google/siglip2-base-patch16-naflex (Apache-2.0 en el repositorio, según la tarjeta).
- Caveat de producción: la calidad de INT4 (paquete mnn/int4_384) no está cuantificada frente a INT8; los resultados de benchmarks fueron a bfloat16 sin cuantizar.
- Repositorio: 3,8 GB, 122 descargas y 1 like; el alcance de parámetros está sin verificar según la ficha.
- La demo en iPhone usa una versión de MNN 3.6.2 concreta; versiones anteriores pueden no cargar los paquetes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hippo0x0/MNN-Pocket-0.3B-VL
- Repositorio GitHub: https://github.com/Hippo0x0/MNN-Pocket-0.3B-VL
- Espacio interactivo: https://huggingface.co/spaces/Hippo0x0/MNN-Pocket-0.3B-VL
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Encoder de visión: https://huggingface.co/google/siglip2-base-patch16-naflex
- Vídeo demo: Pocket-VL-v1.0-iPhone17Pro-9Turns.mp4 (relativa al repositorio del modelo)
- README MNN: mnn/README.md (relativo al repositorio del modelo)
- README GGUF: gguf/README.md (relativo al repositorio del modelo)
