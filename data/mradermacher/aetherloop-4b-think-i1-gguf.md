# mradermacher/AetherLoop-4B-Think-i1-GGUF

## Resumen

AetherLoop-4B-Think-i1-GGUF es la coleccion de cuantizaciones GGUF con calibracion imatrix del modelo AetherLoop-4B-Think, un modelo de 4.000 millones de parametros (7.463.013.674 parametros segun los metadatos del Hub) desarrollado por entity2260 sobre una arquitectura de transformer con bucles (looped transformer) y etiquetada como derivada de la familia Gemma 4. El paquete lo publica mradermacher, especialista en cuantizacion, y ofrece 27 variantes de cuantizacion que cubren desde IQ1_S (3,4 GB) hasta Q6_K (6,3 GB).

El modelo esta orientado a razonamiento, con rasgos destacados en la model card como calibracion Brier (brier-calibration), capacidad de abstenerse (abstain) y un modo de pensamiento indicado por su sufijo "Think" y las etiquetas think. La publicacion de cuantizaciones GGUF facilita su ejecucion en hardware de consumo mediante llama.cpp y Ollama, sin necesidad de GPUs de centro de datos.

La relevancia immediate reside en que combina un tamano pequeno, una arquitectura experimental no convencional (bucles de capas) y un perfil de salida calibrado con abstenccion, lo que resulta util en escenarios donde el modelo debe declarar incertidumbre en lugar de alucinar. La fecha de creacion del repositorio es el 23 de diciembre de 2026 y acumula 3.750 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con bucles), familia Gemma 4 segun etiquetas |
| Parametros totales | 7.463.013.674 (metadatos del Hub); el nombre comercial indica 4B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | Ingles (en); el resto no disponible |
| Licencia | Gemma (license: gemma) |
| Formato de pesos | GGUF (cuantizaciones); repo base en transformers |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como un looped transformer, es decir, una arquitectura en la que un bloque de capas se aplica repetidamente en vez de apilar capas distintas, lo que permite aumentar la profundidad efectiva de computo sin incrementar el numero de parametros. Las etiquetas indican adscripcion a la familia Gemma 4, aunque la model card del paquete cuantizado no aporta detalles sobre la configuracion exacta de capas, dimensiones ocultas ni el numero de iteraciones del bucle.

No se han publicado datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO. La model card si menciona dos rasgos tecnicos especificos del modelo base: calibracion Brier, que sugiere un entrenamiento orientado a que las probabilidades declaradas reflejen la certeza real, y capacidad de abstenerse, es decir, de no responder cuando la incertidumbre es alta. El sufijo "Think" y las mencionadas etiquetas think indican un modo de razonamiento explicito previo a la respuesta final.

Las cuantizaciones de este repositorio se generan con calibracion imatrix (fichero .imatrix de 0,1 GB incluido para crear cuantizaciones propias) y con una version de cuantizacion (quantize_version 2) que indica tensor de salida cuantizado. El repo base pesa 111,0 GB en total, lo que incluye todas las variantes.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo de pensamiento explicito (etiquetas think).
- Salida calibrada probabilisticamente (Brier calibration), orientada a declarar incertidumbre de forma coherente.
- Abstenccion: el modelo puede declinar responder en lugar de inventar.
- Capacidades multimodales: la model card del cuantizador indica que el modelo base es de vision y que las cuantizaciones omite el proyector multimodal (skip_mmproj), por lo que los ficheros mmproj, si existen, estan en el repositorio estatico.
- Compatibilidad con endpoints de la plataforma (tag endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de codigo, matematicas o agentes multi-paso: no disponibles explicitamente, aunque el perfil de razonamiento las hace plausibles.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Sistemas de pregunta-respuesta con control de incertidumbre: la calibracion Brier y la abstenccion permiten integrar el modelo en flujos donde una respuesta con baja confianza debe derivarse a revision humana en lugar de mostrarse al usuario.
- Asistentes conversacionales en ingles sobre hardware modesto: con cuantizaciones Q4_K_M (5,4 GB) o IQ4_XS (5,1 GB) puede ejecutarse en una GPU de consumo de 8-12 GB via llama.cpp u Ollama, sirviendo de backend local para chatbots de soporte.
- Prototipado de investigacion sobre looped transformers: al estar disponible en GGUF y en transformers, permite comparar el comportamiento de una arquitectura con bucles frente a transformers apilados convencionales en tareas de razonamiento.
- Evaluacion de tecnicas de abstenccion: el modelo sirve como banco de pruebas para pipelines que miden tasas de respuesta correcta frente a declinaciones, util en dominios regulados donde una negativa fundamentada es preferible a un error.
- Razonamiento con presupuesto de computo ajustado: el modo de pensamiento explicito permite limitar el numero de tokens de reflexion en entornos con latencia restringida, por ejemplo en asistentes de linea de comandos.
- Despliegue en portatiles sin GPU dedicada: las variantes IQ2 o IQ3 (3,6-4,8 GB) permiten inferencia en CPU con memoria RAM moderada, adecuadas para herramientas personales de resumen o analisis de texto en ingles.
- Generacion de conjunto de datos con etiquetas de confianza: al exponer probabilidades calibradas, puede usarse para filtrar automaticamente respuestas de baja fiabilidad en la construccion de datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead de contexto. Las variantes van de 3,4 GB (IQ1_S) a 6,3 GB (Q6_K); Q4_K_M ocupa 5,4 GB y IQ4_XS 5,1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M o superior con contexto moderado (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para mayor throughput). En A100 y H100 la inferencia es trivial pero el modelo esta pensado para consumo.
- Cabe en GPU de consumo: si, en toda la gama RTX 30/40 con 8 GB o mas para cuantizaciones Q4; en tarjetas de 4-6 GB solo con IQ2/IQ3 y contextos cortos.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF (LM Studio, kobold.cpp). vLLM y TGI requeririan convertir a safetensors del modelo base, no disponible en este paquete.
- Latencia y throughput: no disponible. Se puede asumir el rendimiento tipico de un modelo de 4B en GGUF, pero no hay mediciones publicadas en la informacion proporcionada.
- Nota sobre vision: el proyector multimodal no se incluye en este repositorio (skip_mmproj); para usar la parte de vision hay que descargarlo del repositorio estatico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| AetherLoop-4B-Think (i1-GGUF) | 7,46 M segun Hub, 4B nominal | No disponible | Gemma | GGUF | Looped transformer, calibracion Brier, abstenccion |
| Modelos Gemma 4 de 4B (familia base) | ~4B | No disponible en esta ficha | Gemma | safetensors, GGUF | Arquitectura transformer convencional, sin rasgos de loop ni abstenccion declarados |
| Qwen3-4B (clase de tamano similar) | ~4B | No comparado aqui | Apache 2.0 / otras segun variante | safetensors, GGUF | Alternativa habitual para razonamiento local; datos no verificados en esta fuente |
| Llama 3.2 3B (clase de tamano similar) | ~3B | No comparado aqui | Llama | safetensors, GGUF | Referencia local en ingles; datos no verificados en esta fuente |

No hay datos de benchmarks en la informacion proporcionada que permitan una comparacion cuantitativa; las filas de alternativas son orientativas y no provienen de la fuente consultada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el comportamiento en castellano u otros idiomas no esta verificado.
- La licencia Gemma impone condiciones de uso (terminos de licencia de la familia Gemma) que deben revisarse antes de cualquier despliegue comercial.
- No hay benchmarks publicados, por lo que las capacidades de razonamiento, codigo o matematicas no pueden acreditarse con cifras.
- El modelo puede alucinar; la calibracion Brier y la abstenccion mitigan el riesgo, pero no lo eliminan. Es recomendable validar salidas en produccion.
- Las cuantizaciones de baja precision (IQ1, IQ2, Q2_K_S) degradan la calidad; la propia model card las describe como "para desesperados" o de calidad muy baja. Para uso serio, usar Q4_K_M o superior.
- Las variantes IQ1 e IQ2 pueden comprometer especialmente la calibracion de probabilidades, que es uno de los rasgos diferenciales del modelo.
- El proyector multimodal no esta en este repositorio: quien espere vision directa desde estos GGUF no la tendra disponible sin descargar mmproj del repo estatico.
- El contexto maximo no esta publicado; planificar despliegues con margen y verificar la configuracion de llama.cpp.
- Los metadatos del Hub indican 7,46 mil millones de parametros frente al "4B" del nombre: conviene verificar el tamano real antes de dimensionar infraestructura.
- El repositorio pesa 111 GB por el conjunto de cuantizaciones; descargar solo los ficheros necesarios.

## Enlaces

- Repositorio principal: https://huggingface.co/mradermacher/AetherLoop-4B-Think-i1-GGUF
- Modelo base: https://huggingface.co/entity2260/AetherLoop-4B-Think
- Cuantizaciones estaticas (y mmproj, si existen): https://huggingface.co/mradermacher/AetherLoop-4B-Think-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#AetherLoop-4B-Think-i1-GGUF
- Solicitudes de cuantizacion y FAQ: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de manejo de GGUF multiparte (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Web del cuantizador: https://www.nethype.de/
