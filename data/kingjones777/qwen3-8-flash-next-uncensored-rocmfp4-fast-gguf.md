# kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF

## Resumen

Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF es una cuantización GGUF en formato ROCmFP4 del modelo Qwen3.8-Flash-Next en su variante sin censura, publicada por el usuario kingjones777. El objetivo del repositorio no es tanto ofrecer un modelo nuevo como un artefacto de inferencia optimizado para hardware AMD concretamente Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151), con pesos cuantizados a 4 bits mediante los tipos ROCmFP4 y la arquitectura `qwen4exp` que requiere un fork específico de llama.cpp.

El modelo base tiene 176.943.899.520 parámetros según los metadatos del Hub (unos 176,9 mil millones), lo que lo sitúa en la categoría de modelos de gran escala, y el repositorio ocupa 95,3 GB repartidos en tres ficheros GGUF más un proyector multimodal en BF16. La model card reporta mediciones de rendimiento en un Ryzen AI Max+ 395 con 128 GB de memoria: hasta 2.171 tok/s de procesamiento de prompt en 8.192 tokens y 86,5 tok/s de generación en Lemonade con la receta FAST, además de soporte de visión y de decodificación especulativa mediante multi-token prediction.

Su relevancia actual es doble: por un lado, demuestra que es posible ejecutar un modelo de ~177.000 millones de parámetros en un SoC con memoria unificada de 128 GB; por otro, documenta un ecosistema incipiente de cuantización FP4 sobre ROCm (ROCmFPX) que aún exige parches y forks fuera de la distribución estándar de llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer con atención lineal y multi-token prediction, según la model card) |
| Parámetros totales | 176.943.899.520 (~176,9 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens (valor usado en el comando de ejemplo de Super Roc) |
| Tipos de cuantización | ROCmFP4 (receta FAST), Q4_0; proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | `qwen-community-1.0` (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (3 shards) + `mmproj` BF16 |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `qwen4exp`, un tipo de grafo que el llama.cpp estándar no reconoce y que requiere un fork con soporte simultáneo de `qwen4exp` y de los tipos de tensor ROCmFP4. El repositorio indica que el modelo incorpora atención lineal (referida como QSA en los parches) y una cabeza de multi-token prediction (MTP) empleada para decodificación especulativa mediante `--spec-type draft-mtp`. Los parches incluidos (`qwen4exp-qsa-checkpoint-fix.patch` y `qwen4exp-mtp-graph.patch`) corrigen un combinador defectuoso en el grafo MTP que promediaba los flujos de hyper-connection y hacía caer la tasa de aceptación a ~0,36; tras el arreglo se reporta una mejora del 27,7 % en contexto corto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo base Qwen3.8-Flash-Next. La variante "Uncensored" procede de `orcarouter/Qwen3.8-Flash-Next-Uncensored`, sobre cuyos métodos de ajuste tampoco hay detalles en la información disponible. Sí se menciona que la cuantización emplea una matriz de importancia (imatrix) denominada STRIX_LEAN con parámetros `hcq8` y `ssmf32`, orientada a preservar la calidad en el hardware objetivo.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla que admite modo de razonamiento activable por petición mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Capacidad multimodal de visión: el repositorio incluye un proyector `mmproj-Qwen3.8-Flash-Next-Uncensored-BF16.gguf` y la model card reporta "Vision: pass" en las pruebas realizadas.
- Soporte de tool calling / function calling: se reporta una tasa de 7/8 en llamadas requeridas y 7/8 en modo automático.
- Decodificación especulativa con cabeza MTP propia, con mejora medida del 27,7 % en contexto corto tras aplicar el parche del grafo.
- Caché de prompt funcional: en el segundo turno se reutilizaron 6.961 de 6.986 tokens del prompt.
- Generación de código: se midió a 32,9 tok/s de media en dos prompts de código.
- Contexto largo: el comando de ejemplo carga 131.072 tokens y se reportan 1.909 tok/s de procesamiento de prompt en Lemonade con prompts de entre 14.400 y 22.200 tokens.
- Variante sin censura: el ajuste "Uncensored" elimina parte de los filtros de rechazo del modelo original, orientado a investigación.

## Casos de uso

- Inferencia local de un modelo de ~177.000 millones de parámetros en un único equipo: con 128 GB de memoria unificada en un Ryzen AI Max+ 395, el modelo cabe completo en memoria y evita la necesidad de servidores con múltiples GPU. Es el escenario principal para el que se publica este repositorio.
- Asistente conversacional con contexto largo: el soporte de 131.072 tokens y la caché de prompt permiten mantener conversaciones multi-turno con documentos extensos, reutilizando casi todo el prefijo entre turnos (6.961 de 6.986 tokens en la medición reportada).
- Análisis de documentos e imágenes: el proyector multimodal BF16 habilita tareas de descripción de imágenes, extracción de información de capturas o lectura de diagramas dentro de un flujo local sin conexión a servicios en la nube.
- Automatización con agentes y tool calling: la tasa de 7/8 en llamadas a herramientas permite integrar el modelo en flujos de agente que consultan APIs, ejecutan búsquedas o encadenan pasos, siempre que el cliente respete la plantilla de chat y el modo de razonamiento.
- Generación de código en local: los 32,9 tok/s medidos en prompts de código son suficientes para autocompletado y revisión interactiva en un entorno de desarrollo, aunque no para generación masiva de código en producción.
- Investigación sobre modelos sin censura: la variante Uncensored está etiquetada como `research` y sirve para estudiar comportamientos de modelos sin filtros de rechazo, evaluar sesgos y comparar respuestas frente al modelo base.
- Evaluación de cuantización FP4 sobre ROCm: el repositorio funciona como banco de pruebas para medir la pérdida de calidad de ROCmFP4 frente a cuantizaciones estándar (Q4_0, Q8_0) en hardware AMD gfx1151 y en las demás arquitecturas RDNA 3, 3.5 y 4 incluidas en la vista previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad de inferencia en Ryzen AI Max+ 395 (gfx1151, 128 GB):

| Métrica | Valor | Entorno |
|---|---|---|
| Procesamiento de prompt (8.192 tokens) | 2.171 tok/s | Super Roc 0.22.8, ROCm 7.13 |
| Procesamiento de prompt (2.048 tokens) | 2.063 tok/s | Super Roc 0.22.8 |
| Procesamiento de prompt (14.400-22.200 tokens) | 1.909 tok/s | Lemonade, ROCm 10.2 |
| Procesamiento de prompt (2.062 tokens) | 1.909 tok/s | Lemonade, ROCm 10.2 |
| Generación de texto | 86,5 tok/s | Lemonade Super Roc 0.26.6, mediana de 3 peticiones |
| Generación de texto (p1k) | 33,76 tok/s | Super Roc 0.20.2 |
| Generación de texto (p8k) | 33,35 tok/s | Super Roc 0.20.2 |
| Generación de código | 32,9 tok/s | Super Roc 0.20.2, media de 2 prompts |
| Tiempo de carga | 18 s | Super Roc 0.20.2 |
| Tool calls (requeridas / automáticas) | 7/8 / 7/8 | Super Roc 0.20.2 |

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 95,3 GB, por lo que se necesita un equipo con al menos ~96 GB de memoria disponible para cargar los tres shards GGUF más el proyector BF16. El caso de referencia es un Ryzen AI Max+ 395 con 128 GB de memoria unificada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo) es el objetivo principal y el único con velocidades publicadas. La model card incluye una vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin cifras de rendimiento publicadas.
- GPU de consumo: no cabe en GPUs de consumo con 24 GB o menos. En GPUs con menos memoria que el modelo se pueden mantener algunas capas en memoria del sistema, con una penalización de velocidad no cuantificada.
- Despliegue: requiere un fork de llama.cpp con soporte de `qwen4exp` y ROCmFP4 (`kingjones30/ROCmFPX`, rama `main`), compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`. El llama.cpp estándar no carga el fichero. También se puede ejecutar con Super Roc (`superroc serve`) o a través de Lemonade configurando `llamacpp.rocm_bin=/opt/superroc/lemonade`. No hay soporte documentado para vLLM, Ollama ni TGI con estos pesos.
- Versión de ROCm: se recomienda ROCm 7.13; con ROCm 10.2 el procesamiento de prompt cae aproximadamente un 8 % (1.909 frente a 2.062 tok/s en Lemonade, medido el 2026-12-20), mientras que la generación se mantiene.
- Latencia y throughput: ver la tabla de benchmarks. Las cifras de 86,5 tok/s de generación corresponden a la receta FAST en Lemonade 0.26.6; las de 33,76 tok/s corresponden a Super Roc 0.20.2, una versión anterior.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a lo que se puede verificar:

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF | 176,9 mil millones | 131.072 tokens | qwen-community-1.0 | GGUF ROCmFP4, requiere fork de llama.cpp |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | pesos originales, no cuantizados |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | variante sin censura sin cuantizar |

No hay información sobre modelos de terceros con los que comparar rendimiento o calidad. Los datos de velocidad de la model card corresponden a distintas versiones del motor (Super Roc 0.20.2, 0.22.8 y 0.26.6) y a distintos builds de ROCm, por lo que no son directamente comparables entre sí.

## Limitaciones y advertencias

- El fichero no carga en llama.cpp estándar: requiere el fork `kingjones30/ROCmFPX` con soporte de `qwen4exp` y ROCmFP4, y aplicar los parches incluidos antes de compilar. Sin ellos, la carga falla o el modo MTP funciona con una tasa de aceptación de ~0,36.
- La licencia `qwen-community-1.0` (etiquetada como `other`) no es una licencia open source estándar; hay que revisar sus términos antes de cualquier uso comercial. No se detallan restricciones concretas en la información disponible.
- La variante "Uncensored" elimina filtros de rechazo del modelo original, lo que incrementa el riesgo de generar contenido inapropiado, sesgado o dañino. Está etiquetada como `research` y no se recomienda su despliegue en producción orientada al público sin moderación adicional.
- No hay información sobre idiomas soportados ni sobre sesgos conocidos del modelo base o del ajuste sin censura.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o de tasas de alucinación; aplican los riesgos habituales de un modelo de este tamaño sin datos de verificación.
- Las mediciones de rendimiento proceden de un único hardware (Ryzen AI Max+ 395 con 128 GB) y de builds concretos; no hay cifras para RDNA 3, RDNA 3.5 ni RDNA 4, y la propia model card pide a los usuarios que reporten resultados.
- Con ROCm 10.2 el procesamiento de prompt cae cerca de un 8 % respecto a ROCm 7.13; se recomienda usar ROCm 7.13 hasta que se corrija.
- El repositorio ocupa 95,3 GB, lo que exige un equipo con memoria unificada o VRAM de al menos ~96 GB; en GPUs con menos memoria se produce descarga de capas a memoria del sistema con pérdida de velocidad no cuantificada.
- El modo de razonamiento (etiquetas think) está desactivado por defecto en el comando de ejemplo y debe activarse por petición mediante `chat_template_kwargs.enable_thinking`.
- No se dispone de información sobre el proceso de entrenamiento del modelo base ni del ajuste sin censura, por lo que no se puede evaluar la composición del dataset ni posibles contaminaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Fork de llama.cpp con soporte `qwen4exp` y ROCmFP4: https://github.com/kingjones30/ROCmFPX
- ROCmFPX upstream: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Vista previa para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reporte de resultados en otras GPU: https://github.com/kingjones30/superroc/issues/4
- Vídeo de demostración: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF/resolve/main/media/qwen3.8-flash-next.mp4
