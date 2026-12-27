# kingjones777/Qwen3.5-2B-ROCmFP4-GGUF

## Resumen
Repositorio de cuantizaciones GGUF del modelo multimodal Qwen3.5-2B de Alibaba (Qwen), publicadas por el usuario kingjones777. El modelo base es un transformer de ~1.880 millones de parámetros con pipeline image-text-to-text, pero esta variante está optimizada para AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) mediante los formatos ROCmFP4 y ROCmFPX, que almacenan pesos en 4,5, 6,5 y 8,25 bits con dos escalas por cada 32 pesos.

El objetivo es ofrecer inferencia acelerada del modelo Qwen3.5-2B en GPU integradas AMD con memoria unificada. Requiere la bifurcación ROCmFPX de llama.cpp o el motor Super Roc: no carga en llama.cpp estándar, Ollama ni LM Studio. El repositorio incluye cuatro cuantizaciones verificadas (entre 1,12 y 1,85 GiB) más el proyector multimodal mmproj en BF16.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en el repositorio (modelo base: Qwen/Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 (1,88 mil millones) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | 131.072 tokens (configuración de referencia en Super Roc) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits), ROCmFPX (6,5 y 8,25 bits), Q6_K (6,56 bits), Q8_0 (8,5 bits); proyector multimodal BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento
No se ha publicado información sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineación del modelo base Qwen/Qwen3.5-2B en el material proporcionado. Los tags del repositorio y las referencias a «capas recurrentes» junto a «capas de atención» sugieren un diseño híbrido, pero el repositorio no lo detalla.

Lo relevante técnicamente son los formatos de cuantización ROCmFP4 y ROCmFPX (dos escalas por cada 32 pesos), creados por el equipo ROCmFPX sobre llama.cpp/ggml. En los archivos Q4_0_ROCMFP4 el feed-forward, la atención y las capas recurrentes usan ROCmFP4 (4,5 bits) y el embedding usa Q6_K (6,56 bits), promediando 5,07 bits por peso. La variante Q6_0_ROCMFPX_AGENT mezcla ROCmFPX de 8 y 6 bits con un «receta AGENT» orientada a mejorar la aceptación de borradores especulativos, aunque el modelo base no trae drafter, por lo que ese beneficio no aplica según el propio autor. No se indica ningún proceso de RLHF/DPO ni de entrenamiento adicional en este repositorio.

## Capacidades
- Generación de texto y conversación multi-turno con 131.072 tokens de contexto.
- Entrada de imagen (image-text-to-text): el repositorio incluye `mmproj-BF16.gguf` (0,67 GB), necesario para imágenes; con la compilación de referencia la visión figura como no soportada y requiere `-fa off`.
- Soporte de tool calling / function calling: el autor reporta 7/8 en llamadas requeridas y automáticas.
- Modo razonamiento (thinking) desactivable por petición mediante `chat_template_kwargs.enable_thinking`; por defecto se lanza con `--think off`.
- Caché de prompt: turno 2 reportado con 6.962 de 6.986 tokens en caché.
- No incluye drafter MTP/EAGLE, por lo que no la decodificación especulativa no aplica.

## Casos de uso
- Inferencia local en GPU AMD integrada: despliegue de un modelo multimodal de 2B en un Ryzen AI Max+ 395 con 128 GB unificados, donde la ventana de 131.072 tokens permite sesiones largas sin fragmentar el contexto.
- Agentes con llamadas a herramientas en local: el soporte de tool calling y el modo thinking configurable permiten construir agentes paso a paso que ejecutan funciones sobre datos locales, con cuantización Q4_0 (1,12 GiB) para minimizar huella.
- Asistentes de código en máquina del desarrollador: el autor mide 129,2 tok/s en generación de código con el archivo Q4_0, suficiente para autocompletado interactivo y revisión de parches en local.
- Análisis de imágenes y documentos escaneados: usando `mmproj-BF16.gguf`, el modelo puede describir o extraer información de imágenes en un flujo sin conexión, siempre con `-fa off`.
- Chat de atención al cliente con histórico largo: los 131.072 tokens de contexto permiten mantener conversaciones con transcripciones extensas y recuperación de contexto (prompt caching verificado con 6.962/6.986 tokens reutilizados).
- Evaluación e integración en flujos de Lemonade: el repositorio documenta `lemonade pull/chat Qwen3.5-2B-ROCmFP4`, lo que facilita probar el modelo en un entorno de chat local con llamadas a llama.cpp personalizadas.
- Prototipado de cuantizaciones ROCmFP4/ROCmFPX en otras GPUs AMD: el autor publica una «AMD Preview 1» para RDNA 3, RDNA 3.5 y RDNA 4, útil para medir rendimiento en gfx110x y gfx120x.

## Benchmarks y rendimiento
No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica mediciones de inferencia en Ryzen AI Max+ 395, 128 GB unificados, Super Roc 0.20.0, una petición a la vez, contexto 131.072:

| Métrica | Valor |
|---|---|
| Tiempo de carga (s) | 1 |
| Prompt tok/s (p1k) | 3865,5 |
| Prompt tok/s (p8k) | 515,8 |
| Generación tok/s (p1k) | 127,0 |
| Generación tok/s (p8k) | 110,15 |
| Generación código tok/s | 129,2 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Caché prompt turno 2 | 6.962 / 6.986 tokens |
| Visión | no soportada en esta compilación |
| Contexto cargado | 131.072 tokens |

Decodificación por variante (300 tokens, mediana de 3, `-ngl 999 -c 4096 -fa on -fit off`):

| Archivo | Ftype | Tamaño | Decode (tok/s) | Correctness |
|---|---|---|---|---|
| Q4_0_ROCMFP4_COHERENT | 102 | 1,12 GiB | 106,44 | 3/3 |
| Q6_0_ROCMFPX_AGENT | 114 | 1,68 GiB | 75,05 | 3/3 |
| Q8_0_ROCMFPX | 111 | 1,83 GiB | 77,38 | 3/3 |
| Q8_0_ROCMFPX_AGENT | 115 | 1,85 GiB | 76,77 | 3/3 |

## Requisitos de hardware
- VRAM/unificada estimada: entre ~1,2 GB (Q4_0) y ~2 GB (Q8_0_AGENT), más 0,67 GB del proyector multimodal BF16; el tamaño total del repositorio es de 7,6 GB.
- GPU objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada. El autor publica una preview para RDNA 3 (gfx1100/1101/1102/1103), RDNA 3.5 (gfx1150/1152) y RDNA 4 (gfx1200/1201), sin velocidades publicadas.
- GPU no AMD (NVIDIA, etc.): no soportado por el formato ROCmFP4/ROCmFPX.
- No cabe en GPU consumer con cuantización estándar vía llama.cpp/Ollama/LM Studio porque los tipos de tensor no están reconocidos por esas compilaciones; se requiere ROCmFPX o Super Roc.
- Opciones de despliegue: Super Roc 0.20.0 (`superroc serve ...`), compilaciones ROCmFPX de llama.cpp, integración documentada con Lemonade. vLLM, TGI y Ollama estándar no están soportados.
- Latencia/throughput: 106–127 tok/s de generación y hasta 3.865 tok/s de procesado de prompt en p1k (Strix Halo, una petición simultánea).
- Con GPU con menos memoria que el modelo, Super Roc puede mantener capas en memoria de sistema a menor velocidad.

## Comparativa con modelos similares
No hay datos de modelos comparables en la información proporcionada. En términos de la misma familia, las variantes disponibles en este repositorio son:

| Variante | Bits medios | Tamaño | Velocidad de decodificación | Notas |
|---|---|---|---|---|
| Q4_0_ROCMFP4_COHERENT | 5,07 | 1,19 GB / 1,12 GiB | 106,44 tok/s | Elegida por el autor: la más rápida y pequeña |
| Q6_0_ROCMFPX_AGENT | 7,64 | 1,8 GB / 1,68 GiB | 75,05 tok/s | Calificada por el autor como la peor opción (más grande y más lenta) |
| Q8_0_ROCMFPX | 8,32 | 1,96 GB / 1,83 GiB | 77,38 tok/s | 8 bits puros |
| Q8_0_ROCMFPX_AGENT | 8,42 | 1,98 GB / 1,85 GiB | 76,77 tok/s | 8 bits con receta AGENT |

## Limitaciones y advertencias
- Requiere obligatoriamente una compilación de llama.cpp con soporte ROCmFP4/ROCmFPX o Super Roc; no carga en llama.cpp estándar, Ollama ni LM Studio.
- Los beneficios de la receta AGENT (mayor aceptación de borradores especulativos) no aplican: el modelo Qwen3.5-2B no incluye drafter MTP/EAGLE.
- La visión no está soportada en la compilación de referencia, pese al tag `image-text-to-text` y a incluir `mmproj-BF16.gguf`; además, el proyector exige `-fa off`.
- Las velocidades publicadas solo son válidas para Strix Halo (gfx1151); el resto de GPUs AMD está en fase de preview sin mediciones.
- Etiquetas de razonamiento: el modo thinking está desactivado por defecto en la orden de ejemplo y se activa por petición.
- No se han publicado resultados de benchmarks de calidad (solo «correctness 3/3» en pruebas del autor), ni evaluación de sesgos ni de idiomas.
- El repositorio no documenta composición del dataset ni proceso de entrenamiento, por lo que el riesgo de alucinación debe asumirse como el del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base hereda cualquier restricción adicional de Qwen/Qwen3.5-2B que no aparece en este repositorio.
- Con modelos tan pequeños (2B) conviene validar el comportamiento de tool calling en producción; en las mediciones del autor se observa 7/8 en algunos casos.
- La velocidad de prompt (3.865 tok/s en p1k) cabe dentro de un único hilo de petición; no hay datos de concurrencia.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-2B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- ROCmFPX (llama.cpp fork): https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de pruebas en otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
