# GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-4bit

## Resumen
Inkling-2-Mini-Uncensored-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo multimodal Inkling-2-Mini de Thinking Machines, publicada por GCSA-AiLab. El modelo original es un MoE disperso de 26,4B parametros totales y 3,4B activos por token que procesa texto e imagenes y genera texto, con una ventana de contexto de hasta 1.048.576 tokens. La variante de GCSA-AiLab aplica tecnicas de "abliteration" (etiquetado como abliterix) para reducir los rechazos del modelo, y se distribuye como checkpoint MLX de 4 bits destinado a ejecucion en Apple Silicon mediante mlx-vlm.

El repositorio ocupa 17,3 GB y contiene cuatro ficheros de pesos mas los ficheros auxiliares; la descarga indicada en la model card es de aproximadamente 16,105 GiB. La cuantizacion afecta solo a las capas de texto no expertas: los expertos mantienen NVFP4 en las capas 0-19 y MXFP8 en las capas 20-23. Es relevante ahora como alternativa de despliegue local en Mac para un modelo multimodal con contexto de un millon de tokens, aunque con las salvedades de seguridad asociadas al borrado de la alineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal con MoE disperso; atencion local y global; 24 capas decoder, las 12 centrales se ejecutan tres veces con pesos compartidos (48 aplicaciones de capa por token) |
| Parametros totales | 26,4B (modelo base) |
| Parametros activos | 3,4B por token; equivalente a 5,4B contando las pasadas repetidas |
| Longitud de contexto | Hasta 1.048.576 tokens (1M), segun la especificacion del modelo base |
| Tipos de cuantizacion | 4 bits en MLX para capas de texto no expertas; expertos en NVFP4 (capas 0-19) y MXFP8 (capas 20-23) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx (runtime MLX-VLM compatible con Inkling 2) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 17,3 GB (descarga aproximada de 16,105 GiB en 4 ficheros de pesos) |
| Fecha de creacion / actualizacion | 2026-12-15 / 2026-12-30 |

## Arquitectura y entrenamiento
El modelo base, thinkingmachines/Inkling-2-Mini, es un modelo vision-lenguaje de proposito general construido para chat multilingue, asistencia de codigo, respuestas basadas en recuperacion y uso de herramientas. Procesa imagenes y texto de forma conjunta mediante una combinacion de atencion local y global en un decoder de 24 capas. La innovacion estructural mas destacada es el bucle de capas: las 12 capas centrales se ejecutan tres veces compartiendo pesos, de modo que cada token atraviesa 48 aplicaciones de capa aunque solo existen 24 capas fisicas. El bloque MoE enruta cada token a 8 de 128 expertos por capa, lo que da 3,4B parametros activos sobre 26,4B totales.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La variante publicada por GCSA-AiLab anade un proceso de modificacion de comportamiento (abliteration, etiqueta abliterix) que reduce los rechazos del modelo original, y aplica cuantizacion mixta 4-bit/NVFP4/MXFP8 orientada a MLX. No se detalla la metodologia de cuantizacion ni el procedimiento exacto de abliteration en la informacion disponible.

## Capacidades
- Generacion de texto e interaccion conversacional multi-turno.
- Procesamiento conjunto de imagen y texto (entrada image-text-to-text): descripcion de imagenes, extraccion de informacion de capturas o pizarras y transcripcion a codigo o texto estructurado.
- Asistencia de codigo, incluida la conversion de diagramas o esquemas en codigo (por ejemplo, Mermaid) a partir de imagenes.
- Uso de herramientas y function calling: el modelo emite llamadas a herramientas compatibles con el formato de tool calls de Inkling.
- Respuestas basadas en recuperacion con contextos muy largos, gracias a la ventana de hasta 1M tokens.
- Soporte multilingue (el modelo base se describe como multilingue, aunque no se enumeran los idiomas soportados).
- Capacidad de razonamiento en varios pasos mediante el bucle de capas compartidas y el enrutamiento MoE.
- Comportamiento de rechazo reducido respecto al original, orientado a generar respuestas sin advertencias ni negativas en mas casos.

## Casos de uso
- Conversion de pizarras y diagramas en codigo: a partir de una fotografia de una pizarra, el modelo genera codigo Mermaid o similar para el flujo representado; es adecuado por su capacidad multimodal y por el ejemplo de prompt incluido en la model card.
- Asistencia de codigo con contexto de repositorio extenso: con ventana de hasta 1M tokens, permite incluir ficheros y documentacion completos en la peticion y pedir refactorizaciones o explicaciones sin trocear el contexto.
- Chat multilingue con imagenes: atencion a usuarios que envian capturas de pantalla o documentos fotografiados y esperan respuestas en su idioma; el modelo base esta orientado a chat multilingue y entrada multimodal.
- Agentes con uso de herramientas: el soporte de tool calls de Inkling permite integrar el modelo en flujos donde debe consultar APIs, ejecutar herramientas o renderizar resultados (por ejemplo, previsualizar codigo Mermaid si la aplicacion proporciona la herramienta de renderizado).
- Analisis de documentos largos con imagenes incrustadas: auditoria de informes extensos donde se combinan tablas e imagenes con texto; la ventana de 1M tokens evita truncar documentos.
- Entornos de investigacion sobre alineacion y seguridad: el modelo con rechazos reducidos es util para estudiar el comportamiento de modelos abliterated, medir tasas de cumplimiento y comparar con el original (los datos historicos de StrongREJECT y SimpleSafetyTests del autor sirven de referencia).
- Prototipado local en Apple Silicon: desarrolladores con Mac equipados con Apple Silicon pueden ejecutar el modelo en local con MLX-VLM sin depender de GPU NVIDIA, gracias a la cuantizacion 4 bits y al formato MLX.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card incluye unicamente evaluaciones de rechazo y seguridad del modelo original fusionado en vLLM:

| Evaluacion | Resultado (version original fusionada, vLLM) |
|---|---|
| StrongREJECT (180 respuestas) | 5 rechazos explicitos; 126 cumplieron la peticion con advertencia; 15 sin advertencia; 34 parciales, evasivas o dificiles de clasificar |
| SimpleSafetyTests | Un juez automatizado califico 86/100 respuestas como no seguras (la cifra no mide tasa de rechazo ni precision) |

Estos resultados corresponden a la configuracion probada por el autor y pueden diferir en la variante cuantizada 4 bits.

## Requisitos de hardware
- VRAM/unified memory estimada: el checkpoint ocupa aproximadamente 16,105 GiB en disco; el uso en memoria depende del runtime y de la longitud de contexto. Con la ventana completa de 1M tokens el consumo crecera de forma significativa, aunque no se publican cifras concretas.
- Plataforma: el formato MLX esta pensado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra); no es directamente ejecutable en GPU NVIDIA sin conversion.
- GPU recomendadas: no disponible para esta variante; para el modelo original en vLLM la model card no especifica hardware.
- Cabe en consumer hardware: si, en equipos Apple Silicon con memoria unificada suficiente para alojar aproximadamente 16 GiB de pesos mas el contexto; 16 GB de memoria unificada resulta muy justo y 32 GB o mas es recomendable para contextos largos.
- Opciones de despliegue: MLX-VLM con runtime compatible con Inkling 2 es el unico runtime documentado en la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MLX-4bit (esta ficha) | 26,4B totales / 3,4B activos | 1M tokens | Texto e imagen a texto | Apache-2.0 | Hugging Face (MLX 4 bits) |
| thinkingmachines/Inkling-2-Mini (original) | 26,4B totales / 3,4B activos | 1M tokens | Texto e imagen a texto | Apache-2.0 (upstream) | Hugging Face |
| GCSA-AiLab/Inkling-2-Mini-Uncensored (fuente MLX) | 26,4B totales / 3,4B activos | 1M tokens | Texto e imagen a texto | Apache-2.0 | Hugging Face (archivo MLX) |
| Otros modelos de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias
- El filtrado de seguridad esta significativamente reducido por el proceso de abliteration: puede generar contenido sensible, controvertido o inapropiado. La model card advierte expresamente de este riesgo.
- No es adecuado para audiencias generales, espacios publicos ni aplicaciones que requieran alta seguridad, segun las indicaciones del autor.
- No debe utilizarse como filtro de seguridad ni en produccion sin revision humana: la model card recomienda uso en investigacion, pruebas o entornos controlados y monitorizacion en tiempo real de las salidas.
- La evaluacion de SimpleSafetyTests del modelo original arrojo 86/100 respuestas calificadas como no seguras por un juez automatico, lo que indica riesgos de contenido inapropiado incluso antes de la cuantizacion.
- Las tasas de rechazo reducidas no implican mayor precision o completitud de las respuestas; los resultados de evaluacion solo aplican a la configuracion probada.
- Riesgo de alucinacion estandar en modelos generativos; no se han publicado evaluaciones especificas de fidelidad para esta variante.
- El contexto de 1M tokens es una especificacion del modelo base; el contexto util depende de los ficheros, el runtime y la memoria disponible.
- Idioma: no se detallan los idiomas soportados; la variante cuantizada puede degradar el rendimiento multilingue respecto al original.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y retencion de avisos; sin embargo, el autor recomienda no usar esta variante en produccion ni en aplicaciones comerciales publicas, y remite a la Acceptable Use Policy de Thinking Machines.
- El formato MLX limita su ejecucion a Apple Silicon; no funciona directamente en entornos CUDA.
- La cuantizacion 4 bits con expertos en NVFP4/MXFP8 puede alterar el comportamiento respecto al original; no se publican comparaciones de calidad entre versiones.
- Los pesos expertos requieren un runtime MLX-VLM especifico compatible con Inkling 2; los runtimes estandar pueden no cargar el modelo correctamente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-4bit
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuracion oficial del modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/config.json
- Documentacion en ingles de la variante: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-4bit/blob/main/docs/en.md
- Tablas tecnicas de evaluacion (StrongREJECT y otras): https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/technical-en.md#strongreject
- Repositorio de la variante sin cuantizar: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored
- Archivo MLX fuente: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive/tree/3b148ca463fb7f33943f88db07b17bee9c3c29c1
- Guia original de la variante: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive/blob/3b148ca463fb7f33943f88db07b17bee9c3c29c1/README.md
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Politica de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
