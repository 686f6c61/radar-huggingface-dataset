# mradermacher/RAG-Bilge-9B-GGUF

## Resumen
RAG-Bilge-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo ToprakGundogdu/RAG-Bilge-9B, un modelo de lenguaje de 9.031.693.312 parametros orientado a generacion aumentada por recuperacion (RAG) y citacion de fuentes, con soporte para turco e ingles. La cuantizacion ha sido realizada por mradermacher y publicada en el Hub el 28 de diciembre de 2026.

El modelo esta disenado para tareas de recuperacion y atribucion de citas, y se distribuye bajo la licencia bilge-community-1.0. Al estar en formato GGUF, puede ejecutarse con llama.cpp, Ollama y otros motores compatibles con arquitecturas de cuantizacion K-quant e I-quant, lo que reduce los requisitos de memoria frente a los pesos en punto flotante.

La relevancia actual de esta publicacion radica en que ofrece doce variantes de cuantizacion (desde Q2_K de 3,7 GB hasta f16 de 18,2 GB) que cubren desde entornos con limitaciones severas de VRAM hasta despliegues de alta fidelidad. El repositorio ocupa 80,7 GB en total y acumula 1900 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 9.031.693.312 (aprox. 9,03 mil millones) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (otra) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La model card no proporciona informacion sobre la arquitectura del modelo base ToprakGundogdu/RAG-Bilge-9B: no se especifica si es un transformer denso o hibrido, ni el numero de capas, cabezas de atencion o dimensiones. Tampoco se detalla la ventana de contexto ni si emplea mecanismos como attention lineal o decodificacion especulativa.

Respecto al entrenamiento, no se indica el numero de tokens, la composicion del dataset ni si hubo fases de RLHF, DPO o instruccion con citas. Los metadatos y etiquetas unicamente confirman que el modelo esta orientado a RAG, citacion y generacion conversacional, e incluyen las etiquetas `rag`, `turkish`, `citation` y `bilge`. Las etiquetas `transformers` y `gguf` indican compatibilidad con la libreria Transformers y el formato GGUF, respectivamente.

## Capacidades
- Generacion de texto conversacional en turco e ingles.
- Tareas de generacion aumentada por recuperacion (RAG), con etiqueta explicita `rag` en el repositorio.
- Atribucion y citacion de fuentes (etiquetas `citation` y `bilge`).
- Funcionamiento como modelo base para pipelines de question answering con contexto recuperado.
- Compatibilidad con el ecosistema Transformers (`library_name: transformers`).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento en la informacion disponible.

## Casos de uso
- Sistemas de atencion al ciudadano en turco: el modelo puede utilizarse como generador final de un pipeline RAG que recupere legislacion o documentacion oficial y produzca respuestas citando las fuentes empleadas, aprovechando su orientacion explicita a citacion.
- Buscadores documentales corporativos: integrado con un indice vectorial, genera respuestas a partir de fragmentos recuperados de manuales y politicas internas, con atribucion a los documentos originales.
- Asistencia legal y administrativa: la etiqueta `bilge` y el dominio turco sugieren adecuacion para consultas sobre normativa; el modelo redactaria resumenes con referencias a los articulos recuperados.
- Analisis de politicas y documentos publicos: despliegue en entornos de investigacion para resumir y comparar documentos en turco e ingles, manteniendo trazabilidad de las fuentes.
- Aplicaciones de bajo recurso en local: las cuantizaciones Q4_K_S (5,4 GB) y Q4_K_M (5,6 GB) permiten ejecutar el modelo en estaciones de trabajo sin GPU dedicada o con GPU de consumo, para prototipado rapido de asistentes documentales.
- Evaluacion de calidad de recuperacion: como generador de respuestas en bancos de prueba de sistemas RAG turcos, donde la citacion permite medir la fidelidad frente a los documentos recuperados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: segun el tamano de cada cuantizacion, aproximadamente 3,7 GB para Q2_K, 4,2-5,0 GB para Q3_K, 5,1-5,6 GB para IQ4_XS/Q4_K, 6,4-6,5 GB para Q5_K, 7,5 GB para Q6_K, 9,7 GB para Q8_0 y 18,2 GB para f16, mas el overhead de contexto y KV cache.
- GPU recomendadas: no disponible (no se especifican GPUs probadas por el autor).
- Compatibilidad con GPU de consumo: las variantes Q2_K a Q6_K caben en GPUs con 8 GB de VRAM; Q8_0 requiere al menos 10-12 GB; f16 requiere 20-24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el modelo base es compatible con Transformers y con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria, tamano o tarea.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; en tareas de RAG y citacion, la ausencia de benchmarks publicados impide validar la fidelidad de las citas.
- Cobertura idiomatica: el modelo declara solo turco e ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- Contexto: la longitud de ventana no esta documentada, lo que limita el diseno de pipelines RAG que dependan de contextos extensos.
- Licencia: bilge-community-1.0, una licencia personalizada distinta de las licencias permisivas habituales; debe revisarse el texto en https://bilge.gov.tr/license antes de uso comercial.
- Cuantizaciones de baja precision: las variantes Q2_K y Q3_K tienen perdida de calidad significativa; la model card marca Q3_K_M como "lower quality".
- No existen cuantizaciones ponderadas/imatrix disponibles por el autor en el momento de la publicacion.
- El repositorio ocupa 80,7 GB en total, por lo que conviene descargar unicamente las cuantizaciones necesarias.

## Enlaces
- Hugging Face: https://huggingface.co/mradermacher/RAG-Bilge-9B-GGUF
- Modelo base: https://huggingface.co/ToprakGundogdu/RAG-Bilge-9B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#RAG-Bilge-9B-GGUF
- Enlace de licencia: https://bilge.gov.tr/license
- Guia de uso de GGUF (referencia del autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
