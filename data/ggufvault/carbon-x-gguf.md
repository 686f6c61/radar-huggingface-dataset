# ggufvault/Carbon-X-GGUF

## Resumen

Carbon-X-GGUF es el repositorio de cuantizaciones GGUF del modelo Carbon-X de HuggingFaceBio, un modelo especializado en genómica y predicción de efectos de variantes en ADN. Lo publica el usuario ggufvault y deriva del modelo base HuggingFaceBio/Carbon-X, cuya línea de ascendencia es Qwen/Qwen3-14B. Con 14.820.046.720 parámetros y una ventana de contexto máxima de 40.960 tokens, está pensado para ejecutarse en local mediante llama.cpp, Ollama, LM Studio, Jan o Open WebUI.

La relevancia de esta ficha está en que convierte un modelo biológico de 14,82B en artefactos K-Quant estáticos (Q6_K, Q5_K_M y Q4_K_M) utilizables en hardware de consumo, sin necesidad de infraestructura de servidor. El modelo cubre tareas como clasificación de efectos de variantes codificantes y no-SNV, comprensión y predicción de secuencias de ADN, y clasificación de elementos reguladores (enhancers, promotores, sitios de splicing, marcas de histonas y motivos).

La ficha documenta las especificaciones de la cuantización, la arquitectura heredada del base, las cifras de benchmark que el repositorio copia del modelo original y las limitaciones derivadas de trabajar con un modelo ajustado al dominio biológico y distribuido únicamente en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parámetros totales | 14.820.046.720 (14,82B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticos); IQ4_NL, IQ4_XS, IQ3_M disponibles en repositorio aparte ggufvault/Carbon-X-i1-GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); el modelo base usa safetensors vía transformers |

Datos adicionales del repositorio: tamaño del repo 33,4 GB; plantilla de chat ChatML (Qwen / Thinking-Ready) de 4.358 caracteres, copiada del modelo base y compatible con `--jinja`; tokens de parada/EOS `<|im_end|>` e `<|im_start|>`; valores de muestreo por defecto del `generation_config.json` fuente: `temperature=0.6`, `top_p=0.95`, `top_k=20`.

## Arquitectura y entrenamiento

La arquitectura es la del modelo Qwen3-14B (clase `Qwen3ForCausalLM`), un transformer causal decoder-only con 14,82B parámetros. La model card del repositorio cuantizado no documenta detalles del entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO ni innovaciones técnicas específicas): esa información no está disponible en el material proporcionado.

Lo que sí se detalla es el proceso de cuantización: conversión K-Quant estática con llama.cpp, calibrada sobre el corpus `bartowski_v6` (GGUFVault v6 Hybrid), con composición `Bartowski calibration_datav5.txt` + `teknium/OpenHermes-2.5` + `openai/gsm8k` + `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado de esa mezcla es estratificar dominios: chat multi-turno, function/tool calling, razonamiento matemático con cadena de pensamiento y fragmentos de código.

La plantilla Jinja incrustada en el GGUF es una variante de entrenamiento de la plantilla de Qwen3 con dos modificaciones explícitas: se elimina la condición `loop.index0 > ns.last_query_index` para incluir siempre el bloque de razonamiento (haciendo la plantilla preservadora de prefijo en la transición [user, assistant] → [user, assistant, tool]) y se añaden `{% generation %}` / `{% endgeneration %}` alrededor de la salida del asistente para soportar enmascarado de pérdida solo en el asistente durante SFT.

## Capacidades

- Predicción de efectos de variantes en ADN: variantes codificantes (BioReason Coding) y variantes complejas no-SNV (BioReason Non-SNV, incluidas inserciones/deleciones y variantes de múltiples nucleótidos).
- Comprensión de secuencias de ADN (GenomeQA) y predicción del siguiente nucleótido (NextBase).
- Clasificación de efectos de variantes de una sola base (FrontierVEP).
- Clasificación de elementos genómicos: enhancer frente a promoter, sitios de splicing, grupo de organismo (clasificación de eucariotas), marcas de histonas, sitios de unión de factores de transcripción y motivos.
- Generación de texto conversacional en inglés con plantilla ChatML y modo de razonamiento (thinking) mediante etiquetas think.
- Soporte de tool calling / function calling según la plantilla documentada con bloque `<tool_call>` y sección `# Tools`.
- Capacidad multi-turno hasta 40.960 tokens de contexto.
- Capacidades de código y matemáticas heredadas del modelo base Qwen3 (uso indirecto; el ajuste del modelo está orientado a biología).

## Casos de uso

- Análisis de variantes en investigación genómica: dado un conjunto de variantes candidatas de un paciente o de un estudio de asociación, el modelo puntúa la patogenicidad probable mediante FrontierVEP y BioReason, y ordena las variantes para priorizar su validación experimental. Es adecuado porque su rendimiento en efectos de variantes codificantes (74,9 en BioReason Coding) supera al de modelos generalistas de frontera.
- Priorización de variantes no-SNV en paneles clínicos de investigación: con BioReason Non-SNV (85,1) el modelo evalúa inserciones, deleciones y variantes complejas, un tipo de variante que suele quedar fuera de los pipelines basados en herramientas de un solo nucleótido.
- Anotación de elementos reguladores en genomas recién ensamblados: clasificación de regiones candidatas como enhancer o promoter (70,0), sitios de unión de factores de transcripción (64,0) y motivos (90,0) para priorizar experimentos de validación como ChIP-seq.
- Predicción de sitios de splicing y marcas de histonas en estudios de epigenómica: el modelo puntúa regiones candidatas (29,8 y 34,6 respectivamente), útil como filtro inicial antes de análisis experimentales más costosos.
- Asistente conversacional de bioinformática en local: integrado en Ollama o LM Studio, el modelo responde preguntas sobre secuencias y variantes en inglés dentro de un flujo de trabajo de laboratorio sin enviar datos genómicos a la nube, gracias a su ejecución 100 % local en GGUF.
- Generación de nucleótidos para diseño de sondas y cebadores en pipelines de investigación: la tarea NextBase (39,4, la más alta de la tabla comparativa) permite puntuar secuencias candidatas en un bucle iterativo de diseño.
- Clasificación taxonómica de fragmentos de secuencia: la tarea de grupo de organismo (93,2) permite etiquetar secuencias de origen desconocido como eucariotas u otros grupos en pipelines de metagenómica.
- Despliegue en estaciones de trabajo de laboratorio: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPUs de consumo para experimentación interactiva con datos propios sin infraestructura de servidor.

## Benchmarks y rendimiento

El repositorio copia las cifras del modelo base HuggingFaceBio/Carbon-X (referencia previa a la cuantización; la cuantización puede degradar ligeramente estos valores).

| Tarea | Benchmark | Carbon-X (sin razonamiento) | GPT-6.1 Sol (Max) | Opus 5.5 (Max) | Gemini 4 Argon (Low) | GLM-5.3 (Low) | Kimi K3 (Low) | DeepSeek V4.1 Flash (Low) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Efectos de variantes codificantes | BioReason Coding | **74,9** | 71,0 | 70,3 | 6,5 | 52,1 | 53,9 | 51,4 |
| Efectos de variantes complejas | BioReason Non-SNV | 85,1 | 91,7 | **94,8** | 90,3 | 60,1 | 65,3 | 55,9 |
| Comprensión de ADN | GenomeQA | 63,6 | **67,2** | 62,2 | 63,1 | 44,6 | 52,0 | 49,7 |
| Predicción de ADN | NextBase | **39,4** | 32,9 | 1,1 | 31,2 | 9,7 | 30,6 | 27,2 |
| Efectos de variantes de una base | FrontierVEP | 70,4 | 74,9 | **76,2** | 58,0 | 32,7 | 50,1 | 51,3 |
| **Media** | | 66,7 | **67,5** | 60,9 | 49,8 | 39,8 | 50,4 | 47,1 |

Tareas de clasificación genómica:

| Tarea | Precisión |
|---|---:|
| Enhancer frente a promoter | 70,0 |
| Sitios de splicing | 29,8 |
| Grupo de organismo (clasificación de eucariotas) | 93,2 |
| Marcas de histonas | 34,6 |
| Sitios de unión de factores de transcripción | 64,0 |
| Motivos | 90,0 |

No hay resultados de benchmarks específicos para las versiones cuantizadas en GGUF; las cifras anteriores corresponden al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia (14,82B parámetros, tamaño de archivo aproximado por cuantización): Q8_0 en torno a 15-16 GB; Q6_K en torno a 12-13 GB; Q5_K_M en torno a 10-11 GB; Q4_K_M en torno a 8,5-9,5 GB. El contexto de 40.960 tokens añade varios GB de caché KV, por lo que conviene reservar margen adicional.
- GPU recomendadas: A100 40/80 GB o H100 para el contexto completo y máxima concurrencia; RTX 4090 (24 GB) para Q8_0/Q6_K con contexto amplio; RTX 4080/4070 Ti Super (16 GB) para Q6_K/Q5_K_M con contexto medio.
- Cabe en GPU de consumo: sí. Q4_K_M y Q5_K_M caben en GPUs de 8-12 GB (RTX 4060 Ti 16 GB, RTX 3060 12 GB, RTX 4070 12 GB), y Q4_K_M puede aproximarse en GPUs de 8 GB con contexto reducido. El contexto completo de 40K requiere más VRAM o descarga a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI según la model card; el modelo base usa transformers y hay variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M) en ggufvault/Carbon-X-i1-GGUF.
- Latencia y throughput estimados: no disponibles; el repositorio no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media benchmarks biológicos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carbon-X (base, HuggingFaceBio) | 14,82B | 40.960 | 66,7 | Apache 2.0 | Hugging Face (safetensors) |
| Carbon-X-GGUF (este) | 14,82B | 40.960 | no medida tras cuantizar (referencia base 66,7) | Apache 2.0 | Hugging Face (GGUF), llama.cpp/Ollama/LM Studio |
| Opus 5.5 (Max) | no disponible | no disponible | 60,9 | propietaria | API |
| Gemini 4 Argon (Low) | no disponible | no disponible | 49,8 | propietaria | API |
| DeepSeek V4.1 Flash (Low) | no disponible | no disponible | 47,1 | no disponible | API |

Los modelos propietarios comparados en la tabla de la model card no tienen pesos abiertos ni ficha pública con parámetros; la única alternativa abierta comparable en este material es el modelo base sin cuantizar. Modelos abiertos generalistas en la franja 12-14B con los que se podría comparar no aparecen con datos de benchmark en la información disponible.

## Limitaciones y advertencias

- Dominio estrecho: el ajuste está orientado a genómica; el rendimiento en tareas generales de chat, código o razonamiento puede ser inferior al de su modelo base Qwen3-14B. No hay benchmarks generalistas en el repositorio.
- Idioma: solo inglés; el modelo no está entrenado ni evaluado en castellano ni en otros idiomas, por lo que los resultados en español no están garantizados.
- Riesgo de alucinación: como modelo generativo aplicado a resultados biológicos, puede producir secuencias, anotaciones o predicciones plausibles pero incorrectas. No debe usarse como único criterio en decisiones clínicas o diagnósticas.
- Rendimiento desigual por tarea: las cifras de sitios de splicing (29,8) y marcas de histonas (34,6) son bajas, de forma que no conviene confiar en esas salidas sin validación adicional.
- Cuantización: las cuantizaciones K-Quant reducen la calidad respecto al modelo base; no hay evaluación publicada del impacto del proceso en cada tarea, así que conviene validar en el caso de uso concreto.
- Licencia: Apache 2.0, permite uso comercial con obligaciones de atribución y de incluir el aviso de licencia; conviene conservar los archivos de licencia del repositorio y del modelo base.
- Plantilla de chat modificada: la plantilla Jinja de entrenamiento incrustada en el GGUF difiere de la plantilla original de Qwen3 (siempre incluye bloque de razonamiento); un cliente que no respete `tokenizer.chat_template` o no use `--jinja` puede obtener salidas degradadas.
- Ventana de contexto: los 40.960 tokens son el máximo declarado; la memoria necesaria para esa longitud en cuantizaciones de menor precisión puede degradar la latencia de forma notable.
- Ajustes de muestreo: los valores por defecto (`temperature=0.6`, `top_p=0.95`, `top_k=20`) provienen del modelo base; no hay recomendaciones específicas para las versiones GGUF.
- Datos del base no disponibles: no se documentan sesgos conocidos, composición del dataset de entrenamiento ni uso de RLHF/DPO del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Carbon-X-GGUF
- Modelo base: https://huggingface.co/HuggingFaceBio/Carbon-X
- Repositorio de cuantizaciones iQuant: https://huggingface.co/ggufvault/Carbon-X-i1-GGUF
- Perfil del autor de las cuantizaciones: https://huggingface.co/ggufvault
- Linaje upstream (Qwen3-14B): https://huggingface.co/Qwen/Qwen3-14B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Figura de benchmarks del base: https://huggingface.co/HuggingFaceBio/Carbon-X/resolve/main/figures/carbon-x-banner.png
- Figura de puntuación frente a coste: https://huggingface.co/HuggingFaceBio/Carbon-X/resolve/main/figures/score-vs-cost.png
- Logos de instituciones colaboradoras: https://huggingface.co/HuggingFaceBio/Carbon-X/resolve/main/figures/partner-logos.png
- Recursos de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
