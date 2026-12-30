# kingjones777/Qwen3.5-9B-ROCmFP4-GGUF

## Resumen

Qwen3.5-9B-ROCmFP4-GGUF es una colección de cuantizaciones GGUF del modelo Qwen3.5-9B publicada por el usuario kingjones777, orientada a la ejecución de modelos multimodales en GPUs AMD, concretamente en el chip Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151 / RDNA 3.5). El modelo original Qwen3.5-9B lo desarrolla el equipo Qwen de Alibaba, mientras que esta publicación aporta los pesos cuantizados con formatos propietarios ROCmFP4 y ROCmFPX, un proyector multimodal mmproj-BF16.gguf y un motor de inferencia propio llamado Super Roc (versión 0.28.1).

La relevancia de esta publicación reside en que ofrece pesos de aproximadamente 5,4 a 9,4 GB con los que se alcanzan hasta 2.377 tok/s de procesamiento de prompt y hasta 158 tok/s de generación en el chip integrado Strix Halo, cifras medidas con decodificación especulativa mediante un drafter DFlash2 de terceros. El modelo base cuenta con 8.953.803.264 parámetros en los metadatos del Hub (unos 8,95 mil millones), soporta contexto de 131.072 tokens según la invocación de ejemplo de la model card, y licencia Apache 2.0.

Es importante señalar que este repositorio no es el modelo oficial de Qwen: es una cuantización comunitaria con requisitos no estándar (motor Super Roc, ficheros .recipe.json, tipos de tensor ROCmFP4/ROCmFPX que Hugging Face aún no reconoce). El repositorio original de referencia es Qwen/Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (modelo base Qwen/Qwen3.5-9B, con capas feed-forward, atención y recurrentes según la descripción de la model card); multimodal image-text-to-text |
| Parametros totales | 8.953.803.264 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica en la información que sea un modelo MoE) |
| Longitud de contexto | 131.072 tokens según el ejemplo de lanzamiento (--context 131072); la model card indica que un valor menor reduce la memoria necesaria |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits, dos escalas cada 32 pesos), ROCmFP5, ROCmFPX 6-bit (6,5 bits), ROCmFPX 8-bit (8,25 bits), Q6_K (6,56 bits), Q8_0 (8,5 bits); normas y escalas en FP32 |
| Idiomas soportados | no disponible (el Hub no lista idiomas; las pruebas de la model card se hicieron con textos en inglés y código) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficherros .gguf) más ficheros .recipe.json por variante y mmproj-BF16.gguf (BF16, 0,92 GB) |

Variantes incluidas en el repositorio (extraídas de la model card):

| Fichero | Cuantización | Bits por peso (media) | Tamaño |
|---|---|---|---:|
| `Qwen3.5-9B-ROCmFP4-LEAN-w3.gguf` | ROCmFP4 | no disponible | 5,4 GB |
| `Qwen3.5-9B-ROCmFP5-FAST-w3.gguf` | ROCmFP5 | no disponible | 6,0 GB |
| `Qwen3.5-9B-ROCmFP5-COHERENT-w3.gguf` | ROCmFP5 | no disponible | 6,3 GB |
| `Qwen3.5-9B-Q4_0_ROCMFP4_COHERENT.gguf` | mixta 4/6 bits | 4,97 | 5,56 GB |
| `Qwen3.5-9B-Q6_0_ROCMFPX_AGENT.gguf` | mixta 6/8 bits | 7,57 | 8,48 GB |
| `Qwen3.5-9B-Q8_0_ROCMFPX.gguf` | 8 bits | 8,31 | 9,3 GB |
| `Qwen3.5-9B-Q8_0_ROCMFPX_AGENT.gguf` | 8 bits | 8,41 | 9,41 GB |
| `mmproj-BF16.gguf` | BF16 | no disponible | 0,92 GB |

El tamaño total del repositorio en el Hub es de 51,3 GB, lo que incluye todas las variantes y ficheros auxiliares.

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Qwen3.5-9B en la información proporcionada. La model card de esta cuantización menciona explícitamente capas feed-forward, capas de atención y capas recurrentes, lo que sugiere una arquitectura híbrida con componentes recurrentes, aunque no se especifica el tipo concreto (SSM, Mamba u otro). El modelo es multimodal: incluye un proyector mmproj-BF16.gguf para entrada image-text-to-text, y el pipeline declarado en el Hub es "image-text-to-text".

El modelo base Qwen3.5-9B se describe como el modelo "post-trained" de la familia Qwen3.5, cuyo punto de partida es Qwen/Qwen3.5-9B-Base. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La model card menciona que el razonamiento ("thinking") se puede activar o desactivar durante la inferencia, y que las mediciones se realizaron con thinking desactivado, temperatura 0 y una petición simultánea.

La innovación técnica destacable de esta publicación es la cuantización ROCmFP4, un formato de 4 bits diseñado para GPUs AMD que emplea 4,5 bits por peso con dos escalas cada 32 pesos, junto con el motor Super Roc, que incorpora decodificación especulativa con un drafter DFlash2 (qwen3.5-9b-dflash2-Q4_K_M.gguf) de oneiron-dev. La model card reporta una métrica de fidelidad ("same next word") que mide la coincidencia de la primera opción de siguiente palabra frente al modelo Qwen3.5-9B en precisión completa sobre 10.341 posiciones de prosa inglesa, código y chats: 93,8 % para LEAN, 95,4 % para FAST, 96,4 % para COHERENT y 90,6 % para el fichero anterior Q4_0_ROCMFP4_COHERENT.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta conversational en el Hub, pipeline image-text-to-text).
- Procesamiento de imágenes como entrada mediante el proyector mmproj-BF16.gguf (capacidad multimodal image-text-to-text).
- Generación de código, con mejor velocidad reportada en tareas de código que en prosa (por ejemplo, 85,7 tok/s en código 4K frente a 53,9 tok/s en prosa 4K con LEAN).
- Razonamiento con modo "thinking" activable y desactivable; las mediciones de rendimiento de la model card se hicieron con thinking desactivado.
- Decodificación especulativa con drafter DFlash2 externo, integrada en el motor Super Roc.
- Conversación con contexto largo: el ejemplo de lanzamiento usa 131.072 tokens de contexto y las pruebas incluyen prompts de hasta 46.000 tokens.
- Soporte de llamadas a herramientas y modo agente: no confirmado explícitamente en la información disponible, aunque existen variantes etiquetadas AGENT (Q6_0_ROCMFPX_AGENT y Q8_0_ROCMFPX_AGENT), lo que sugiere afinado o configuración específica para flujos de agente.
- Capacidades multilingües: no disponible (no se documentan idiomas soportados).

## Casos de uso

- Asistente conversacional local en un equipo con Ryzen AI Max+ 395: el modelo cabe completo en los 128 GB de memoria unificada del chip y alcanza hasta 158 tok/s de generación, lo que permite mantener una conversación interactiva con contexto de 131.072 tokens sin depender de la nube.
- Análisis de documentos largos con entrada de imágenes: la combinación de contexto de 131.072 tokens, el proyector mmproj-BF16 y el pipeline image-text-to-text permite procesar informes, capturas de pantalla o PDF renderizado a imagen junto con preguntas sobre su contenido.
- Asistencia a la programación en editor o IDE local: las pruebas de la model card miden tareas de programación con hasta 85,7 tok/s y un procesamiento de prompt de más de 2.300 tok/s, adecuado para completado de código y refactorizaciones en un portátil o mini-PC con Strix Halo.
- Generación de código en pipelines de integración continua: el modelo se expone como servidor HTTP con `superroc serve` en 127.0.0.1, por lo que puede consumirse desde scripts de CI para revisión de diffs, generación de pruebas o resúmenes de cambios.
- Prototipado y evaluación de cuantizaciones: con cuatro niveles de precisión (LEAN, FAST, COHERENT y los ficheros Q6/Q8 anteriores) y su métrica de fidelidad de siguiente palabra, el repositorio sirve como banco de pruebas para medir el compromiso entre tamaño, velocidad y calidad frente al modelo en precisión completa.
- Despliegue en GPU AMD con memoria limitada: los ficheros de 5,4 a 6,3 GB permiten ejecutar un modelo de 9B en GPUs RDNA 3, RDNA 3.5 o RDNA 4 (build de vista previa AMD Preview 1), con la opción de mantener capas en memoria del sistema a menor velocidad cuando la VRAM no alcanza.
- Procesamiento por lotes de texto con prompt caching desactivado: las mediciones con caché de prompt vacía y una petición a la vez marcan un escenario conservador para evaluar rendimiento real en tareas de análisis de documentos o clasificación masiva.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí incluye datos de rendimiento de inferencia y fidelidad de cuantización, medidos en Ryzen AI Max+ 395 (gfx1151), 128 GB, perfil de energía "performance", unos 140 W bajo carga, Super Roc 0.28.1, thinking desactivado, temperatura 0, una petición a la vez, caché de prompt vacía y 128 tokens generados.

| Métrica | LEAN (5,4 GB) | FAST (6,0 GB) | COHERENT (6,3 GB) |
|---|---:|---:|---:|
| Procesamiento de prompt, máximo (tok/s) | 2.377 | 2.128 | 2.079 |
| Generación, máximo (tok/s) | 158,0 | 148,0 | 137,0 |
| Misma siguiente palabra que el original | 93,8 % | 95,4 % | 96,4 % |
| Prosa 4K (prompt / generación, tok/s) | 2.377 / 53,9 | 2.128 / 50,2 | 2.079 / 47,2 |
| Código 4K (prompt / generación, tok/s) | 2.356 / 85,7 | 2.120 / 78,7 | 2.066 / 60,1 |
| Prosa 32K (prompt / generación, tok/s) | 1.958 / 47,9 | 1.780 / 45,6 | 1.750 / 42,1 |
| Código 32K (prompt / generación, tok/s) | 1.869 / 77,2 | 1.704 / 70,7 | 1.674 / 65,3 |

Notas de medición: los textos son prompts públicos de 3.200 a 46.000 tokens (Strix Benchmarks); "máximo" es la mejor velocidad medida con cada fichero sobre esos textos o sobre tres tareas de programación; la métrica de "misma siguiente palabra" se calcula sobre 10.341 posiciones. El fichero anterior `Qwen3.5-9B-Q4_0_ROCMFP4_COHERENT.gguf` (5,56 GB) obtiene 90,6 % de fidelidad. Con Super Roc 0.20.0 y el mismo equipo se midieron 1.214,6 tok/s de procesamiento de prompt y 40,13 tok/s de generación (40,4 tok/s en código). No hay comparación con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: de 5,4 GB (LEAN) a 9,41 GB (Q8_0_ROCMFPX_AGENT) solo para pesos, más 0,92 GB del proyector mmproj-BF16 y la memoria de contexto (el parámetro --context controla el tamaño; con 131.072 tokens la demanda crece considerablemente).
- GPU objetivo: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151), el chip para el que está ajustado Super Roc; la model card reporta 128 GB de memoria y unos 140 W bajo carga en perfil "performance".
- Otras GPUs AMD: build de vista previa AMD Preview 1 con soporte para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- Si la GPU tiene menos memoria que el modelo, es posible mantener algunas capas en memoria del sistema, a menor velocidad.
- GPU NVIDIA (A100, H100, RTX 4090) o Apple Silicon: no disponible (la información no documenta compatibilidad con estas plataformas; los tipos de tensor ROCmFP4/ROCmFPX son específicos de AMD y Hugging Face aún no los reconoce).
- Motores de despliegue: Super Roc 0.28.1 o superior (servidor HTTP mediante `superroc serve`); no se documenta compatibilidad con vLLM, Ollama o TGI. Los ficheros son GGUF y provienen de llama.cpp, pero la model card solo detalla el uso con Super Roc.
- Decodificación especulativa: requiere descargar aparte el drafter DFlash2 de oneiron-dev (`qwen3.5-9b-dflash2-Q4_K_M.gguf`) y pasar `--dflash-model`.
- Latencia y throughput: hasta 2.377 tok/s de procesamiento de prompt y 158 tok/s de generación en el máximo; en las pruebas detalladas, generación de 42,1 a 85,7 tok/s según longitud y tipo de contenido. Con Super Roc 0.20.0: 40,13 tok/s de generación.
- Consumo y límite térmico: un límite de potencia menor reduce la velocidad (la model card lo advierte explícitamente).

## Comparativa con modelos similares

No se proporcionan en la información disponible datos comparativos con otros modelos. La única comparación interna es entre las variantes cuantizadas de este mismo repositorio:

| Variante | Tamaño | Generación máx. (tok/s) | Fidelidad (misma siguiente palabra) | Compromiso |
|---|---:|---:|---:|---|
| LEAN (ROCmFP4) | 5,4 GB | 158,0 | 93,8 % | Menor tamaño y mayor velocidad, menor fidelidad |
| FAST (ROCmFP5) | 6,0 GB | 148,0 | 95,4 % | Punto intermedio |
| COHERENT (ROCmFP5) | 6,3 GB | 137,0 | 96,4 % | Mayor fidelidad, menor velocidad |
| Q4_0_ROCMFP4_COHERENT (anterior) | 5,56 GB | no disponible | 90,6 % | Versión previa, menor fidelidad |
| Q6_0_ROCMFPX_AGENT | 8,48 GB | no disponible | no disponible | Más precisión y etiqueta de agente |
| Q8_0_ROCMFPX / _AGENT | 9,3 / 9,41 GB | no disponible | no disponible | Máxima precisión del repositorio |

Como referencia de categoría, el modelo base es Qwen/Qwen3.5-9B, de 8,95 mil millones de parámetros y licencia Apache 2.0; no hay datos disponibles sobre su comparación con modelos de otros fabricantes.

## Limitaciones y advertencias

- Repositorio comunitario, no oficial: los pesos están cuantizados por un tercero (kingjones777) a partir de Qwen/Qwen3.5-9B; para uso en producción conviene validar la fidelidad frente al modelo original, que en el mejor fichero es del 96,4 % en la métrica de coincidencia de siguiente palabra, no del 100 %.
- Dependencia de un motor específico: la model card exige Super Roc 0.28.1 o superior y ficheros .recipe.json por variante; el rendimiento con otros motores GGUF no está documentado.
- Tipos de tensor no estándar: ROCmFP4 y ROCmFPX no son reconocidos por Hugging Face, por lo que las etiquetas del Hub pueden mostrar cifras incorrectas de precisión o tamaño; hay que leer los ficheros.
- Compatibilidad limitada a GPUs AMD: no se documenta funcionamiento en NVIDIA, Apple Silicon ni CPU; incluso en AMD, las velocidades solo se han medido en gfx1151, y para el resto de arquitecturas existe únicamente un build de vista previa sin datos de rendimiento.
- Riesgo de alucinación: no se reportan evaluaciones de veracidad ni de tasas de alucinación en la información disponible; como cualquier modelo de lenguaje, puede generar contenido incorrecto, especialmente en contexto largo o tareas factuales.
- Sesgos: no se documentan análisis de sesgos ni composición de datos de entrenamiento.
- Idioma: no se listan idiomas soportados; las pruebas de la model card se hicieron en inglés y código, por lo que el rendimiento en castellano no está verificado.
- Contexto: el ejemplo usa 131.072 tokens, pero la memoria necesaria crece con el contexto y la model card advierte de que conviene reducir --context si falta memoria; las velocidades bajan claramente al pasar de 4K a 32K (por ejemplo, LEAN baja de 2.377 a 1.958 tok/s en prompt de prosa).
- Rendimiento dependiente del perfil de energía y del tipo de texto: con menor límite de potencia el chip va más despacio, y el código es más rápido que la prosa.
- Multimodalidad: el proyector mmproj-BF16 requiere 0,92 GB adicionales y no se documentan métricas de calidad en tareas de visión.
- Licencia: Apache 2.0 según el Hub, permisiva para uso comercial; no obstante, conviene revisar la licencia y las condiciones del modelo base Qwen/Qwen3.5-9B y del drafter DFlash2 de oneiron-dev, que se distribuyen por separado.
- Tamaño del repositorio: 51,3 GB totales; es necesario descargar ficheros individuales en lugar del repositorio completo si no se dispone de ese espacio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-9B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base sin post-entrenamiento: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Organización Qwen en Hugging Face: https://huggingface.co/Qwen
- Drafter DFlash2 para Qwen3.5 9B: https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash2-GGUF
- Motor Super Roc, versión 0.28.1: https://github.com/kingjones30/superroc/releases/tag/v0.28.1
- Build de vista previa para otras GPUs AMD (AMD Preview 1): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Strix Benchmarks (prompts de evaluación): https://github.com/JohannesBertens/strix-benchmarks
