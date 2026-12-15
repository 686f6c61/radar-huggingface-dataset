# Hippo0x0/MNN-Pocket-0.3B-VL

## Resumen

MNN-Pocket-0.3B-VL es una adaptación multimodal (visión-lenguaje) de código abierto del modelo de lenguaje taobao-mnn/MNN-Pocket-0.3B (310M parámetros), desarrollada por el usuario Hippo0x0. Combina un codificador visual SigLIP2-NaFlex (85,8M parámetros, congelado solo parcialmente) con el backbone LLM congelado mediante adaptadores LoRA (r=32, α=32), alcanzando unos 412M parámetros totales. El objetivo es ofrecer percepción visual bilingüe (chino/inglés) en dispositivos de borde (edge AI), con soporte para OCR de escenas naturales, preguntas y respuestas sobre imágenes y conmutación a modo texto puro sin degradación.

La propuesta técnica más destacable es su doble modo de funcionamiento: en turnos de texto puro (`image=None`), el sistema desactiva los 196 adaptadores LoRA y utiliza los pesos base congelados al 100%, logrando una degradación matemáticamente nula (0,00% de deriva) respecto al modelo base. En turnos multimodales, los LoRA se activan automáticamente. Está publicado bajo licencia Apache-2.0 y se distribuye en formato safetensors, con una versión ligera de adaptadores (198 MB) y una versión fusionada de archivo único (860 MB).

El modelo se encuentra en estado de vista previa de investigación (v1.0-preview), entrenado con aproximadamente 1,1M de muestras en 4.610 pasos sobre Apple Silicon MPS, y está orientado a despliegue en dispositivos con recursos limitados más que a competición en benchmarks de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM: SigLIP2-NaFlex (vision encoder) + proyector NaFlexPixelShuffle + LLM Qwen3 (28L × 896d) con LoRA |
| Parámetros totales | ~412M (85,8M visión + 3,56M proyector + 310M LLM + 12,65M LoRA) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens (heredada del backbone Qwen3) |
| Tipos de cuantización | No disponible (pesos en bfloat16/FP32 master; no se documentan cuantizaciones GGUF/AWQ) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors de 198 MB con LoRA; model_merged.safetensors de 860 MB fusionado) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de visión-lenguaje estándar de tres componentes. El codificador visual es google/siglip2-base-patch16-naflex (12 capas, 85,8M parámetros), completamente descongelado y con soporte nativo de relación de aspecto dinámica (NaFlex), lo que permite preservar proporciones originales como capturas móviles 9:16, terminales 16:9 o documentos A4. El proyector NaFlexPixelShuffleProjector (3,56M parámetros) aplica un pixel shuffle 2×2, un MLP GELU de 2 capas con RMSNorm y tokens especiales 2D (`image_newline` y `tile_sep`) para el bucketing AnyRes. El backbone LLM es taobao-mnn/MNN-Pocket-0.3B (Qwen3 de 28 capas y dimensión 896, 310M parámetros), que permanece 100% congelado, y sobre él se aplican adaptadores LoRA (r=32, α=32, dropout=0,05) en las proyecciones q/k/v/o/gate/up/down (12,65M parámetros entrenables).

El entrenamiento se realizó en dos fases: Stage-V1 con ~520K imágenes de alineación y Stage-V2/V3/ZH-OCR con ~590K muestras multimodales de SFT, totalizando 1 época y 4.610 pasos sin NaN, con planificación I.I.D. determinista por offsets de bytes en archivos .npz. Se entrenó íntegramente en Apple Silicon MPS con precisión bfloat16 y decodificación greedy. Entre las innovaciones destacadas figuran el guardia de repetición OCR con exención de dígitos (evita la eliminación silenciosa de dígitos por tokenización BPE individual, por ejemplo 2026 → 206) y el conmutador LoRA que garantiza texto puro bit-exacto.

## Capacidades

- Generación de texto y razonamiento en chino e inglés.
- Comprensión de imágenes con relación de aspecto dinámica (NaFlex-AnyRes) y bucketing.
- OCR de escenas naturales, documentos y gráficos (DocVQA, ChartQA, TextVQA, OCRBench).
- Respuesta visual a preguntas (VQA) bilingüe.
- Conmutación dual-mode: texto puro sin degradación (LoRA desactivado) y multimodal con LoRA activo.
- Guardia anti-alucinación con rechazo explícito (refusal) en casos sin evidencia visual.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades de visión: sí (image-text-to-text). Audio: no disponible.

## Casos de uso

- OCR en dispositivos móviles: el modelo procesa capturas de pantalla 9:16 y documentos A4 sin recortar gracias a NaFlex-AnyRes, extrayendo texto de escenas naturales con un 56,0% en texto de escena regular (OCRBench 0-200), adecuado para apps de escaneo offline.
- Asistencia visual bilingüe en el borde: preguntas y respuestas sobre imágenes en chino e inglés con un modelo de ~412M parámetros que cabe en dispositivos con poca VRAM, útil para aplicaciones de accesibilidad o traducción de carteles.
- Análisis de documentos y gráficos: con 26,0% en DocVQA y 24,5% en ChartQA, puede emplearse como extractor preliminar de tablas y gráficos en pipelines de digitalización con verificación humana posterior.
- Chat de texto puro sin degradación: al desactivar LoRA en turnos sin imagen, el modelo reproduce bit-exactamente el backbone MNN-Pocket-0.3B (55,2 tok/s en Apple Silicon MPS), adecuado para asistentes conversacionales que alternan texto e imagen.
- Filtrado anti-alucinación en producción: el modo refusal permite rechazar preguntas sobre imágenes sin evidencia visual, reduciendo respuestas inventadas en sistemas de atención automatizada.
- Despliegue en edge AI y prototipado: el paquete LoRA de 198 MB y la versión fusionada de 860 MB permiten integrar el modelo en entornos con memoria limitada (móviles, SBC, portátiles) mediante PyTorch y safetensors.
- Investigación reproducible: el entrenamiento documentado (4.610 pasos, <100 Colab CU, planificación determinista) sirve como referencia para adaptaciones VLM de bajo coste sobre backbones pequeños.

## Benchmarks y rendimiento

Resultados publicados en la model card (step 4.610, Apple Silicon MPS, bfloat16, greedy):

| Benchmark | Split / tamaño | v0.1 (576 single-frame) | v1.0-preview (AnyRes) | Delta |
|---|---|---|---|---|
| OCRBench | Full test (1.000) | 16,3% | 27,1% (texto regular 0-200: 56,0%) | +10,8% |
| MMStar | Full val (1.500) | 29,87% (gen) | 29,47% (gen) / 27,13% (lp) | -0,40% |
| MMBench-CN | dev (n=500) | 43,4% (lp) / 39,2% (gen) | 30,4% (lp) / 25,4% (gen) | -13,0% |
| TextVQA | val (n=200) | 21,0% (n=100) | 40,67% | +19,7% |
| DocVQA | val (n=200) | 2,0% (n=100) | 26,0% | +24,0% |
| ChartQA | test (n=200) | 3,0% (n=100) | 24,5% | +21,5% |
| POPE | test (n=200) | 61,0% / F1 66,1 | 63,5% / F1 68,7 | +2,5% / +2,6 F1 |

Retención de texto puro (base vs v1.0-preview):

| Modo | C-Eval (n=195) | ARC-Easy (n=500) | HellaSwag (n=500) |
|---|---|---|---|
| Adapter Mode (LoRA-OFF) | 24,10% (exacto base) | 41,00% (exacto base) | 32,80% (exacto base) |
| Merged Single-File | 29,74% (+5,64%) | 46,80% (+5,80%) | 35,80% (+3,00%) |

## Requisitos de hardware

- VRAM estimada: el paquete LoRA de 198 MB más el backbone base (310M) y SigLIP2 (85,8M) en bfloat16 requiere aproximadamente 1-2 GB de VRAM para inferencia; la versión fusionada (860 MB) ronda 1,5-2,5 GB.
- GPU recomendadas: Apple Silicon (MPS, entorno de entrenamiento y referencia con 55,2 tok/s en texto puro), GPUs consumer con >=4 GB VRAM (RTX 3060, RTX 4060, RTX 4090) y GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: sí, en cualquier GPU con >=4 GB VRAM; también en dispositivos de borde (edge AI) por su tamaño reducido.
- Opciones de despliegue: PyTorch (torch>=2.4) con transformers>=4.51.0, safetensors y pillow; scripts incluidos chat_vlm.py y demo_cases/run_showcase.py. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la documentación.
- Latencia y throughput: 55,2 tok/s en texto puro sobre Apple Silicon MPS (bfloat16, greedy). No se documentan cifras para multimodal ni para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MNN-Pocket-0.3B-VL (este) | ~412M (85,8M visión + 310M LLM + 12,65M LoRA) | 32K | Apache-2.0 | VLM bilingüe zh/en, edge AI, modo texto sin degradación |
| taobao-mnn/MNN-Pocket-0.3B (base) | 310M | 32K | No disponible | Solo texto; base congelada del VLM |
| SigLIP2-base-patch16-naflex | 85,8M | No aplica | No disponible | Codificador visual usado como componente |
| Otros VLM pequeños (p. ej. SmolVLM, Qwen2-VL-0.5B) | No disponible en la información | No disponible | No disponible | Alternativas de categoría similares; sin datos comparativos proporcionados |

No se dispone de comparativas directas con modelos de la misma categoría en la información suministrada; la única referencia cuantitativa es la evolución interna v0.1 → v1.0-preview.

## Limitaciones y advertencias

- Estado v1.0-preview: es una vista previa de investigación, no un modelo validado para producción; el autor declara explícitamente su alcance limitado.
- Rendimiento modesto en benchmarks: OCRBench 27,1%, MMStar ~29%, MMBench-CN 30,4% (lp) / 25,4% (gen); MMBench-CN empeora -13,0% respecto a v0.1.
- Idiomas limitados a chino e inglés; no hay soporte documentado de otros idiomas.
- Riesgo de alucinación: aunque incluye modo refusal, el POPE F1 de 68,7 indica margen de mejora en fidelidad visual.
- Sesgos conocidos: no documentados explícitamente; al entrenarse con datos zh/en puede heredar sesgos de esas distribuciones.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y SigLIP2 tienen sus propias condiciones que deben verificarse (no disponibles en la información).
- El modo fusionado (model_merged.safetensors) degrada ligeramente el texto abierto (respuestas más cortas por sesgo de brevedad VQA) y no es bit-exacto en texto puro.
- La cuantización no está documentada; el despliegue en hardware muy limitado puede requerir conversión manual.
- Solo 1 descarga y 0 likes en el momento de la consulta: ecosistema y validación comunitaria mínimos.

## Enlaces

- Hugging Face: https://huggingface.co/Hippo0x0/MNN-Pocket-0.3B-VL
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Codificador visual: https://huggingface.co/google/siglip2-base-patch16-naflex
