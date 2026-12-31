# kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix-GGUF

## Resumen

Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix-GGUF es una cuantización comunitaria de Agnes-AI/Agnes-3.0-Flash (modelo de 33B parámetros densos, 262.144 tokens de contexto, texto e imagen) publicada por el usuario kingjones777. El repositorio ofrece dos variantes GGUF cuantizadas a 4 bits con el formato propietario ROCmFP4, pensado para GPUs AMD, junto con un proyector multimodal en BF16 y una cabeza MTP integrada para decodificación especulativa. Incluye además una cuantización guiada por matriz de importancia (imatrix) para reducir el daño de calidad.

La particularidad de este paquete es que está optimizado para AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) y su motor Super Roc, con cifras medidas de 446,3 tok/s de procesamiento de prompt y 25,5 tok/s de generación. Es la segunda compilación del autor: mantiene los mismos tamaños y tipos de tensor que la build estándar, pero redistribuye la precisión con criterio de calidad, obteniendo una KLD un 11,6 % menor frente a BF16 en el mismo tamaño.

La ficha se publica con licencia Apache 2.0 heredada del modelo base y puede resultar relevante para quien quiera ejecutar un modelo multimodal de 33B con contexto muy largo en hardware AMD de memoria unificada, sin depender de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base texto + imagen; el repo solo indica GGUF, MTP y capas feed-forward, atención y recurrentes) |
| Parametros totales | 33B (según la model card, "Preview, 33B dense") |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (modelo base); la build de ejemplo carga 131.072 tokens |
| Tipos de cuantizacion | ROCmFP4 (4,25 o 4,5 bits por peso) en capas feed-forward, atención, recurrentes y cabeza draft; Q6_K en la cabeza de salida; Q5_K o Q6_K en el embedding de entrada; normas y escalas en FP32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj en BF16 GGUF |

Detalle de archivos del repositorio (38,1 GB en total):

| Archivo | Cuantizacion | Bits medios | Tamano |
|---|---|---:|---:|
| Agnes-3.0-Flash-Preview-MTP-imatrix-Q4_0-ROCmFP4-STRIX_LEAN.gguf | 4-bit | 4,42 | 18,05 GB |
| Agnes-3.0-Flash-Preview-MTP-imatrix-Q4_0-ROCmFP4-COHERENT.gguf | 4-bit | 4,67 | 19,06 GB |
| mmproj-Agnes-3.0-Flash-Preview-BF16.gguf | BF16 | no disponible | 0,93 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Agnes-3.0-Flash: la model card de esta cuantización solo menciona que existen capas feed-forward, de atención y recurrentes, lo que sugiere una arquitectura híbrida con componentes recurrentes, pero no se confirma el tipo exacto (transformer, híbrido con SSM, etc.). Tampoco se publican datos sobre tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO.

Sí se describes el proceso de cuantización: las capas principales se almacenan en ROCmFP4, un formato de 4 bits desarrollado para GPUs AMD que usa una escala por cada 32 pesos (4,25 bits) o dos escalas por cada 32 pesos (4,5 bits); la cabeza de salida y, según la variante, el embedding de entrada, se conservan en Q6_K o Q5_K; y las normas y escalas permanecen en FP32. La cuantización se ha guiado con imatrix, y el autor publica una evaluación de calidad frente a BF16 sobre wikitext-2 test (40 fragmentos de 1.023 tokens cada uno, 40.920 tokens puntuados): la variante STRIX_LEAN de esta segunda build obtiene una KLD de 0,0387 frente a 0,0438 de la build estándar, con un 91,52 % de coincidencia en top-1 frente a BF16.

El paquete integra una cabeza MTP (multi-token prediction) para decodificación especulativa dentro del propio GGUF. La model card cita como referencia técnica el formato y los trabajos de llama.cpp de ROCmFPX.

## Capacidades

- Generación de texto conversacional, con soporte de plantilla de chat y modo de razonamiento opcional mediante "etiquetas think".
- Razonamiento paso a paso, activable por petición con `chat_template_kwargs.enable_thinking`.
- Multimodalidad texto-imagen: el repo incluye un proyector `mmproj` en BF16 y el pipeline es `image-text-to-text`; el autor reporta "Vision: pass" en su prueba.
- Decodificación especulativa con la cabeza MTP integrada (parámetro `--speculative mtp -d 3` en Super Roc).
- Generación de código (el autor mide 32,6 tok/s en dos prompts de código).
- Llamadas a herramientas (tool calling): el autor reporta 7/8 aciertos tanto en modo required como auto.
- Caché de prompt: en la segunda vuelta se reutilizan 6.961 de 6.986 tokens.
- El tag `qwen3.5` aparece en el repositorio, aunque no se documenta la relación con ese modelo.

## Casos de uso

- Asistente de programación local en un equipo con Ryzen AI Max+ 395: el modelo generaría código a 32,6 tok/s con 262.144 tokens de contexto, suficiente para cargar repositorios completos en la ventana y mantener conversaciones largas sin recortes.
- Procesamiento de documentos extensos con contexto de 131.072 tokens cargados en la configuración de ejemplo: resumen, extracción de información y preguntas y respuestas sobre manuales o expedientes largos en local.
- Análisis de imágenes y documentos escaneados: el proyector multimodal en BF16 permite pasar imágenes al modelo y obtener descripciones técnicas o extracción de datos dentro de una conversación de texto.
- Agentes con tool calling: el repositorio reporta 7/8 en peticiones con herramientas obligatorias y en modo automático, así que sería adecuado para asistentes que consultan APIs o ficheros mediante funciones.
- Razonamiento en local para tareas de análisis: el modo thinking se activa por petición, lo que permite desactivarlo en tareas simples para ahorrar tokens y activarlo en problemas complejos.
- Despliegue offline o en redes aisladas: al ser GGUF sobre un motor local (Super Roc o llama.cpp) con licencia Apache 2.0, permite ejecutar un modelo de 33B multimodal sin enviar datos a la nube.
- Evaluación de cuantizaciones: el autor publica KLD frente a BF16, de modo que este repositorio sirve como referencia para medir el impacto de la cuantización ROCmFP4 en un modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de conocimiento (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de fidelidad de la cuantización y de velocidad:

| Metrica | Valor |
|---|---|
| KLD vs BF16 (STRIX_LEAN, segunda build) | 0,0387 ± 0,0010 |
| Coincidencia top-1 vs BF16 | 91,52 % |
| Perplejidad frente a BF16 | ×1,0154 (6,4269 ± 0,0777) |
| KLD percentil 99 | 0,3863 |
| Mejora de la segunda build en KLD | -11,6 % (3,5σ) frente a la build estándar |
| Mejora en perplejidad | -0,9 % (0,5σ) |
| Mejora en top-1 | +0,23 pp |

Cifras de velocidad medidas en Super Roc 0.20.0 sobre Ryzen AI Max+ 395, 128 GB (una petición a la vez, 2026-11-23):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 4 s |
| Prompt tok/s (p1k) | 446,3 |
| Prompt tok/s (p8k) | 440,5 |
| Generación tok/s (p1k) | 25,5 |
| Generación tok/s (p8k) | 34,86 |
| Generación de código tok/s | 32,6 |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Caché de prompt en turno 2 | 6.961 / 6.986 tokens |
| Visión | pass |

## Requisitos de hardware

- VRAM o memoria unificada estimada: los archivos de pesos ocupan 18,05 GB (STRIX_LEAN) y 19,06 GB (COHERENT), más 0,93 GB del `mmproj`; hay que añadir la memoria para contexto (hasta 131.072 tokens en la configuración de ejemplo) y el estado de decodificación especulativa, que la model card no cuantifica.
- GPU recomendada principal: AMD Ryzen AI Max+ 395 / Radeon 8060S (Strix Halo, gfx1151) con 128 GB de memoria unificada, la plataforma para la que se compila y mide.
- Compatibilidad en otras AMD: compilación de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, algunas capas se quedan en memoria del sistema a menor velocidad.
- GPUs NVIDIA (A100, H100, RTX 4090): no se mencionan; el tensor ROCmFP4 está pensado para AMD y la model card advierte de que la etiqueta de Hugging Face para este repositorio puede no reflejar el formato real.
- Opciones de despliegue: motor Super Roc (servidor OpenAI compatible) y Lemonade como cliente; el paquete deriva de llama.cpp/ggml (MIT), pero no se documenta su ejecución directa con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y rendimiento medidos: carga en 4 s, 446,3 tok/s de prompt (p1k) y 25,5–34,86 tok/s de generación según el tamaño de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia |
|---|---|---|---|---|
| Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix-GGUF (esta ficha) | 33B denso | 262.144 tokens | GGUF ROCmFP4, AMD Strix Halo y otras AMD | apache-2.0 |
| kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-GGUF (build estándar) | 33B denso | 262.144 tokens | GGUF ROCmFP4, mismos tipos de tensor | apache-2.0 |
| Agnes-AI/Agnes-3.0-Flash (modelo base) | 33B denso | 262.144 tokens | Pesos sin cuantizar (no se especifica formato) | apache-2.0 (según esta ficha) |

No se dispone de información sobre otros modelos de 33B con contexto comparable para una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- La model card no documenta sesgos del modelo base ni riesgos de alucinación específicos; al ser una cuantización de 4 bits, existe pérdida respecto a BF16 documentada en KLD (0,0387) y perplejidad (×1,0154).
- El formato ROCmFP4 está pensado para GPUs AMD; Hugging Face no reconoce esos tipos de tensor y la etiqueta de tamaño del repositorio puede mostrar cifras distintas a las reales. El paquete no está pensado para hardware NVIDIA.
- Las velocidades publicadas corresponden solo a Strix Halo (gfx1151); en otras AMD la compatibilidad es de vista previa y sin datos de rendimiento. Si el modelo no cabe en la GPU, baja de forma notable la velocidad por el uso de memoria del sistema.
- El despliegue documentado depende del motor Super Roc y del modo servidor; la versión de Super Roc (0.20.0) y la configuración deben coincidir para reproducir las cifras.
- La información sobre idiomas soportados no está disponible, por lo que no se puede asegurar su calidad más allá del inglés que aparece en la documentación.
- La licencia es Apache 2.0, por lo que permite uso comercial según los términos de esa licencia; el autor de la cuantización no añade restricciones explícitas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.0-Flash
- Build estándar: https://huggingface.co/kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Guía de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Compilación AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencias sobre otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
