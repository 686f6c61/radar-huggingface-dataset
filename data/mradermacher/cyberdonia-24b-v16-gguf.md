# mradermacher/Cyberdonia-24B-v16-GGUF

## Resumen

Cyberdonia-24B-v16-GGUF es la distribucion en formato GGUF del modelo Cyberdonia-24B-v16, publicado por el usuario mradermacher a partir del modelo original de 24B-Suite/Cyberdonia-24B-v16. Se trata de un modelo conversacional de tipo transformer con aproximadamente 23.572 millones de parametros en pesos completos, orientado a generacion de texto en ingles y distribuido en cuantizaciones estaticas de 2 a 8 bits para su uso con llama.cpp y derivados.

La relevancia de esta publicacion radica en que facilita el despliegue local del modelo base en hardware de consumo: las versiones Q4_K_S y Q4_K_M ocupan entre 13,6 y 14,4 GB, lo que permite ejecutarlo en GPUs de gama alta con 16-24 GB de VRAM o en configuraciones hibridas CPU/GPU. El repositorio tiene un tamano total de 161,4 GB porque agrupa todas las cuantizaciones en un unico espacio.

No se dispone de informacion publica sobre la arquitectura interna detallada, los datos de entrenamiento ni el rendimiento en benchmarks del modelo base, por lo que los apartados correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia no especificada en la model card) |
| Parametros totales | 23.572.403.200 (23,57 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion estatica); el modelo base esta en formato Hugging Face |
| Libreria | transformers, gguf |
| Modelo base | 24B-Suite/Cyberdonia-24B-v16 |
| Cuantizador | mradermacher |
| Tamano del repositorio | 161,4 GB (todas las cuantizaciones) |
| Variante iMatrix | mradermacher/Cyberdonia-24B-v16-i1-GGUF (quants ponderados/imatrix) |

## Arquitectura y entrenamiento

La model card disponible no describe la arquitectura interna del modelo original: no se detalla el numero de capas, la dimension del modelo, el tipo de atencion (completa, lineal o hibrida), si emplea Mixture of Experts ni si incluye componentes multimodales. Los unicos datos estructurales confirmados son el numero total de parametros (23.572.403.200, es decir, 23,57 B en pesos completos), la categoria funcional de modelo conversacional y el idioma de trabajo, ingles.

Tampoco se documenta la composicion del dataset de entrenamiento, el numero de tokens utilizados, si hubo fases de RLHF o DPO, ni si se aplico alguna tecnica de fusion de modelos (el nombre Cyberdonia y la version v16 sugieren una serie de iteraciones, pero esto no esta confirmado en la informacion proporcionada). El trabajo del publicador de la quantizacion, mradermacher, se limita a convertir el modelo base a GGUF con cuantizacion estatica mediante una pipeline propia; el contenido de los comentarios de la model card indica `quantize_version: 2` y `output_tensor_quantised: 1`, lo que describe el proceso de conversion, no la arquitectura del modelo.

## Capacidades

- Generacion de texto en ingles con estilo conversacional, segun la clasificacion del modelo.
- Razonamiento y dialogos multi-turno: la etiqueta `conversational` indica que esta preparado para interacciones de chat.
- Compatibilidad con endpoints de inferencia: el tag `endpoints_compatible` sugiere que se puede servir mediante APIs compatibles.
- Ejecucion local en multiples backends: al estar en GGUF es compatible con llama.cpp, Ollama, LM Studio y otros motores que cargan este formato.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles confirmado; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible; no hay mmproj en el repositorio, lo que descarta componentes de vision o audio en esta distribucion.
- Generacion de codigo y matematicas: no documentada especificamente en la informacion disponible.

## Casos de uso

- Chat local en escritorio: desplegar la cuantizacion Q4_K_M (14,4 GB) con Ollama o llama.cpp para disponer de un asistente conversacional en ingles totalmente offline, sin enviar datos a terceros.
- Prototipado de aplicaciones conversacionales: usar el modelo via una API compatible con OpenAI para probar chatbots de dominio general en ingles antes de escalar a modelos mas grandes en la nube.
- Pruebas de evaluacion de cuantizaciones: comparar el comportamiento de Q2_K, Q4_K_M, Q6_K e IQ4_XS sobre el mismo modelo base para medir el impacto de la cuantizacion en calidad de respuesta en una aplicacion concreta.
- Servicio de inferencia en GPU de gama alta de consumo: con Q4_K_S (13,6 GB) se puede servir el modelo en una RTX 4090 o similar con margen para el contexto, atendiendo a peticiones de chat concurrentes con vLLM o llama.cpp server.
- Integracion en pipelines de procesamiento de texto en servidores sin GPU: las cuantizaciones Q2_K (9,0 GB) y Q3_K_S (10,5 GB) permiten ejecucion parcial en CPU o en GPUs de 8-12 GB, con calidad reducida, para tareas de generacion auxiliar o resumen.
- Fines educativos e investigacion sobre cuantizacion: el repositorio incluye 12 variantes distintas mas la linea iMatrix, lo que lo convierte en un banco de pruebas para estudiar la relacion entre tamano de cuantizacion, latencia y calidad.
- Generacion de datos sinteticos en ingles: usar el modelo en batch offline para producir corpus de texto o pares de dialogo para entrenamiento o validacion de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Ni la model card del repositorio GGUF ni los metadatos del Hub incluyen puntuaciones de MMLU, HumanEval, GSM8K u otras pruebas, ni comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia (peso de los ficheros mas overhead de contexto y KV cache):
  - Q2_K: 9,0 GB de pesos; alrededor de 10-12 GB totales con contexto moderado.
  - Q3_K_M: 11,6 GB; alrededor de 13-15 GB totales.
  - Q4_K_S: 13,6 GB; alrededor de 15-17 GB totales.
  - Q4_K_M: 14,4 GB; alrededor de 16-18 GB totales (recomendado por el publicador).
  - Q5_K_M: 16,9 GB; alrededor de 19-21 GB totales.
  - Q6_K: 19,4 GB; alrededor de 22-24 GB totales.
  - Q8_0: 25,2 GB; alrededor de 28-30 GB totales.
- GPUs recomendadas: A100 80 GB, H100 80 GB o L40S para Q8_0 y Q6_K con contexto amplio; RTX 4090, RTX 5090 o RTX 6000 Ada para Q4_K_M y Q4_K_S; GPUs de 12-16 GB (RTX 4070 Ti Super, RTX 4080) para Q3_K_M o Q3_K_L con contextos cortos.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con Q4_K_S (13,6 GB) siempre que el contexto se mantenga moderado; en tarjetas de 24 GB caben Q6_K y Q8_0 con margen reducido. En GPUs de 8-12 GB solo caben Q2_K y Q3_K_S.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama, LM Studio, koboldcpp y cualquier motor que admita GGUF; transformers con el paquete gguf para la variante de pesos completos.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones en el repositorio.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones detalladas de modelos comparables. La unica comparacion posible es de datos estructurales con otros modelos de tamano parecido (rango 24 B), pero al no haber benchmarks publicados no es posible establecer cual es superior. A continuacion, se listan los datos disponibles de este modelo frente a la alternativa directa que si aparece en la informacion:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|---|
| Cyberdonia-24B-v16-GGUF | 23,57 B | no disponible | en | no disponible | GGUF | no disponible |
| Cyberdonia-24B-v16 (base) | 23,57 B | no disponible | en | no disponible | HF (safetensors, presumiblemente) | no disponible |
| Cyberdonia-24B-v16-i1-GGUF | 23,57 B | no disponible | en | no disponible | GGUF (imatrix) | no disponible |

No hay datos suficientes para comparar con otros modelos de terceros; el apartado queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. No hay evaluacion de sesgos publicada; al ser un modelo solo en ingles entrenado presumiblemente con datos web, es esperable que presente sesgos propios de esa fuente, pero no esta verificado.
- Riesgo de alucinacion: no evaluado en la informacion disponible. Como cualquier LLM de 24 B sin datos de alineacion documentados, debe usarse con validacion humana en dominios facticos.
- Limitaciones de contexto e idioma: solo se confirma soporte de ingles; no se documenta la longitud de contexto, por lo que cualquier uso con contexto largo debe probarse empiri­camente.
- Restricciones de licencia: la licencia figura como no disponible tanto en los metadatos del Hub como en la model card. Antes de un uso comercial es imprescindible consultar el repositorio del modelo base (24B-Suite/Cyberdonia-24B-v16) y contactar con el autor para aclarar los terminos.
- Calidad de cuantizaciones bajas: el propio publicador marca Q3_K_M como "lower quality" y Q2_K/Q3_K_S implican perdidas apreciables; en produccion conviene usar Q4_K_M o superior salvo que la VRAM sea muy limitada.
- Origen del modelo desconocido: no se documenta quien entrena Cyberdonia-24B-v16 ni su procedencia de datos; la version v16 sugiere muchas iteraciones sin informacion publica sobre los cambios entre versiones.
- Repositorio muy pesado: 161,4 GB en total; descargar solo los ficheros de la cuantizacion concreta necesaria, no el repositorio completo.
- Sin componente multimodal: al no existir fichero mmproj, esta distribucion no soporta vision ni audio.
- Estado de adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de uso en produccion ni de verificacion independiente de la calidad.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/Cyberdonia-24B-v16-GGUF
- Modelo base: https://huggingface.co/24B-Suite/Cyberdonia-24B-v16
- Variante imatrix: https://huggingface.co/mradermacher/Cyberdonia-24B-v16-i1-GGUF
- Pagina de resumen de descargas del publicador: https://hf.tst.eu/model#Cyberdonia-24B-v16-GGUF
- Instrucciones de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
