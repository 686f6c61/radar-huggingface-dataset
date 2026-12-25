# mradermacher/maritime-tag-prediction-Llama-3.2-3B-Instruct-v5-GGUF

## Resumen

`mradermacher/maritime-tag-prediction-Llama-3.2-3B-Instruct-v5-GGUF` es una coleccion de cuantizaciones en formato GGUF del modelo `pranay27sy/maritime-tag-prediction-Llama-3.2-3B-Instruct-v5`, un fine-tuning de Llama 3.2 3B Instruct orientado a la prediccion de etiquetas en el dominio maritimo. El trabajo de cuantizacion lo publica mradermacher, mientras que el modelo base ajustado es de pranay27sy.

El modelo original cuenta con 3.212.749.888 parametros y esta orientado a tareas conversacionales en ingles. Esta publicacion concreta no aporta pesos nuevos: ofrece 15 variantes GGUF de entre 1,5 GB (Q2_K) y 6,5 GB (f16), pensadas para ejecucion local y despliegue con herramientas como llama.cpp, Ollama o servidores compatibles.

Su relevancia es practica: permite ejecutar un modelo de 3.000 millones de parametros especializado en etiquetado maritimo en hardware de consumo, sin GPU de datacenter, algo especialmente util para clasificacion documental, procesado de partes maritimos y pipelines de anotacion automatica. La informacion disponible sobre entrenamiento, licencia y evaluaciones es muy limitada, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 3.2 3B Instruct; detalles especificos del fine-tuning no disponibles) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de 3.212.749.888 parametros, heredada de Llama 3.2 3B Instruct. El autor original (pranay27sy) ha aplicado un fine-tuning especifico para prediccion de etiquetas maritimas, aunque no se han publicado en la informacion disponible detalles sobre el dataset, el numero de tokens de entrenamiento, la composicion del corpus ni si se emplearon tecnicas de RLHF o DPO.

El trabajo realizado por mradermacher consiste en la conversion y cuantizacion de los pesos a GGUF mediante version 2 del proceso de cuantizacion, con la variante static quants. Las cuantizaciones de tipo imatrix ponderadas no estan disponibles segun la model card. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal u otras modificaciones arquitectonicas en esta publicacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Prediccion y asignacion de etiquetas en dominio maritimo (proposito principal del fine-tuning).
- Funcionamiento como modelo instructivo con formato conversacional (tag `conversational`, `endpoints_compatible`).
- Capacidades generales heredadas de Llama 3.2 3B Instruct: instrucciones, razonamiento basico y generacion de texto.
- Soporte de cuantizacion GGUF para ejecucion local en CPU y GPU.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, vision, audio ni modo pensamiento explicito.
- Capacidades multilingues: solo ingles segun los metadatos.

## Casos de uso

- Clasificacion documental maritima: el modelo puede recibir descripciones o fragmentos de partes de buques, manifiestos o incidencias portuarias y devolver etiquetas normalizadas, aprovechando el fine-tuning especifico en este dominio.
- Etiquetado de partes e informes de incidencias: util en gestores de mantenimiento de flotas donde se necesitan categorias consistentes para agrupar eventos, averias o inspecciones.
- Preprocesado en pipelines de datos de transporte maritimo: integrar la variante Q4_K_M en scripts de ingesta para anotar automaticamente texto no estructurado antes de alimentar bases analiticas.
- Asistencia en atencio n al cliente maritimo: respuestas conversacionales a consultas sobre documentacion y procedimientos en ingles, desplegado en local sobre una GPU de consumo.
- Prototipado de clasificadores con LLM: usar el modelo como baseline rapido para validar etiquetas antes de invertir en entrenamientos mayores.
- Ejecucion en entornos con requisitos de privacidad: al poder correr con llama.cpp o Ollama en una estacion local, permite procesar informacion operativa sensible sin enviar datos a la nube.
- Anotacion asistida para investigadores: generar etiquetas preliminares sobre corpora maritimos en ingles que luego se revisan manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (parametros del modelo mas memoria de contexto y overhead): aproximadamente 2-3 GB en Q4_K_M, 3-4 GB en Q6_K y 5-7 GB en Q8_0; la variante f16 ronda los 7-8 GB.
- GPU recomendadas: para cuantizaciones medias, RTX 3060/4060 de 8 GB o superiores; para mayor throughput, RTX 4090, A100 o H100; tambien puede ejecutarse en CPU con las variantes Q4_K_S y Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 4-8 GB para cuantizaciones de Q2_K a Q5_K; la f16 requiere al menos 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere despliegue en endpoints gestionados tipo TGI o similares, aunque los pesos originales de safetensors residen en el repo base.
- Latencia y throughput estimados: no disponibles; dependen de la cuantizacion, el hardware y el backend.
- Tamano del repo: 33,9 GB en total por incluir todas las variantes GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maritime-tag-prediction-Llama-3.2-3B-Instruct-v5-GGUF (este) | 3,2 B | No disponible | Sin benchmarks publicados | No disponible | GGUF en Hugging Face |
| Llama 3.2 3B Instruct (modelo original) | 3,2 B | No disponible en esta ficha | Benchmarks oficiales de Meta disponibles en su model card | Llama 3.2 Community License | Multiple formatos en Hugging Face |
| Qwen2.5 3B Instruct | ~3 B | No disponible en esta ficha | Benchmarks publicados por Alibaba | Apache 2.0 (segun version) | Hugging Face |
| Gemma 2 2B | ~2 B | No disponible en esta ficha | Benchmarks publicados por Google | Gemma Terms of Use | Hugging Face |

La comparacion con alternativas generalistas es orientativa: este modelo es un fine-tuning de dominio, por lo que se espera mejor rendimiento dentro del nicho maritimo pero sin datos publicados que lo cuantifiquen.

## Limitaciones y advertencias

- No hay resultados de benchmarks ni evaluaciones publicadas en la informacion disponible; el rendimiento real es incierto.
- La licencia no esta especificada en la ficha: antes de uso comercial es imprescindible consultar la licencia del modelo base Llama 3.2 y del autor original del fine-tuning.
- Solo soporta ingles; no hay soporte documentado para espanol ni otros idiomas.
- La longitud de contexto no se indica; hereda la de Llama 3.2 3B Instruct, pero conviene verificar en la model card original antes de usarlo con entradas largas.
- Riesgo de alucinacion como cualquier LLM de 3.000 millones de parametros, especialmente en tareas fuera del dominio maritimo.
- Sesgos humanos y de idioma no evaluados; no hay informacion sobre sesgos conocidos.
- Las cuantizaciones Q2_K, Q3 y IQ inferiores sacrifican calidad; para produccion se recomienda Q4_K_M o superior.
- No se documenta soporte de tool calling ni agentes; integraciones que dependan de estas capacidades deben validarse.
- El repo ocupa 33,9 GB por incluir todas las variantes; descargar solo la cuantizacion necesaria.
- Confirmar la calidad del fine-tuning sobre datos reales antes de sustituir un sistema establecido.

## Enlaces

- Hugging Face (repo GGUF): https://huggingface.co/mradermacher/maritime-tag-prediction-Llama-3.2-3B-Instruct-v5-GGUF
- Modelo base del fine-tuning: https://huggingface.co/pranay27sy/maritime-tag-prediction-Llama-3.2-3B-Instruct-v5
- Pagina de descarga de mradermacher para este modelo: https://hf.tst.eu/model#maritime-tag-prediction-Llama-3.2-3B-Instruct-v5-GGUF
- Repositorio de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Legado de TheBloke sobre uso de GGUF (referencia citada en la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Graf de perplexity de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa de mradermacher: https://www.nethype.de/
