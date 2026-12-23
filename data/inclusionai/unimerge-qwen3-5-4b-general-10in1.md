# inclusionAI/UniMerge-Qwen3.5-4B-General-10in1

## Resumen

UniMerge-Qwen3.5-4B-General-10in1 es un checkpoint multimodal de 4B parámetros publicado por inclusionAI que fusiona diez especialistas de código abierto (5 LLM y 5 MLLM) derivados todos del mismo modelo base, Qwen/Qwen3.5-4B. La fusión se realiza sin entrenamiento adicional mediante CADS-Flow, una técnica de model merging que combina los pesos de los expertos en un único checkpoint en `bfloat16`. El modelo resultante conserva la arquitectura y el pipeline `image-text-to-text` del base, por lo que procesa texto e imágenes.

El objetivo del modelo es resolver el problema de consolidar múltiples especializaciones (código, matemáticas, OCR de documentos, extracción estructurada, grounding de GUI, razonamiento espacial y uso de herramientas) en un único checkpoint de 4B sin reentrenar ni servir diez modelos separados. Según la model card, alcanza un 113,73% de retención general en el conjunto Common-8 (+6,74 puntos porcentuales sobre el base), absorbe el 95,47% del rendimiento de los especialistas (94,92% en LLM y 96,03% en MLLM) y mejora en 10,56 puntos el razonamiento con modo thinking a 16K tokens (de 46,50 a 57,06).

Es relevante ahora porque demuestra que el merging training-free puede ampliar capacidades multimodales y de razonamiento en modelos pequeños de 4B, un tamaño desplegable en GPU de consumo, y porque forma parte de una familia con variantes de 2B, 4B y 9B que permite escalar según presupuesto de cómputo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, pipeline image-text-to-text); detalles internos no disponibles |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66B) |
| Parametros activos | No aplica (no es MoE según la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada; la evaluacion de razonamiento se realiza con `max_tokens=16,384` en modo thinking |
| Tipos de cuantizacion | No disponible; el checkpoint publicado esta en `bfloat16` |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | other (licencia personalizada; consultar terminos del repositorio) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es el resultado de fusionar diez checkpoints especializados, todos ellos fine-tuned a partir de Qwen/Qwen3.5-4B, mediante CADS-Flow, un metodo de model merging sin entrenamiento (training-free). Los diez expertos son: ccore/Qwen3.5-4B-3D-Coder (codigo 3D y razonamiento), empero-ai/Qwen3.8-4B-Distill (matematicas y razonamiento), h2oai/h2o-lightning-4b (salida estructurada), TokenRhythm/NeoHorse-1-4B (uso de herramientas y codigo), occ-ai/OCC-4B (codigo), llamaindex/OCRia-1 (OCR de documentos), lightonai/LightOnOCR-3-4B (OCR de documentos), numind/NuExtract3 (extraccion de documentos), tencent/WePocketModel1.0-4B (grounding de GUI y OCR) e inclusionAI/ZoomGain-4B (razonamiento espacial).

La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si los expertos usaron RLHF o DPO. La innovacion tecnica destacable es el propio procedimiento de fusion CADS-Flow, que combina los pesos de los diez especialistas en un unico checkpoint en `bfloat16` y esta disponible como toolkit en GitHub. El modelo soporta modo thinking (etiquetas think) con `enable_thinking=True`, y la evaluacion de razonamiento se realiza con un presupuesto de 16.384 tokens de generacion.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comprension de imagenes (pipeline image-text-to-text), con especializacion heredada en OCR de documentos y extraccion de informacion estructurada.
- Razonamiento matematico y de proposito general, con modo thinking a 16K tokens.
- Generacion de codigo, incluyendo codigo 3D y tareas de LiveCodeBench.
- Uso de herramientas y function calling (herencia de NeoHorse-1-4B) y salida estructurada (herencia de h2o-lightning-4b).
- Grounding de interfaz grafica (ScreenSpot-Pro) y razonamiento espacial (ZoomBench, vstar, HR-Bench-4K).
- Razonamiento multi-paso en modo thinking, evaluado en GPQA-Diamond, MATH-500 y LiveCodeBench.
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Digitalizacion de documentos y facturas: el modelo combina los especialistas de OCR (OCRia-1, LightOnOCR-3-4B) y extraccion (NuExtract3) en un solo checkpoint, por lo que puede transcribir imagenes de documentos y devolver campos estructurados sin desplegar dos modelos separados.
- Automatizacion de agentes con tool calling: la herencia de NeoHorse-1-4B y h2o-lightning-4b permite generar llamadas a funciones y JSON estructurado, adecuado para pipelines de agentes en produccion con presupuesto de 4B parametros.
- Asistente de codigo en IDE o CI/CD: el modelo cubre HumanEval+ y LiveCodeBench (16K) gracias a los expertos OCC-4B, NeoHorse-1-4B y 3D-Coder, y puede integrarse en revisiones de codigo o generacion de tests.
- Automatizacion de GUI y testing de interfaces: el grounding de WePocketModel1.0-4B (ScreenSpot-Pro) permite localizar elementos en capturas de pantalla para agentes que operan aplicaciones.
- Analisis de imagenes con razonamiento espacial: ZoomGain-4B aporta capacidades en ZoomBench, vstar y HR-Bench-4K, util para preguntas sobre imagenes de alta resolucion o diagramas.
- Tutoria y resolucion de problemas matematicos: el modo thinking con 16K tokens y la herencia de empero-ai/Qwen3.8-4B-Distill lo hacen apto para problemas de MATH-500 y GPQA-Diamond en entornos educativos o de analisis tecnico.
- Atencion al cliente multilingue (ingles/chino): conversaciones multi-turno con comprension de imagenes adjuntas (capturas, documentos) en un unico modelo de 4B desplegable en una sola GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card (Base frente a Merged):

| Metrica | Base | Merged | Resultado |
|---|---:|---:|---:|
| Retencion general (Common-8) | 68,95 | 75,68 | 113,73% (+6,74 pp) |
| Absorcion de especialistas LLM (4 owners) | — | — | 94,92% |
| Absorcion de especialistas MLLM (4 owners) | — | — | 96,03% |
| Absorcion global de especialistas (8 owners) | — | — | 95,47% |
| Razonamiento thinking 16K (media 3 benchmarks) | 46,50 | 57,06 | +10,56 pp |

Desglose por benchmark del conjunto Common-8:

| Benchmark | Modalidad | Base | Media expertos | Mejor experto | Merged | Retencion (M/B) |
|---|---|---:|---:|---:|---:|---:|
| MMStar | MLLM | 65,87 | 63,20 | 68,67 | 68,07 | 103,34% |
| MMMU | MLLM | 40,44 | 43,36 | 56,11 | 60,67 | 150,00% |
| MMBench-EN | MLLM | 87,50 | 82,74 | 90,30 | 90,20 | 103,09% |
| HallusionBench | MLLM | 66,14 | 63,61 | 72,45 | 74,03 | 111,92% |
| IFEval | LLM | 82,26 | 75,70 | 81,52 | 76,89 | 93,48% |
| C-Eval | LLM | 69,69 | 70,47 | 75,04 | 74,52 | 106,93% |

El razonamiento thinking a 16K se mide como media de GPQA-Diamond (198 items), MATH-500 (500 items) y LiveCodeBench (175 items) con `enable_thinking=True` y `max_tokens=16,384`. La model card no publica el desglose individual de esos tres benchmarks para la variante 4B, ni resultados de los benchmarks especificos de cada especialista (GSM8K, HumanEval+, olmOCR-Bench, ScreenSpot-Pro, ZoomBench, vstar, HR-Bench-4K, Jev-Decisions) mas alla de la tabla de absorcion agregada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en `bfloat16` pesa aproximadamente 9,3 GB (tamano del repositorio), por lo que requiere alrededor de 10-12 GB de VRAM en bf16 incluyendo overhead de activaciones. En cuantizacion de 8 bits se estima en torno a 5-6 GB y en 4 bits en torno a 3-4 GB, aunque la model card no publica cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con mayor throughput; el modelo cabe en GPU de consumo de gama alta como RTX 4090 (24 GB) en bf16 sin problemas, y en RTX 3090 (24 GB) o RTX 4080 (16 GB) con margen.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 4080 en bf16; en GPUs de 8-12 GB seria necesario cuantizar.
- Opciones de despliegue: transformers (libreria oficial declarada en la model card); al estar en formato safetensors y ser compatible con endpoints, es desplegable con vLLM, TGI y otras soluciones de serving estandar, aunque la model card no confirma integraciones especificas. No se mencionan versiones GGUF ni soporte verificado en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Retencion Common-8 | Absorcion global | Thinking 16K (3-bench) |
|---|---|---:|---:|---:|---:|
| UniMerge-Qwen3.5-9B-General-10in1 | Qwen3.5-9B | 9B | 101,62% | 102,71% | 69,73% |
| UniMerge-Qwen3.5-4B-General-10in1 | Qwen3.5-4B | 4,66B | 113,73% | 95,47% | 57,06% |
| UniMerge-Qwen3.5-2B-General-10in1 | Qwen3.5-2B | 2B | 104,91% | 93,39% | 40,04% |
| Qwen/Qwen3.5-4B (base) | — | 4B | 68,95 (referencia) | — | 46,50 |

La variante 4B ofrece la mayor retencion general de la familia (113,73%) pero una absorcion de especialistas inferior a la de 9B (95,47% frente a 102,71%) y menor rendimiento en razonamiento thinking (57,06 frente a 69,73). Frente al base Qwen3.5-4B, mejora en Common-8 (+6,74 pp) y en razonamiento thinking (+10,56 pp). La model card no proporciona comparativas con modelos de otros autores.

## Limitaciones y advertencias

- La licencia es "other": no se detallan en la informacion disponible los terminos exactos para uso comercial, por lo que debe revisarse el archivo de licencia del repositorio antes de desplegar en produccion.
- Solo se declaran ingles y chino como idiomas soportados; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la model card; aunque la evaluacion de thinking usa 16K tokens de generacion, no debe asumirse una ventana de contexto mayor sin verificacion.
- Al ser una fusion sin entrenamiento, el rendimiento por dominio puede degradarse respecto al mejor experto individual; de hecho, IFEval cae al 93,48% de la retencion frente al base y la absorcion LLM (94,92%) es inferior a la MLLM (96,03%).
- No se publican resultados individuales de los benchmarks de cada especialista (GSM8K, HumanEval+, olmOCR-Bench, ScreenSpot-Pro, etc.), solo medias agregadas de absorcion, lo que limita la evaluacion fina por tarea.
- Riesgo de alucinacion no cuantificado: no hay datos de benchmarks de fidelidad o hallucination especificos para esta variante.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- No hay versiones cuantizadas oficiales ni confirmacion de soporte en llama.cpp/Ollama, lo que puede complicar el despliegue en entornos con VRAM limitada.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion de la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-4B-General-10in1
- Pagina del proyecto UniMerge: https://www.inclusion-ai.org/Uni-merge/
- Toolkit CADS-Flow en GitHub: https://github.com/inclusionAI/Uni-merge
- Coleccion UniMerge en Hugging Face: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 9B: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-9B-General-10in1
- Variante 2B: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-2B-General-10in1
- Variante Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-4B-DomainMix-16in1
- Expertos fusionados: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder, https://huggingface.co/empero-ai/Qwen3.8-4B-Distill, https://huggingface.co/h2oai/h2o-lightning-4b, https://huggingface.co/TokenRhythm/NeoHorse-1-4B, https://huggingface.co/occ-ai/OCC-4B, https://huggingface.co/llamaindex/OCRia-1, https://huggingface.co/lightonai/LightOnOCR-3-4B, https://huggingface.co/numind/NuExtract3, https://huggingface.co/tencent/WePocketModel1.0-4B, https://huggingface.co/inclusionAI/ZoomGain-4B
