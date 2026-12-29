# inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1

## Resumen

Uni-Merge-Qwen3.5-4B-DomainMix-16in1 es un modelo multimodal de 4.000 millones de parámetros (etiqueta 4B) obtenido por fusión de pesos de 16 especialistas (10 de propósito general y 6 verticales), todos ellos ajustados a partir del mismo checkpoint base Qwen/Qwen3.5-4B. Lo publica inclusionAI y aplica la técnica CADS-Flow, que combina los modelos sin reentrenamiento ni coste adicional de inferencia.

El problema que resuelve es la consolidación de capacidades: en lugar de desplegar dieciséis especialistas separados (OCR de documentos, código 3D, matemáticas, razonamiento clínico, comercio electrónico, multilingüe africano, etc.), un único checkpoint bfloat16 hereda los dominios de todos ellos manteniendo el coste de un modelo de 4B. Los incrementos reportados sobre la base son sustanciales en tareas que la base resuelve mal: MMLU 57,0 → 83,0 (+26,0), MATH-500 50,4 → 79,0 (+28,6), GSM8K 75,4 → 94,0 (+18,7) y MMMU 40,4 → 56,3 (+15,9).

Es relevante ahora porque demuestra que el model merging guiado deja de ser una técnica de laboratorio y produce un artefacto desplegable con pesos oficiales en safetensors y GGUF cuantizados con imatrix, listo para llama.cpp, Ollama o LM Studio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen3.5 (LLM + proyección de visión), pesos fusionados con CADS-Flow |
| Parámetros totales | Etiqueta 4B; recuento de parámetros no verificado en la información disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (se evalúa con ajuste de 16K en modo thinking) |
| Tipos de cuantización | BF16 (raíz), GGUF Q8_0 y Q4_K_M con imatrix; mmproj-F16.gguf para la torre visual |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe; incluye un experto de 50 idiomas africanos y uno de portugués (BLUEX) |
| Licencia | other |
| Formato de pesos | safetensors y GGUF |
| Pipeline | image-text-to-text |
| Librería | transformers |
| Tamaño del repositorio | 17,6 GB |
| Descargas / likes | 2.010 descargas, 12 likes (a 29-12-2026) |

## Arquitectura y entrenamiento

El modelo no se entrena: se fusiona. Los 16 expertos proceden del mismo punto de partida (Qwen/Qwen3.5-4B), lo que hace sus pesos linealmente aptos para el merge. CADS-Flow es la metodología descrita en el informe técnico arXiv:2612.38977 y combina los tensores de los especialistas en un único conjunto en bfloat16. No hay datos de tokens de entrenamiento porque no existe una fase de entrenamiento propia del modelo fusionado; la composición del dataset es la agregada de los 16 modelos de origen, no detallada en la información proporcionada.

Los especialistas cubren dos modalidades. En text-only: ccore/Qwen3.5-4B-3D-Coder (código y razonamiento 3D), empero-ai/Qwen3.8-4B-Distill (matemáticas y razonamiento), h2oai/h2o-lightning-4b (salida estructurada, evaluado en Jev-Decisions), TokenRhythm/NeoHorse-1-4B (tool use y código), occ-ai/OCC-4B (código y LiveCodeBench a 16K), adidukrembzuai/MedChain-R1-4B (clínico), charcot-ai/crs-4b, YijiaFan/CaPtain-4B, McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 (AfriMMLU) y maritaca-ai/S5-nano (portugués, BLUEX). En multimodal: llamaindex/OCRia-1, lightonai/LightOnOCR-3-4B, numind/NuExtract3, inclusionAI/ZoomGain-4B (ZoomBench), tencent/WePocketModel1.0-4B y tencent/WeMM-Ecom-4B (Chinese-EcomQA).

El detalle comparativo: los resultados indican que la fusión no degrada de forma apreciable la capacidad general mientras añade las verticales. No se documenta la estrategia de RLHF/DPO aplicada; esa información queda en los modelos base e expertos individuales, no en el fusionado.

## Capacidades

- Generación de texto, razonamiento multi-paso y rastreo guiado en modo thinking con presupuesto de tokens (evaluado a 16K: MATH-500 y LiveCodeBench).
- Visión: entrada image-text-to-text con torre visual heredada de los especialistas MLLM, incluido mmproj-F16.gguf para el despliegue GGUF.
- OCR y parseo de documentos: heredado de OCRia-1 y LightOnOCR-3-4B; evaluado en olmOCR-Bench.
- Razonamiento espacial y panorama visual: ZoomBench, EmbSpatial y HR-Bench-4K.
- Código y matemáticas: HumanEval+, LiveCodeBench, GSM8K y MATH-500.
- Tool calling y función de salida estructurada: heredado de NeoHorse-1 y h2o-lightning-4b, evaluado en Jev-Decisions.
- Razonamiento vertical: médico (MedMCQA, VQA-RAD), comercio electrónico chino (Chinese-EcomQA) y mercados africanos y brasileño (AfriMMLU, BLUEX).
- Capacidad multilingüe: inglés, chino y multilingüe en general, con especial foco en lenguas africanas y portugués.
- Modo thinking activable, implícito al revisar los benchmarks de 16K.
- Entrada multimodal con texto e imagen; no se documentan capacidades de audio.

## Casos de uso

- Procesamiento de documentos y digitalización: el modelo ingiere capturas de página y devuelve texto estructurado gracias a los expertos contenido-OCR. Adecuado para facturas, contratos o formularios donde interesa un único modelo que también extraiga datos.
- Agente de escritorio o navegación GUI: el ajuste por ZoomBench y EmbSpatial así como las capacidades de tool calling permiten resolver pasos secuenciales sobre interfaces visuales, con un único peso desplegado y sin orquestación entre modelos.
- Asistente médico de apoyo administrativo: los resultados en MedMCQA (66,2) y VQA-RAD (56,3) regresan mejoras sobre base, pero su uso debe limitarse a triaje documentado o apoyo al personal sanitario, dado el margen de error.
- Atención al cliente para comercio electrónico en idioma chino: los datos de Chinese-EcomQA (79,2 desde 72,2) lo habilitan para consultas de catálogo, comparación de productos y devoluciones conversacionales con imágenes de producto.
- Code assistant y CI/CD ligeros: los resultados en HumanEval+ y LiveCodeBench a 16K lo hacen plausible para generación de tests, revisión de código o extracción de salidas JSON en Stages de validación, con la ventaja de su tamaño reducido.
- Generación para mercados africanos y brasileño: el desempeño superior en AfriMMLU (+5,2) y BLUEX (+5,0) lo convierte en opción para productos en portugués e idiomas africanos que no quieren desplegar checkpoints específicos por país.
- Educación y tutoría de matemáticas: el salto en MATH-500 y GSM8K (94,01 en este último) lo hace viable para corrección y explicación de ejercicios, cuando se ejecuta con modo thinking activado.
- Análisis de imágenes 3D: la presencia de 3D-Coder y de capacities de razonamiento espacial lo orienta a tareas de inspección de modelos 3D y descripción de escena desde imágenes.

## Benchmarks y rendimiento

Resultados reportados por el autor (Base = Qwen/Qwen3.5-4B, UniMerge = este modelo). Los del bloque especialista se registran en modo thinking con presupuesto 16K cuando el benchmark lo permite.

| Benchmark | Base | UniMerge | Diferencia |
|---|---:|---:|---:|
| MMMU | 40,44 | 56,33 | +15,89 |
| BBH | 48,89 | 62,81 | +13,92 |
| HallusionBench | 66,14 | 74,34 | +8,20 |
| C-Eval | 69,69 | 73,25 | +3,56 |
| MMBench-EN | 87,50 | 89,90 | +2,40 |
| MMStar | 65,87 | 68,07 | +2,20 |
| ARC-Challenge | 90,78 | 92,75 | +1,97 |
| Media mejorada Common-8 (7 benchmarks) | 67,04 | 73,92 | +6,88 |
| MMLU | 56,98 | 83,02 | +26,04 |
| GSM8K | 75,36 | 94,01 | +18,65 |
| Jev-Decisions | 56,00 | 65,60 | +9,60 |
| AfriMMLU | 38,80 | 44,00 | +5,20 |
| BLUEX | 67,60 | 72,60 | +5,00 |
| MedMCQA | 65,90 | 66,20 | +0,30 |
| ZoomBench | 46,56 | 50,95 | +4,39 |
| olmOCR-Bench | 44,51 | 47,89 | +3,38 |
| HR-Bench-4K | 72,62 | 75,62 | +3,00 |
| vstar | 79,58 | 80,63 | +1,05 |
| EmbSpatial | 68,60 | 79,60 | +11,00 |
| Chinese-EcomQA | 72,25 | 79,19 | +6,94 |
| VQA-RAD | 54,77 | 56,32 | +1,55 |
| MATH-500 | 50,40 | 79,00 | +28,60 |
| LiveCodeBench | 28,00 | 30,86 | +2,86 |
| Media mejorada (15 benchmarks especialistas) | 58,53 | 67,03 | +8,50 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 17,6 GB porque contiene BF16, GGUF Q8_0, Q4_K_M y mmproj-F16; cargar un único conjunto implica aproximadamente 8-9 GB en BF16 para el modelo de 4B, unos 4,5-5 GB en Q8_0 y 2,5-3 GB en Q4_K_M. La torre visual añade aproximadamente 0,5-1 GB.
- GPU recomendadas: A100, H100 o L40S para producción con lote y contexto largo; L4 o A10G para un único tráfico moderado.
- Consumer GPU: sí es viable; RTX 3090, RTX 4090 o RTX 4080 en cuantización Q8_0 o Q4_K_M, e incluso GPUs de 8 GB en Q4_K_M con margen justo.
- Opciones de despliegue: transformers (librería declarada), vLLM u TGI para servicio con lotes, llama.cpp, Ollama y LM Studio para el GGUF cuantizado. Los pesos GGUF incorporan un imatrix que mejora la calidad en Q4_K_M.
- Latencia y throughput: no se han publicado cifras de latencia o tokens por segundo en la información disponible.
- El contexto real máximo para el que el checkpoint está entrenado no se detalla en la información proporcionada, lo que obliga a probar el modo thinking con presupuestos de 16K antes de prometer más contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | ~4B | No disponible | other | 16 especialistas fusionados, GGUF oficial, multimodal |
| Qwen/Qwen3.5-4B | ~4B | No disponible | No indicada | Base de referencia; MMLU 56,98 y MATH-500 50,40 |
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | ~9B | No disponible | other | Misma técnica sobre base mayor; disponible en el mismo autor |
| Uni-Merge-Qwen3.5-4B-General-10in1 | ~4B | No disponible | other | Variante sin los especialistas verticales, si se prioriza peso más ligero |

No se han publicado comparativas denominadas "igual" en la información disponible; los únicos modelos de la misma categoría documentados son la propia familia Uni-Merge y su base Qwen3.5-4B.

## Limitaciones y advertencias

- Licencia "other": el autor no detalla los términos. Es imprescindible revisar los derechos de los 16 modelos de origen antes de uso comercial; la licencia del modelo base Qwen3.5 no garantiza automáticamente cobertura para todos los expertos fusionados.
- Contexto: la longitud máxima de contexto no está definida en la información disponible; el ajuste de 16K es un presupuesto de evaluación, no una especificación de contexto soportado.
- Sesgos: el modelo fusiona un especialista de salud, otro de comercio electrónico chino y dos de mercados africanoportugueses, lo que puede producir respuestas dominadas por el sesgo del especialista en lugar de un conocimiento equilibrado; los datos de origen de cada especialista no se detallan.
- Riesgo de alucinación: el salto en HallusionBench (+8,2) indica que la base era proclive a la alucinación visual; el modelo mejora, pero no elimina el riesgo, sobre todo en OCR de documentos degradados.
- Latencia del modo thinking: los benchmarks especialistas más fuertes se obtienen con 16K tokens de razonamiento, lo que multiplica el tiempo de inferencia; no es un modelo rápido para interacción cuando se activa el modo.
- Descalibración por identidad: el nombre "Qwen3.5-4B" y la mezcla de pesos pueden inducir al modelo a recitar capacidades de Qwen, no de los especialistas fusionados; conviene validar los prompts de sistema.
- Capacidades no cubiertas: no se documentan audio, vídeo, ni agentes multi-turno evaluados; la evidencia de tool calling es limitada a Jev-Decisions.
- Idioma: aunque se etiqueta como multilingüe, las métricas publicadas son en su mayoría inglesas y chinas, además de dos lenguas concretas; los resultados en español, catalán, euskera o gallego no están verificados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Pesos GGUF: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1/tree/main/gguf
- Página del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Kit de herramientas en GitHub: https://github.com/inclusionAI/Uni-merge
- Informe técnico (arXiv:2612.38977): https://arxiv.org/abs/2612.38977
- PDF del informe: https://arxiv.org/pdf/2612.38977
- Colección Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Contacto: mailto:yanhong.sjtu@gmail.com
- Expertos fusionados: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder, https://huggingface.co/empero-ai/Qwen3.8-4B-Distill, https://huggingface.co/h2oai/h2o-lightning-4b, https://huggingface.co/TokenRhythm/NeoHorse-1-4B, https://huggingface.co/occ-ai/OCC-4B, https://huggingface.co/llamaindex/OCRia-1, https://huggingface.co/lightonai/LightOnOCR-3-4B, https://huggingface.co/numind/NuExtract3, https://huggingface.co/inclusionAI/ZoomGain-4B, https://huggingface.co/charcot-ai/crs-4b, https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, https://huggingface.co/maritaca-ai/S5-nano, https://huggingface.co/adidukrembzuai/MedChain-R1-4B, https://huggingface.co/YijiaFan/CaPtain-4B, https://huggingface.co/tencent/WePocketModel1.0-4B, https://huggingface.co/tencent/WeMM-Ecom-4B
