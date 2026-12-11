# mradermacher/defector-qwen3-4b-GGUF

## Resumen

Defector-qwen3-4b es un ajuste fino (fine-tune) del modelo Qwen3 de 4.000 millones de parametros, desarrollado por ashish-soni08 y orientado especificamente a tareas de seguridad en IA, deteccion de colusion y analisis de comportamiento en sistemas multiagente. La version aqui descrita es la cuantizacion estatica en formato GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo hereda la arquitectura transformer densa de la familia Qwen3, con 4.022.468.096 parametros totales, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de investigacion.

El interes de este modelo radica en su especializacion: no es un modelo generalista, sino una herramienta afinada sobre los datasets `defector-sft` y `defector-eval` para detectar patrones de colusion entre agentes LLM, un problema creciente en entornos donde multiples modelos interactuan (subastas, negociaciones, mercados simulados o sistemas de agentes autonomos). La cuantizacion de mradermacher cubre desde Q2_K (1,8 GB) hasta f16 (8,2 GB), lo que permite desplegarlo desde portatiles modestos hasta estaciones de trabajo con GPU consumer.

La relevancia actual del modelo esta ligada al auge de los sistemas multiagente y a la necesidad de auditar si los modelos cooperan de forma espuria cuando se les deja interactuar libremente. Al estar basado en Qwen3-4B, conserva las capacidades linguisticas y de razonamiento del modelo original, pero las redirige hacia una tarea de clasificacion y analisis muy concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint `ashish-soni08/defector-qwen3-4b`, que a su vez parte de la familia Qwen3 de Alibaba en su variante de 4.000 millones de parametros. Se trata de un transformer denso con atencion estandar (no se documenta atencion lineal ni arquitecturas hibridas en la informacion disponible). El ajuste se realizo sobre los datasets `ashish-soni08/defector-sft` (supervised fine-tuning) y se evalua con `ashish-soni08/defector-eval`, ambos centrados en la deteccion de colusion y el comportamiento de agentes. No se especifica en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las cuantizaciones GGUF han sido generadas por mradermacher mediante conversion desde pesos Hugging Face (convert_type: hf) con quantize_version 2 y output_tensor_quantised 1; no hay imatrix ni quants ponderados disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados de Qwen3-4B.
- Deteccion y analisis de colusion entre agentes LLM (tarea principal del fine-tune).
- Analisis de comportamiento en entornos multiagente (interacciones, patrones de cooperacion espuria).
- Clasificacion y evaluacion de seguridad en IA (ai-safety).
- Soporte de conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de tool calling, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Auditoria de sistemas multiagente: el modelo puede analizar transcripciones de interacciones entre agentes para identificar patrones de colusion, fijacion de precios o coordinacion no deseada, aprovechando su entrenamiento especifico sobre el dataset `defector-eval`.
- Investigacion en seguridad de IA: sirve como clasificador de referencia para estudiar si dos o mas LLM cooperan de forma espuria en entornos controlados (subastas simuladas, mercados, negociaciones).
- Monitorizacion de plataformas de agentes: integrado como componente de un pipeline de observabilidad, puede etiquetar conversaciones sospechosas entre agentes desplegados en produccion.
- Evaluacion de modelos rivales: util para comparar el comportamiento de distintos LLM cuando se les expone a escenarios de teoria de juegos o dilemas del prisionero iterados.
- Despliegue en hardware de consumo: gracias a las cuantizaciones Q4_K_S y Q4_K_M (2,5-2,6 GB), puede ejecutarse en portatiles con 8 GB de RAM mediante llama.cpp u Ollama para pruebas rapidas de investigacion.
- Prototipado de filtros de seguridad: como modelo pequeno y Apache 2.0, es adecuado para iterar rapidamente sobre heuristicas de deteccion antes de escalar a modelos mayores.
- Educacion y divulgacion: permite demostrar en talleres como se detecta la colusion entre agentes sin requerir infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q2_K ~1,8 GB; Q3_K_S ~2,0 GB; Q4_K_S ~2,5 GB; Q4_K_M ~2,6 GB; Q5_K_M ~3,0 GB; Q6_K ~3,4 GB; Q8_0 ~4,4 GB; f16 ~8,2 GB.
- GPU recomendadas: para cuantizaciones Q4-Q5 basta una GTX 1660 (6 GB) o RTX 3060 (12 GB); para Q8_0 o f16 se recomienda RTX 4070/4080/4090 (12-24 GB) o A100/H100 si se busca throughput alto.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 6 GB o mas usando Q4_K_M; en CPU con 8 GB de RAM para Q4_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; tambien vLLM o TGI si se convierte a safetensors (formato original del modelo base).
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo de 4B en Q4_K_M, se espera un rendimiento interactivo en GPU consumer, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| defector-qwen3-4b (este) | 4,02 B | no disponible | Apache 2.0 | Deteccion de colusion / seguridad multiagente |
| Qwen3-4B (base) | ~4 B | no disponible | Apache 2.0 | Proposito general |
| Llama 3.2 3B | ~3,2 B | 128k | Llama 3.2 Community | Proposito general |
| Phi-3.5-mini | ~3,8 B | 128k | MIT | Proposito general |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a tamano, licencia y orientacion.

## Limitaciones y advertencias

- El modelo esta afinado para una tarea muy concreta (deteccion de colusion y seguridad multiagente); su rendimiento en tareas generales puede degradarse respecto a Qwen3-4B original.
- Idioma limitado al ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de 4B, especialmente en tareas de clasificacion con contextos ambiguos.
- No se documentan sesgos especificos, pero al derivar de Qwen3-4B hereda los sesgos del modelo base y de los datos de ajuste.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la precision en la tarea de deteccion; se recomienda Q4_K_M o superior para uso serio.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3-4B y de los datasets de entrenamiento antes de un uso comercial.
- No hay informacion sobre la longitud de contexto soportada, lo que impide planificar su uso en conversaciones o transcripciones largas sin pruebas previas.
- El repo tiene 36,4 GB y 754 descargas, con 0 likes; es un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mradermacher/defector-qwen3-4b-GGUF
- Modelo base en Hugging Face: https://huggingface.co/ashish-soni08/defector-qwen3-4b
- Pagina de overview de quants de mradermacher: https://hf.tst.eu/model#defector-qwen3-4b-GGUF
- Dataset SFT: https://huggingface.co/datasets/ashish-soni08/defector-sft
- Dataset de evaluacion: https://huggingface.co/datasets/ashish-soni08/defector-eval
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de comparacion de quants de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
