# mradermacher/Behemoth-v1.1-Magnum-v4-123B-GGUF

## Resumen

Behemoth-v1.1-Magnum-v4-123B-GGUF es la distribucion en formato GGUF del modelo knifeayumu/Behemoth-v1.1-Magnum-v4-123B, un modelo de lenguaje conversacional de 122.610.069.504 parametros (~122,6 mil millones) generado mediante mergekit, es decir, fusionando checkpoints existentes. La cuantizacion en GGUF corre a cargo de mradermacher, un perfil conocido en Hugging Face por producir conversiones cuantizadas de modelos abiertos para ejecucion local con llama.cpp.

El modelo esta orientado a generacion de texto conversacional en ingles y no aparece acompanado de informacion sobre arquitectura concreta (transformer o MoE), longitud de contexto ni proceso de entrenamiento. La publicacion en GGUF resuelve el problema practico de desplegar un modelo de este tamano en infraestructura propia, ofreciendo desde variantes Q2_K de 45,3 GB hasta Q8_0 de 130,4 GB, con reparto en varios ficheros para cuantizaciones de mas de 50 GB.

Su relevancia actual radica en que permite ejecutar localmente un modelo de escala 123B sin depender de APIs propietarias, siempre que se disponga de hardware con suficiente memoria. La licencia es MRL (Mistral Research License 0.1), heredada del modelo base, lo que restringe el uso comercial. En el momento de redactar esta ficha el repositorio acumula 217 descargas y 2 likes, con un tamano total de 832,2 GB (incluyendo todas las variantes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se especifica en la informacion proporcionada; el modelo base se genero con mergekit) |
| Parametros totales | 122.610.069.504 (~122,6B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones ponderadas/imatrix disponibles en repositorio hermano i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | mrl (Mistral Research License 0.1) |
| Formato de pesos | GGUF (multi-parte a partir de Q3_K_S; repositorio base en formato Hugging Face) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en los metadatos ni en la model card. Los tags indican que el modelo se obtuvo mediante mergekit (tags "mergekit" y "merge"), por lo que se trata de una fusion de checkpoints y no de un entrenamiento desde cero. Se desconoce si la arquitectura subyacente es un transformer denso, un MoE o una variante hibrida, asi como el numero de capas, dimensiones ocultas o mecanismos de atencion empleados.

Tampoco se detalla el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron fases de RLHF, DPO o ajuste instructivo. La model card se limita a describir la cuantizacion a GGUF realizada por mradermacher (con metadatos de version de cuantizacion 2 y conversiones tipo hf) y a enumerar las variantes disponibles, sin informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o tecnicas de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ingles, segun el tag "conversational".
- Razonamiento general y continuacion de secuencias de texto.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun los metadatos.
- No se dispone de informacion sobre modo "pensamiento", vision, audio, codigo o matematicas como capacidades verificadas.

## Casos de uso

- Ejecucion local de un modelo de 123B en infraestructura propia: gracias a las variantes Q2_K (45,3 GB) a Q8_0 (130,4 GB), el modelo puede servirse con llama.cpp en un servidor con suficiente VRAM o memoria unificada, sin dependencia de APIs externas.
- Prototipado y investigacion en entornos con restricciones de confidencialidad: al ser desplegable on-premise, encaja en escenarios donde los datos no pueden salir de la organizacion, siempre que el uso encaje en la licencia MRL.
- Escritura y reescritura de contenido conversacional en ingles: el tag "conversational" sugiere su uso en tareas de redaccion asistida y generacion de dialogos en ingles.
- Evaluacion comparativa de merges: sirve para estudiar el comportamiento de modelos fusionados con mergekit frente a los checkpoints originales, en el marco de investigacion sobre merge de pesos.
- Generacion de respuestas en pipelines de alta latencia tolerada: su tamano desaconseja aplicaciones interactivas de baja latencia, pero puede encajar en procesos por lotes donde la calidad de generacion prima sobre el tiempo de respuesta.
- Aprendizaje y experimentacion con cuantizacion: la disponibilidad de once variantes de cuantizacion permite estudiar el impacto de Q2_K frente a Q8_0 en la calidad perceptiva de las respuestas, con el grafico de perplejidad citado en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el espacio para contexto y overhead. Orientativamente, Q2_K requiere al menos ~46 GB, Q4_K_M ~74 GB, Q8_0 ~131 GB.
- GPU recomendadas: no se ofrecen recomendaciones oficiales. Por tamano, configuraciones multi-GPU tipo A100 80 GB o H100 80 GB (dos o mas unidades para Q4_K_M en adelante) son necesarias para ejecucion completamente en VRAM.
- Cabe en consumer GPU: no de forma individual en tarjetas de 24 GB. Requiere configuraciones multi-GPU o ejecucion en CPU con memoria RAM del orden de 46 GB (Q2_K) hasta 131 GB (Q8_0), o en sistemas con memoria unificada.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints gestionados tipo TGI. No hay informacion sobre soporte especifico de vLLM, Ollama o TGI en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al tratarse de un modelo denso de 123B, se espera velocidad de generacion baja en configuraciones solo CPU.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en los datos proporcionados; no se ofrecen cifras de parametros, contexto, rendimiento ni licencia de alternativas. Para la comparacion deberian consultarse los repositorios relacionados de mergekit y el modelo base knifeayumu/Behemoth-v1.1-Magnum-v4-123B.

| Modelo | Parametros | Contexto | Licencia | Formato | Disposicion |
|---|---|---|---|---|---|
| Behemoth-v1.1-Magnum-v4-123B-GGUF (ideal) | 122,6B | no disponible | MRL | GGUF | Disponible, cuantizado por mradermacher |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; el modelo deriva de checkpoints fusionados cuya procedencia detallada apenas se describe.
- Riesgo de alucinacion: no evaluado; al ser un merge sin benchmarks publicados, no hay evidencia de fiabilidad en tareas factuales.
- Limitaciones de idioma: solo ingles segun los metadatos (en); no se garantiza el funcionamiento en castellano u otros idiomas.
- Restricciones de licencia: MRL (Mistral Research License 0.1) restringe el uso comercial; cualquier despliegue en produccion requiere revisar los terminos en https://mistral.ai/licenses/MRL-0.1.md.
- Contexto: la longitud de contexto no esta disponible, por lo que no debe asumirse una ventana amplia en aplicaciones de dialogo multi-turno.
- Sin garantias de calidad especificas: las cuantizaciones de menor bit-depth (Q2_K, Q3_K_S/M) degradan la calidad, y la propia model card recomienda Q4_K_S/Q4_K_M como equilibradas y Q8_0 como mejor calidad.
- Tamano elevado y reparto en multiples ficheros: las variantes desde Q3_K_S se reparten en 2 o 3 partes que deben concatenarse; la cuantizacion Q8_0 ocupa 130,4 GB solo, dentro de un repositorio de 832,2 GB.
- No se han publicado datos de entrenamiento ni fases de alineacion (RLHF/DPO) para el modelo original.

## Enlaces

- Hugging Face del repositorio cuantizado: https://huggingface.co/mradermacher/Behemoth-v1.1-Magnum-v4-123B-GGUF
- Repositorio con cuantizaciones ponderadas/imatrix (i1-GGUF): https://huggingface.co/mradermacher/Behemoth-v1.1-Magnum-v4-123B-i1-GGUF
- Modelo base: https://huggingface.co/knifeayumu/Behemoth-v1.1-Magnum-v4-123B
- Pagina de vision general y descargas de mradermacher: https://hf.tst.eu/model#Behemoth-v1.1-Magnum-v4-123B-GGUF
- Licencia MRL 0.1: https://mistral.ai/licenses/MRL-0.1.md
- Guia sobre uso de ficheros GGUF (README de TheBloke, referencia citada): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes y FAQ de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre calidades de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gracias y contexto de infraestructura (nethype GmbH): https://www.nethype.de/
- Perfil de nicoboss, mencionado en agradecimientos: https://huggingface.co/nicoboss
