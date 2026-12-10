# mradermacher/PrismSQL-27B-v2-GGUF

## Resumen

PrismSQL-27B-v2-GGUF es la distribucion en formato GGUF del modelo PrismSQL-27B-v2, un modelo especializado en text-to-SQL desarrollado por flintglass y cuantizado por mradermacher. El modelo base parte de la familia Qwen3 y cuenta con 27.320.697.856 parametros (aproximadamente 27,3 mil millones), orientado especificamente a la traduccion de lenguaje natural a consultas SQL, con soporte declarado para SQLite y entrenamiento mediante tecnicas de RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de 27B especializado en generacion de SQL en hardware de consumo, gracias a la disponibilidad de cuantizaciones desde Q2_K (11,4 GB) hasta Q8_0 (29,2 GB). El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta etiquetado como compatible con endpoints conversacionales.

Esta version GGUF es una cuantizacion estatica del modelo original flintglass/PrismSQL-27B-v2, publicada por mradermacher, un conocido cuantizador de la comunidad. Incluye ademas archivos mmproj (multi-modal supplement) en Q8_0 y f16, lo que sugiere capacidades multimodales en el modelo base, aunque la model card no detalla su funcionamiento. El repositorio ocupa 192,6 GB en total y acumula 900 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3 (transformer denso, segun tags del modelo base) |
| Parametros totales | 27.320.697.856 (aproximadamente 27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles, segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base PrismSQL-27B-v2 se construye sobre la familia Qwen3, segun los tags declarados, lo que implica una arquitectura transformer densa con 27,3 mil millones de parametros. La especializacion en text-to-SQL se ha realizado mediante entrenamiento con RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization), tecnicas de aprendizaje por refuerzo que permiten optimizar el modelo frente a recompensas verificables, en este caso presumiblemente la correctitud de las consultas SQL generadas. El dataset de entrenamiento declarado es flintglass/PrismSQL-Hard-Corpus.

La model card del repositorio GGUF no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o attention linear. La presencia de archivos mmproj sugiere que el modelo base incorpora algun componente multimodal, pero no se especifica su naturaleza ni su utilidad para la tarea text-to-SQL.

## Capacidades

- Generacion de consultas SQL a partir de descripciones en lenguaje natural (text-to-SQL), con soporte declarado para SQLite.
- Razonamiento especializado en estructura de bases de datos y traduccion de intenciones a consultas.
- Entrenamiento mediante RLVR y GRPO, orientado a mejorar la correctitud verificable de las consultas generadas.
- Soporte conversacional (tag conversational y endpoints_compatible).
- Posible capacidad multimodal por la presencia de archivos mmproj, aunque no documentada en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles (en).
- Capacidades especiales (thinking mode, vision, audio): no disponible, salvo la mencion generica a componentes multimodales via mmproj.

## Casos de uso

- Generacion de consultas SQL en asistentes de analitica: el modelo traduce preguntas en lenguaje natural a SQL sobre esquemas SQLite, adecuado para integrarse en herramientas de BI donde el usuario final no domina SQL.
- Automatizacion de pipelines de datos: puede generar consultas para procesos ETL o validaciones, reduciendo la intervencion manual en la construccion de queries repetitivas.
- Educacion y formacion en SQL: util para explicar o proponer consultas a partir de enunciados, sirviendo como apoyo en plataformas de aprendizaje.
- Prototipado rapido de APIs de consulta: al ser compatible con endpoints conversacionales, puede desplegarse como servicio interno que reciba preguntas y devuelva SQL ejecutable.
- Integracion en herramientas de desarrollo: mediante llama.cpp u Ollama, puede incorporarse a editores o plugins que asistan en la escritura de consultas.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (17,1 GB) o Q5_K_M (19,8 GB) permiten ejecutar el modelo en GPUs de consumo con suficiente VRAM, facilitando pruebas locales de text-to-SQL sin infraestructura cloud.
- Generacion de consultas en entornos con requisitos de privacidad: al poder ejecutarse localmente, es apto para escenarios donde los esquemas de base de datos no deben salir de la infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 11,4 GB; Q3_K_S 12,4 GB; Q3_K_M 13,8 GB; Q3_K_L 15,1 GB; IQ4_XS 15,8 GB; Q4_K_S 16,0 GB; Q4_K_M 17,1 GB; Q5_K_S 19,1 GB; Q5_K_M 19,8 GB; Q6_K 22,6 GB; Q8_0 29,2 GB. A estas cifras hay que anadir el overhead de contexto y el posible uso de mmproj (0,7-1,0 GB adicionales).
- GPU recomendadas: para Q8_0 se recomienda una A100 40GB o H100; para Q4_K_M y Q5_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) resulta suficiente.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas de VRAM para cuantizaciones Q4 o inferiores; las cuantizaciones Q6_K y Q8_0 requieren 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y presumiblemente con vLLM y TGI en formato safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PrismSQL-27B-v2-GGUF | 27,3B | no disponible | Apache 2.0 | GGUF | Especializado en text-to-SQL, entrenado con RLVR/GRPO |
| Qwen3-32B (referencia de familia) | 32B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista base de la familia; no especializado en SQL |
| Modelos text-to-SQL genericos de 7B-13B | 7B-13B | no disponible | variable | GGUF, safetensors | Menor tamano, menor capacidad de razonamiento en esquemas complejos |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas. La comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La model card no especifica la longitud de contexto, lo que dificulta planificar su uso con esquemas de base de datos extensos.
- Riesgo de alucinacion en la generacion de SQL: puede producir consultas sintacticamente validas pero semanticamente incorrectas, por lo que se recomienda validacion y ejecucion controlada.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado principalmente en ingles y orientado a SQL, puede presentar sesgos derivados de los datos de entrenamiento no publicados.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento antes de un uso comercial critico.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar la precision en la generacion de SQL; se recomienda Q4_K_M o superior para produccion.
- Los archivos mmproj sugieren capacidades multimodales no documentadas; no se debe asumir su funcionamiento sin pruebas.
- El repositorio tiene muy pocas descargas (900) y ningun like, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PrismSQL-27B-v2-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismSQL-27B-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#PrismSQL-27B-v2-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
