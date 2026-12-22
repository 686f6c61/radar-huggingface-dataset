# kingjones777/Qwen3.8-Flash-Next-ROCmFP4-FAST-GGUF

## Resumen

Qwen3.8-Flash-Next-ROCmFP4-FAST-GGUF es una cuantización en formato GGUF con tipos de tensor ROCmFP4 del modelo Qwen3.8-Flash-Next, publicada por el usuario kingjones777. El repositorio está optimizado para ejecutarse en hardware AMD Ryzen AI Max+ 395 (Strix Halo, arquitectura gfx1151) mediante el motor de inferencia Super Roc y una bifurcación específica de llama.cpp que incorpora la arquitectura `qwen4exp` y los tipos ROCmFP4.

El modelo base tiene 176.943.899.520 parámetros según los metadatos del Hub y el repositorio ocupa 94,4 GB. La model card documenta un contexto cargado de 131.072 tokens, soporte de modo de razonamiento con etiquetas think desactivables por petición, y decodificación especulativa mediante un cabezal de predicción multi-token (MTP) que aporta una mejora medida del 27,7 % en contexto corto.

Su relevancia radica en que permite ejecutar un modelo de gran tamaño en una APU con memoria unificada de 128 GiB, con velocidades de procesamiento de prompt de hasta 2.171 tok/s y generación de 86,5 tok/s en las mediciones más recientes del autor. No obstante, requiere compilaciones personalizadas y no funciona con llama.cpp estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (familia Qwen3.8-Flash-Next, con cabezal MTP para decodificación especulativa) |
| Parámetros totales | 176.943.899.520 |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens (contexto cargado documentado) |
| Tipos de cuantización | ROCmFP4 (receta FAST; el autor menciona también variantes hcq8/ssmf32 en su build STRIX_LEAN) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (dividido en 3 shards: `...-00001-of-00003.gguf`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base más allá de la etiqueta `qwen4exp` y de la existencia de un cabezal de predicción multi-token (MTP) para decodificación especulativa. El fork de llama.cpp utilizado implementa tanto el grafo `qwen4exp` como los tipos de tensor ROCmFP4, y el autor distribuye parches para corregir el combinador del grafo MTP (que promediaba los flujos de hiperconexión y reducía la tasa de aceptación a ~0,36) y para habilitar `--spec-type draft-mtp`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización ROCmFP4 es una receta de precisión reducida diseñada específicamente para las unidades de matriz de las GPU AMD con soporte ROCm, y el autor indica que la receta FAST se usó para los archivos de este repositorio.

## Capacidades

- Generación de texto conversacional en formato chat.
- Modo de razonamiento (thinking) activable o desactivable por petición mediante `chat_template_kwargs.enable_thinking`; la model card menciona etiquetas think.
- Soporte de llamadas a herramientas (tool calling): el autor reporta una tasa de acierto de 7/8 en modo requerido y 6/8 en modo automático.
- Procesamiento de contexto largo: 131.072 tokens cargados, con caché de prompt funcional (6.961 de 6.986 tokens reutilizados en el segundo turno).
- Decodificación especulativa con cabezal MTP (mejora medida del 27,7 % en contexto corto).
- Generación de código (medida a 33,7 tok/s en dos prompts de código).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente conversacional local en estación de trabajo: el modelo puede mantener conversaciones multi-turno con contexto de 131.072 tokens y reutilización de caché de prompt, lo que reduce el coste de procesamiento en turnos sucesivos sobre una APU Strix Halo con 128 GiB de memoria unificada.
- Automatización de agentes con llamadas a herramientas: la tasa de acierto documentada (7/8 en modo requerido) permite integrarlo en flujos donde el modelo debe invocar funciones externas, aunque conviene validar las llamadas en producción por el 12,5 % de fallos observado.
- Generación de código asistida en local: con 33,7 tok/s en prompts de código y soporte de contexto largo, es viable para autocompletado, revisión de parches y generación de pruebas en entornos sin conexión.
- Análisis de documentos extensos: el contexto de 131.072 tokens permite cargar contratos, informes o bases de código completas en una sola ventana sin troceado previo.
- Inferencia privada en hardware de consumo profesional: al ejecutarse íntegramente en una APU AMD sin GPU discreta, encaja en escenarios con requisitos de soberanía de datos o despliegue en el borde.
- Servidor de inferencia experimental con ROCm: mediante `superroc serve` o Lemonade, puede exponerse una API compatible con endpoints para pruebas de latencia y throughput en hardware AMD RDNA 3.5.
- Evaluación de cuantizaciones de baja precisión: el repositorio sirve como referencia para medir el impacto de ROCmFP4 frente a cuantizaciones tradicionales en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos numéricos son mediciones de rendimiento del autor en Ryzen AI Max+ 395 (128 GiB):

| Métrica | Valor | Condiciones |
|---|---|---|
| Procesamiento de prompt (8.192 tokens) | 2.171 tok/s | Super Roc 0.22.8, ROCm 7.13, build STRIX_LEAN |
| Procesamiento de prompt (2.048 tokens) | 2.063 tok/s | Super Roc 0.22.8, ROCm 7.13 |
| Procesamiento de prompt (14.400-22.200 tokens) | 1.909 tok/s | Lemonade, ROCm 10.2 |
| Generación | 86,5 tok/s | Lemonade Super Roc 0.26.6, mediana de 3 peticiones sin caché |
| Procesamiento de prompt (1k) | 1.435,9 tok/s | Super Roc 0.20.2, 2026-11-24 |
| Procesamiento de prompt (8k) | 1.591,6 tok/s | Super Roc 0.20.2, 2026-11-24 |
| Generación (1k) | 33,95 tok/s | Super Roc 0.20.2, 2026-11-24 |
| Generación (8k) | 33,38 tok/s | Super Roc 0.20.2, 2026-11-24 |
| Generación de código | 33,7 tok/s | Media de 2 prompts, Super Roc 0.20.2 |
| Tiempo de carga | 28 s | Super Roc 0.20.2 |
| Mejora por MTP | +27,7 % | Contexto corto, con parche de grafo MTP |

Nota del autor: con ROCm 10.2 el procesamiento de prompt es aproximadamente un 8 % inferior que con ROCm 7.13; recomienda usar compilaciones con ROCm 7.13 hasta que se corrija.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 94,4 GB, por lo que requiere al menos ~96 GB de memoria unificada o VRAM para cargar todos los shards. El autor lo probó en Ryzen AI Max+ 395 con 128 GiB.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) es el objetivo principal. Hay una compilación de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- GPU de consumo: no cabe en GPU de consumo con menos de 96 GB de VRAM; en GPUs con menos memoria el motor puede mantener algunas capas en memoria del sistema a menor velocidad.
- Despliegue: Super Roc (`superroc serve`), Lemonade (`lemonade pull Qwen3.8-Flash-Next-ROCmFP4-FAST`), y llama.cpp mediante la bifurcación `kingjones30/ROCmFPX` compilada con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`. llama.cpp estándar no carga estos archivos.
- Latencia y throughput: ver tabla de benchmarks; el tiempo de carga medido es de 28 s y la generación sostenida se sitúa entre 33 y 86 tok/s según versión del motor y configuración.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, este repositorio es una cuantización de Qwen/Qwen3.8-Flash-Next (176.943.899.520 parámetros, licencia qwen-community-1.0) y comparte modelo base con otras variantes del mismo autor, como `kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF` (cabezales MTP) y la build STRIX_LEAN mencionada en la model card.

## Limitaciones y advertencias

- Requiere una bifurcación específica de llama.cpp (`kingjones30/ROCmFPX`) con la arquitectura `qwen4exp` y los tipos ROCmFP4; llama.cpp estándar no carga el archivo.
- Es necesario aplicar los parches incluidos (`qwen4exp-qsa-checkpoint-fix.patch` siempre, y `qwen4exp-mtp-graph-fork.patch` para decodificación especulativa) antes de compilar.
- El rendimiento depende de la versión de ROCm: con ROCm 10.2 el procesamiento de prompt cae ~8 % respecto a ROCm 7.13.
- Las velocidades publicadas corresponden a un único chip (Ryzen AI Max+ 395); no hay datos para otras GPU AMD.
- Tasa de acierto en llamadas a herramientas del 87,5 % en modo requerido y 75 % en modo automático, insuficiente para flujos críticos sin validación.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura lingüística.
- Licencia qwen-community-1.0: es necesario revisar sus términos antes de uso comercial, ya que no es una licencia permisiva estándar.
- El modo de razonamiento está desactivado en el comando de ejemplo; debe habilitarse explícitamente por petición.
- El repositorio tiene 571 descargas y 2 likes, por lo que la validación comunitaria es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-FAST-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cabezales MTP: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF
- Fork de llama.cpp (ROCmFPX): https://github.com/kingjones30/ROCmFPX
- ROCmFPX original: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Guía de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Build de vista previa para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Vídeo de rendimiento: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-FAST-GGUF/resolve/main/media/qwen3.8-flash-next.mp4
