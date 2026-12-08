# gringo1980/gemma4-creative-micro-e2b

## Resumen

Gemma4 Creative Micro E2B es un asistente de ingeniería de prompts construido sobre la arquitectura elástica Gemma 4 E2B de Google, en su variante con cuantización QAT Q4_K_M. Lo desarrolla el usuario independiente gringo1980 como la edición más ligera de su familia Creative, que incluye también las variantes 26B y Nano E4B. El modelo no genera imágenes ni vídeo: transforma un concepto breve en un prompt técnicamente detallado para modelos externos de generación visual (ComfyUI, FLUX, Z-Image, modelos de vídeo), o analiza una imagen de referencia y devuelve prompts, instrucciones de edición y bloques de prompt negativo.

Su relevancia radica en el objetivo de llevar la misma caja de herramientas creativa de las ediciones mayores a equipos con GPUs de 4-8 GB, portátiles y sistemas con memoria limitada. Según las mediciones del autor en una RTX 3090 Ti, el proceso del modelo ocupa entre 3040 y 3308 MiB de VRAM según el contexto y el uso de visión, con una velocidad de generación de 186,5 a 198,2 tok/s en GPU y 19,9 tok/s en CPU.

La ficha corresponde a un repositorio en estado "preparado para publicación, aún no publicado" según la propia model card, con cero descargas y cero likes en el momento de la consulta. El repositorio no incluye pesos: solo contiene un Modelfile y documentación, y la instalación se realiza vía Ollama reutilizando los blobs del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer elástica Gemma 4 E2B (según modelo base); detalles internos no disponibles |
| Parametros totales | no disponible (la nomenclatura E2B sugiere escala de 2B efectivos, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 8192 tokens medidos en las pruebas del autor; máximo oficial no disponible |
| Tipos de cuantizacion | QAT Q4_K_M (Q4_0 en el modelo base); otras no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | Ollama (Modelfile); el repositorio no incluye pesos, se reutilizan blobs del base en formato Ollama |
| Modelo base | google/gemma-4-E2B-it-qat-q4_0-unquantized |
| Tamaño de descarga de pesos | ~4,40 GB (4.402.962.478 bytes, ≈4,10 GiB) |
| Libreria | ollama |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base más allá de describirlo como la "arquitectura elástica Gemma 4 E2B" de Google, cuantizada con QAT (quantization-aware training) en Q4_K_M. No se especifican número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO. El autor tampoco documenta el proceso de ajuste: la edición Micro se construye sobre los pesos del modelo base (vía la variante abliterated huihui_ai/gemma-4-abliterated:E2b-qat) y añade únicamente un system prompt de familia más un addendum específico de Micro que suprime los prompts negativos no solicitados.

La innovación principal no está en el entrenamiento sino en el empaquetado: el repositorio contiene solo el Modelfile y la documentación, de modo que `ollama create` almacena el system prompt y los parámetros junto a los blobs ya descargados del modelo base, sin duplicar pesos. La familia comparte un system prompt byte a byte idéntico entre las tres ediciones, salvo el addendum exclusivo de Micro, lo que según el autor implica que la calidad creativa de Micro no debe asumirse equivalente a la de las ediciones mayores.

## Capacidades

- Expansión detallada de prompts creativos para text-to-image.
- Generación de prompts para text-to-video e image-to-video con movimiento de cámara explícito.
- Análisis de imágenes de referencia y reconstrucción de prompts (visión).
- Instrucciones de edición de imagen que preservan los elementos no modificados.
- Optimización de prompts específicos por modelo (por ejemplo, bloques de etiquetas para ComfyUI).
- Generación de prompt negativo, solo cuando se solicita.
- Reconocimiento automático de intención creativa: clasifica cada petición (text-to-image, image-to-image, text-to-video, image-to-video, análisis de referencia, reconstrucción de prompt, edición de imagen, mejora de prompt u optimización por modelo) y aplica la guía correspondiente sin selección manual de modo.
- Capacidad multimodal de visión limitada al análisis de imágenes de referencia.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Generación de prompts para ComfyUI: el modelo recibe un concepto corto y devuelve un prompt técnicamente detallado con bloques de etiquetas compatibles con ComfyUI, aprovechando su reconocimiento automático de intención para no requerir selección de modo.
- Creación de prompts de vídeo con movimiento de cámara: para flujos text-to-video o image-to-video, el modelo añade indicaciones explícitas de movimiento de cámara, adecuado porque su system prompt está diseñado específicamente para esa tarea.
- Reconstrucción de prompts a partir de una imagen de referencia: el modelo analiza la imagen (consume ~3308 MiB de VRAM a contexto 8192) y devuelve un prompt que reproduce su estilo y composición, útil para replicar estéticas en FLUX o Z-Image.
- Edición de imágenes guiada por prompt: genera instrucciones de edición que preservan los elementos que no deben cambiar, un caso donde la instrucción explícita del system prompt reduce el riesgo de alteraciones no deseadas.
- Estaciones de trabajo con GPU de 4-8 GB: el proceso del modelo ocupa ~3,0-3,2 GB de VRAM en texto y ~3,3 GB con imagen de referencia, por lo que cabe en tarjetas de 4 GB y con holgura en 6-8 GB, según mediciones del autor en una RTX 3090 Ti.
- Despliegue en CPU para prompts cortos: el autor midió 19,9 tok/s y 10,6 s hasta el primer token en modo solo CPU, suficiente para generar prompts breves en portátiles sin GPU dedicada.
- Integración con Open WebUI: la documentación incluye instrucciones de integración, lo que permite usar el modelo como asistente de prompts dentro de una interfaz conversacional local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor aporta métricas de rendimiento medidas en una RTX 3090 Ti con offload completo a GPU:

| Configuracion | VRAM del proceso (medida) |
|---|---|
| Generación de texto, contexto 2048 | 3040 MiB |
| Generación de texto, contexto 4096 | 3048 MiB |
| Generación de texto, contexto 8192 | 3202 MiB |
| Contexto 8192 + imagen de referencia (visión) | 3308 MiB |

| Metrica | Valor medido |
|---|---|
| Carga en frío del modelo | 2,9-3,2 s |
| Generación en caliente (GPU) | 186,5-198,2 tok/s (doce ejecuciones instrumentadas) |
| Solo CPU | 19,9 tok/s; 10,6 s hasta el primer token |
| Suite completa de doce categorías en CPU | 24,8 s de tiempo total (host con RTX 3090 Ti) |

El autor indica que las cifras en GPUs menores y Apple Silicon son estimaciones, no afirmaciones verificadas. No se aportan métricas de calidad; la model card declara explícitamente `metrics: []` y remite a las comprobaciones mecánicas del showcase (tokens malformados, repetición, terminación limpia).

## Requisitos de hardware

- VRAM estimada: ~3,0-3,2 GB para texto a contexto 2048-8192; ~3,3 GB con imagen de referencia a contexto 8192 (medido en RTX 3090 Ti).
- GPU recomendadas: encaje realista en tarjetas de 4 GB; encaje cómodo en 6-8 GB. El autor probó en RTX 3090 Ti con offload completo.
- Cabe en GPU de consumo: sí, en tarjetas de 4 GB o más según las estimaciones del autor; Apple Silicon con 8 GB o más de memoria unificada es un objetivo plausible pero no probado.
- Opciones de despliegue: Ollama (vía `ollama pull gringo1980/gemma4-creative:e2b` o construcción local con `ollama create` a partir del Modelfile); integración documentada con Open WebUI. No se mencionan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: 186,5-198,2 tok/s en GPU; 19,9 tok/s en CPU con 10,6 s hasta el primer token; carga en frío de 2,9-3,2 s.
- Descarga de pesos: ~4,40 GB desde el modelo base; el repositorio en sí no contiene pesos.

## Comparativa con modelos similares

| | 26B (flagship) | Nano E4B | Micro E2B (esta edición) |
|---|---|---|---|
| Instalación Ollama | `gringo1980/gemma4-creative:26b` | `gringo1980/gemma4-creative:e4b` | `gringo1980/gemma4-creative:e2b` |
| Descarga de pesos | ~17,99 GB | ~6,29 GB | ~4,40 GB (≈76% menos que 26B) |
| VRAM medida, texto a contexto 8192 | ~16,3 GiB | 3203 MiB | 3202 MiB |
| VRAM medida, imagen de referencia a 8192 | 18,6-18,8 GiB | 4778 MiB | 3308 MiB |
| Velocidad medida | 129,5-133,7 tok/s | 121-134 tok/s | 186,5-198,2 tok/s |
| Fallback solo CPU | no disponible | no disponible | 19,9 tok/s (medido) |
| Hardware recomendado | ~24 GiB VRAM probados | clase 8-12 GB (estimado) | clase 4-8 GB (estimado) |
| Temperatura por defecto publicada | 1 | 0,7 | 0 |

Las tres ediciones comparten el mismo system prompt de familia, salvo el addendum exclusivo de Micro. El autor advierte que la calidad creativa, el detalle descriptivo y el seguimiento de instrucciones pueden diferir entre ediciones y que Micro no debe asumirse como un reemplazo directo de igual calidad. No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Estado del repositorio: la model card indica "preparado para publicación, aún no publicado"; cero descargas y cero likes en el momento de la consulta. Los nombres de destino en Hugging Face y Ollama son propuestas, no publicaciones confirmadas.
- El autor declara explícitamente que Micro no debe asumirse como un reemplazo de igual calidad creativa que las ediciones 26B y Nano.
- Solo soporta inglés; no se documentan capacidades multilingües.
- No es un modelo de imagen ni de vídeo: genera prompts para modelos externos, no contenido visual.
- El modelo base es una variante abliterated (huihui_ai/gemma-4-abliterated:E2b-qat), lo que puede alterar el comportamiento respecto al Gemma 4 original; no se documentan los efectos concretos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni métricas de calidad; el autor remite solo a comprobaciones mecánicas de formato.
- Las cifras en GPUs menores y Apple Silicon son estimaciones del autor, no pruebas verificadas; solo se midió en RTX 3090 Ti.
- No se documenta soporte de tool calling, function calling ni flujos agénticos.
- Licencia apache-2.0 declarada en el repositorio, pero conviene verificar las condiciones del modelo base de Google antes de uso comercial en producción.
- El contexto máximo no está documentado oficialmente; 8192 tokens es el mayor valor medido por el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gringo1980/gemma4-creative-micro-e2b
- Edición 26B de la familia: https://huggingface.co/gringo1980/gemma4-creative-26b
- Edición Nano E4B de la familia: https://huggingface.co/gringo1980/gemma4-creative-nano-e4b
- Modelo base abliterated en Ollama: huihui_ai/gemma-4-abliterated:E2b-qat
- Documentación de instalación: docs/INSTALL.md (dentro del repositorio)
- Documentación de rendimiento: docs/PERFORMANCE.md (dentro del repositorio)
- Comparativa de la familia: docs/COMPARISON.md (dentro del repositorio)
- Showcase de doce categorías: showcase-prompts/SHOWCASE.md (dentro del repositorio)
