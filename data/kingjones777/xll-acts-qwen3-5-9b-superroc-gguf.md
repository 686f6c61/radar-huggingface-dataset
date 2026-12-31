# kingjones777/XLL-Acts-Qwen3.5-9B-SuperRoc-GGUF

## Resumen

XLL-Acts-Qwen3.5-9B-SuperRoc-GGUF es una cuantización GGUF en formato ROCm-FP4 preparada por el usuario kingjones777 a partir del modelo thurstonpowers/xll-acts-qwen3.5-9b. Está pensada para ejecutarse en Super Roc, un motor de inferencia local orientado al chip Strix Halo de AMD (Ryzen AI Max+ 395, gfx1151) con 128 GB de memoria unificada. La release toma como base la revisión `acts-20261118` (revisión `c77dba13`) del modelo original.

El paquete no distribuye únicamente un archivo de pesos, sino un artefacto dual: un GGUF mixto de 4 y 6 bits (4,81 bits por peso de media, 5,38 GB) y un `mmproj` en BF16 (0,92 GB) que aporta el encoder de visión. El pipeline declarado en el Hub es `image-text-to-text`, de modo que la intención de uso es multimodal (texto e imagen), aunque la model card no documenta las capacidades concretas del modelo original más allá de las mediciones de inferencia.

La relevancia de esta ficha radica en que documenta un flujo de despliegue habilitado para hardware AMD de consumo y estación de trabajo: el formato ROCmFP4, el `mmproj` en BF16 y las mediciones en Super Roc 0.20.3 (1899,8 tok/s de prompt processing, 46,92 tok/s de generación, contexto de 131072 tokens cargado). La licencia declarada es Apache 2.0. No hay información sobre idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (existen capas recurrentes según la tabla de precisión del autor; la arquitectura del modelo base no se detalla) |
| Parámetros totales | no disponible (el nombre del repositorio indica "9B", dato no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131072 tokens (valor del comando de servidor publicado y de la medición "Context loaded") |
| Tipos de cuantización | GGUF mixto: ROCmFP4 (4,25–4,5 bits), Q6_K, Q8_0 y FP32; 4,81 bits por peso de media |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF + GGUF mmproj BF16 (918,7 MB) |

Desglose de la cuantización según los encabezados del archivo (datos del autor):

| Parte del modelo | Almacenamiento | Bits por peso | Tamaño |
|---|---|---:|---:|
| Capas feed-forward, atención y recurrentes | ROCmFP4 | 4,25–4,5 | 3,70 GB |
| Cabeza de salida y embedding de entrada | Q6_K | 6,56 | 1,67 GB |
| Capas recurrentes | Q8_0 | 8,5 | 7 MB |
| Capas recurrentes, norms y scales | FP32 | 32 | 4 MB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni su procedimiento de entrenamiento. Los indicios disponibles son indirectos: la tabla de precisión del autor menciona explícitamente "capas recurrentes" junto con capas feed-forward y de atención, lo que apunta a un modelo híbrido con componentes recurrentes; el nombre del modelo base (`qwen3.5-9b`) sugiere una familia Qwen 3.5, sin confirmación documental. No se indica número de tokens de entrenamiento, composición del dataset ni uso de RLHF, DPO u otras técnicas de alineamiento.

La innovación técnica atribuible a esta release es de formato, no de modelo: ROCmFP4, un formato de 4 bits diseñado para GPU AMD con un scale por cada 32 pesos (4,25 bits por peso) o dos scales por cada 32 pesos (4,5 bits por peso). Según el autor, Hugging Face todavía no reconoce estos tipos de tensor, por lo que la etiqueta de tamaño calculada por la plataforma puede no coincidir con la real. El autor documenta una perplejidad de 9,68 sobre un documento técnico en inglés de 11K tokens con contexto de 4096, frente a 9,49 de un Q4_K_M estándar del mismo modelo.

## Capacidades

- Generación de texto: el pipeline GGUF y las mediciones de generación (46,92 tok/s en p1k, 129,9 tok/s en p8k) confirman generación de texto autorregresiva.
- Multimodalidad: el repositorio incluye un `mmproj` BF16 y declara el pipeline `image-text-to-text`; la prueba de visión publicada por el autor figura como "pass". No se documenta si admite audio o vídeo.
- Modo de razonamiento: la model card indica que las "etiquetas think" se pueden activar por petición mediante `chat_template_kwargs.enable_thinking`; el comando publicado arranca con el razonamiento desactivado (`--think off`).
- Tool calling / function calling: el autor mide 7/8 en modo "required" y 7/8 en modo "auto" sobre un conjunto de pruebas no especificado.
- Contexto largo: se carga una ventana de 131072 tokens, con caché de prompt operativa (6961 tokens cacheados frente a 6985 de prompt en el segundo turno).
- Generación de código: capacidad medida con dos prompts de código (media de 41,6 tok/s); no se publican puntuaciones de exactitud de código.
- Idiomas y matemáticas: no disponible; no se puede confirmar sin datos.

## Casos de uso

- Inferencia local de multimodal en Strix Halo: el paquete está compilado y medido para Ryzen AI Max+ 395 con 128 GB de memoria unificada, con 5,38 GB de pesos y 0,92 GB de `mmproj`; se ejecuta con el comando de Super Roc y sirve una API local en 127.0.0.1:8080.
- Asistentes con contexto muy largo en local: la ventana de 131072 tokens permite procesar documentos extensos sin troceado, con caché de prompt que recupera 6961 de 6985 tokens en el segundo turno (evita reprocesar la entrada).
- Automatización con tool calling en flujos locales: el modelo resuelve 7 de 8 llamadas en modo obligatorio y 7 de 8 en modo automático, por lo que puede actuar como agente con herramientas dentro de una estación de trabajo.
- Generación de código asistida sin salida a la nube: 41,6 tok/s de media en dos prompts de código, suficiente para completado interactivo en local.
- Integración en Lemonade: la model card documenta `lemonade pull` y `lemonade chat` con el backend de Super Roc, útil para usuarios de ese entorno de modelos locales.
- Evaluación de cuantizaciones ROCmFP4: el paquete sirve como referencia reproducible (SHA256 por archivo) para comparar perplejidad y velocidad frente a Q4_K_M estándar en GPU AMD.
- Despliegue en GPU AMD RDNA 3 y 4 (preview): la build "AMD Preview 1" apunta a gfx1100/gfx1101/gfx1102/gfx1103, gfx1150/gfx1152 y gfx1200/gfx1201, con la advertencia de que no hay velocidades publicadas y que el offload a memoria de sistema reduce el rendimiento.

## Benchmarks y rendimiento

El autor publica perplejidad y métricas de servidor, no benchmarks de exactitud de tareas.

| Métrica | Valor |
|---|---|
| Perplejidad (documento técnico inglés 11K tokens, contexto 4096) | 9,68 (Q4_K_M estándar: 9,49) |
| Tiempo de carga | 2 s |
| Prompt processing p1k | 1899,8 tok/s |
| Prompt processing p8k | 1982,7 tok/s |
| Generación p1k | 46,92 tok/s |
| Generación p8k | 129,9 tok/s |
| Generación de código | 41,6 tok/s (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Caché de prompt turno 2 | 6961 / 6985 tokens |
| Contexto cargado | 131072 tokens |
| Visión | pass |
| Drafter | off |

Condiciones declaradas: Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.3, una petición a la vez, medido el 2026-11-24. No se publican MMLU, HumanEval, GSM8K ni comparativas con modelos similares; no disponible.

## Requisitos de hardware

- VRAM: los pesos ocupan 5,38 GB y el `mmproj` 0,92 GB, aproximadamente 6,3 GB en total; la memoria adicional depende del contexto, la caché de prompt y de cuántas capas se mantengan en memoria.
- Hardware de referencia: Ryzen AI Max+ 395 (gfx1151), 128 GB de memoria unificada, con Super Roc 0.20.3.
- Otras GPU AMD: build de preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); sin velocidades publicadas.
- Si la GPU tiene menos memoria que el modelo, Super Roc puede mantener capas en memoria de sistema a menor velocidad.
- Gestores de despliegue: Super Roc (serve/llm con flags `--context`, `--mmproj`, `--presence-penalty`, `--prompt-lookup`, `--think`) y Lemonade como front-end; no se documenta compatibilidad con vLLM, TGI ni Ollama.
- Throughput: prompt processing ~1900–1983 tok/s y generación 46,92 tok/s (p1k) hasta 129,9 tok/s (p8k) en el hardware de referencia; la latencia por petición no se publica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLL-Acts-Qwen3.5-9B-SuperRoc-GGUF (este) | no verificado ("9B" en el nombre) | 131072 (servidor) | Perplejidad 9,68; 46,92 tok/s gen. p1k | Apache 2.0 | Hub, GGUF ROCmFP4 |
| Stock Q4_K_M del mismo modelo | no verificado | no disponible | Perplejidad 9,49 | Apache 2.0 | no disponible |
| thurstonpowers/xll-acts-qwen3.5-9b (base) | no disponible | no disponible | no disponible | no disponible | Hub (revisión `acts-20261118`) |

No se dispone de datos comparativos con otros modelos de 9B de la misma categoría; no disponible.

## Limitaciones y advertencias

- La model card advierte de que las releases más recientes del modelo original aceptan otras entradas y producen otras salidas; este archivo corresponde a la revisión `acts-20261118` (revisión `c77dba13`) y debe usarse con los prompts de esa página.
- Perplejidad ligeramente superior a la cuantización Q4_K_M estándar (9,68 frente a 9,49), con la consiguiente pérdida de fidelidad.
- La etiqueta de tamaño de Hugging Face puede ser incorrecta por no reconocer los tipos de tensor ROCmFP4; deben usarse los tamaños de la tabla del autor y verificar SHA256.
- El alcance del recuento de parámetros figura como no verificado; no se debe inferir el tamaño real de los pesos a partir de él.
- Rendimiento medido con una sola petición simultánea; no hay datos de concurrencia ni de latencia bajo carga.
- Las GPU AMD distintas de Strix Halo solo tienen build de preview y no hay velocidades publicadas; el offload a memoria de sistema degrada el rendimiento.
- Riesgo de alucinación, sesgos y calidad multilingüe: no documentados; no disponible.
- Tool calling con una tasa de acierto de 7/8, por lo que requiere validación de argumentos en producción.
- Licencia Apache 2.0 permite uso comercial sin obligación de copyleft, pero el modelo base puede tener condiciones propias no reflejadas aquí.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/XLL-Acts-Qwen3.5-9B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/thurstonpowers/xll-acts-qwen3.5-9b
- Revisión base `acts-20261118`: https://huggingface.co/thurstonpowers/xll-acts-qwen3.5-9b/tree/acts-20261118
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencias de compatibilidad AMD (issue #4): https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Formatos ROCmFPX: https://github.com/charlie12345/ROCmFPX
