# mradermacher/Inkling-2-Mini-Abliterated-Healed-GGUF

## Resumen

Inkling-2-Mini-Abliterated-Healed-GGUF es la version cuantizada en formato GGUF del modelo derrickNg1412/Inkling-2-Mini-Abliterated-Healed, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) de aproximadamente 26.070 millones de parametros totales. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de quants GGUF, y esta pensado para su uso en llama.cpp, Ollama y otros runners compatibles con GGUF. El modelo base incorpora tecnicas de "abliteration" (eliminacion de capas de rechazo) y un proceso de "curado" mediante DPO y KL, orientado a producir un modelo conversacional sin filtros de rechazo.

La relevancia de esta ficha reside en que combina tres elementos poco habituales: una arquitectura MoE de tamano medio (26B totales), un caracter multimodal (se distribuye un fichero mmproj para procesamiento de vision) y una licencia Apache 2.0 que permite uso comercial sin restricciones. El modelo esta etiquetado como "inkling2_loop", lo que sugiere una arquitectura con bucles de atencion o reutilizacion de capas, aunque la informacion disponible no detalla el mecanismo exacto.

El modelo esta entrenado y orientado principalmente al idioma ingles (unico idioma declarado en la model card) y se distribuye en una amplia gama de cuantizaciones que van desde Q2_K (11 GB) hasta Q8_0 (27.9 GB), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo hasta servidores con multiples aceleradores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con etiqueta "inkling2_loop"; detalles internos no disponibles |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticos); quants ponderados/imatrix en repo -i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye mmproj para multimodal) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE, segun las etiquetas de la model card. La etiqueta "inkling2_loop" sugiere un diseno con bucles de computo o reutilizacion de capas, pero la informacion disponible no especifica el numero de expertos, el ratio de activacion ni la configuracion de atencion. El modelo incorpora capacidades multimodales, evidenciadas por la publicacion de ficheros mmproj (Q8_0 y f16) que permiten el procesamiento de imagenes junto con texto.

El proceso de entrenamiento del modelo base incluye tecnicas de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones), seguidas de un proceso de "curado" (healed) que combina DPO (Direct Preference Optimization) y una correccion KL para recuperar capacidades degradadas durante la abliteracion. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno.
- Procesamiento multimodal: acepta imagenes junto con texto mediante el fichero mmproj (vision-lenguaje).
- Modelo "abliterated" y "uncensored": disenado para no aplicar rechazos por defecto en peticiones que un modelo alineado rechazaria.
- Razonamiento y generacion de codigo: capacidades propias de un modelo de 26B parametros, aunque sin benchmarks publicados que las cuantifiquen.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo "thinking" explicito: no disponible en la informacion.

## Casos de uso

- Generacion creativa sin restricciones: el caracter abliterated y uncensored lo hace adecuado para escritura de ficcion, guiones o narrativa adulta donde los modelos alineados aplican rechazos. El operador asume la responsabilidad del contenido generado.
- Prototipado de asistentes conversacionales en ingles: con 26B parametros totales y cuantizacion Q4_K_M (17,6 GB) puede ejecutarse en una unica GPU de 24 GB, sirviendo para iterar rapidamente en diseno de prompts y flujos conversacionales.
- Analisis de documentos con imagenes: gracias al fichero mmproj, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales, util para extraccion de informacion en pipelines internos.
- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de modelos sin capas de rechazo, comparar respuestas frente a versiones alineadas y analizar sesgos residuales tras el proceso de abliteration y curado.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q3_K_S (12,7 GB) y Q4_K_S (16,2 GB) caben en GPUs de consumo de 16-24 GB, permitiendo inferencia offline sin dependencia de APIs.
- Generacion de datos sinteticos para fine-tuning: util para producir datasets de entrenamiento en dominios donde los modelos censurados se niegan a generar ejemplos, con supervision humana posterior.
- Experimentacion con arquitecturas MoE: al ser un modelo MoE de 26B con pesos abiertos y licencia Apache 2.0, sirve para estudiar el comportamiento de expertos y el enrutamiento en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~11,0 GB
  - Q3_K_S: ~12,7 GB
  - Q3_K_M: ~13,8 GB
  - Q3_K_L: ~14,3 GB
  - IQ4_XS: ~14,9 GB
  - Q4_K_S: ~16,2 GB
  - Q4_K_M: ~17,6 GB
  - Q5_K_S: ~18,7 GB
  - Q5_K_M: ~20,0 GB
  - Q6_K: ~23,6 GB
  - Q8_0: ~27,9 GB
  - mmproj (vision): 0,4 GB (Q8_0) o 0,7 GB (f16)
- GPU recomendadas:
  - RTX 4090 (24 GB): Q4_K_M, Q5_K_M o Q6_K con contexto moderado; Q8_0 requiere offload parcial a CPU.
  - RTX 3090 / 4080 (16-24 GB): Q4_K_S o Q4_K_M.
  - A100 40 GB / H100 80 GB: Q8_0 con contexto largo y margen amplio.
- Cabe en GPU de consumo: si, desde Q3_K_S en GPUs de 16 GB; Q4_K_M es el punto de equilibrio recomendado por el autor para velocidad y calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runner compatible con GGUF. Para vision, usar el fichero mmproj correspondiente.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el repo completo ocupa 190,5 GB porque incluye todas las cuantizaciones; basta descargar el fichero GGUF concreto que se vaya a usar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-Abliterated-Healed (este) | ~26,07B (MoE) | no disponible | Apache 2.0 | Multimodal, abliterated, GGUF disponible |
| derrickNg1412/Inkling-2-Mini-Abliterated-Healed | ~26,07B (MoE) | no disponible | Apache 2.0 | Modelo base en safetensors, sin cuantizar |
| mradermacher/Inkling-2-Mini-Abliterated-Healed-i1-GGUF | ~26,07B (MoE) | no disponible | Apache 2.0 | Variante con quants ponderados/imatrix del mismo modelo |

No se dispone de informacion sobre modelos alternativos de otros autores con los que comparar rendimiento, contexto o benchmarks.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": no aplica rechazos de seguridad por defecto, lo que implica riesgo de generar contenido danino, ilegal o sesgado. El operador debe implementar sus propias salvaguardas si lo despliega en produccion.
- El proceso de abliteration puede degradar capacidades de razonamiento, seguimiento de instrucciones y coherencia; el "healed" con DPO y KL mitiga pero no garantiza una recuperacion completa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay benchmarks publicados que permitan acotarlo.
- Solo idioma ingles declarado: el rendimiento en castellano u otros idiomas no esta garantizado ni evaluado.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; la responsabilidad recae en el desplegador.
- El modelo base no incluye model card detallada sobre datos de entrenamiento, sesgos conocidos ni evaluaciones de seguridad.
- El repo de 190,5 GB incluye todas las cuantizaciones; descargar el repo completo sin filtrado consume un espacio considerable.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/mradermacher/Inkling-2-Mini-Abliterated-Healed-GGUF
- Modelo base: https://huggingface.co/derrickNg1412/Inkling-2-Mini-Abliterated-Healed
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/Inkling-2-Mini-Abliterated-Healed-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Inkling-2-Mini-Abliterated-Healed-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre quants (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
