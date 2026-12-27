# mradermacher/Llama-3-Taiwan-70B-Instruct-GGUF

## Resumen

Llama-3-Taiwan-70B-Instruct-GGUF es la version cuantizada en formato GGUF del modelo yentinglin/Llama-3-Taiwan-70B-Instruct, un modelo de lenguaje de 70.553.706.496 parametros basado en la familia Llama 3 y ajustado para chino tradicional de Taiwan (etiqueta `zhtw`) e ingles. Las cuantizaciones las publica mradermacher, un autor conocido por generar y mantener versiones GGUF de modelos open source para su uso con llama.cpp y herramientas derivadas como Ollama.

El modelo original parte de Llama 3 70B y ha sido instruido y adaptado al chino tradicional hablado en Taiwan, un nicho donde la mayoria de modelos open source presentan un sesgo hacia el chino simplificado o el chino tradicional de otros registros. Esta version GGUF hace accesible un modelo de 70B en hardware de consumo o servidores con menos VRAM que la necesaria para los pesos completos en bfloat16 (unos 141 GB), mediante cuantizaciones que van de 26,5 GB en Q2_K a 75,1 GB en Q8_0.

Es relevante para desarrolladores que necesitan un modelo conversacional grande, con buen conocimiento del chino tradicional de Taiwan, que pueda desplegarse en entornos locales o autoalojados con llama.cpp, vLLM o Ollama. El repositorio pesa 481,3 GB porque incluye todas las variantes de cuantizacion, y acumula 354 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3, segun modelo base) |
| Parametros totales | 70.553.706.496 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Chino tradicional de Taiwan (zhtw), chino (zh), ingles (en) |
| Licencia | llama3 |
| Formato de pesos | GGUF (cuantizado a partir de safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF del modelo yentinglin/Llama-3-Taiwan-70B-Instruct, que a su vez deriva de la arquitectura Llama 3 de 70B parametros: un transformer decoder-only denso con atencion por grupos de consultas y las dimensiones tipicas de esta familia. La model card de esta version no detalla la composicion del dataset de entrenamiento, el numero de tokens empleados ni si hubo fases de RLHF, DPO u otra alineacion en el modelo original.

La innovacion tecnica de esta publicacion reside en la cuantizacion: mradermacher genera cuantizaciones estaticas (Q2_K a Q8_0) mediante el pipeline de llama.cpp, con opcion adicional de cuantizaciones ponderadas e imatrix publicadas en un repositorio hermano (Llama-3-Taiwan-70B-Instruct-i1-GGUF). Las cuantizaciones IQ y K-quants permiten reducir el tamano de 141 GB en bfloat16 a 26,5-75,1 GB con distintos compromisos de calidad, segun las recomendaciones del autor (Q4_K_S y Q4_K_M como "fast, recommended"; Q6_K como "very good quality"; Q8_0 como "fast, best quality").

## Capacidades

- Generacion de texto conversacional multi-turno en chino tradicional de Taiwan y en ingles.
- Razonamiento y resolucion de tareas generales de NLP en regimen de instrucciones.
- Comprension y generacion en chino tradicional con registro de Taiwan, diferenciado de otros registros de chino tradicional.
- Capacidad bilingue zh/en, con prediccion y conocimiento del ingles heredada de Llama 3.
- Integracion con llama.cpp, Ollama y otros runtimes que consumen GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en chino tradicional de Taiwan: el modelo puede gestionar conversaciones multi-turno con un tono y registro adecuados al mercado taiwanes, algo que modelos genericos de chino simplificado no consiguen sin retoques.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M (42,6 GB) o Q5_K_M (50,0 GB) puede ejecutarse en estaciones con una o dos GPU de 24-48 GB mediante llama.cpp, evitando el envio de datos a APIs externas.
- Traduccion y localizacion zh-TW a ingles y viceversa: util para localizar productos, documentacion o contenidos al chino tradicional de Taiwan con terminologia acorde al mercado.
- Procesamiento de documentos privados: al poder ejecutarse completamente on-premise, sirve para resumir y analizar documentos internos sin exponer datos a terceros.
- Generacion de contenidos editoriales en chino tradicional de Taiwan: articulos, correos, respuestas de soporte o material de marketing adaptados al registro taiwanes.
- Investigacion sobre modelos multilingues: el modelo permite estudiar el sesgo y la calidad de un Llama 3 ajustado a un registro linguistico especifico frente a versiones generalistas.
- Prototipado con asignacion de memoria variable: el rango de cuantizaciones (de 26,5 GB a 75,1 GB) permite ajustar la huella de memoria al hardware disponible sin cambiar de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K unos 26,5 GB; Q3_K_M unos 34,4 GB; Q4_K_M unos 42,6 GB; Q5_K_M unos 50,0 GB; Q6_K unos 58,0 GB; Q8_0 unos 75,1 GB (mas memoria para el contexto KV cache).
- Modelo base en bfloat16: aproximadamente 141 GB, requiere multiples GPU de alta capacidad.
- GPU recomendadas: para pesos completos, A100 80GB (2x) o H100; para cuantizaciones Q4_K_M, dos RTX 4090 de 24 GB o una A6000 de 48 GB.
- Cabe en GPU de consumo: Q2_K (26,5 GB) y Q3_K_S (31,0 GB) solo o con offloading parcial en tarjetas de 24 GB con RAM del sistema; Q3_K_M en adelante requiere 32 GB o mas de VRAM combinada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio; vLLM y TGI solo con el modelo base en safetensors, no con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/Llama-3-Taiwan-70B-Instruct-GGUF | 70,55 B | No disponible | llama3 | GGUF | Cuantizaciones Q2_K a Q8_0 |
| yentinglin/Llama-3-Taiwan-70B-Instruct | 70,55 B | No disponible | llama3 | safetensors | Modelo base sin cuantizar |
| mradermacher/Llama-3-Taiwan-70B-Instruct-i1-GGUF | 70,55 B | No disponible | llama3 | GGUF (imatrix) | Cuantizaciones ponderadas e imatrix |
| Meta Llama 3 70B Instruct | 70 B | 8.192 tokens (segun documentacion de Llama 3, no confirmado para esta variante) | llama3 | safetensors / GGUF | Modelo original sin ajuste especifico de Taiwan |

## Limitaciones y advertencias

- Es un modelo cuantizado: las versiones Q2_K y Q3 pierden calidad de forma apreciable; el propio autor cataloga Q3_K_M como "lower quality".
- No se dispone de informacion sobre el dataset de entrenamiento ni sobre procesos de alineacion del modelo base, por lo que el riesgo de sesgo y de alucinacion no puede cuantificarse.
- La licencia llama3 impone restricciones de uso comercial y condiciones sobre la atribucion y el nombre del modelo; hay que revisar la licencia del modelo base antes de un despliegue en produccion.
- Los idiomas cubiertos se limitan a chino tradicional de Taiwan y a ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- El repositorio pesa 481,3 GB, por lo que conviene descargar solo la cuantizacion necesaria.
- El modelo es denso de 70B, lo que implica requisitos de memoria altos incluso en cuantizaciones bajas y un coste de latencia superior al de modelos de 7-14 B.
- El contexto maximo no aparece en la ficha; conviene verificar la configuracion de llama.cpp y el contexto efectivo del modelo base antes de confiar en ventanas largas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama-3-Taiwan-70B-Instruct-GGUF
- Modelo base: https://huggingface.co/yentinglin/Llama-3-Taiwan-70B-Instruct
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Llama-3-Taiwan-70B-Instruct-i1-GGUF
- Pagina de descarga del modelo: https://hf.tst.eu/model#Llama-3-Taiwan-70B-Instruct-GGUF
- Guia de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
