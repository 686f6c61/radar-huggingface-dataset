# inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1

## Resumen
Uni-Merge-Qwen3.5-9B-DomainMix-16in1 es un modelo multimodal (image-text-to-text) de 9B parámetros desarrollado por inclusionAI, creado fusionando 16 especialistas de código abierto (10 generales y 6 verticales) derivados del checkpoint base Qwen/Qwen3.5-9B. La fusión se realiza mediante la técnica CalibFlow ($\lambda_{gen}=1.0$, 2-Pass), sin reentrenamiento ni sobrecarga adicional en inferencia, produciendo un único modelo en `bfloat16`.

El objetivo es consolidar en un solo modelo capacidades de razonamiento matemático, generación de código, OCR, agentes GUI, razonamiento espacial, dominio sanitario, comercio electrónico, traducción multilingüe e IA encarnada, sin necesidad de mantener 16 despliegues separados. Las mejoras declaradas frente al modelo base incluyen MATH-500 (51.2 → 81.0), GSM8K (69.8 → 95.4), MMLU (67.2 → 84.6) y LiveCodeBench (26.9 → 38.3).

El modelo está publicado bajo licencia Apache 2.0, con pesos en safetensors (BF16) y compilaciones oficiales GGUF (`Q8_0`, `Q4_K_M` y `mmproj-F16.gguf`) listas para `llama.cpp`, Ollama y LM Studio. Su relevancia actual radica en demostrar que la fusión de especialistas multimodales puede superar al modelo base en múltiples dominios sin coste adicional de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Qwen/Qwen3.5-9B; tag `qwen3_5`) |
| Parametros totales | 9B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (se menciona evaluación "16K Thinking" en benchmarks, no la ventana máxima oficial) |
| Tipos de cuantizacion | BF16 (pesos raíz), GGUF `Q8_0`, GGUF `Q4_K_M`, `mmproj-F16.gguf` |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
El modelo no se entrena desde cero: es el resultado de una fusión de modelos (model merging) sobre el checkpoint Qwen/Qwen3.5-9B. Se combinan 16 especialistas, todos ellos fine-tunes del mismo checkpoint base, lo que garantiza compatibilidad de pesos para la fusión. La técnica empleada es CalibFlow en configuración de 2 pases y $\lambda_{gen}=1.0$, descrita en el paper arXiv:2612.38977 y soportada por el kit de herramientas Uni-merge publicado por inclusionAI.

Los 16 especialistas cubren tanto la modalidad de texto (LLM) como la multimodal (MLLM), e incluyen modelos especializados en código y razonamiento (Ornith-1.5-9B), matemáticas y razonamiento (Qwen3.8-9B-Distill), seguimiento de instrucciones (GRPO-ifeval-v0-think-step200), razonamiento general (Qwythos-9B-v2), código (OmniCoder-9B), agentes GUI (Sico-GUI-9B, UI-Mate-9B), OCR (ZoomGain-9B), comercio electrónico (WeMM-Ecom-9B), traducción (Index-Translate-9B), dominio sanitario (HuatuoGPT-3-9B, MedChain-R1-9B), lenguas africanas (AfriqueQwen3.5-9B-50Langs), IA encarnada (RynnBrain1.1-9B) y otros (VISTA-9B, clairic-flash). No se documentan datos de entrenamiento adicionales ni composición del dataset durante la fusión, ya que no hay reentrenamiento implicado. Los detalles concretos de calibración de CalibFlow no se detallan en la información disponible.

## Capacidades
- Generación de texto y razonamiento general, con mejoras declaradas en MMLU (84.63) y BBH (53.78).
- Matemáticas: GSM8K (95.38) y MATH-500 (81.0), evaluadas en modo de "16K thinking" (etiquetas think).
- Generación de código: LiveCodeBench (38.29) y HumanEval+ empleado como benchmark de evaluación.
- Visión y multimodalidad: evaluación en MMStar (70.53), MMMU (60.33) y MMBench-EN (90.60).
- OCR y comprensión de documentos: olmOCR-Bench (50.40) y HR-Bench-4K (78.63).
- Agentes GUI e interacción con interfaces: ScreenSpot-Pro (46.87).
- Razonamiento espacial y perceptual: ZoomBench (51.66), EmbSpatial (81.60).
- Dominio sanitario: capacidades derivadas de HuatuoGPT-3-9B y MedChain-R1-9B (PathVQA 37.30).
- Comercio electrónico: evaluación en Chinese-EcomQA (77.46).
- Traducción multilingüe: FLORES-200 (62.13) y AfriMMLU (50.00).
- Soporte de etiquetas think para modos de razonamiento prolongado.
- Capacidades multilingües en inglés, chino y otros idiomas (tag `multilingual`).
- No se documenta explícitamente soporte de tool calling, function calling ni modos de audio en la información proporcionada.

## Casos de uso
- Razonamiento matemático asistido: el modelo puede resolver problemas de tipo competición (GSM8K y MATH-500) con un salto de +25 a +30 puntos frente al base, útil para evaluar cadenas de razonamiento en modo think.
- Generación de código en pipelines de desarrollo: LiveCodeBench de 38.29 permite usar el modelo como asistente de código en entornos con requisitos de privacidad, ejecutándolo localmente vía GGUF.
- Automatización de tareas GUI: con ScreenSpot-Pro (46.87) y las capacidades heredadas de Sico-GUI y UI-Mate, puede usarse para agentes que localicen y accionen elementos en interfaces.
- Procesamiento OCR y de documentos largos: olmOCR-Bench y HR-Bench-4K soportan extracción de texto y comprensión de documentos con imágenes, adecuado para digitalización de archivos.
- Atención sanitaria asistida: la fusión de HuatuoGPT-3 y MedChain-R1 habilita preguntas médicas y análisis de imágenes clínicas (PathVQA), siempre con supervisión humana por las limitaciones de seguridad.
- Traducción multilingüe: FLORES-200 de 62.13 y cobertura de 50 lenguas africanas (vía AffriqueQwen) permiten traducción multilingüe en planes de despliegue con requisitos de idiomas menos comunes.
- Comercio electrónico: capacidades de WeMM-Ecom permiten descripción de productos y clasificación multimodal en catálogos (Chinese-EcomQA 77.46).
- Razonamiento espacial para robótica o sistemas encarnados: EmbSpatial (81.60) y ZoomBench (51.66) resultan útiles en entornos de percepción de espacio.

## Benchmarks y rendimiento

### Benchmarks generales (Common-8)

| Benchmark | Base | UniMerge | Δ vs Base |
| :--- | ---: | ---: | ---: |
| MMStar | 67.53 | 70.53 | +3.00 |
| MMMU | 57.78 | 60.33 | +2.55 |
| BBH | 52.44 | 53.78 | +1.34 |
| MMBench-EN | 89.90 | 90.60 | +0.70 |
| C-Eval | 77.27 | 77.86 | +0.59 |
| Promedio mejorado Common-8 (5 benchmarks) | 68.98 | 70.62 | +1.64 |

### Benchmarks de especialista

| Categoría | Benchmark | Base | UniMerge | Δ vs Base |
| :--- | :--- | ---: | ---: | ---: |
| LLM General | GSM8K | 69.75 | 95.38 | +25.63 |
|  | MMLU | 67.23 | 84.63 | +17.40 |
| LLM Vertical | AfriMMLU | 41.80 | 50.00 | +8.20 |
|  | FLORES-200 | 60.55 | 62.13 | +1.58 |
| MLLM General | Jev-Decisions | 55.40 | 66.50 | +11.10 |
|  | HR-Bench-4K | 72.62 | 78.63 | +6.01 |
|  | ScreenSpot-Pro | 41.75 | 46.87 | +5.12 |
|  | ZoomBench | 48.70 | 51.66 | +2.96 |
|  | olmOCR-Bench | 49.62 | 50.40 | +0.78 |
| MLLM Vertical | EmbSpatial | 70.40 | 81.60 | +11.20 |
|  | Chinese-EcomQA | 74.57 | 77.46 | +2.89 |
|  | PathVQA | 36.90 | 37.30 | +0.40 |
| 16K Thinking | MATH-500 | 51.20 | 81.00 | +29.80 |
|  | LiveCodeBench | 26.86 | 38.29 | +11.43 |
| Promedio mejorado especialista (14 benchmarks) |  | 54.81 | 64.42 | +9.61 |

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo tiene 9B parámetros; en BF16 se requieren aproximadamente 18-20 GB de VRAM (más margen para activaciones y KV cache). En GGUF Q8_0, ~10 GB; en Q4_K_M, ~6-7 GB. El `mmproj-F16.gguf` añade el consumo del proyector multimodal. No se han publicado cifras oficiales.
- GPU recomendadas para BF16: A100 40GB, H100, RTX 6000 Ada, o cualquier GPU con ≥24 GB (RTX 4090/3090).
- GPU consumer: con cuantización Q4_K_M es posible ejecutar en GPUs de 8GB (RTX 3070/4060 Ti) e incluso en Apple Silicon con 16 GB de memoria unificada. En Q8_0 necesita 12-16 GB.
- Opciones de despliegue: `transformers` (pipeline `image-text-to-text`), `llama.cpp`, Ollama y LM Studio (GGUF oficiales), vLLM y TGI no documentados pero compatibles con safetensors si Qwen3.5 lo está.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Foco | Diferencias frente a UniMerge |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Apache 2.0 | Multimodal general | Base sin fine-tuning de dominio; UniMerge lo supera en los 14 benchmarks de especialista (+9.61 de media) |
| inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1 | 9B | no disponible | Apache 2.0 | 10 especialistas generales | Variante sin los 6 verticales; DomainMix incluye además sanitario, e-commerce, traducción y espacial |
| inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | 4B | no disponible | Apache 2.0 | 16 especialistas | Versión más ligera; requiere menos VRAM pero con menor rendimiento esperado |
| inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | 2B | no disponible | Apache 2.0 | 16 especialistas | Alternativa ultra-compacta para GPUs de gama baja |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 | 0.8B | no disponible | Apache 2.0 | 16 especialistas | Opción para entornos limitados o edge |

No se han publicado comparativas numéricas contra otros modelos de fusión o externos en la información disponible.

## Limitaciones y advertencias
- Riesgo de alucinación inherente a modelos de 9B; no se han publicado análisis específicos de tasa de alucinación.
- Sesgos: el dominio sanitario (PathVQA 37.30) es bajo; no debe usarse sin supervisión para diagnóstico clínico.
- Rendimiento limitado en tareas especializadas muy concretas: PathVQA y olmOCR-Bench tienen márgenes pequeños frente al base (Δ +0.40 y +0.78), lo que sugiere que la fusión no mejora sustancialmente esas áreas.
- Idiomas: el soporte declarado se centra en inglés, chino y multilingüe (incluyendo 50 lenguas africanas); no se detalla cobertura de castellano ni de otras lenguas europeas.
- Longitud de contexto oficial no disponible: la evaluación en "16K Thinking" no equivale a la ventana máxima del modelo.
- El recuento de parámetros y tamaño de pesos no ha sido verificado por el revisor; no inferir VRAM exacta del tamaño del repo (36.6 GB incluye múltiples cuantizaciones).
- Licencia Apache 2.0 permite uso comercial, pero al ser una fusión de 16 modelos derivados, conviene verificar la licencia de cada base_model (todos Apache 2.0 o compatible según los tags, pero no se detalla).
- No se documentan garantías de paridad de comportamiento con los modelos originales en dominios específicos.
- El modelo puede requerir configuración específica para activar el modo de razonamiento (etiquetas think); no se detalla en la información disponible el procedimiento exacto.

## Enlaces
- [Hugging Face: inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1](https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1)
- [Carpeta GGUF](https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1/tree/main/gguf)
- [Página del proyecto Uni-merge](https://www.inclusion-ai.org/Uni-merge/)
- [Kit de herramientas GitHub](https://github.com/inclusionAI/Uni-merge)
- [Paper arXiv:2612.38977](https://arxiv.org/abs/2612.38977)
- [PDF del paper](https://arxiv.org/pdf/2612.38977)
- [Colección Uni-Merge en Hugging Face](https://huggingface.co/collections/inclusionAI/uni-merge)
- [Modelo base Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- [Variante 4B](https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1)
- [Variante 2B](https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1)
- [Variante 0.8B](https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1)
- [Variante General-10in1](https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1)
- Contacto: yelan.lj@antgroup.com, yanhong.sjtu@gmail.com
