# mradermacher/Weird-Small-1.6-3.2-22B-Abliterated-v1-bf16-GGUF

## Resumen

Weird-Small-1.6-3.2-22B-Abliterated-v1-bf16-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF generadas por mradermacher a partir del modelo base Yrkelia/Weird-Small-1.6-3.2-22B-Abliterated-v1-bf16. El modelo base cuenta con 21.349.381.120 parametros en pesos completos (unos 21,3 mil millones), esta orientado a conversacion en ingles y se distribuye bajo la libreria transformers.

La relevancia de esta publicacion radica en que facilita la ejecucion local del modelo de 22B en hardware de consumo mediante cuantizaciones que van desde 8,2 GB (Q2_K) hasta 22,8 GB (Q8_0). El repo completo ocupa 146,3 GB e incluye multiples variantes de cuantizacion estatica; no se ofrecen cuantizaciones con imatrix o ponderadas en el momento de la publicacion.

No se dispone de informacion sobre arquitectura interna, contexto, entrenamiento ni licencia en los metadatos proporcionados; el sufijo "Abliterated" del nombre sugiere un proceso de eliminacion o modificacion de alineamiento, pero no hay documentacion oficial que lo confirme.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 21.349.381.120 (aprox. 21,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en bf16 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base en los datos disponibles. El nombre "Weird-Small-1.6-3.2" y el recuento de 21,3 mil millones de parametros no permiten inferir con rigor si se trata de un transformer denso o de una arquitectura hibrida o MoE, por lo que dichos datos deben considerarse no disponibles.

Tampoco hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, tecnicas de alineamiento (RLHF, DPO) ni innovaciones tecnicas. El termino "Abliterated" en el identificador sugiere que el modelo ha sido sometido a algun procedimiento de ablacion o eliminacion de caracteristicas (posiblemente de rechazo o alineamiento), pero no existe documentacion que lo verifique. La unica innovacion tecnica documentada en esta ficha es el propio proceso de cuantizacion estatica en GGUF realizado por mradermacher, con cuantizaciones con imatrix no disponibles por ahora.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del modelo base.
- Compatible con endpoints (tag "endpoints_compatible"), lo que permite su despliegue en infraestructura compatible con la API de transformers.
- No hay informacion disponible sobre razonamiento, generacion de codigo, matematicas, vision, tool calling, soporte de agentes, capacidades multilingues (solo ingles confirmado) ni modos especiales como vision o audio.
- El sufijo "Abliterated" sugiere un comportamiento potencialmente menos restrictivo, pero no esta documentado ni verificado.

## Casos de uso

- Inferencia local en equipos con GPU de consumo: las cuantizaciones Q4_K_S (12,4 GB) y Q4_K_M (13,1 GB) estan marcadas como "fast, recommended" en la model card y permiten ejecutar un modelo de 21,3B en tarjetas de 16 GB o 24 GB de VRAM.
- Prototipado de asistentes conversacionales en ingles: el modelo esta etiquetado como conversacional y puede integrarse con llama.cpp u Ollama para pruebas de chat en entornos de desarrollo.
- Evaluacion comparativa de cuantizaciones: el repo ofrece 11 variantes de cuantizacion con tamanos desde 8,2 GB hasta 22,8 GB, lo que facilita estudios de trade-off calidad/tamano en el propio modelo.
- Investigacion sobre modelos "abliterated": el modelo puede servir como sujeto de estudio para analizar el efecto de tecnicas de ablacion sobre el comportamiento del modelo.
- Despliegue en entornos con memoria limitada: la variante Q2_K (8,2 GB) permite cargar el modelo en GPUs de 12 GB, aunque la calidad sera menor.
- Pipeline de evaluacion offline: al ser compatible con endpoints y transformers, puede integrarse en scripts de generacion por lotes para tareas de texto en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero): Q2_K 8,2 GB, Q3_K_S 9,5 GB, Q3_K_M 10,5 GB, Q3_K_L 11,3 GB, IQ4_XS 11,8 GB, Q4_K_S 12,4 GB, Q4_K_M 13,1 GB, Q5_K_S 14,9 GB, Q5_K_M 15,3 GB, Q6_K 17,6 GB, Q8_0 22,8 GB. A estos valores hay que anadir la memoria del contexto KV cache.
- GPUs recomendadas: para Q8_0 o bf16 completo, A100 40 GB, H100 80 GB o RTX 4090 24 GB; para Q4_K_M/Q4_K_S, RTX 4090 24 GB o GPUs de 16 GB; para Q2_K/Q3_K, GPUs de 12 GB como RTX 4070.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) incluso con Q8_0 y contexto moderado; en GPUs de 12 GB con cuantizaciones Q2_K o Q3_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF; el modelo base es compatible con transformers y endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparativa rigurosa con alternativas de la misma categoria. Como referencia de formato, cualquier modelo denso de ~22B cuantizado en GGUF Q4_K_M ocuparia un espacio similar (en torno a 13 GB), pero no se dispone de datos medidos para este modelo en concreto.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Weird-Small-1.6-3.2-22B-Abliterated-v1-bf16-GGUF | 21,3B | no disponible | no disponible | GGUF | Esta ficha |
| Alternativas | no disponible | no disponible | no disponible | no disponible | Sin datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos; el modelo solo esta etiquetado para ingles, por lo que su comportamiento en otros idiomas no esta documentado.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimarlo.
- Licencia no disponible: no puede asumirse uso comercial sin verificar los terminos en el repositorio del modelo base.
- La longitud de contexto no esta documentada; no se debe asumir una ventana superior a la de modelos comparables sin verificacion.
- El sufijo "Abliterated" implica un proceso de modificacion del alineamiento no documentado: el modelo podria generar contenido que otros modelos alineados rechazan, lo que requiere revision antes de usarlo en produccion.
- Las cuantizaciones Q2_K y Q3_K reducen notablemente la fidelidad de los pesos; la model card advierte que Q3_K_M tiene "lower quality".
- No hay cuantizaciones con imatrix disponibles en el momento de la publicacion; el autor indica que podrian no llegar a publicarse.
- El numero de descargas y likes es 0, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Weird-Small-1.6-3.2-22B-Abliterated-v1-bf16-GGUF
- Modelo base: https://huggingface.co/Yrkelia/Weird-Small-1.6-3.2-22B-Abliterated-v1-bf16
- Pagina de resumen del autor para este modelo: https://hf.tst.eu/model#Weird-Small-1.6-3.2-22B-Abliterated-v1-bf16-GGUF
- Guia de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
