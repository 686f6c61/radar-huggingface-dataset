# mradermacher/gemma-3-12b-it-vl-GLM-4.7-Flash-INSTRUCT-Thinking-Hybrid-Heretic-Uncensored-i1-GGUF

## Resumen

`mradermacher/gemma-3-12b-it-vl-GLM-4.7-Flash-INSTRUCT-Thinking-Hybrid-Heretic-Uncensored-i1-GGUF` es una coleccion de cuantizaciones GGUF (con y sin importancia matricial, imatrix) generadas por mradermacher a partir del modelo base `DavidAU/gemma-3-12b-it-vl-GLM-4.7-Flash-INSTRUCT-Thinking-Hybrid-Heretic-Uncensored`. El modelo subyacente parte de Gemma 3 12B instruct (con capacidad de vision-lenguaje, segun el nombre) y ha sido fusionado y ajustado por DavidAU con un dataset derivado de GLM-4.7 (`TeichAI/glm-4.7-2000x`), con tecnicas de "abliteration"/"heretic" para reducir los rechazos y con un modo hibrido de razonamiento (etiquetas think) orientado a escritura creativa y ficcion.

El paquete GGUF incluye 25 variantes de cuantizacion que van desde 3,4 GB (IQ1_S) hasta aproximadamente 9-10 GB (Q6_K), con un archivo imatrix adicional de 0,1 GB para generar cuantizaciones propias. El repo completo ocupa 150,1 GB y el modelo cuenta con 12.772.912.896 parametros en los metadatos del Hub. La licencia declarada es Apache 2.0 y el unico idioma declarado es ingles.

Su relevancia practica radica en que permite ejecutar en hardware de consumo (GPU de 8-24 GB o incluso CPU) un modelo de 12B afinado para escritura creativa sin censura y con modo de razonamiento, algo que los modelos oficiales Gemma restringen mediante politicas de seguridad y no ofrecen en formato GGUF de forma nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 3 12B, con proyeccion de vision segun el nombre) |
| Parametros totales | 12.772.912.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, IQ3_XXS, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q4_0, Q4_1, Q5_K_S, Q5_K_M, Q6_K (estaticas e imatrix) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix y estaticas); modelo base en safetensors/bfloat16 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de 12.772.912.896 parametros derivado de Gemma 3 12B instruct, con soporte de vision-lenguaje indicado en el nombre (`it-vl`). Sobre esa base, DavidAU aplico un proceso de fusion ("Hybrid") con un ajuste fino realizado sobre el dataset `TeichAI/glm-4.7-2000x`, orientado a instrucciones y escritura creativa, y anadio un modo de razonamiento hibrido mediante etiquetas think. El tag "heretic"/"abliterated" indica que se aplico una modificacion de pesos para reducir la tendencia del modelo a rechazar peticiones (abliteration).

Las cuantizaciones de mradermacher se generan con `llama.cpp` a partir de un archivo imatrix (0,1 GB) para mejorar la calidad de las cuantizaciones de baja precision, y se ofrecen tanto en versiones imatrix (`i1-*`) como estaticas en un repo hermano. No se dispone de datos sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles con estilo narrativo y "vivid prosing" (segun los tags del autor).
- Escritura creativa y de ficcion: generacion de tramas, subtramas, continuacion de escenas, cuentos, ciencia ficcion, romance y otros generos.
- Modo de razonamiento hibrido mediante etiquetas think (pensamiento explicito opcional).
- Capacidad de vision-lenguaje indicada en el nombre del modelo (`vl`), aunque no se detallan modalidades soportadas en la informacion disponible.
- Comportamiento "uncensored"/abliterated: menor tasa de rechazos ante peticiones sensibles o creativas.
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Escritura de ficcion y novelas: el modelo esta afinado especificamente con tags de "fiction writing", "plot generation" y "story generation", por lo que puede generar tramas, subtramas y continuaciones de escenas con estilo narrativo vivido en ingles.
- Continuacion de escenas interactivas: con el modo hibrido de razonamiento (etiquetas think) el modelo puede planificar la continuidad de una escena antes de redactarla, util en herramientas de escritura asistida.
- Generacion de guiones y dialogos: para produccion de contenido de entretenimiento donde se requiere menor filtrado de temas sensibles, gracias a la modificacion abliterated.
- Prototipado de chatbots creativos: al ser GGUF y compatible con endpoints, puede desplegarse en `llama.cpp`, Ollama o servidores compatibles con OpenAI para asistentes de escritura.
- Analisis de imagenes con descripcion textual: si la componente de vision (`vl`) esta operativa en la cuantizacion, puede emplearse para generar descripciones o narrativas a partir de imagenes en pipelines creativos.
- Ejecucion local en hardware modesto: las cuantizaciones IQ3/IQ4 (5,3-7 GB) permiten ejecutar el modelo en GPUs de consumo de 8 GB o en CPU, util para escritores que quieren un asistente local sin dependencia de la nube.
- Generacion de datos sinteticos de ficcion: para crear datasets de historias o dialogos en ingles en proyectos de investigacion sobre generacion creativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion):
  - IQ1_S (3,4 GB) / IQ1_M (3,6 GB): ~4 GB de VRAM o ejecucion en CPU.
  - IQ2_XXS a IQ2_M (4,0-4,8 GB): ~5-6 GB de VRAM.
  - Q2_K_S a IQ3_M (4,9-6,2 GB): ~6-7 GB de VRAM.
  - Q3_K_M a IQ4_XS (6,5-7,5 GB aprox.): ~8 GB de VRAM.
  - Q4_K_S / Q4_K_M (7,5-8,5 GB aprox.): ~9-10 GB de VRAM.
  - Q5_K_S / Q5_K_M (8,5-9,5 GB aprox.): ~10-11 GB de VRAM.
  - Q6_K (~9-10 GB): ~11-12 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 8-24 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) para cuantizaciones Q3-Q5; A100/H100 solo si se busca maxima precision o throughput alto con Q6_K o el modelo base en bfloat16.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con cuantizaciones IQ3/Q4; en 6 GB solo con cuantizaciones IQ2.
- Opciones de despliegue: `llama.cpp`, Ollama, LM Studio, servidores compatibles con OpenAI (tag `endpoints_compatible`); el modelo base en `transformers` con bfloat16.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Gemma 3 12B heretic GGUF) | 12,77B | no disponible | Escritura creativa sin censura, modo think, vision | Apache 2.0 | GGUF en HF (mradermacher) |
| Gemma 3 12B IT oficial (Google) | 12B | no disponible en esta ficha | Asistente general con filtros de seguridad | Gemma Terms of Use | Safetensors/GGUF oficiales |
| Modelos abliterated de 12-14B (p. ej. variantes de Qwen/Llama) | 12-14B | variable | Sin censura, uso general | variable (Apache/MIT/Llama) | GGUF en HF |

No se dispone de datos comparativos de rendimiento (benchmarks) en la informacion proporcionada; la comparativa se limita a parametros, enfoque y licencia.

## Limitaciones y advertencias

- El modelo esta modificado con tecnicas "abliterated"/"heretic": puede generar contenido sensible, ofensivo o inapropiado que los modelos oficiales rechazarian; no es apto para productos orientados al publico general sin moderacion adicional.
- Idioma: solo se declara ingles (`en`); el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; los modelos afinados para ficcion priorizan la creatividad sobre la exactitud factual.
- La cuantizacion degrada la calidad: las variantes IQ1/IQ2 (3,4-4,8 GB) tienen calidad muy baja segun las propias notas del autor ("for the desperate", "very low quality").
- La licencia Apache 2.0 se declara en el repo, pero el modelo base es Gemma 3 de Google, cuyos terminos de uso pueden imponer restricciones adicionales; conviene revisar la licencia del modelo base antes de uso comercial.
- La capacidad de vision (`vl`) no esta documentada en detalle en la informacion disponible; su funcionamiento en las cuantizaciones GGUF no esta verificado.
- No hay datos de contexto maximo, benchmarks ni evaluaciones de seguridad en la informacion proporcionada.
- El repo completo ocupa 150,1 GB; descargar todas las cuantizaciones es innecesario, conviene seleccionar una sola variante.

## Enlaces

- Repo GGUF (este modelo): https://huggingface.co/mradermacher/gemma-3-12b-it-vl-GLM-4.7-Flash-INSTRUCT-Thinking-Hybrid-Heretic-Uncensored-i1-GGUF
- Repo de cuantizaciones estaticas: https://huggingface.co/mradermacher/gemma-3-12b-it-vl-GLM-4.7-Flash-INSTRUCT-Thinking-Hybrid-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/DavidAU/gemma-3-12b-it-vl-GLM-4.7-Flash-INSTRUCT-Thinking-Hybrid-Heretic-Uncensored
- Pagina de resumen del autor: https://hf.tst.eu/model#gemma-3-12b-it-vl-GLM-4.7-Flash-INSTRUCT-Thinking-Hybrid-Heretic-Uncensored-i1-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/TeichAI/glm-4.7-2000x
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
