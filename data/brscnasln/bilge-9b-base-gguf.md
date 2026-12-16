# brscnasln/Bilge-9B-base-GGUF

## Resumen

Bilge-9B-base-GGUF es una colección de cuantizaciones GGUF de la comunidad del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. El modelo original cuenta con 9.031.693.312 parámetros (aproximadamente 9,03 mil millones) y está orientado a generación de texto en turco e inglés, con especial énfasis en el idioma turco. Esta publicación no es una versión oficial de TÜBİTAK BİLGEM, sino una conversión comunitaria realizada por el usuario brscnasln.

El interés principal de esta ficha radica en que ofrece cuantizaciones ligeras (IQ4_XS de 5,00 GB y Q4_K_M de 5,53 GB) que permiten ejecutar un modelo de 9B en GPUs de consumo con 8 GB de VRAM, manteniendo una fidelidad de tokenización del 100 % en turco gracias al pre-tokenizer nativo `bilge`. Las cuantizaciones IQ4_XS y Q4_K_M se han generado con una matriz de importancia (imatrix) calibrada con texto turco de Wikipedia (~82,6 %) e inglés técnico y código (~17,3 %).

La relevancia actual reside en la combinación de un modelo base de tamaño medio con un ecosistema de cuantización optimizado para llama.cpp, lo que facilita el despliegue local en entornos con recursos limitados. Al tratarse de un modelo base sin plantilla de chat, está pensado para tareas de continuación de texto y fine-tuning, no para conversación directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según tag `qwen3`; detalles de capas y atención no disponibles) |
| Parametros totales | 9.031.693.312 (~9,03 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; los ejemplos de ejecución usan 4K, 8K y 16K según cuantización |
| Tipos de cuantizacion | IQ4_XS (4,42 BPW), Q4_K_M (4,89 BPW), Q8_0 (8,50 BPW) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Topluluk Lisans Sözleşmesi) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Bilge-9B-base más allá de la etiqueta `qwen3`, que sugiere una arquitectura transformer de la familia Qwen3. No se proporcionan datos sobre el número de capas, dimensión de los estados ocultos, mecanismo de atención ni composición del dataset de entrenamiento del modelo original. Tampoco se indica si hubo fases de RLHF, DPO u otro ajuste por preferencias.

La innovación técnica destacable de esta publicación comunitaria es el proceso de cuantización: se ha utilizado una matriz de importancia (`imatrix.gguf`) calculada sobre 100 × 512 tokens de calibración con predominio de turco (82,6 %) e inglés técnico y código (17,3 %), cubriendo las 252 matrices de peso de las 36 capas del modelo. Además, la conversión se realizó con una versión de llama.cpp que preserva el pre-tokenizer nativo `bilge` (`tokenizer.ggml.pre = bilge`), verificado con un 100 % de coincidencia de token IDs en ejemplos turcos con apóstrofos como `Ankara'da`, `İstanbul'dan` o `TÜBİTAK BİLGEM'in`.

## Capacidades

- Generación de texto en turco e inglés mediante continuación de texto (modelo base, sin plantilla de chat).
- Tokenización fiel del turco, incluyendo sufijos y apóstrofos, gracias al pre-tokenizer `bilge`.
- Capacidad de fine-tuning como modelo base para tareas posteriores (clasificación, resumen, generación condicionada).
- Ejecución local en llama.cpp con soporte para CUDA, Metal, Vulkan, ROCm y CPU.
- Compatible con endpoints `/v1/completions` de `llama-server`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Continuación de texto en turco para asistentes de redacción: el modelo puede completar frases y párrafos en turco con tokenización correcta de sufijos, adecuado para herramientas de autocompletado o generación de borradores.
- Fine-tuning para dominios específicos en turco: al ser un modelo base de 9B con licencia comunitaria, sirve como punto de partida para ajuste supervisado en tareas como clasificación de documentos o extracción de información.
- Despliegue local en estaciones de trabajo con GPU de 8 GB: las cuantizaciones IQ4_XS y Q4_K_M permiten ejecutar el modelo en tarjetas como RTX 4060 Ti con contextos de 8K–16K, útil para prototipos y pruebas sin infraestructura en la nube.
- Servidor de completado de texto autoalojado: mediante `llama-server` y el endpoint `/v1/completions`, se puede integrar en pipelines internos que requieran generación de texto en turco sin depender de APIs externas.
- Investigación en cuantización y evaluación de modelos turcos: la publicación incluye imatrix y mediciones de rendimiento que permiten reproducir y comparar estrategias de cuantización para idiomas de recursos medios.
- Generación de contenido técnico bilingüe turco-inglés: la calibración de la imatrix incluye texto técnico y código en inglés, lo que favorece la coherencia en prompts mixtos.
- Base para experimentos de evaluación de tokenización: el 100 % de coincidencia de token IDs con AutoTokenizer facilita estudios comparativos entre implementaciones de tokenización para turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye mediciones de rendimiento de inferencia en una NVIDIA RTX 4060 Ti de 8 GB con CUDA 13.5:

| Cuantizacion | Configuracion | VRAM pico | Procesamiento de prompt | Velocidad de generacion |
|---|---|---|---|---|
| IQ4_XS | `-ngl 99` (37/37 GPU), `-c 4096 -fa on -ctk q8_0 -ctv q8_0` | 6.090 MiB (5.089 MiB CUDA0) | 114,93 t/s | 52,11 t/s |
| Q4_K_M | `-ngl 99` (37/37 GPU), `-c 4096 -fa on -ctk q8_0 -ctv q8_0` | 6.580 MiB (5.579 MiB CUDA0) | 107,45 t/s | 47,15 t/s |
| Q8_0 | `-ngl 18` (18/37 GPU), `-c 2048` | 5.861 MiB (4.804 MiB CUDA0) | 33,21 t/s | 9,56 t/s |

## Requisitos de hardware

- VRAM estimada para inferencia: 8 GB para IQ4_XS (hasta 16K de contexto con KV en Q8_0) y Q4_K_M (hasta 8K de contexto con KV en Q8_0); 12–16 GB para Q8_0, o 8 GB de VRAM con 16 GB de RAM en transferencia parcial.
- GPU recomendadas: RTX 4060 Ti 8 GB (mediciones oficiales de la model card), GPUs NVIDIA con CUDA, Apple Silicon con Metal, Vulkan y ROCm.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB con las cuantizaciones IQ4_XS y Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-completion`, `llama-server`), con soporte para CUDA, Metal, Vulkan y ROCm. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: 52,11 t/s (IQ4_XS) y 47,15 t/s (Q4_K_M) en RTX 4060 Ti 8 GB con contexto de 4096; 9,56 t/s para Q8_0 con descarga parcial a CPU.
- Requisito de software: llama.cpp build `5303dd9c7` (PR #34408, 11 de diciembre de 2026) o posterior, para reconocer el campo `tokenizer.ggml.pre = bilge`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones oficiales en la información proporcionada. Como referencia estructural, el modelo se sitúa en la categoría de modelos base de ~9B parámetros con soporte para GGUF y llama.cpp, pero no se han encontrado comparativas publicadas con alternativas concretas en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bilge-9B-base-GGUF | 9,03 B | No disponible (ejemplos hasta 16K) | bilge-community-1.0 | GGUF | Cuantizaciones comunitarias con imatrix turco |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se han encontrado datos en la informacion disponible |

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no está diseñado para conversación directa ni para seguir instrucciones sin ajuste previo. Debe usarse con `llama-completion -no-cnv` o el endpoint `/v1/completions`.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la información disponible.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en otros idiomas no está documentado.
- La licencia `bilge-community-1.0` es una licencia comunitaria con términos específicos (archivos `LICENSE`, `NOTICE` y `TRADEMARK.md`); es necesario revisar las restricciones de uso comercial y de marca antes de desplegar en producción.
- Esta publicación es una cuantización comunitaria no oficial y no está aprobada ni respaldada por TÜBİTAK BİLGEM.
- Requiere una versión reciente de llama.cpp (build `5303dd9c7` o posterior); versiones anteriores no reconocen el pre-tokenizer `bilge` y pueden degradar la tokenización en turco.
- La cuantización Q8_0 no cabe completa en 8 GB de VRAM y requiere descarga parcial a CPU, con una caída notable de velocidad (9,56 t/s frente a 47–52 t/s en Q4).
- No se documentan sesgos conocidos, límites exactos de contexto del modelo base ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/brscnasln/Bilge-9B-base-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Model card en inglés: https://huggingface.co/brscnasln/Bilge-9B-base-GGUF/blob/main/README_EN.md
- Repositorio llama.cpp (referencia al PR #34408): no disponible como enlace directo en la información proporcionada.
