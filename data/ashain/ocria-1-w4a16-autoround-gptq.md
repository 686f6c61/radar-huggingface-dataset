# Ashain/OCRia-1-W4A16-AutoRound-GPTQ

## Resumen

OCRia-1 W4A16 (AutoRound, GPTQ format) es una cuantización de pesos a 4 bits del modelo multimodal OCRia-1 desarrollado por LlamaIndex, orientado a OCR y parseo de documentos (image-text-to-text). La cuantización la firma el usuario independiente Ashain mediante Intel AutoRound y se serializa en formato GPTQ para que vLLM la sirva con sus kernels Marlin. No es un fine-tune: el conocimiento y el comportamiento provienen íntegramente de OCRia-1; solo cambia la precisión de almacenamiento de los pesos del decodificador.

El modelo base emplea la arquitectura Qwen3.5 (tag `qwen3_5`), con capas de atención lineal Gated DeltaNet, y cuenta con 4.539.265.536 parámetros totales según los safetensors del repositorio. El aporte principal de esta build es que también cuantiza las proyecciones `linear_attn` (`in_proj_qkv`, `in_proj_z`, `out_proj`), que en otras builds W4A16 permanecen en bf16 y ocupan 1,88 GiB. El resultado son 3,74 GiB de pesos, lo que permite ejecutar el modelo completo en una GPU de 6 GB con vLLM.

Es relevante ahora porque demuestra que un modelo de OCR de ~4,5B parámetros puede desplegarse en hardware de consumo (probado en una RTX 3050 Laptop de 6 GB) manteniendo una velocidad de decodificación de ~32 tok/s por petición y ganando throughput mediante batching en vLLM. La licencia es la OCRia-1 Model and Code License, una variante de OpenRAIL-M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5, con atención lineal Gated DeltaNet en las capas `linear_attn` |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (configuración recomendada en vLLM: `--max-model-len 8192`) |
| Tipos de cuantizacion | W4A16 (pesos int4, activaciones bf16); formato GPTQ generado con AutoRound |
| Idiomas soportados | en (inglés) |
| Licencia | ocria-1-model-and-code-license (variante de OpenRAIL-M, licenciada por LlamaIndex, Inc.) |
| Formato de pesos | safetensors (GPTQ), compatible con vLLM y kernels Marlin |

## Arquitectura y entrenamiento

El modelo base OCRia-1 se construye sobre la arquitectura Qwen3.5, un transformer multimodal para image-text-to-text con capas de atención lineal Gated DeltaNet en las proyecciones `linear_attn`. Esta build no reentrena el modelo: aplica cuantización de solo pesos (W4A16) con Intel AutoRound en formato GPTQ, cuantizando tanto las proyecciones estándar como `linear_attn.in_proj_qkv`, `in_proj_z` y `out_proj`. La calibración se realizó con 200 iteraciones de tuning por bloque sobre el dataset de texto `NeelNanda/pile-10k`, sin imágenes de documentos.

El autor reconoce que la cuantización fue rápida: la mayoría de los bloques seguían mejorando al final del proceso, y una ejecución más larga (1000+ iteraciones) con datos de calibración multimodales debería reducir la brecha respecto a bf16. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF/DPO; esos detalles corresponden a la model card original de OCRia-1.

## Capacidades

- OCR y parseo de documentos: extracción de texto, tablas, gráficos de líneas, transcripciones y matemáticas manuscritas a partir de imágenes de páginas.
- Generación de texto estructurado a partir de imágenes (image-text-to-text) con formato conversacional.
- Manejo de tablas con reordenación de columnas (el autor evalúa con word F1 insensible al orden).
- Procesamiento de documentos técnicos: papers de arXiv, informes técnicos, páginas con figuras.
- Transcripción de contenido manuscrito y matemático (con limitaciones en formularios manuscritos desordenados).
- Conversacional multi-turno (tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling ni de agentes multi-step en la información disponible.

## Casos de uso

- Digitalización de papers académicos: el modelo extrae título, resumen, tablas y texto de páginas de arXiv; en las pruebas reprodujo idénticamente 8 de 13 páginas frente a la referencia Q8_0, lo que lo hace adecuado para pipelines de indexación de literatura científica.
- Parseo de informes técnicos: procesa documentos como el Docling technical report con CER del 0,0% en las páginas evaluadas, útil para convertir PDFs corporativos en texto estructurado.
- Extracción de tablas en documentos financieros o administrativos: el word F1 insensible al orden tolera reordenaciones de columnas, adecuado para tablas con estructura variable.
- Procesamiento por lotes en GPU de consumo: con 3,74 GiB de pesos y 0,78 GiB de caché KV (17.164 tokens, dos peticiones de 8k concurrentes), permite servir dos páginas simultáneas en una RTX 3050 Laptop a 3,65 páginas/min, útil para pequeños equipos sin acceso a A100/H100.
- Transcripción de actas y audiencias: en la página de ejemplo de transcripción de audiencia obtuvo CER del 2,1% y word F1 de 100, adecuado para digitalizar transcripciones escaneadas.
- Reconocimiento de matemáticas manuscritas: CER del 10,7% y word F1 de 94,0 en la página de ejemplo, útil para digitalizar apuntes o pizarras con revisión humana posterior.
- Integración en pipelines de CI/CD documental: al servirse con vLLM y endpoint compatible, puede conectarse a flujos automatizados de validación de documentos, siempre con revisión en casos críticos.

## Benchmarks y rendimiento

Evaluación sobre 13 páginas públicas (3 papers de arXiv, el informe técnico de Docling, 4 páginas de ejemplo de la model card de OCRia-1 y una página sintética). Referencia: OCRia-1 Q8_0 GGUF en llama.cpp, decodificación greedy, system prompt oficial y 4096 tokens máximos.

| Página | Esta build (W4A16) CER / word F1 | Q6_K GGUF oficial CER / word F1 |
|---|---|---|
| 6 páginas arXiv/Docling, tabla Texas, página sintética (8 páginas) | 0,0% / 100 (las 8 idénticas) | 0,0% / 100 |
| arXiv 2611.00092 p1 (título + resumen) | 5,6% / 96,5 | 1,0% / 99,8 |
| Ejemplo OCRia: transcripción de audiencia | 2,1% / 100 | 2,3% / 100 |
| Ejemplo OCRia: matemáticas manuscritas | 10,7% / 94,0 | 11,8% / 93,6 |
| Ejemplo OCRia: gráfico de líneas | 21,3% / 89,9 | 20,3% / 89,9 |
| arXiv 2611.00092 p5 (página de miniaturas de figuras) | 57,7% / 29,4 | 1,2% / 99,4 |
| Todas las 13 páginas | 7,1% / 93,1 | 1,2% / 98,7 |
| 12 páginas, sin la de miniaturas | 1,7% / 98,4 | 1,2% / 98,6 |

Notas del autor: las diferencias en gráficos y matemáticas manuscritas provienen sobre todo de subtítulos de gráfico distintos y espaciado LaTeX (`\left(`), no de errores de contenido; el ruido entre ejecuciones es de ~2% CER; la página de miniaturas hace que todas las builds, incluida Q8_0, inventen una tabla de datos hasta el límite de tokens.

Rendimiento y memoria (RTX 3050 Laptop 6 GB, vLLM 0.34.0):

| Métrica | Esta build, vLLM | Q6_K GGUF oficial, llama.cpp |
|---|---|---|
| Memoria del modelo en GPU | 3,88 GiB (modelo completo, kernels Marlin int4) | modelo completo |
| Caché KV | 0,78 GiB = 17.164 tokens (2 peticiones de 8k simultáneas) | contexto 8k, 1 slot |
| Velocidad de decodificación, una petición | ~32 tok/s | ~32 tok/s |
| Conjunto de 13 páginas | 3,65 páginas/min (2 peticiones concurrentes) | 1,87 páginas/min (1 petición) |

En un PDF escaneado privado de 5 páginas, el tiempo de pared fue de 91 s frente a 157 s para Q6_K.

## Requisitos de hardware

- VRAM estimada: 3,74 GiB de pesos; 3,88 GiB de memoria total del modelo en GPU con kernels Marlin int4; 0,78 GiB adicionales de caché KV para 17.164 tokens.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para la configuración probada; A100, H100, L40S o RTX 4090 para mayor throughput y contextos más largos.
- Cabe en GPU de consumo: sí, probado en RTX 3050 Laptop de 6 GB. Otras builds W4A16 de OCRia-1 (~6,25 GiB) no caben en 6 GB.
- Opciones de despliegue: vLLM (recomendado, probado con 0.34.0 y kernels Marlin); llama.cpp sirve la referencia Q6_K/Q8_0 GGUF, pero esta build está pensada para vLLM. No se documenta soporte de Ollama ni TGI.
- Configuración probada en 6 GB: `--gpu-memory-utilization 0.90 --max-num-seqs 4 --max-num-batched-tokens 4096 --mm-processor` (parámetros de procesador multimodal truncados en la información disponible).
- Latencia y throughput: ~32 tok/s por petición en decodificación; 3,65 páginas/min con dos peticiones concurrentes en RTX 3050 Laptop.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCRia-1 W4A16 AutoRound GPTQ (esta build) | 4,54B | 8192 | W4A16 int4 GPTQ | ocria-1-model-and-code-license | Hugging Face, 27 descargas |
| OCRia-1 (bf16 oficial) | 4,54B | no disponible | bf16 (10,35 GB) | ocria-1-model-and-code-license | Hugging Face (llamaindex/OCRia-1) |
| OCRia-1 GGUF (Q8_0 / Q6_K) | 4,54B | 8k en la prueba | GGUF Q8_0/Q6_K | ocria-1-model-and-code-license | Hugging Face (llamaindex/OCRia-1-GGUF) |
| Otras builds W4A16 de OCRia-1 | 4,54B | no disponible | W4A16 con `linear_attn` en bf16 (~6,25 GiB) | ocria-1-model-and-code-license | Hugging Face |
| LightOnOCR-3-4B W4A16 | ~4B | no disponible | W4A16 (misma arquitectura Qwen3.5, 3,74 GiB) | no disponible | Hugging Face |

En calidad medida sobre 12 páginas (sin la de miniaturas), esta build obtiene 1,7% CER / 98,4 word F1 frente a 1,2% / 98,6 del Q6_K, dentro del ruido de ejecución. La ventaja diferencial es el footprint (3,74 GiB frente a ~6,25 GiB de otras builds W4A16 y 10,35 GB en bf16).

## Limitaciones y advertencias

- Manuscrito desordenado en formularios: en formularios médicos escaneados y manuscritos (conjunto privado no publicado) a veces rellena filas vacías con entradas inventadas repetidas (por ejemplo, `—) 10 mg` cuatro veces) y omite secciones de plan manuscritas que las builds Q6_K/Q8_0 sí transcriben. No usarlo sin revisión donde importen valores manuscritos (médico, legal, financiero).
- Cuantización rápida: 200 iteraciones de tuning por bloque, con la mayoría de bloques aún mejorando al final; una ejecución más larga (1000+ iteraciones y más datos de calibración) debería reducir la brecha.
- Calibración solo con texto: se usó `NeelNanda/pile-10k`, no imágenes de documentos.
- Páginas dominadas por miniaturas o gráficos: OCRia-1 puede inventar tablas de datos de gráficos hasta agotar el límite de tokens; es comportamiento del modelo base, pero el texto inventado de esta build difiere más del de Q8_0.
- Conjunto de prueba pequeño: 13 páginas públicas y un PDF escaneado privado; no es un benchmark completo como OmniDocBench.
- Hereda todas las limitaciones de OCRia-1 (ver model card original).
- Licencia: OCRia-1 Model and Code License (variante OpenRAIL-M) con posibles restricciones de uso; revisar el archivo LICENSE antes de uso comercial.
- Idioma: solo inglés documentado.
- No afiliada ni respaldada por LlamaIndex.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ashain/OCRia-1-W4A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/llamaindex/OCRia-1
- GGUF oficial de referencia: https://huggingface.co/llamaindex/OCRia-1-GGUF
- Intel AutoRound: https://github.com/intel/auto-round
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/Ashain/OCRia-1-W4A16-AutoRound-GPTQ/blob/main/LICENSE
