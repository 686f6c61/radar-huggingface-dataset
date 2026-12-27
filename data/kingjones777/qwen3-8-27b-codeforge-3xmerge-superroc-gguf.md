# kingjones777/Qwen3.8-27B-CodeForge-3xMerge-SuperRoc-GGUF

## Resumen

Qwen3.8-27B-CodeForge-3xMerge-SuperRoc-GGUF es una cuantización GGUF en formato ROCmFP4 del modelo xtools-at/Qwen3.8-27B-CodeForge-3xMerge, publicada por el usuario kingjones777. El objetivo del repositorio es ofrecer una build optimizada para el motor de inferencia local Super Roc, orientado a chips AMD Strix Halo (Ryzen AI Max+ 395, gfx1151), con soporte de decodificación especulativa mediante un drafter MTP integrado.

El modelo cubre la modalidad image-text-to-text (visión y texto), con una ventana de contexto declarada de 131.072 tokens en la configuración de ejemplo. El archivo principal ocupa 15,3 GB con una media de 4,48 bits por peso, lo que permite ejecutar el modelo completo en un equipo con 128 GB de memoria unificada.

Es relevante ahora porque ilustra la aparición de cuantizaciones de 4 bits específicas para GPU AMD (ROCmFP4, 4,25 bits por peso con una escala por cada 32 pesos) que no son compatibles todavía con el etiquetado automático de Hugging Face, y porque publica métricas de rendimiento medidas en hardware real, algo poco habitual en repositorios de cuantización de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card; el nombre del modelo indica la familia Qwen3.8 y el archivo incluye un drafter MTP y capas recurrentes |
| Parametros totales | No disponible (el nombre indica 27B; el recuento de parámetros del repo está sin verificar y no debe inferirse de él) |
| Parametros activos | No disponible |
| Longitud de contexto | 131.072 tokens (valor cargado en la medición de referencia) |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso), Q6_K (6,56 bits/peso), Q8_0 (8,5 bits/peso), FP32 para normas y escalas; media de 4,48 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, más un archivo mmproj BF16 para la parte multimodal (0,93 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre el entrenamiento del modelo base en la documentación proporcionada. Los metadatos del repositorio lo describen como una cuantización del modelo xtools-at/Qwen3.8-27B-CodeForge-3xMerge (relación `quantized`), que a su vez procede de un merge de tres modelos según el nombre. No consta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La build presenta innovaciones propias de la cuantización y del motor de ejecución, más que de la arquitectura del modelo. El archivo usa ROCmFP4 para capas feed-forward, atención y capas recurrentes, además de un cabezal de borrador (draft head) integrado. La parte multimodal reside en un archivo separado `mmproj` en BF16. El motor Super Roc emplea decodificación especulativa con `speculative mtp`, con lo que combina un drafter MTP con el modelo principal. La precisión se distribuye de forma heterogénea: embeddings de entrada y cabezal de salida en Q6_K, capas recurrentes y draft head en Q8_0, y normas y escalas en FP32.

## Capacidades

- Generación de texto y de código, con métricas específicas de generación de código reportadas por el autor.
- Procesamiento multimodal image-text-to-text: la medición de referencia indica "Vision: pass" con el archivo mmproj BF16.
- Llamada a herramientas (tool calling): se reportan 7 de 8 aciertos en tool calls "required" y 7 de 8 en modo "auto".
- Modo de razonamiento configurable: el comando de ejemplo desactiva el pensamiento con `--think off`, y puede activarse por petición mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Decodificación especulativa con drafter MTP (`--speculative mtp -d 2 --min-draft-tokens 1`) y `--prompt-lookup`.
- Caché de prompt: en el segundo turno se reutilizan 6.961 de 6.985 tokens de prompt.
- Contexto largo efectivamente cargado de 131.072 tokens.

## Casos de uso

- Asistente de programación local: el modelo se orienta a generación de código (32,0 tok/s medidos en dos prompts de código) y puede ejecutarse enteramente en un Ryzen AI Max+ 395 sin GPU discreta, lo que resulta adecuado para entornos de desarrollo con requisitos de privacidad.
- Agentes con uso de herramientas: el soporte de tool calling (7/8 en modo automático) y la ventana de 131.072 tokens permiten mantener historiales largos de conversación con invocaciones encadenadas en un servidor local.
- Análisis de documentos técnicos largos: el autor evalúa el modelo con un documento técnico en inglés de 11.000 tokens (perplejidad 5,21), un escenario representativo de resumen y preguntas sobre documentación extensa.
- Pipelines con imágenes y texto: la modalidad image-text-to-text con el archivo mmproj permite describir capturas de pantalla, diagramas o documentación escaneada en flujos de extracción de información.
- Despliegue en equipos de escritorio con GPU AMD: la build está pensada para Strix Halo y mantiene una vista previa para RDNA 3, RDNA 3.5 y RDNA 4, lo que facilita pruebas en hardware AMD distinto.
- Integración con Lemonade: el autor documenta un flujo `lemonade pull` y `lemonade chat` para usar el modelo desde esa interfaz, adecuado para usuarios que prefieran una capa de gestión de modelos local.
- Servidor local compatible con API HTTP: el comando `superroc serve` expone un endpoint con nombre de modelo servido, útil para conectar aplicaciones existentes mediante API.

## Benchmarks y rendimiento

Las métricas publicadas corresponden a rendimiento de inferencia y calidad de cuantización, no a benchmarks de razonamiento como MMLU o HumanEval.

| Metrica | Valor |
|---|---|
| Perplejidad en documento técnico en inglés de 11K tokens (contexto 4096) | 5,21 (Q4_K_M estándar del mismo modelo: 5,14) |
| Bits por peso (media) | 4,48 |
| Tamaño del archivo principal | 15.309.796.896 bytes (15,3 GB) |
| Prompt processing, p1k | 578,7 tok/s |
| Prompt processing, p8k | 615,1 tok/s |
| Generación, p1k | 26,55 tok/s |
| Generación, p8k | 67,18 tok/s |
| Generación de código | 32,0 tok/s (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Caché de prompt, turno 2 | 6.961 tokens reutilizados de 6.985 |
| Tiempo de carga | 21 s |
| Visión | pass |

Estas cifras se midieron en un Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.0, una petición a la vez, el 2026-11-23. No se han publicado resultados de benchmarks de razonamiento (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: el archivo principal ocupa 15,3 GB y el mmproj 0,93 GB; el modelo completo cabe holgadamente en los 128 GB de memoria unificada del Ryzen AI Max+ 395. No se han publicado cifras de VRAM para GPU discretas.
- GPU objetivo: Strix Halo (Ryzen AI Max+ 395, gfx1151), donde se han medido las cifras de la tabla anterior.
- Vista previa para otras GPU AMD: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante la build AMD Preview 1. El autor advierte de que las GPU con menos memoria que el modelo pueden mantener capas en memoria del sistema a menor velocidad, y no publica velocidades para esos chips.
- No hay datos de ejecución en GPU NVIDIA ni en equipos consumer con menos de 16 GB dedicados.
- Opciones de despliegue: Super Roc (`superroc serve`) y Lemonade con el binario ROCm de Super Roc.
- Latencia y rendimiento: ver la tabla de benchmarks; el tiempo de carga medido es de 21 s y la caché de prompt reutiliza casi todo el prompt en el segundo turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Qwen3.8-27B-CodeForge-3xMerge-SuperRoc-GGUF | 27B (según nombre; no verificado) | 131.072 | GGUF ROCmFP4, 4,48 bits/peso | Apache 2.0 | Perplejidad 5,21; 578,7 tok/s prompt p1k; 26,55 tok/s generación p1k |
| xtools-at/Qwen3.8-27B-CodeForge-3xMerge (modelo base) | No disponible | No disponible | Peso original del base model | No disponible | No disponible en esta ficha |
| Q4_K_M estándar del mismo modelo | 27B (según nombre) | No disponible | GGUF Q4_K_M | Apache 2.0 (presumiblemente la del base) | Perplejidad 5,14 |

No se dispone de información sobre modelos alternativos de la misma categoría con datos comparables en la material proporcionado.

## Limitaciones y advertencias

- Los formatos ROCmFP4 no están reconocidos por Hugging Face, de modo que la etiqueta automática del repositorio puede mostrar un número incorrecto; las tablas del autor proceden de las cabeceras de los archivos.
- El recuento de parámetros del repositorio está sin verificar; no debe deducirse el tamaño real ni el requisito de VRAM a partir de esa cifra.
- El modelo está pensado para el motor Super Roc; no se ha verificado que funcione en llama.cpp estándar u otros motores que no acepten los tipos de tensor ROCmFP4.
- Solo hay velocidades medidas en Strix Halo; la vista previa en RDNA 3, 3.5 y 4 no tiene cifras publicadas y el autor solicita informes de compatibilidad.
- La perplejidad (5,21) es ligeramente peor que la del Q4_K_M estándar (5,14), lo que indica una pérdida pequeña pero real de calidad en la cuantización.
- En el modo de razonamiento se recomienda controlar las etiquetas think; el comando de ejemplo las desactiva por defecto.
- La modalidad de visión depende del archivo mmproj BF16, que debe descargarse y cargarse por separado.
- No hay información sobre idiomas soportados, sesgos, riesgos de alucinación ni comportamiento fuera del inglés (la única evaluación de perplejidad es sobre un documento en inglés).
- El repositorio tiene 0 likes y 1.127 descargas; la evidencia independiente de su comportamiento en producción es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-CodeForge-3xMerge-SuperRoc-GGUF
- Modelo base: https://huggingface.co/xtools-at/Qwen3.8-27B-CodeForge-3xMerge
- Motor Super Roc: https://github.com/kingjones30/superroc
- Guía de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Build de vista previa para GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de informes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- ROCmFPX (formato de cuantización): https://github.com/charlie12345/ROCmFPX
