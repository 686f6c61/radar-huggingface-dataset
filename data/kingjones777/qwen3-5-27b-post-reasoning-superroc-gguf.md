# kingjones777/Qwen3.5-27B-Post-Reasoning-SuperRoc-GGUF

## Resumen

Qwen3.5-27B-Post-Reasoning-SuperRoc-GGUF es una compilación cuantizada en formato GGUF del modelo richmondsin/Qwen3.5-27B-Post-Reasoning, publicada por el usuario kingjones777 y optimizada para GPUs AMD mediante el formato de cuantización ROCm-FP4. El objetivo es doble: ofrecer una versión de 4 bits del modelo base y hacerla ejecutable en el motor de inferencia local Super Roc, diseñado específicamente para el chip Strix Halo (Ryzen AI Max+ 395, gfx1151). La tarjeta de modelo indica que el pipeline es image-text-to-text, por lo que el repositorio incluye un proyector multimodal mmproj en BF16 además de los pesos principales.

El repositorio ocupa 16,7 GB y contiene un archivo de pesos de 15,81 GB con una media de 4,7 bits por peso, más el mmproj de 0,93 GB. La cuantización combina ROCmFP4 (4,5 bits por peso) en capas feed-forward, atención y recurrentes, Q6_K (6,56 bits) en la cabeza de salida y los embeddings de entrada, Q8_0 en capas recurrentes y FP32 en normas y escalas. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, siempre que se cumplan las obligaciones de atribución del modelo base.

La relevancia actual del repositorio radica en su rol como vehículo de despliegue: muestra cuánto contexto real y qué velocidades es capaz de soportar un modelo de 27B en un procesador convergente AMD con 128 GB de memoria unificada. Los datos medidos por el autor en Super Roc 0.20.1 reportan 131.072 tokens de contexto cargado, 343,6 tokens/s de procesamiento de prompt y 13,17 tokens/s de generación a 1.000 tokens de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (el modelo base Qwen3.5-27B puede incluir componentes recurrentes, segun los tipos de tensor del GGUF) |
| Parametros totales | No disponible (el nombre del modelo indica 27B; el conteo de parametros no esta verificado ni se debe inferir de las etiquetas) |
| Parametros activos | No disponible; no se indica que sea MoE |
| Longitud de contexto | 131.072 tokens (medido con `--context 131072` en Super Roc 0.20.1) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits), Q6_K, Q8_0, FP32; media de 4,7 bits por peso; mmproj en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ademas de un proyector multimodal mmproj GGUF) |

## Arquitectura y entrenamiento

No se publica en la información proporcionada la arquitectura interna del modelo base richmondsin/Qwen3.5-27B-Post-Reasoning: no consta el número de capas, si emplea atención completa o algún mecanismo recurrente, ni composición del dataset. La única inferencia puramente estructural que puede hacerse sin riesgo es que existen tensores etiquetados como "recurrent layers", lo que sugiere que el modelo base incorpora componentes recurrentes además de los bloques transformer clásicos. Esta observación debe tratarse como descripción del GGUF y no como una afirmación de arquitectura completa, que no está disponible.

Sobre el entrenamiento tampoco hay datos: no constan el número de tokens de entrenamiento, las técnicas de alineación (RLHF, DPO, RL) ni la composición del dataset. Lo que sí se especifica es el postprocesado de cuantización: el archivo principal se generó con un método imatrix (LEAN-imatrix, según el nombre), y se midió perplejidad sobre un documento técnico en inglés de 11.000 tokens con contexto de 4.096, obteniendo 7,21 frente a 7,07 de un Q4_K_M estándar del mismo modelo. La innovación técnica destacable es el propio formato ROCmFP4: una cuantización de 4 bits orientada a GPU AMD con dos escalas por cada 32 pesos, lo que da 4,5 bits por peso. El autor indica que las herramientas y tipos de tensor provienen del proyecto ROCmFPX y de trabajos previos de Carlo Pasquale y Donato Capitella. También se documenta el entrenamiento de la compilación: Super Roc 0.20.1 y las mediciones se hicieron el 23 de noviembre de 2026 en un Ryzen AI Max+ 395 con 128 GB, con `--think off` por defecto y con el modo thinking activable por petición mediante `chat_template_kwargs.enable_thinking`.

## Capacidades

- Generación de texto y razonamiento: la variante "Post-Reasoning" del modelo base indica un ajuste posterior a razonamiento, y el pensamiento puede activarse por petición con la etiqueta think del chat_template.
- Multimodalidad de entrada: el repositorio incluye `mmproj-Qwen3.5-27B-Post-Reasoning-BF16.gguf` (0,93 GB) y el pipeline es image-text-to-text; la prueba de visión figure como "pass" en las mediciones del autor.
- Tool calling / function calling: reportado por el autor como 7/8 en modo required y 7/8 en modo auto, con 7 llamadas exitosas de 8 en ambos casos.
- Prompt caching: en el segundo turno se reutilizaron 6.961 de 6.986 tokens del prompt, un 99,6 %, lo que implica soporte de caché de prefijo.
- Generación de código: medida 13,1 tokens/s como media de dos prompts de código, aunque no se aportan resultados de benchmarks de precisión.
- Soporte de modo thinking: desactivable por defecto (`--think off`) y activable por petición, lo que permite alternar entre respuestas directas y razonamiento extendido.
- Despliegue local en Strix Halo y en otras GPU AMD: el autor indica una compilación de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), aunque sin velocidades publicadas.
- Integración con Lemonade: el modelo se puede descargar y ejecutar desde ese cliente mediante `lemonade pull` y `lemonade chat`.

## Casos de uso

- Asistente de código local sin conexión: sobre un Ryzen AI Max+ 395 con 128 GB, el modelo genera código a 13,1 tokens/s y mantiene 131.072 tokens de contexto, suficiente para meter un repositorio mediano en el prompt y generar cambios sin depender de la nube.
- Procesamiento de documentos técnicos largos: el autor midió perplejidad de 7,21 sobre un documento técnico de 11.000 tokens en inglés con contexto de 4.096; con 131.072 tokens de ventana puede ingerir informes extensos completos en una sola pasada.
- Agentes con tool calling: el 7/8 en llamadas requeridas y automáticas permite construir flujos de varios pasos en los que el modelo elige herramientas; conviene validar individualmente cada herramienta antes de pasar a producción, dado que el 12,5 % de fallos observados no es despreciable.
- Análisis de capturas y diagramas: al ser un modelo image-text-to-text con proyector BF16 y prueba de visión superada, se puede usar para extraer texto de capturas, revisar diagramas de arquitectura o describir imágenes técnicas en entornos sin conexión.
- Procesamiento de prompts muy repetitivos: la caché de prefijo reutilizó 6.961 de 6.986 tokens en el segundo turno; esto hace rentable mantener un contexto de sistema estable en aplicaciones conversacionales sobre consultas cortas.
- Laboratorio de cuantización en AMD: el GGUF permite evaluar el formato ROCmFP4 frente a Q4_K_M midiendo perplejidad (7,21 frente a 7,07) y velocidad, lo que resulta útil para estudiar el compromiso entre precisión y rendimiento en RDNA.
- Asistente de redacción bilingüe o multilingüe: no hay lista de idiomas confirmada, pero si el modelo base admite varios idiomas, el contexto largo permite mantener un glosario o guía de estilo de 100.000 tokens; debe validarse el rendimiento por idioma antes de adoptarlo, porque no se aportan datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos números declarados son métricas de inferencia medidas por el autor en Super Roc 0.20.1 sobre Ryzen AI Max+ 395 con 128 GB, a una petición simultánea:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 19 |
| Prompt tok/s (p1k) | 343,6 |
| Prompt tok/s (p8k) | 358,3 |
| Generacion tok/s (p1k) | 13,17 |
| Generacion tok/s (p8k) | 27,21 |
| Generacion de codigo tok/s | 13,1 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheados / total) | 6.961 / 6.986 |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Perplejidad (11K tokens, contexto 4.096) | 7,21 (Q4_K_M de referencia: 7,07) |

## Requisitos de hardware

- VRAM y memoria unificada: el archivo principal ocupa 15,81 GB y el mmproj 0,93 GB; con el contexto de 131.072 tokens y las capas en FP32, el requisito real supera la suma de pesos. El autor probó la configuración en un Ryzen AI Max+ 395 con 128 GB de memoria unificada; no se publican cifras cerradas de VRAM para otras GPU.
- GPU recomendadas: el hardware objetivo es Strix Halo (gfx1151). Hay compilación de vista previa para RDNA 3 (gfx1100 a gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- Cabe en GPU de consumo: sí en un Ryzen AI Max+ 395 de 128 GB; en GPU genéricas de 24 GB los pesos caben (16,7 GB), pero el contexto completo de 131.072 tokens no, y el formato ROCmFP4 está pensado para AMD. El autor advierte que una GPU con menos memoria que el modelo puede dejar capas en memoria del sistema a costa de velocidad.
- Motores de despliegue: Super Roc (motor principal), Lemonade como cliente con `llamacpp.rocm_bin=/opt/superroc/lemonade` y, por origen de los tipos de tensor, el ecosistema llama.cpp/ggml, del que la propia tarjeta indica que Super Roc se construye encima.
- Latencia y throughput: 343,6 a 358,3 tokens/s de preprocesado y 13,17 a 27,21 tokens/s de generación según el tamaño de prefijo; la carga inicial de 19 s. No se publican cifras de throughput con varias peticiones simultáneas; de hecho, las mediciones se realizaron a una petición por vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Lanzamiento |
|---|---|---|---|---|---|
| Este repositorio (ROCmFP4 de Qwen3.5-27B-Post-Reasoning) | 27B segun nombre, no verificado | 131.072 tokens | Generacion 13,17-27,21 tok/s; perplejidad 7,21 | Apache 2.0 | GGUF optimizado para AMD (ROCmFP4) |
| richmondsin/Qwen3.5-27B-Post-Reasoning | 27B segun nombre, no verificado | No disponible | Referencia de Q4_K_M: perplejidad 7,07 | No disponible en la informacion | Modelo base del repositorio |
| Qwen3.5-27B (original) | 27B segun nomenclatura | No disponible | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos de benchmarks ni de especificaciones de la familia original Qwen3.5-27B en la información proporcionada, por lo que la comparación queda limitada a la procedencia del repositorio y a la comparativa de perplejidad frente a un Q4_K_M del mismo modelo.

## Limitaciones y advertencias

- Perplejidad ligeramente superior al cuantizado estándar: 7,21 frente a 7,07 del Q4_K_M, una diferencia del 2 % en la métrica, con el compromiso habitual de pérdida de precisión por la cuantización a 4,7 bits.
- Formato poco soportado por herramientas generales: la propia tarjeta indica que Hugging Face no reconoce aún los tipos de tensor ROCmFP4, de modo que la etiqueta de cuantización del repositorio puede mostrar otro número. El uso fuera de Super Roc o de una compilación compatible de llama.cpp no está garantizado.
- Rendimiento dependiente del chip: las cifras publicadas corresponden exclusivamente a Strix Halo (gfx1151); para el resto de GPU AMD configuradas en vista previa no hay velocidades y el autor pide a los usuarios que notifiquen aciertos y fallos en el issue 4 del repositorio.
- Tool calling con fallos: 7 de 8 llamadas correctas en modo required y 7 de 8 en modo auto; un sistema crítico debe añadir validación de argumentos y reintentos.
- Idiomas no declarados: no hay lista de idiomas oficialmente soportados para esta cuantización ni para el modelo base en la información disponible; las mediciones de perplejidad son sobre texto técnico en inglés, de modo que el rendimiento en castellano u otros idiomas no está medido.
- Multimodalidad limitada a visión: el pipeline image-text-to-text y el mmproj BF16 cubren imagen; no hay datos de audio ni de vídeo.
- No hay métricas de calidad del modelo base: sin resultados de MMLU, HumanEval, GSM8K u otros, la evaluación de capacidades reales depende de las pruebas propias del lector, más allá de los valores de tool calling y visión declarados.
- Uso comercial: la licencia Apache 2.0 lo permite con obligaciones de atribución y conservación de avisos, pero conviene revisar que el modelo base y los datos de entrenamiento no impongan restricciones adicionales, ya que no se aportan datos sobre ellos.
- Riesgo de alucinación: habitual en modelos generativos de este tamaño, especialmente agravado en contextos de 131.000 tokens si la información relevante está dispersa; no se han publicado evaluaciones de fidelidad a contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-27B-Post-Reasoning-SuperRoc-GGUF
- Modelo base: https://huggingface.co/richmondsin/Qwen3.5-27B-Post-Reasoning
- Repositorio de Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes en GPU AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
