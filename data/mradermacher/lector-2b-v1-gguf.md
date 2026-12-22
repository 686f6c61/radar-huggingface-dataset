# mradermacher/lector-2b-v1-GGUF

## Resumen

Lector 2B v1 es un modelo vision-language de pequeno tamano (1.881.825.088 parametros) especializado en OCR y transcripcion diplomatica de documentos historicos en latin. Desarrollado por julioalonzom, el modelo original se distribuye bajo licencia Apache 2.0 y esta disenado para leer y transcribir textos manuscritos o impresos antiguos, una tarea que los modelos OCR genericos suelen resolver mal por la presencia de abreviaturas, ligaduras y tipografias historicas.

La ficha corresponde a la version cuantizada en GGUF publicada por mradermacher, que ofrece el modelo en una amplia gama de cuantizaciones (desde Q2_K de 1,1 GB hasta f16 de 3,9 GB, ademas de los ficheros mmproj para el componente multimodal). Esta pensada para ejecucion local en hardware modesto, incluyendo GPUs de consumo, lo que la hace accesible para proyectos de digitalizacion de archivos y humanidades digitales.

Su relevancia actual radica en la combinacion de un modelo multimodal pequeno con una especializacion muy concreta (documentos historicos en latin) y una licencia permisiva, que facilita su integracion en pipelines de digitalizacion y transcripcion sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language (transformers); arquitectura interna no disponible |
| Parametros totales | 1.881.825.088 (aprox. 1,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (mas mmproj Q8_0 y f16) |
| Idiomas soportados | latin (la) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (original en transformers/safetensors) |

## Arquitectura y entrenamiento

El modelo es un vision-language de tipo transformer con capacidad de procesar imagenes y generar texto, orientado a OCR y transcripcion diplomatica. Los metadatos del Hub indican 1.881.825.088 parametros en los pesos completos y el modelo base es `julioalonzom/lector-2b-v1`. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, aunque se referencia el dataset `julioalonzom/lector-bench` como dataset asociado, presumiblemente utilizado para evaluacion o entrenamiento.

No se dispone de informacion sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La version publicada por mradermacher es una cuantizacion estatica del modelo original mediante conversion a GGUF, con cuantizaciones de tipo K-quant e IQ-quant; no se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicacion.

## Capacidades

- OCR y transcripcion de documentos historicos, con enfasis en transcripcion diplomatica (respeto de grafias originales, abreviaturas y ligaduras).
- Procesamiento de imagenes de documentos (vision-language) para extraer texto.
- Generacion de texto en latin.
- Conversacional (tag `conversational` en los metadatos del Hub).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matematicas o codigo.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo puede transcribir paginas manuscritas o impresas en latin, respetando las convenciones diplomaticas, lo que reduce el trabajo manual en proyectos de humanidades digitales.
- Creacion de corpus de texto para investigacion linguistica: transcripcion masiva de documentos para alimentar bases de datos de latin medieval o moderno temprano.
- Integracion en pipelines de OCR locales: al estar en GGUF, puede ejecutarse con llama.cpp u Ollama en estaciones de trabajo sin conexion, lo que es util en archivos con restricciones de confidencialidad.
- Revision asistida de transcripciones: combinado con un modelo de lenguaje mayor, puede generar una primera transcripcion que luego se valida manualmente.
- Catalogacion de fondos documentales: extraccion automatica de texto para generar metadatos y indices de busqueda en repositorios.
- Docencia e investigacion: ejecucion en GPU de consumo para experimentos de transcripcion en entornos academicos con presupuesto limitado.
- Procesamiento por lotes en servidores modestos: las cuantizaciones Q4_K_S (1,3 GB) permiten ejecutar el modelo en paralelo en varias instancias sobre una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,1 GB (Q2_K) y 3,9 GB (f16) para los pesos, mas el fichero mmproj (0,5 GB en Q8_0 o 0,8 GB en f16) y el overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes. En entornos de servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 6 GB o mas; las cuantizaciones Q2_K/Q3_K pueden caber incluso en 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo original en transformers puede servirse con vLLM o TGI si se dispone del formato safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lector 2B v1 (GGUF) | 1,9 B | no disponible | OCR / transcripcion diplomatica en latin | Apache 2.0 | Hugging Face (GGUF) |
| Modelos OCR genericos (p. ej. TrOCR) | no disponible | no disponible | OCR general | variable | Hugging Face |
| Modelos vision-language pequenos (p. ej. Qwen2-VL 2B) | ~2 B | no disponible | vision-language general | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al estar entrenado sobre documentos historicos en latin puede presentar sesgos hacia ese dominio y rendir peor en otros idiomas o tipos de documento.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar texto en zonas ilegibles o danadas; se recomienda validacion humana en transcripciones criticas.
- Limitaciones de contexto o idioma: solo se declara soporte de latin; no hay informacion sobre la longitud de contexto maxima.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y del dataset asociado.
- Caveats para produccion: las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; para transcripcion precisa se recomienda Q4_K_M o superior. No hay cuantizaciones ponderadas/imatrix disponibles, lo que puede afectar la calidad en comparacion con otras alternativas.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/lector-2b-v1-GGUF
- Modelo base: https://huggingface.co/julioalonzom/lector-2b-v1
- Dataset asociado: https://huggingface.co/datasets/julioalonzom/lector-bench
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#lector-2b-v1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
