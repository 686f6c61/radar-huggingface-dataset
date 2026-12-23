# akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-MACaQ-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-LiberShift-MACaQ-GGUF es una colección de cuantizaciones GGUF para llama.cpp de un modelo MoE de aproximadamente 95B parámetros (98.492.739.727 pesos completos según los metadatos del Hub) con 7B parámetros activos, derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview` y publicado por el usuario akumaburn. El modelo base es un build con edición de rechazos ("LiberShift", etiquetado como abliterated/uncensored) al que se le ha eliminado deliberadamente el alineamiento de seguridad, y esta versión añade cuantizaciones refinadas mediante MACaQ-R, una técnica que re-resuelve los pesos cuantizados de cada experto frente a activaciones muestreadas del propio modelo.

El interés técnico principal es la metodología de cuantización: los 512 expertos enrutados por capa se entrenaron con quantization-aware training en MXFP4 y solo se publicaron en ese formato, por lo que no existe una copia de mayor precisión. Esto convierte el archivo MXFP4 (59,9 GB) en el techo sin pérdida y obliga a que todas las demás cuantizaciones recuantizen pesos ya de 4 bits. La refinación MACaQ-R reduce drásticamente el daño en los formatos de baja precisión (hasta un 92,3 % de reducción de KL en IQ2_M).

El repositorio ocupa 262,6 GB e incluye un proyector de visión F16 (3,34 GB) para el pipeline image-text-to-text. Cuenta con 9.055 descargas y 2 likes, y se distribuye bajo la licencia `mistral-5-ecosystem-open-weight` con la etiqueta `research-only`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Mistral 5 / NemoChonk), con 512 expertos enrutados por capa en MXFP4 |
| Parametros totales | 98.492.739.727 (~95B) |
| Parametros activos | ~7B (A7B) |
| Longitud de contexto | No disponible en la información proporcionada (los benchmarks se miden a 32K) |
| Tipos de cuantizacion | MXFP4 (lossless), Q3_K_M, IQ3_XXS, Q2_K, IQ2_M, IQ2_XXS (todos salvo MXFP4 refinados con MACaQ-R) |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight` (campo `license: other`), etiqueta `research-only` |
| Formato de pesos | GGUF (llama.cpp) + proyector de visión F16 (`mmproj`) |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 262,6 GB |
| Modelo base | akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 512 expertos enrutados por capa y aproximadamente 7B parámetros activos sobre un total de ~95B. Los expertos fueron entrenados con quantization-aware training en MXFP4 por Mistral y se publicaron únicamente en ese formato; no existe una versión de mayor precisión de los expertos ni en este repositorio ni en el upstream. El modelo base `LiberShift` es un build con edición de rechazos (abliterated) que elimina el alineamiento de seguridad del modelo original `mistralai/NemoChonk-Nano-95B-A7B-Preview`. La edición en sí cuesta KL 0,0131 y +0,2 % de perplejidad frente a la fuente sin editar en el mismo harness de evaluación.

La innovación destacable de esta ficha es la refinación MACaQ-R: en lugar de aceptar el redondeo de llama.cpp, se re-resuelven los pesos cuantizados de cada experto contra activaciones muestreadas del propio modelo. Los resultados medidos con `llama-perplexity --kl-divergence` sobre WikiText-2 test (80 × 512 tokens, vocabulario completo, comparando contra el propio GGUF MXFP4 lossless con perplejidad 6,735) muestran reducciones de KL del 62,6 % en Q3_K_M, 66,3 % en IQ3_XXS, 66,1 % en Q2_K, 92,3 % en IQ2_M y 75,4 % en IQ2_XXS. El caso extremo es IQ2_M: la cuantización 2-bit sin refinar de llama.cpp puntúa KL 1,28 con perplejidad 22,4 (incoherente), mientras que refinada baja a KL 0,098 y +9,6 % de perplejidad.

## Capacidades

- Generación de texto conversacional y razonamiento (etiquetas `reasoning` y `conversational` en los tags).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, con proyector de visión F16 de 3,34 GB).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito: etiquetado como `reasoning`; la model card no detalla el mecanismo.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Comportamiento sin moderación de contenido: el modelo está deliberadamente desalineado y responderá a peticiones dañinas, peligrosas, ilegales o poco éticas que el modelo fuente rechaza.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo sirve como artefacto de estudio para medir cómo la edición de rechazos afecta al comportamiento, comparando respuestas frente al modelo fuente `mistralai/NemoChonk-Nano-95B-A7B-Preview`. La model card lo declara explícitamente como research artifact.
- Evaluación de técnicas de cuantización: los archivos publicados permiten reproducir y comparar el impacto de MACaQ-R frente a las cuantizaciones imatrix estándar de llama.cpp, con métricas KL y perplejidad documentadas para cada tipo.
- Despliegue local en GPU de consumo o workstation: las variantes IQ2_XXS (31,2 GiB) e IQ2_M (36,8 GiB) permiten ejecutar un MoE de ~95B en tarjetas de 32 GB y 40 GB respectivamente, algo inviable con pesos de mayor precisión.
- Inferencia multimodal en local: con el proyector `mmproj` F16 se pueden procesar imágenes y texto en entornos con llama.cpp, por ejemplo para descripción de imágenes o análisis de documentos escaneados.
- Servidores de inferencia con llama.cpp: los archivos GGUF son compatibles con llama.cpp y con endpoints compatibles, lo que permite integrarlos en servicios de chat autoalojados.
- Experimentos de razonamiento sin restricciones de contenido: para investigación sobre comportamiento de modelos sin moderación en entornos controlados y aislados.
- Benchmarking de cuantizaciones en producción: útil para decidir qué nivel de cuantización ofrece el mejor equilibrio calidad/VRAM antes de desplegar modelos MoE similares.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de cuantización (KL y perplejidad) medidas con `llama-perplexity --kl-divergence` sobre WikiText-2 test (80 × 512 tokens, vocabulario completo), comparando contra el propio GGUF MXFP4 lossless (perplejidad 6,735):

| Archivo | Tipo | Tamaño | VRAM (32K ctx) | KL vs lossless | KL sin refinar | Perplejidad | Sin refinar |
|---|---|---|---|---|---|---|---|
| MXFP4 | MXFP4 (lossless) | 59,9 GB | ~59 GiB | 0,000000 | — | 6,735 | — |
| Q3_K_M | Q3_K_M + MACaQ-R | 51,3 GB | 50,8 GiB | 0,0194 | 0,0519 | +1,4 % | +4,2 % |
| IQ3_XXS | IQ3_XXS + MACaQ-R | 41,0 GB | 41,2 GiB | 0,0449 | 0,1331 | +3,4 % | +12,9 % |
| Q2_K | Q2_K + MACaQ-R | 40,7 GB | 41,0 GiB | 0,0782 | 0,2308 | +7,1 % | +23,6 % |
| IQ2_M | IQ2_M + MACaQ-R | 36,2 GB | 36,8 GiB | 0,0983 | 1,2808 | +9,6 % | +232,5 % |
| IQ2_XXS | IQ2_XXS + MACaQ-R | 30,2 GB | 31,2 GiB | 0,2075 | 0,8440 | +20,4 % | +117,0 % |
| mmproj F16 | Proyector de visión | 3,34 GB | — | — | — | — | — |

La edición de rechazos del modelo base cuesta KL 0,0131 y +0,2 % de perplejidad frente al modelo sin editar en el mismo harness. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia a 32K de contexto con proyector de visión cargado, según la tabla del autor:
  - GPU de 80 GB: MXFP4 lossless (~59 GiB), KL 0.
  - GPU de 64 GB: Q3_K_M (50,8 GiB), KL 0,019.
  - GPU de 48 GB: IQ3_XXS (41,2 GiB), KL 0,045.
  - GPU de 40 GB: IQ2_M (36,8 GiB), KL 0,098.
  - GPU de 32 GB: IQ2_XXS (31,2 GiB), KL 0,208.
- GPUs recomendadas por modelo: A100/H100 de 80 GB para MXFP4; A100 80GB o tarjetas de 64 GB para Q3_K_M; tarjetas de 48 GB (por ejemplo A6000/L40S) para IQ3_XXS; tarjetas de 40 GB para IQ2_M; RTX 4090 (24 GB) no cabe en ninguna variante con contexto completo, aunque reducir contexto y omitir el proyector (ahorra 3,3 GiB) reduce requisitos.
- Si cabe en GPU de consumo: no en RTX 4090 (24 GB) con los archivos publicados; IQ2_XXS requiere 31,2 GiB.
- Opciones de despliegue: llama.cpp (formato nativo), endpoints compatibles; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-LiberShift-MACaQ-GGUF (este) | ~95B | ~7B | No disponible (benchmarks a 32K) | mistral-5-ecosystem-open-weight, research-only | GGUF en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | ~95B | ~7B | No disponible | mistral-5-ecosystem-open-weight | Modelo fuente upstream |
| akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift | ~95B | ~7B | No disponible | mistral-5-ecosystem-open-weight | Modelo base sin cuantizar/otras cuantizaciones |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el alineamiento de seguridad se ha eliminado deliberadamente; el modelo intentará cumplir peticiones dañinas, peligrosas, ilegales o poco éticas sin moderación de contenido. La model card lo restringe a fines de investigación, sin garantía y sin responsabilidad del autor.
- Licencia `mistral-5-ecosystem-open-weight` con etiqueta `research-only`: verificar las restricciones de uso comercial en el archivo LICENSE.md antes de cualquier despliegue en producción.
- Los expertos solo existen en MXFP4: no hay copia de mayor precisión, por lo que el archivo lossless es el techo de calidad y todas las demás cuantizaciones recuantizan pesos ya de 4 bits.
- IQ2_XXS es el suelo de calidad (+20,4 % de perplejidad), visible en uso; IQ2_M solo es usable gracias a la refinación MACaQ-R.
- Q2_K está dominado por IQ3_XXS (0,3 GB más grande, 43 % menos KL y un tercio de la deriva de perplejidad); se publica solo por compatibilidad de herramientas.
- Riesgo de alucinación: no disponible en la información proporcionada, aunque la perplejidad elevada en cuantizaciones bajas incrementa el riesgo de incoherencia.
- Idiomas soportados: no disponibles en la información proporcionada.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El tamaño del repositorio (262,6 GB) exige espacio en disco considerable para descargar todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-MACaQ-GGUF
- Modelo base (LiberShift): https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift
- Modelo fuente upstream: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio MACaQ: https://github.com/huawei-csl/MACaQ
- Infografía de KL y perplejidad: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-MACaQ-GGUF/resolve/main/infographic.png
