# inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1

## Resumen

Uni-Merge-Qwen3.5-4B-General-10in1 es un modelo multimodal (image-text-to-text) de tipo fusionado, desarrollado por inclusionAI (Ant Group), que combina diez especialistas abiertos de 4B parámetros derivados del mismo checkpoint base, Qwen/Qwen3.5-4B. La fusión se realiza con CADS-Flow, una técnica de model merging que no requiere reentrenamiento ni añade sobrecoste de inferencia. El resultado es un único modelo en bfloat16 que concentra capacidades de LLM y MLLM en un único paquete.

La relevancia del modelo radica en la mejora reportada frente a su base: +30,0 puntos en MATH-500 (50,4 a 80,4), +23,4 en MMLU (57,0 a 80,3), +20,2 en MMMU (40,4 a 60,7) y +18,9 en GSM8K (75,4 a 94,2). Todo ello manteniendo un tamaño de 4B parámetros, lo que permite desplegarlo en hardware de consumo y en cuantizaciones GGUF oficiales.

El modelo está pensado para tareas de razonamiento, código, matemáticas, OCR, parsing de documentos, GUI grounding y razonamiento espacial, en inglés y chino.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B; no se especifican detalles internos adicionales |
| Parametros totales | 4B (heredado del checkpoint base Qwen3.5-4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (se menciona una evaluación "16K Thinking" para razonamiento) |
| Tipos de cuantizacion | BF16 (raíz), GGUF Q8_0, GGUF Q4_K_M con imatrix; mmproj-F16.gguf para componentes de visión |
| Idiomas soportados | en, zh |
| Licencia | other (licencia personalizada; consultar términos del repositorio) |
| Formato de pesos | safetensors (BF16) y GGUF (Q8_0, Q4_K_M, mmproj-F16) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una fusión de pesos de diez especialistas construidos sobre el mismo base Qwen/Qwen3.5-4B, cinco de ellos LLM y cinco MLLM. Entre los especialistas fusionados están ccore/Qwen3.5-4B-3D-Coder (código 3D), empero-ai/Qwen3.8-4B-Distill (matemáticas y razonamiento), h2oai/h2o-lightning-4b (salida estructurada), TokenRhythm/NeoHorse-1-4B (tool use y código), occ-ai/OCC-4B (código), llamaindex/OCRia-1 y lightonai/LightOnOCR-3-4B (OCR de documentos), numind/NuExtract3 (extracción de documentos), tencent/WePocketModel1.0-4B (GUI grounding y OCR) e inclusionAI/ZoomGain-4B (razonamiento espacial).

La técnica de fusión, CADS-Flow, se describe en el paper arXiv:2612.38977. El autor destaca que la fusión no implica reentrenamiento ni sobrecoste de inferencia, y reporta porcentajes de retención y absorción por categoría (por ejemplo, retención del 113,73 % en el conjunto Common-8, que parte de una puntuación de 68,95). No se detalla en la información disponible la composición exacta del dataset de entrenamiento de los especialistas ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general (MMLU, BBH, ARC-Challenge).
- Razonamiento matemático avanzado, evaluado en MATH-500 y GSM8K.
- Generación y comprensión de código (HumanEval+, LiveCodeBench en modo 16K thinking).
- Comprensión multimodal de imágenes: MMMU, MMStar, MMBench-EN, HallusionBench.
- OCR y parsing de documentos (olmOCR-Bench, NuExtract3 para extracción estructurada).
- GUI grounding (ScreenSpot-Pro) orientado a entornos de interfaz gráfica.
- Razonamiento espacial y de alta resolución (ZoomBench, vstar, HR-Bench-4K).
- Generación de salida estructurada (Jev-Decisions) y tool use / function calling con la variante NeoHorse.
- Modo de razonamiento con contexto de 16K ("16K Thinking"), reflejado en las etiquetas think de la model card.
- Soporte multilingüe limitado a inglés y chino.

## Casos de uso

- Procesamiento de documentos en producción: el modelo puede extraer campos estructurados de facturas, contratos y formularios combinando las capacidades de LightOnOCR-3-4B, NuExtract3 y OCRia-1 fusionadas, lo que permite sustituir pipelines de OCR + extracción por un único modelo de 4B.
- Agentes GUI automatizados: el grounding de WePocketModel1.0-4B permite integrar el modelo en automatizaciones que interpretan pantallas (ScreenSpot-Pro) y generan acciones clic/typing sobre aplicaciones.
- Asistente de código y matemáticas integrado en IDEs: la mejora en HumanEval+ y MATH-500 (+30,0) lo hace viable como backend local para autocompletado, corrección de código y resolución de problemas matemáticos sin enviar datos a la nube.
- Atención al cliente con entrada visual: el modelo acepta imágenes de tickets, capturas y documentos en una conversación multi-turno; el contexto de 16K en modo thinking permite razonamiento extendido sobre la entrada.
- Razonamiento espacial para apps industriales o de robótica: ZoomGain-4B aporta mejora en ZoomBench y vstar, útil para inspección visual de alta resolución y comprensión de disposiciones espaciales.
- Evaluación y benchmarking interno: el modelo sirve como baseline compacto de referencia para comparar nuevas técnicas de merging o fine-tuning sobre Qwen3.5-4B sin necesitar GPUs de gama alta.
- Despliegue en local para desarrolladores: al estar en GGUF Q4_K_M y Q8_0 con mmproj-F16, puede ejecutarse con llama.cpp, Ollama o LM Studio en un portátil o estación de trabajo de consumo.

## Benchmarks y rendimiento

| Benchmark | Base | UniMerge | Δ vs Base |
|---|---:|---:|---:|
| MMMU | 40,44 | 60,67 | +20,23 |
| BBH | 48,89 | 67,41 | +18,52 |
| HallusionBench | 66,14 | 74,03 | +7,89 |
| C-Eval | 69,69 | 74,52 | +4,83 |
| ARC-Challenge | 90,78 | 93,69 | +2,91 |
| MMBench-EN | 87,50 | 90,20 | +2,70 |
| MMStar | 65,87 | 68,07 | +2,20 |
| Promedio Common-8 (7 benchmarks) | 67,04 | 75,51 | +8,47 |
| MMLU | 56,98 | 80,35 | +23,37 |
| GSM8K | 75,36 | 94,24 | +18,88 |
| Jev-Decisions | 56,00 | 70,80 | +14,80 |
| ZoomBench | 46,56 | 52,96 | +6,40 |
| olmOCR-Bench | 44,51 | 48,87 | +4,36 |
| vstar | 79,58 | 81,68 | +2,10 |
| HR-Bench-4K | 72,62 | 74,25 | +1,63 |
| MATH-500 (16K Thinking) | 50,40 | 80,40 | +30,00 |
| LiveCodeBench (16K Thinking) | 28,00 | 33,71 | +5,71 |
| Promedio specialist (9 benchmarks) | 56,67 | 68,58 | +11,92 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 10-12 GB incluyendo overhead de activaciones; el repo pesa 17,6 GB por incluir BF16 y las variantes GGUF.
- VRAM estimada en GGUF Q8_0: en torno a 5-6 GB; en Q4_K_M: en torno a 3 GB más el mmproj-F16 para visión.
- GPU recomendadas: RTX 4090, RTX 3090, L40S, A100 40/80 GB o H100; cabe también en GPUs de consumo con 8-12 GB como RTX 4070 o RTX 3060 12 GB en cuantización Q4_K_M.
- Opciones de despliegue: transformers (librería oficial), llama.cpp, Ollama, LM Studio y servidores compatibles con endpoints (tag "endpoints_compatible").
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Comentario |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-4B-General-10in1 | 4B | 16K en modo thinking (no confirmado global) | other | Modelo fusionado multimodal con mejoras amplias frente a base |
| Qwen/Qwen3.5-4B | 4B | no disponible | no disponible | Checkpoint base; sirve de referencia y todas las mejoras se miden frente a él |
| Uni-Merge-Qwen3.5-9B-General-10in1 | 9B | no disponible | other | Misma receta de merging en una escala superior del mismo base |
| Uni-Merge-Qwen3.5-2B-General-10in1 | 2B | no disponible | other | Variante reducida para hardware más limitado |

## Limitaciones y advertencias

- Licencia "other": los términos son personalizados y deben revisarse antes de uso comercial; no se especifica si permite redistribución o uso en productos.
- Cobertura lingüística limitada a inglés y chino; no hay datos de rendimiento en castellano ni en otros idiomas.
- Al ser un modelo fusionado (no entrenado con RLHF propio), el riesgo de alucinación se mantiene similar al del base, aunque las métricas de MMMU y HallusionBench sugieren menor susceptibilidad que el base.
- El contexto efectivo en modo normal no está documentado; solo se indica funcionamiento de 16K en modo thinking.
- Los benchmarks reportados provienen del autor; no hay validación independiente en la información disponible.
- El modelo incorpora capacidades de GUI grounding y OCR que pueden fallar en capturas de baja resolución o fuera de dominio; conviene validar sobre muestras representativas antes de producción.
- El peso del repo (17,6 GB) se debe a incluir BF16 y GGUF; descargar solo la cuantización necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- GGUF: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1/tree/main/gguf
- Paper (arXiv:2612.38977): https://arxiv.org/abs/2612.38977
- PDF: https://arxiv.org/pdf/2612.38977
- GitHub Toolkit: https://github.com/inclusionAI/Uni-merge
- Project Page: https://www.inclusion-ai.org/Uni-merge/
- Colección Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Org inclusioAI: https://huggingface.co/inclusionAI
- Org inclusioAI (GitHub): https://github.com/inclusionAI
- Sitio inclusioAI: https://www.inclusion-ai.org/
- Contacto: yanhong.sjtu@gmail.com
