# mradermacher/Cerebral-Lemonade-9B-GGUF

## Resumen

Cerebral-Lemonade-9B-GGUF es la distribucion en formato GGUF del modelo Cerebral-Lemonade-9B, un modelo de lenguaje de aproximadamente 9.000 millones de parametros creado mediante tecnicas de fusion (merge) de modelos con mergekit. El modelo original lo desarrolla ABX-AI, mientras que esta version cuantizada la publica mradermacher, un conocido autor de cuantizaciones GGUF para la comunidad. Esta pensado para ejecucion local en hardware de consumo mediante llama.cpp y derivados.

El modelo parte de una arquitectura de tipo transformer con herencia de la familia Mistral, segun las etiquetas de la model card, y esta orientado a generacion de texto en ingles. Su relevancia practica radica en que ofrece una version ejecutable en CPU y GPU de consumo con multiples niveles de cuantizacion (desde Q2_K de 3,5 GB hasta f16 de 18,1 GB), lo que permite desplegarlo en equipos modestos sin necesidad de infraestructura de servidor.

Se trata de un modelo de tipo comunitario, sin benchmarks publicados en la informacion disponible, con licencia "other" y marcado como no apto para todas las audiencias (not-for-all-audiences). No dispone de pipeline declarado ni de datos de contexto o entrenamiento documentados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (herencia Mistral, segun tags de la model card) |
| Parametros totales | 8.986.628.096 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna mas alla de las etiquetas que indican herencia Mistral y el uso de mergekit para la fusion. El modelo base ABX-AI/Cerebral-Lemonade-9B se genero combinando otros modelos mediante mergekit, una herramienta de fusion de pesos que permite crear modelos nuevos sin reentrenamiento. No se especifican los modelos donantes, la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO.

Esta version GGUF es una conversion y cuantizacion del modelo base realizada por mradermacher, con cuantizaciones estaticas (no imatrix en este repositorio; las versiones ponderadas/imatrix estan en un repositorio separado). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento general y conversacion multi-turno (capacidad esperada por su naturaleza de modelo de lenguaje, no verificada con benchmarks).
- Posible herencia de capacidades de codigo y matematicas de los modelos donantes, no confirmada en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion.
- Marcado como not-for-all-audiences, lo que sugiere contenido potencialmente sensible sin filtros estrictos.

## Casos de uso

- Prototipado local de asistentes conversacionales: gracias a sus cuantizaciones de 4-6 GB, se puede ejecutar en un portatil con GPU de consumo para probar flujos de chat sin coste de API.
- Experimentacion con modelos fusionados: util para investigadores que quieran estudiar el comportamiento de merges de la familia Mistral y comparar con los modelos donantes.
- Generacion de texto creativo en ingles: el modelo, al ser un merge sin filtros estrictos, puede emplearse para escritura creativa y lluvia de ideas en entornos controlados.
- Educacion y demostraciones: permite ilustrar en talleres como funciona la cuantizacion GGUF y el despliegue con llama.cpp u Ollama en hardware modesto.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce niveles de cuantizacion, lo que facilita estudios de degradacion de calidad frente a tamano (Q2_K vs Q8_0).
- Procesamiento por lotes offline: al poder ejecutarse en CPU con llama.cpp, sirve para tareas de generacion de texto no sensibles al tiempo en servidores sin GPU.
- Base para fine-tuning ligero: al estar disponible en safetensors el modelo base, se puede adaptar con LoRA para dominios especificos antes de cuantizar de nuevo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,5 GB; Q3_K_S ~4,0 GB; IQ4_XS ~5,0 GB; Q4_K_M ~5,5 GB; Q5_K_M ~6,5 GB; Q6_K ~7,5 GB; Q8_0 ~9,7 GB; f16 ~18,1 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones altas; A100/H100 solo si se busca throughput elevado o f16.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones Q3/Q4; en 12-16 GB con Q6/Q8.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Tambien es posible usar transformers con el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cerebral-Lemonade-9B-GGUF | ~9B | no disponible | other | GGUF | Merge comunitario, solo ingles |
| Mistral 7B Instruct (TheBloke GGUF) | 7B | 8K (tipico) | Apache 2.0 | GGUF | Referencia de la familia, benchmarks publicados |
| Llama 3.1 8B Instruct GGUF | 8B | 128K | Llama 3.1 Community | GGUF | Ampliamente soportado, multilingue |
| Gemma 2 9B IT GGUF | 9B | 8K | Gemma Terms | GGUF | Buen rendimiento en razonamiento |

La comparativa se ofrece como referencia de categoria; no se dispone de datos de rendimiento del modelo evaluado para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No hay benchmarks publicados, por lo que el rendimiento real es desconocido y no se puede garantizar su calidad frente a modelos establecidos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; sin datos de evaluacion que lo cuantifiquen.
- Solo soporta ingles segun la model card; no se debe asumir calidad en castellano u otros idiomas.
- Licencia "other": es imprescindible revisar los terminos exactos antes de cualquier uso comercial, ya que puede heredar restricciones de los modelos donantes del merge.
- Marcado como not-for-all-audiences: puede generar contenido sensible; requiere moderacion en produccion.
- Longitud de contexto no documentada; no se recomienda para tareas que dependan de ventanas largas sin verificacion previa.
- Al ser un merge comunitario sin documentacion de entrenamiento, la trazabilidad de sesgos y datos es limitada.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso practico.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cerebral-Lemonade-9B-GGUF
- Modelo base: https://huggingface.co/ABX-AI/Cerebral-Lemonade-9B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Cerebral-Lemonade-9B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Cerebral-Lemonade-9B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
