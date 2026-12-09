# mradermacher/Monarch-Kunoichi-7B-GGUF

## Resumen

Monarch-Kunoichi-7B-GGUF es la distribucion en formato GGUF del modelo Monarch-Kunoichi-7B, un merge de modelos de 7B de parametros creado por SilverFan mediante mergekit (concretamente lazymergekit) y cuantizado por mradermacher. El modelo combina los pesos de mlabonne/AlphaMonarch-7B y crestf411/daybreak-kunoichi-2dpo-7b, dos modelos afinados para conversacion y roleplay, dando lugar a un modelo orientado a generacion de texto conversacional en ingles.

El repositorio proporciona unicamente pesos cuantizados estaticos en formato GGUF, sin versiones ponderadas ni imatrix disponibles en el momento de la publicacion. Con 7.241.732.096 parametros totales, la arquitectura subyacente es la de un transformer decoder-only denso (no MoE) heredada de la familia de modelos base de 7B sobre la que se construyeron los modelos fusionados.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo conversacional de 7B en hardware de consumo mediante llama.cpp u Ollama, con cuantizaciones que van desde 2,8 GB (Q2_K) hasta 14,6 GB (f16). El modelo esta marcado como "not-for-all-audiences", lo que indica que su contenido puede incluir material para adultos y no es apto para todos los publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (derivado de modelos base de 7B; merge mediante mergekit/lazymergekit) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas; el modelo base original esta en safetensors) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusion (merge) de dos modelos de 7B: mlabonne/AlphaMonarch-7B y crestf411/daybreak-kunoichi-2dpo-7b. La fusion se realizo con mergekit en su variante lazymergekit, una tecnica que combina los pesos de varios modelos afinados sin necesidad de reentrenamiento. La arquitectura resultante es la de un transformer decoder-only denso con aproximadamente 7.240 millones de parametros, heredada de la familia de modelos base de 7B sobre la que se construyeron los modelos originales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el merge (aunque uno de los modelos fuente, daybreak-kunoichi-2dpo-7b, sugiere un afinado con DPO). El repositorio de mradermacher solo contiene las cuantizaciones GGUF estaticas; no se han publicado versiones ponderadas ni imatrix. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en dialogos multi-turno y roleplay.
- Razonamiento conversacional y mantenimiento de contexto en conversaciones extensas.
- Capacidades de roleplay y personificacion, derivadas de los modelos fuente Kunoichi y AlphaMonarch.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Contenido para adultos: el modelo esta marcado como "not-for-all-audiences".

## Casos de uso

- Roleplay y personificacion local: el modelo puede mantener conversaciones de rol multi-turno con una persona, ejecutandose en local con llama.cpp u Ollama gracias a sus cuantizaciones de 4-5 GB, sin depender de servicios en la nube.
- Asistente conversacional personal: para dialogos generales en ingles en entornos de escritorio, con la cuantizacion Q4_K_M (4,5 GB) que cabe en GPUs de consumo y ofrece un buen equilibrio calidad/velocidad.
- Generacion creativa de ficcion: redaccion de relatos y dialogos narrativos, aprovechando el afinado de los modelos fuente para escritura creativa y conversacional.
- Prototipado de chatbots: integracion en pipelines de desarrollo mediante llama.cpp para probar flujos conversacionales antes de pasar a modelos mayores.
- Experimentacion con merges: util como referencia para estudiar el comportamiento de fusiones de modelos de 7B y comparar cuantizaciones (Q2_K frente a Q8_0) en tareas conversacionales.
- Despliegue en hardware limitado: la cuantizacion Q2_K (2,8 GB) permite ejecutar el modelo en equipos con poca VRAM o incluso en CPU, para pruebas rapidas de generacion de texto.
- Investigacion sobre seguridad y contenido: al estar marcado como not-for-all-audiences, sirve para estudiar el comportamiento de modelos conversacionales sin filtros en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~2,8 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100/H100 no son necesarias para un modelo de 7B.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 6-8 GB de VRAM puede ejecutar cuantizaciones Q4-Q5; las cuantizaciones Q2-Q3 caben en GPUs de 4 GB o incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no son la via natural para GGUF, aunque existen soportes parciales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Monarch-Kunoichi-7B-GGUF | 7,24B | no disponible | GGUF | no disponible | Merge conversacional/roleplay, solo ingles, not-for-all-audiences |
| mlabonne/AlphaMonarch-7B | ~7B | no disponible | safetensors | no disponible | Modelo fuente del merge |
| crestf411/daybreak-kunoichi-2dpo-7b | ~7B | no disponible | safetensors | no disponible | Modelo fuente del merge, afinado con DPO |
| SilverFan/Monarch-Kunoichi-7B | 7,24B | no disponible | safetensors | no disponible | Modelo original sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un merge de modelos conversacionales, puede heredar sesgos de sus fuentes.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 7B; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: solo soporta ingles segun la model card; la longitud de contexto no esta documentada.
- Restricciones de licencia: la licencia no esta disponible, lo que impide confirmar si se permite uso comercial. Verificar antes de cualquier despliegue en produccion.
- Contenido para adultos: el modelo esta marcado como "not-for-all-audiences"; puede generar contenido inapropiado y no es apto para todos los publicos.
- Solo cuantizaciones estaticas: no hay versiones ponderadas ni imatrix, lo que puede reducir la calidad frente a cuantizaciones imatrix en tamanos equivalentes.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Monarch-Kunoichi-7B-GGUF
- Modelo base original: https://huggingface.co/SilverFan/Monarch-Kunoichi-7B
- Modelo fuente del merge: https://huggingface.co/mlabonne/AlphaMonarch-7B
- Modelo fuente del merge: https://huggingface.co/crestf411/daybreak-kunoichi-2dpo-7b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Monarch-Kunoichi-7B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
