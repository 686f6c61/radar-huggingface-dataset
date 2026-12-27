# mradermacher/Cyberdonia-24B-v14-GGUF

## Resumen

Cyberdonia-24B-v14-GGUF es la version cuantizada en formato GGUF del modelo Cyberdonia-24B-v14, publicado por el autor 24B-Suite y convertido a cuantizaciones GGUF por mradermacher. El modelo original cuenta con 23.572.403.200 parametros (aproximadamente 23,6 mil millones) y esta orientado a tareas conversacionales en ingles, segun los metadatos disponibles.

El repositorio ofrece cuantizaciones estaticas de 2 a 8 bits (Q2_K hasta Q8_0, ademas de IQ4_XS) generadas con el flujo de trabajo habitual de mradermacher, lo que permite ejecutar el modelo en hardware consumer mediante llama.cpp y sus derivados. La relevancia de esta ficha radica en que es la via practica para desplegar el modelo base en local, ya que el repo GGUF pesa 161,4 GB en total y cada archivo individual oscila entre 9,0 GB (Q2_K) y 25,2 GB (Q8_0).

No se dispone de informacion detallada sobre la arquitectura interna, los datos de entrenamiento, la licencia ni la longitud de contexto del modelo original en la informacion proporcionada, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun la libreria transformers declarada) |
| Parametros totales | 23.572.403.200 (~23,6B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes i1 (imatrix) en repo separado |
| Idiomas soportados | ingles (segun language: en de la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); modelo base original en formato Hugging Face |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Cyberdonia-24B-v14, mas alla de que se distribuye como modelo de transformers y que la ficha del GGUF lo cataloga como modelo conversacional. El recuento de parametros de 23.572.403.200 sugiere un transformer denso de aproximadamente 24B, pero no se confirma si emplea Mixture of Experts, atencion lineal u otra innovacion.

Tampoco se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Las cuantizaciones GGUF se han generado con el pipeline de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf), que produce cuantizaciones estaticas sin imatrix; las versiones ponderadas/imatrix estan en un repositorio aparte (Cyberdonia-24B-v14-i1-GGUF).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, segun la etiqueta conversational y el campo language: en.
- Compatible con endpoints de inferencia (tag endpoints_compatible en el Hub).
- Ejecutable en llama.cpp y entornos compatibles con GGUF, incluyendo Ollama y servidores basados en GGUF.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo: usar Q4_K_M (14,4 GB) en una GPU consumer de 16 GB o en CPU con RAM suficiente para ejecutar el modelo sin depender de la nube.
- Chat conversacional en ingles embebido en aplicaciones de escritorio: el modelo conversacional puede integrarse via llama.cpp para asistentes locales con privacidad de datos.
- Prototipado de pipelines RAG: el modelo puede actuar como generador final en un sistema de recuperacion documental en ingles, desplegado con servidores GGUF compatibles con la API de OpenAI.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 11 variantes de cuantizacion, lo que permite medir el impacto de la cuantizacion en calidad y velocidad en un caso de uso concreto.
- Despliegue en entornos con recursos limitados: la variante Q2_K (9,0 GB) permite ejecutar el modelo en portatiles con 16 GB de RAM en modo CPU, a costa de perdida de calidad.
- Filtrado y clasificacion de texto en ingles: usar el modelo como clasificador zero-shot o generador de etiquetas en pipelines de procesamiento por lotes con llama.cpp.
- Servicio de generacion de texto autoalojado: exponer el modelo mediante endpoints compatibles con la API de OpenAI para equipos internos que requieran un modelo de ~24B en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada por cuantizacion: Q2_K ~9,0 GB; Q3_K_S ~10,5 GB; Q3_K_M ~11,6 GB; Q3_K_L ~12,5 GB; IQ4_XS ~13,0 GB; Q4_K_S ~13,6 GB; Q4_K_M ~14,4 GB; Q5_K_S ~16,4 GB; Q5_K_M ~16,9 GB; Q6_K ~19,4 GB; Q8_0 ~25,2 GB. A estos tamanos hay que anadir el espacio de contexto KV cache.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M, Q5_K_M o Q6_K con contexto moderado; A100 40/80 GB o H100 para Q8_0 y contextos largos; GPUs de 16 GB (RTX 4060 Ti 16 GB, RTX 4080) para Q4_K_S/Q4_K_M con contexto corto o descarga parcial a CPU.
- Cabe en GPU consumer: si, con cuantizaciones Q2_K a Q4_K_M en GPUs de 12-16 GB, y hasta Q6_K en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, servidores GGUF compatibles con la API de OpenAI (el repo incluye la etiqueta endpoints_compatible); vLLM y TGI requieren el modelo base en safetensors, no las cuantizaciones GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyberdonia-24B-v14-GGUF | ~23,6B | no disponible | GGUF | no disponible | Hugging Face (mradermacher) |
| Modelo base Cyberdonia-24B-v14 | ~23,6B | no disponible | HF (safetensors presuntamente) | no disponible | Hugging Face (24B-Suite) |
| Cyberdonia-24B-v14-i1-GGUF | ~23,6B | no disponible | GGUF imatrix | no disponible | Hugging Face (mradermacher) |
| Otros modelos de ~24B en GGUF | no disponible | no disponible | GGUF | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial; verificar la licencia del modelo base 24B-Suite/Cyberdonia-24B-v14 antes de desplegar en produccion.
- Idioma limitado al ingles segun la model card; el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto no documentada; no se puede asumir una ventana concreta para conversaciones largas o RAG.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks; cualquier uso en dominios sensibles requiere validacion propia.
- Sesgos conocidos: no disponible.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_M marcada como "lower quality" por el autor) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- El repositorio pesa 161,4 GB en total, por lo que descargar todas las variantes requiere espacio considerable; descargar solo la cuantizacion necesaria.
- No hay informacion sobre el entrenamiento, la alineacion ni la procedencia de los datos del modelo base, lo que limita la evaluacion de riesgos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cyberdonia-24B-v14-GGUF
- Modelo base: https://huggingface.co/24B-Suite/Cyberdonia-24B-v14
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/Cyberdonia-24B-v14-i1-GGUF
- Pagina de descargas del autor para este modelo: https://hf.tst.eu/model#Cyberdonia-24B-v14-GGUF
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
