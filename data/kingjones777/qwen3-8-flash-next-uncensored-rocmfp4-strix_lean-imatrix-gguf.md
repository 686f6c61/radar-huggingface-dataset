# kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-imatrix-GGUF

## Resumen

Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-imatrix-GGUF es una cuantización GGUF en formato ROCmFP4 del modelo Qwen3.8-Flash-Next en su variante sin censura, publicada por el usuario kingjones777. Se trata de una adaptación específica para GPUs AMD, con especial énfasis en el chip Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151), y no de un modelo entrenado desde cero: es un artefacto de cuantización derivado de orcarouter/Qwen3.8-Flash-Next-Uncensored y del modelo base Qwen/Qwen3.8-Flash-Next.

El problema que resuelve es doble. Por un lado, ofrece una versión del modelo base sin los filtros de contenido habituales, orientada a investigación. Por otro, empaqueta los pesos en tipos de tensor ROCmFP4 (4,25 y 4,5 bits por peso) que el llama.cpp estándar no reconoce, de modo que el modelo solo se carga con un fork específico (ROCmFPX) que incorpora tanto la arquitectura qwen4exp como los tipos ROCmFP4. El repositorio ocupa 212,8 GB e incluye dos variantes principales de cuantización mixta de 4 y 5 bits, además de un proyector multimodal mmproj en BF16.

Su relevancia actual radica en que permite ejecutar un modelo de arquitectura híbrida (atención y capas recurrentes SSM) en hardware AMD de consumo y gama profesional con memoria unificada, con rendimientos medidos de hasta 2.171 tok/s en procesamiento de prompt y 86,5 tok/s en generación sobre un Ryzen AI Max+ 395 con 128 GiB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen4exp (atención + capas recurrentes SSM, con cabeza de predicción multi-token MTP) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (se han medido prompts de hasta 26.849 tokens) |
| Tipos de cuantización | ROCmFP4 (4,25 y 4,5 bits por peso), Q5_1 (6 bits) en embeddings de entrada, Q8_0 y F32 en tensores seleccionados, FP32 en routers, BF16 en mmproj |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp fork ROCmFPX); mmproj en GGUF BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura denominada qwen4exp en el ecosistema llama.cpp, que combina capas de atención con capas recurrentes de tipo SSM (state space model), un esquema híbrido similar al de las familias Mamba-Transformer. La model card menciona explícitamente tensores `hc_attn` y `hc_ffn` (matrices de proyección), tensores de inyección `hc`, y parámetros `ssm_alpha` y `ssm_beta`, lo que confirma la presencia de componentes recurrentes además de la atención. También incorpora una cabeza de predicción multi-token (MTP), utilizada para decodificación especulativa mediante la opción `--spec-type draft-mtp` del fork.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La variante "Uncensored" procede de orcarouter/Qwen3.8-Flash-Next-Uncensored, pero la model card no detalla el proceso de fine-tuning ni el método de eliminación de filtros. La cuantización ROCmFP4 es una innovación de formato orientada a AMD: almacena los pesos con una escala por cada 32 pesos (4,25 bits) o dos escalas por cada 32 pesos (4,5 bits), y mantiene los routers en FP32 para preservar la precisión de enrutamiento. La variante `hcq8-ssmf32` recupera del archivo original de Unsloth los tensores `hc_attn`/`hc_ffn` a Q8_0 y los tensores `hc` inject junto con `ssm_alpha`/`ssm_beta` a F32.

## Capacidades

- Generación de texto con arquitectura híbrida atención-SSM y contexto extenso (medido hasta 26.849 tokens).
- Razonamiento multi-paso y decodificación especulativa mediante cabeza MTP.
- Capacidad multimodal: el repositorio incluye un proyector mmproj en BF16 (0,91 GB), lo que indica soporte de entrada de imágenes.
- Funcionamiento sin filtros de contenido ("uncensored") orientado a investigación.
- Ejecución en GPUs AMD mediante el fork ROCmFPX, con soporte específico para gfx1151 (Strix Halo) y vista previa para RDNA 3, RDNA 3.5 y RDNA 4.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad y alineamiento: el modelo sin censura permite estudiar respuestas ante prompts que los modelos filtrados rechazan, con la ventaja de ejecutarse localmente en una sola máquina AMD con 128 GiB de memoria unificada.
- Asistentes de código en estación de trabajo local: con 86,5 tok/s de generación y 2.171 tok/s de procesamiento de prompt en Strix Halo, es viable integrarlo en editores o terminales para autocompletado y refactorización sin depender de la nube.
- Análisis de documentos largos: los prompts de 14.400 a 22.200 tokens procesados a 1.909 tok/s en Lemonade permiten resumir o consultar contratos, informes o bases de código extensas en una sola pasada.
- Procesamiento multimodal local: el proyector mmproj BF16 habilita tareas de descripción de imágenes o extracción de información de capturas y diagramas en entornos sin conexión.
- Prototipado de pipelines de razonamiento especulativo: la cabeza MTP y la opción `--spec-type draft-mtp` permiten experimentar con decodificación especulativa sobre hardware AMD, un terreno poco cubierto por las herramientas habituales.
- Evaluación comparativa de cuantizaciones: las dos variantes (STRIX_LEAN base y hcq8-ssmf32) permiten medir el impacto de mantener ciertos tensores en Q8_0/F32 frente a ROCmFP4 en calidad y velocidad.
- Despliegue en clústeres AMD de gama profesional: la vista previa para RDNA 3 y RDNA 4 abre la puerta a servir el modelo en GPUs como las series RX 7000 y RX 9000, aunque sin velocidades publicadas todavía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos son mediciones de rendimiento de inferencia:

| Medición | Resultado | Condiciones |
|---|---:|---|
| Procesamiento de prompt, 8.192 tokens | 2.171 tok/s | Ryzen AI Max+ 395 (gfx1151), 128 GiB, Super Roc 0.22.8, ROCm 7.13 |
| Generación | 86,5 tok/s | Lemonade 0.26.6, mediana de tres primeras peticiones sin caché de prompt |
| Procesamiento de prompt, 2.048 tokens | 2.063 tok/s | Mismo benchmark |
| Procesamiento de prompt, 14.400–22.200 tokens | 1.909 tok/s | A través de Lemonade |
| Procesamiento de prompt, 1.594 tokens | 1.587,4 tok/s | Shards hcq8-ssmf32, una petición, temperatura 0, caché fría |
| Generación tras prompt de 1.594 tokens | 64,1 tok/s | Hasta 256 tokens |
| Procesamiento de prompt, 13.412 tokens | 1.734,8 tok/s | Mismas condiciones |
| Generación tras prompt de 13.412 tokens | 56,7 tok/s | Mismas condiciones |
| Procesamiento de prompt, 26.849 tokens | 1.753,9 tok/s | Mismas condiciones |
| Generación (medición anterior) | 64,1 tok/s (código: 65,8 tok/s) | Release 0.22.8 |

Con ROCm 10.2 el procesamiento de prompt cae aproximadamente un 8 % respecto a ROCm 7.13 (1.909 frente a 2.062 tok/s en Lemonade), por lo que el autor recomienda compilar con ROCm 7.13.

## Requisitos de hardware

- Memoria: los archivos principales pesan 105,74 GB y 106,12 GB. El repo completo suma 212,8 GB, por lo que se necesita espacio en disco suficiente para ambos si se quieren conservar.
- Hardware objetivo: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GiB de memoria unificada, donde el modelo cabe completo en memoria y utiliza alrededor del 80 % de la capacidad.
- GPUs AMD adicionales: vista previa para RDNA 3 (gfx1100–gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas. En GPUs con menos memoria, algunas capas caen a memoria del sistema con la consiguiente pérdida de rendimiento.
- No cabe en GPUs de consumo con 16 o 24 GB de VRAM; tampoco se ha verificado su ejecución en GPUs NVIDIA, ya que el formato ROCmFP4 está diseñado para AMD.
- Despliegue: imprescindible compilar el fork ROCmFPX (basado en llama.cpp) con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`, aplicando los parches `qwen4exp-qsa-checkpoint-fix.patch` y, si se desea decodificación especulativa, `qwen4exp-mtp-graph-fork.patch`. El llama.cpp estándar no carga estos archivos. También funciona a través de Lemonade (probado con la versión 0.26.6) y de Super Roc.
- Throughput y latencia: hasta 86,5 tok/s de generación y más de 2.000 tok/s de procesamiento de prompt en Strix Halo; la generación desciende a 56,7 tok/s con prompts muy largos (13.000 tokens o más).

## Comparativa con modelos similares

| Modelo | Formato / cuantización | Memoria ocupada | Hardware objetivo | Licencia | Rendimiento medido |
|---|---|---:|---|---|---|
| Este repositorio (ROCmFP4 STRIX_LEAN) | GGUF ROCmFP4 mixto 4,78–4,8 bits | 105,74–106,12 GB | AMD gfx1151 (preview RDNA 3/4) | qwen-community-1.0 | 86,5 tok/s gen, 2.171 tok/s prompt |
| Qwen3.8-Flash-Next-Uncensored (Unsloth UD-Q4_K_XL) | GGUF estándar Q4_K_XL | no disponible | llama.cpp genérico (NVIDIA, AMD, CPU) | qwen-community-1.0 | no disponible |
| Qwen/Qwen3.8-Flash-Next (original) | safetensors | no disponible | GPUs con VRAM suficiente | qwen-community-1.0 | no disponible |

No se dispone de datos suficientes para comparar el rendimiento de calidad con modelos de la misma categoría. Las alternativas de formato GGUF estándar (como las cuantizaciones de Unsloth) tienen la ventaja de funcionar con llama.cpp sin forks, pero carecen de los tipos ROCmFP4 optimizados para AMD.

## Limitaciones y advertencias

- La variante "Uncensored" elimina los filtros de contenido, lo que supone un riesgo de generar respuestas inapropiadas o dañinas; su uso está orientado a investigación y requiere las salvaguardas oportunas si se despliega en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como cualquier modelo generativo, puede producir información incorrecta con aparente seguridad, especialmente en contextos largos.
- Dependencia de un runtime no oficial: el modelo no carga en llama.cpp estándar y requiere el fork ROCmFPX con parches concretos, lo que implica riesgo de mantenimiento y de divergencia con la rama principal.
- Licencia qwen-community-1.0: es una licencia propia de la comunidad Qwen con condiciones que conviene revisar antes de un uso comercial; la etiqueta "other" en Hugging Face indica que no es una licencia estándar.
- Idiomas soportados no disponibles: no se concreta qué lenguas maneja con calidad, por lo que el uso multilingüe debe validarse empíricamente.
- Regresión de rendimiento con ROCm 10.2 (un 8 % menos en procesamiento de prompt); el autor recomienda ROCm 7.13.
- Alcance experimental: las velocidades fuera de gfx1151 son una vista previa sin mediciones publicadas, y el propio autor solicita reportes de qué funciona y qué falla.
- El recuento de parámetros de la plataforma no está verificado y no debe usarse para inferir el tamaño real del modelo.
- Falta de datos sobre tool calling, agentes y fine-tuning del modelo base: no deben asumirse capacidades no documentadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-imatrix-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura de la que deriva: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Fork del runtime: https://github.com/kingjones30/ROCmFPX
- Fork original del runtime: https://github.com/charlie12345/ROCmFPX
- Build de vista previa para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues para reportar compatibilidad en otras GPUs: https://github.com/kingjones30/superroc/issues/4
- Vídeo de demostración de velocidad: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-imatrix-GGUF/resolve/main/media/qwen3.8-flash-next.mp4
