# mradermacher/MeliodasPercival_01_Experiment24Shadow-GGUF

## Resumen

MeliodasPercival_01_Experiment24Shadow-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo MeliodasPercival_01_Experiment24Shadow, un modelo de lenguaje de tipo merge (fusion de pesos) creado por MaziyarPanahi y cuantizado por mradermacher. El modelo base cuenta con 7.241.732.096 parametros (aproximadamente 7,2 mil millones) y esta orientado a generacion de texto en ingles. Su relevancia practica radica en que las cuantizaciones GGUF permiten ejecutar un modelo de 7B en hardware de consumo, desde GPUs modestas hasta CPU, con tamanos que van de 2,8 GB (Q2_K) a 14,6 GB (f16).

El repositorio fue creado el 19 de enero de 2025 y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de inferencia local. Al tratarse de un merge experimental (la nomenclatura "Experiment24Shadow" sugiere una fusion de prueba), no dispone de model card tecnica detallada del autor original: no se documentan datos de entrenamiento, arquitectura interna ni resultados de benchmarks.

Esta ficha describe lo que se puede verificar a partir de los metadatos del Hub y de la model card del cuantizador, marcando explicitamente como "no disponible" todo aquello que no consta en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante; modelo de tipo merge) |
| Parametros totales | 7.241.732.096 (aproximadamente 7,2B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base usa Safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Los metadatos indican que es un modelo de tipo merge, es decir, una fusion de pesos de otros modelos, con 7.241.732.096 parametros y etiqueta de pipeline text-generation. La libreria asociada es transformers y el formato original es Safetensors, mientras que esta ficha corresponde a las versiones GGUF generadas por mradermacher con su herramienta de cuantizacion (quantize_version 2, output_tensor_quantised 1, convert_type hf).

No consta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino adicional. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card del cuantizador indica que las cuantizaciones ponderadas o imatrix no estaban disponibles en el momento de la publicacion, por lo que solo se ofrecen cuantizaciones estaticas.

## Capacidades

- Generacion de texto en ingles, segun la etiqueta de idioma del repositorio.
- Compatibilidad con text-generation-inference y con el ecosistema transformers.
- Ejecucion local mediante GGUF en motores compatibles (llama.cpp, Ollama y derivados).
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision, audio ni modo de pensamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles declarado; no disponible para otros idiomas.

## Casos de uso

- Prototipado local de generacion de texto: usar la cuantizacion Q4_K_M (4,5 GB) en un portatil con GPU de 8 GB para experimentar con generacion de texto en ingles sin depender de la nube.
- Evaluacion de merges experimentales: investigadores que quieran comparar el comportamiento de este merge frente a sus modelos de origen pueden descargar Q8_0 (7,8 GB) y ejecutar pruebas controladas de perplexidad.
- Despliegue en entornos con recursos limitados: la version Q2_K (2,8 GB) permite ejecutar el modelo en CPU o en GPUs integradas para tareas de generacion de texto no criticas.
- Generacion de texto en aplicaciones de escritorio: integrar el GGUF mediante llama.cpp en una aplicacion local que requiera completado de texto o redaccion asistida en ingles.
- Filtrado y clasificacion de texto: usar el modelo como generador de etiquetas o resumenes breves en pipelines por lotes ejecutados en una unica GPU de consumo.
- Base para ajuste fino ligero: partir de los pesos Safetensors del modelo base (7,2B) para experimentar con LoRA en tareas de generacion de texto en ingles, aprovechando la licencia Apache 2.0.
- Experimentacion docente: ilustrar en un aula el flujo completo de cuantizacion GGUF (de f16 a Q2_K) y el impacto en el tamano y la calidad de la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,8 GB (Q2_K) y 14,6 GB (f16) solo para los pesos; hay que anadir el overhead de contexto y el runtime, por lo que en la practica se recomienda al menos 1-2 GB adicionales.
- GPU recomendadas: para f16 o Q8_0, GPUs de 16-24 GB (RTX 4090, A100 40 GB); para Q4_K_M, GPUs de 8 GB (RTX 3060 Ti, RTX 4060, RTX 4070); para Q2_K-Q3_K, GPUs de 4-6 GB o CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPUs modernas con cuantizaciones Q4 o inferiores; en tarjetas de 8 GB la Q4_K_M es la opcion recomendada por el cuantizador.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (para el modelo base en Safetensors), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MeliodasPercival_01_Experiment24Shadow-GGUF | 7,2B | no disponible | Apache 2.0 | GGUF | Merge experimental cuantizado por mradermacher |
| MaziyarPanahi/MeliodasPercival_01_Experiment24Shadow | 7,2B | no disponible | Apache 2.0 | Safetensors | Modelo base del que derivan estas cuantizaciones |
| Mistral 7B (referencia de la categoria) | 7,2B | 8K (segun version) | Apache 2.0 | Safetensors, GGUF | Modelo ampliamente documentado con benchmarks publicos |
| Llama 3.1 8B (referencia de la categoria) | 8B | 128K | Llama 3.1 Community License | Safetensors, GGUF | Mayor contexto y benchmarks publicos, licencia con restricciones |

La comparativa con Mistral 7B y Llama 3.1 8B se ofrece como referencia de categoria (modelos de ~7-8B en ingles); no se dispone de datos de rendimiento de este merge para una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un merge sin documentacion, no se conocen los datos de entrenamiento ni los sesgos heredados.
- Riesgo de alucinacion: no cuantificado; sin benchmarks ni evaluaciones publicadas, no hay evidencia sobre su fiabilidad factual.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta documentada, por lo que no se debe asumir una ventana amplia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, al ser un merge, conviene verificar las licencias de los modelos de origen que lo componen.
- Caveats para produccion: es un experimento de merge sin model card tecnica del autor original; no hay garantias de calidad, ni resultados de benchmarks, ni soporte documentado de tool calling o agentes. Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun el propio cuantizador. No hay cuantizaciones imatrix o ponderadas disponibles. El numero de descargas (40) y likes (0) indica una adopcion muy baja, por lo que no hay comunidad que haya validado el modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MeliodasPercival_01_Experiment24Shadow-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/MeliodasPercival_01_Experiment24Shadow
- Lista de descargas del cuantizador: https://hf.tst.eu/model#MeliodasPercival_01_Experiment24Shadow-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
