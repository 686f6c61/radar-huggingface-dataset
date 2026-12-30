# goldnode/gemma-4-26B-A4B-it-gnde-GGUF

## Resumen

Gemma 4 26B A4B (it) es un modelo de lenguaje de Google disponible en Hugging Face como `google/gemma-4-26B-A4B-it`. Se trata de un modelo de tipo mixture-of-experts (MoE) con aproximadamente 25.230 millones de parámetros totales, del cual solo se activa una fracción por token (A4B indica alrededor de 4.000 millones de parámetros activos). Está afinado para instrucciones ("it") y su licencia declarada en el repositorio es Apache 2.0, con enlace a la licencia oficial de Gemma.

La ficha que nos ocupa, `goldnode/gemma-4-26B-A4B-it-gnde-GGUF`, es una cuantización GGUF del modelo base realizada por el usuario goldnode. El interés de esta versión radica en su método de cuantización "gnde", que según la model card selecciona los formatos de cada matriz mediante medición en lugar de aplicar reglas fijas. El resultado son archivos más pequeños que las cuantizaciones estándar equivalentes y con menor divergencia KL respecto al modelo original, lo que permite ejecutar un modelo de 25.000 millones de parámetros (MoE) en tarjetas gráficas de 12, 16 y 24 GB sin cambiar a un modelo de menor tamaño.

La relevancia práctica de esta ficha es que facilita el despliegue local del modelo en hardware de consumo. Con 4991 descargas y actualizaciones recientes (diciembre de 2026), la versión GGUF cubre el caso de uso típico de desarrolladores que quieren ejecutar Gemma 4 26B A4B en llama.cpp, LM Studio, Ollama o tensrun, sacrificando una fracción mínima de fidelidad frente al modelo en precisión completa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), transformador (según la nomenclatura A4B del modelo base) |
| Parametros totales | 25.233.142.046 (aprox. 25,2 mil millones) |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4 mil millones activos; no confirmado en la información) |
| Longitud de contexto | no disponible en los metadatos; la model card usa ventanas de 8192 tokens en las mediciones |
| Tipos de cuantizacion | GGUF: IQ3_XXS (10,70 GB), IQ4_XS (13,37 GB), Q4_K_M (16,61 GB) en la versión gnde |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (enlace a la licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | GGUF (safetensors en el modelo base google/gemma-4-26B-A4B-it) |

## Arquitectura y entrenamiento

El modelo base es un mixture of experts de Google. Los metadatos del Hub indican 25.233.142.046 parámetros de pesos completos. El sufijo A4B identifica un MoE con aproximadamente 4.000 millones de parámetros activos por token, lo que permite que la inferencia sea mucho más rápida que la de un modelo denso del mismo tamaño. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas concretas (como decodificación especulativa o atención lineal). Tampoco se especifica el número exacto de expertos ni el ratio de activación.

La versión GGUF de goldnode aplica una cuantización "gnde" en la que los formatos de cuantización de cada matriz se eligen mediante medición, no con reglas fijas. Las métricas publicadas comparan cada archivo gnde con su equivalente estándar, ambas frente al modelo en precisión completa sobre 120 conversaciones propias con ventanas de 512 tokens: IQ3_XXS obtiene divergencia KL media 0,858 y 78,8% de coincidencia en el siguiente token frente a 1,326 y 73,3% del IQ3_XXS estándar; IQ4_XS obtiene 0,408 y 86,3% frente a 0,626 y 83,3%; y Q4_K_M obtiene 0,295 y 89,0% frente a 0,464 y 85,3%. Además, los archivos gnde son marginalmente más pequeños que los estándar del mismo nombre (10,70 vs 11,33 GB, 13,37 vs 13,92 GB y 16,61 vs 16,80 GB).

## Capacidades

- Generación de texto conversacional para tareas de instrucciones, con el pipeline `text-generation` declarado.
- Razonamiento y generación de código y matemáticas: capacidades esperadas de un modelo instructivo de esta familia, aunque la información proporcionada no las evalúa con benchmarks propios.
- Soporte multilingüe: no disponible (el repo no declara idiomas).
- Ejecución local en programas que leen GGUF: llama.cpp, LM Studio, Ollama y tensrun.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidad específica del MoE: cada token activa solo una fracción del modelo, de modo que un archivo GGUF más grande que la VRAM disponible puede ejecutarse dejando parte de los expertos en memoria del sistema.
- Modo "thinking": no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en portátil o PC de gama media con GPU de 12 GB: usar el archivo `IQ3_XXS` (10,70 GB) en llama.cpp para obtener unos 148 tokens por segundo generando respuestas con contexto de 8k, dejando aproximadamente 1 GB de VRAM para el escritorio.
- Despliegue en GPU de 16 GB: usar `IQ4_XS` (13,37 GB) para obtener unos 118 tokens por segundo en una RTX 5060 Ti 16 GB, con 86,3% de coincidencia de siguiente token con el modelo original.
- Despliegue en GPU de 24 GB: usar `Q4_K_M` (16,61 GB) con la menor divergencia KL (0,295) y 89,0% de coincidencia de siguiente token, adecuado cuando prioriza fidelidad sobre velocidad.
- Asistente conversacional offline en estaciones de trabajo con Linux: lanzar `llama-server -hf goldnode/gemma-4-26B-A4B-it-gnde-GGUF:IQ4_XS` y exponer una API local compatible con el cliente que use el equipo.
- Integración en Ollama: `ollama run hf.co/goldnode/gemma-4-26B-A4B-it-gnde-GGUF:IQ4_XS` para prototipado rápido de aplicaciones de chat sin gestionar pesos manualmente.
- Inferencia con GPU limitada mediante tensrun: en una tarjeta de 8 GB con `IQ3_XXS` y ~16 GB de RAM del sistema se obtienen 104-113 tokens por segundo generando y ~2.110 leyendo prompts largos, gracias a que tensrun mantiene los expertos en uso en la tarjeta automáticamente.
- Evaluación de pipelines de código y razonamiento en entornos sin acceso a modelos en la nube: el modelo instructivo con cuantización IQ4_XS o Q4_K_M permite integrar generación de código en herramientas locales de CI o IDE plugins sin exposición de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de fidelidad de la cuantización frente al modelo en precisión completa:

| Archivo | Tamano | KL media | Coincidencia siguiente token | Equivalente estándar (tamaño / KL / coincidencia) |
|---|---|---|---|---|
| gnde IQ3_XXS | 10,70 GB | 0,858 | 78,8% | IQ3_XXS (11,33 GB / 1,326 / 73,3%) |
| gnde IQ4_XS | 13,37 GB | 0,408 | 86,3% | IQ4_XS (13,92 GB / 0,626 / 83,3%) |
| gnde Q4_K_M | 16,61 GB | 0,295 | 89,0% | Q4_K_M (16,80 GB / 0,464 / 85,3%) |

Rendimiento medido en llama.cpp sobre RTX 5060 Ti 16 GB (Linux):

| Archivo | Generacion (tok/s) | Lectura de prompt (tok/s) | VRAM a 8k contexto |
|---|---|---|---|
| IQ3_XXS | 148 | no disponible | 10,7 GB (tensrun 10,9 GB) |
| IQ4_XS | 118 (117 en la nota del fabricante) | 3.990 | 13,2 GB (tensrun 13,4 GB) |
| Q4_K_M | no medido | no disponible | ~16,2 GB |

Con tensrun 0.5.1 (RTX 5060 Ti 16 GB parcialmente ocupada, Core i7-10700K, Linux):

| GPU | Archivo | Generacion (tok/s) | Lectura de prompt largo (tok/s) |
|---|---|---|---|
| 8 GB | IQ3_XXS | 104-113 | 2.110 |
| 12 GB | IQ4_XS | 96-103 | 2.370 |
| 16 GB | Q4_K_M | 95-102 | 2.530 |

## Requisitos de hardware

- VRAM estimada para inferencia a 8k de contexto: ~10,7 GB para IQ3_XXS, ~13,2 GB para IQ4_XS y ~16,2 GB para Q4_K_M (unidades de tarjeta, es decir GiB).
- GPU recomendadas: RTX 5060 Ti 16 GB (usada para las mediciones oficiales), tarjetas de 12 GB para IQ3_XXS e IQ4_XS, tarjetas de 24 GB para Q4_K_M sin problema. El uso con GPU NVIDIA es requisito para tensrun; la model card indica que no debe compararse con una tarjeta real de 8 GB o 12 GB, que puede ser más lenta.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB, 16 GB y 24 GB con el archivo correspondiente. En una GPU de 16 GB el archivo `IQ4_XS` cabe entero (117 tok/s generando, 3.990 leyendo prompt), mientras que el Q4_K_M estándar requiere mover parte del modelo a memoria del sistema (94 tok/s generando, 2.000 leyendo).
- Con GPU de 8 GB, el modelo completo no cabe; puede ejecutarse con tensrun dejando los expertos no activos en RAM del sistema (necesita unos 16 GB de memoria del sistema para la fila de 8 GB).
- Opciones de despliegue: llama.cpp (servidor y CLI, con la opción `--moe-cache-fit` en versiones nuevas), Ollama, LM Studio, tensrun (cliente de goldnode).
- Latencia y throughput estimados: ver las tablas de la sección de benchmarks. En IQ4_XS sobre RTX 5060 Ti 16 GB, 118 tok/s generando y 3.990 tok/s leyendo prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B A4B (it) gnde IQ4_XS (esta ficha) | 25,2 mil M totales (MoE) | no disponible (medido a 8k) | 86,3% coincidencia con el original | Apache 2.0 | GGUF, 5k descargas |
| Gemma 4 26B A4B (it) gnde Q4_K_M | 25,2 mil M totales (MoE) | no disponible (medido a 8k) | 89,0% coincidencia con el original | Apache 2.0 | GGUF |
| Gemma 4 26B A4B (it) estándar Q4_K_M | 25,2 mil M totales (MoE) | no disponible | 85,3% coincidencia con el original | Apache 2.0 | GGUF estándar |
| Gemma 4 12B (gnde, familia) | ~12 mil M (modelo base) | no disponible | no disponible | Apache 2.0 (según enlace de licencia Gemma 4) | GGUF (otro repo de goldnode) |
| Gemma 4 E4B (gnde, familia) | ~4 mil M (modelo base) | no disponible | no disponible | Apache 2.0 (según enlace de licencia Gemma 4) | GGUF (otro repo de goldnode) |

La model card indica que, en tarjetas de 12 GB, Gemma 4 26B A4B gnde `IQ3_XXS` es más capaz que Gemma 4 12B `Q4_K_M`; en tarjetas de 8 GB recomienda elegir entre 12B `Q3_K_M` y E4B `Q4_K_M` según prioridad (capacidad frente a velocidad). No se comparan con modelos de otras familias.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: incluso en `Q4_K_M` gnde, solo el 89,0% de los siguientes tokens coinciden con el modelo en precisión completa; en `IQ3_XXS`, la coincidencia baja al 78,8%. No debe usarse si la tarea exige máxima precisión del modelo original.
- El modelo base es un MoE de 25,2 mil millones de parámetros; su ejecución completa requiere hardware con GPU NVIDIA si se quiere aprovechar el offload automático de expertos de tensrun. En otros programas hay que elegir manualmente un archivo que quepa en la VRAM.
- El archivo `Q4_K_M` es el predeterminado cuando no se especifica etiqueta; en tarjetas de 16 GB conviene pedir explícitamente `IQ4_XS` y en 12 GB `IQ3_XXS`.
- `Q4_K_M` no tiene medición de velocidad publicada; solo tiene mediciones de fidelidad y de uso de VRAM.
- La model card advierte de que las velocidades de tensrun se midieron en una RTX 5060 Ti 16 GB con parte de su memoria ocupada; una tarjeta real de 8 o 12 GB puede ser más lenta.
- La licencia declarada es Apache 2.0, pero el enlace apunta a la licencia de Gemma 4; conviene revisar los términos oficiales de Google para uso comercial antes de desplegar en producción.
- No se dispone de datos sobre sesgos, idiomas soportados ni comportamiento en dominios sensibles del modelo base.
- No se dispone de información sobre tool calling, agentes, modo thinking ni benchmarks estándar del modelo base, por lo que no se pueden garantizar esas capacidades en esta cuantización.
- El repositorio tiene 0 "likes" y 4.991 descargas; es una cuantización de un tercero, no una versión oficial de Google. Para producción, considerar validar el servicio frente al modelo base oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/gemma-4-26B-A4B-it-gnde-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Cliente tensrun: https://github.com/goldnode/tensrun
- Cuantizaciones hermanas (familia Gemma 4 gnde):
  - Gemma 4 E2B: https://huggingface.co/goldnode/gemma-4-E2B-it-gnde-GGUF
  - Gemma 4 E4B: https://huggingface.co/goldnode/gemma-4-E4B-it-gnde-GGUF
  - Gemma 4 12B: https://huggingface.co/goldnode/gemma-4-12B-it-gnde-GGUF
