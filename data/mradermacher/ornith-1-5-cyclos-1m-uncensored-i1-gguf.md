# mradermacher/Ornith-1.5-Cyclos-1M-Uncensored-i1-GGUF

## Resumen

Ornith-1.5-Cyclos-1M-Uncensored-i1-GGUF es la publicacion de cuantizaciones GGUF con calibracion imatrix del modelo abhaymin/Ornith-1.5-Cyclos-1M-Uncensored, realizada por mradermacher. Se trata de un derivado de la familia Qwen3 en configuracion MoE (mezcla de expertos) con capacidades multimodales de vision y una ventana de contexto declarada de hasta 1M de tokens mediante extension YaRN. El modelo base ha sido sometido a un proceso de "uncensoring" que elimina total o parcialmente las capas de rechazo alineadas, lo que lo orienta a generacion sin filtros editoriales.

La relevancia de esta ficha radica en que el repositorio original pesa 385,6 GB en safetensors (35.505.251.456 parametros totales), lo que hace practicamente inviable su uso en hardware de consumo sin cuantizacion. mradermacher ofrece 24 variantes GGUF desde i1-IQ1_S (8,5 GB) hasta i1-Q6_K (29,3 GB), lo que permite desplegar el modelo en GPUs consumer de 12-24 GB con perdidas de calidad controladas. La licencia Apache 2.0 del modelo base facilita el uso comercial, aunque el caracter "uncensored" introduce riesgos de cumplimiento que deben evaluarse.

El modelo combina etiquetas de razonamiento (thinking mode) propias de Qwen3, soporte de tool calling y vision, lo que lo situa en la categoria de modelos agenticos de proposito general. No obstante, la documentacion disponible es escasa: no hay benchmarks publicados ni detalles sobre el dataset de entrenamiento o el proceso de alineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen3) con vision y extension de contexto YaRN |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (segun nombre del modelo y tag long-context; no verificado en model card) |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (segun metadatos; el modelo base podria soportar mas, no confirmado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) heredada de Qwen3, segun las etiquetas del repositorio. Incluye un componente de vision (tag "vision") que requiere ficheros mmproj, los cuales se distribuyen en el repositorio estatico hermano y no en este. La extension de contexto se implementa mediante YaRN, tecnica que escala las frecuencias rotatorias de atencion para extrapolar la ventana original a longitudes mucho mayores; el nombre "1M" sugiere un objetivo de un millon de tokens, aunque no se documenta el contexto nativo previo ni el factor de escala aplicado.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o instruccion tuning. El proceso de "uncensoring" tampoco esta documentado: se desconoce si se realizo mediante fine-tuning supervisado sobre datos sin filtro, ablacion de direcciones de rechazo o merge con otros modelos. Las cuantizaciones i1 de mradermacher usan calibracion imatrix ponderada, que mejora la preservacion de calidad en bits bajos frente a cuantizaciones estaticas.

## Capacidades

- Generacion de texto conversacional multi-turno con etiquetas think para razonamiento explicito.
- Razonamiento multi-paso y descomposicion de problemas complejos.
- Capacidades de vision: procesamiento de imagenes mediante ficheros mmproj (disponibles en el repositorio estatico).
- Soporte declarado de tool calling y function calling (tags vllm, sglang, endpoints_compatible).
- Contexto largo mediante YaRN, orientado a tareas de recuperacion y analisis de documentos extensos.
- Generacion de codigo y matematicas (capacidad esperada por herencia Qwen3; no verificada con benchmarks).
- Modo "uncensored": responde sin las capas de rechazo tipicas de modelos alineados.
- Despliegue compatible con llama.cpp, vLLM y SGLang segun los tags.

## Casos de uso

- Analisis de documentacion tecnica extensa: la ventana de hasta 1M tokens permite ingerir manuales, repositorios completos o expedientes y hacer preguntas sobre ellos sin chunking agresivo, aunque el rendimiento real a esas longitudes no esta verificado.
- Procesamiento de imagenes en pipelines de accesibilidad: con los ficheros mmproj, el modelo puede describir capturas, diagramas o graficos y generar alt-text o resumenes estructurados.
- Generacion de codigo en produccion: el soporte de tool calling y la compatibilidad con vLLM/SGLang permiten integrarlo en pipelines de CI/CD para revision de parches, generacion de tests o explicacion de errores de compilacion.
- Investigacion creativa sin restricciones editoriales: util para estudiar sesgos, generar corpus de contraste o analizar contenido sensible en entornos controlados donde los filtros de rechazo interfieren con la tarea.
- Despliegue local en estaciones de trabajo: las variantes i1-Q4_K_M (21,8 GB) o i1-IQ4_XS (19,3 GB) caben en GPUs de 24 GB y permiten inferencia privada sin enviar datos a la nube.
- Agentes autonomos con contexto largo: combinando tool calling y ventana extendida, el modelo puede mantener estado de tareas de varios pasos con historial extenso de observaciones y resultados de herramientas.
- Atencion al cliente especializada: conversaciones multi-turno con contexto largo para mantener el hilo de incidencias tecnicas complejas, siempre que se implementen capas de moderacion externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead de contexto KV. Con i1-Q4_K_M (21,8 GB) se necesitan ~24 GB; con i1-IQ2_M (12,7 GB) cabe en 16 GB; con i1-IQ1_S (8,5 GB) cabe en 12 GB con calidad severamente degradada.
- GPUs recomendadas: A100 80 GB o H100 para contexto completo y precision alta; RTX 4090 (24 GB) para i1-Q4_K_M o i1-IQ4_XS; RTX 4080/4070 Ti Super (16 GB) para cuantizaciones IQ2/IQ3.
- Cabe en GPU consumer: si, en RTX 4090, 4080, 4070 Ti Super y 3090 con cuantizaciones de 2 a 4 bits.
- Opciones de despliegue: llama.cpp y Ollama para GGUF local; vLLM y SGLang para servidor (segun tags, aunque la compatibilidad GGUF en vLLM es experimental); TGI no confirmado.
- Latencia y throughput: no disponibles. Como referencia orientativa, un MoE de ~35B totales con expertos activos reducidos puede superar en velocidad a un denso del mismo tamano, pero no hay mediciones publicadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-Cyclos-1M-Uncensored (este) | 35,5B totales (MoE) | hasta 1M (declarado) | Apache 2.0 | GGUF i1 y estatico | Sin benchmarks publicados; uncensored; vision |
| Qwen3 (modelo base de referencia) | variable (familia) | variable | Apache 2.0 | safetensors, GGUF oficiales | Alineado con filtros; benchmarks publicados por Alibaba |
| Modelos MoE abiertos de ~30-40B | ~30-40B | 32K-128K tipico | variable | variable | Sin datos concretos disponibles para comparar en esta ficha |

No se dispone de informacion suficiente para comparar rendimiento numerico con alternativas concretas.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni tareas multimodales.
- El caracter "uncensored" implica que el modelo puede generar contenido ofensivo, ilegal o peligroso; requiere moderacion externa obligatoria en produccion.
- El contexto de 1M tokens es una declaracion del nombre y los tags; no se documenta el contexto nativo, el factor YaRN ni la degradacion de calidad a longitudes extremas.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Las cuantizaciones por debajo de Q3 pierden calidad de forma notable (el propio autor advierte "very low quality" en Q2_K_S).
- La licencia Apache 2.0 permite uso comercial, pero el cumplimiento normativo (por ejemplo, AI Act) recae en el desplegador dado el caracter sin filtros.
- No se documenta el proceso de uncensoring, lo que impide auditar que capacidades se degradaron durante el fine-tuning.
- Los ficheros mmproj para vision estan en el repositorio estatico, no en este; hay que descargarlos por separado.
- Riesgo de alucinacion no cuantificado; en contextos largos con YaRN la degradacion puede ser significativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ornith-1.5-Cyclos-1M-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/abhaymin/Ornith-1.5-Cyclos-1M-Uncensored
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Ornith-1.5-Cyclos-1M-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Ornith-1.5-Cyclos-1M-Uncensored-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
