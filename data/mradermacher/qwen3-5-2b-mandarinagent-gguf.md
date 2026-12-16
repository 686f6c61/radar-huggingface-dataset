# mradermacher/Qwen3.5-2B-MandarinAgent-GGUF

## Resumen

Qwen3.5-2B-MandarinAgent-GGUF es la version cuantizada en formato GGUF del modelo TheSlavvv/Qwen3.5-2B-MandarinAgent, un modelo de lenguaje de 1.881.825.088 parametros (aproximadamente 1,88 mil millones) derivado de la familia Qwen3.5-2B. La cuantizacion la realiza mradermacher, un autor conocido en el ecosistema Hugging Face por publicar versiones GGUF de modelos populares para su uso en llama.cpp y herramientas compatibles.

El modelo base esta etiquetado como "abliterated", "coding", "agentic" y "windows", lo que sugiere que ha sido modificado para eliminar mecanismos de rechazo (abliteration) y orientado a tareas de programacion y uso agente. Se distribuye bajo licencia Apache 2.0 y cuenta con 761 descargas en el momento de la consulta.

Su relevancia radica en que ofrece una version ejecutable localmente en hardware de consumo gracias a las cuantizaciones de 1,1 GB a 3,9 GB, con soporte multimodal (archivos mmproj) y compatibilidad con endpoints estandar. No obstante, la informacion publicada sobre el modelo base es muy limitada: no se detallan datos de entrenamiento, contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante; derivado de Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj-Q8_0 y mmproj-f16 (multimodal) |
| Idiomas soportados | en (segun la model card); no se detallan otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La model card no proporciona informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Se sabe que el modelo deriva de Qwen3.5-2B y que ha sido etiquetado como "abliterated", lo que implica una modificacion post-entrenamiento para reducir los rechazos del modelo, y como "agentic" y "coding", lo que indica un ajuste orientado a tareas de programacion y uso como agente.

La cuantizacion GGUF realizada por mradermacher utiliza el formato estandar de llama.cpp, con cuantizaciones estaticas (no se han publicado versiones weighted/imatrix en el momento de la consulta). Se incluyen archivos mmproj para soporte multimodal, lo que sugiere que el modelo base tiene capacidad de vision, aunque no se detalla su naturaleza.

## Capacidades

- Generacion de texto conversacional (pipeline: conversational).
- Programacion y generacion de codigo (etiqueta "coding").
- Uso agente y razonamiento multi-paso (etiqueta "agentic").
- Capacidad multimodal inferida por la presencia de archivos mmproj (vision), aunque no se detalla.
- Comportamiento "abliterated": menor tendencia a rechazar peticiones.
- Orientado a entornos Windows (etiqueta "windows").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles ("en").

## Casos de uso

- Asistente de programacion local: el modelo puede integrarse en editores o IDEs mediante llama.cpp u Ollama para autocompletado y generacion de codigo, aprovechando su etiqueta "coding" y su tamano reducido (1,4 GB en Q4_K_M) que permite ejecucion en GPU de consumo.
- Agente autonomo en escritorio Windows: su etiqueta "agentic" y "windows" lo hace adecuado para tareas de automatizacion local, como ejecucion de comandos o gestion de archivos, con un modelo que cabe en VRAM de 4-8 GB.
- Prototipado rapido de aplicaciones conversacionales: al ser un modelo de ~1,88 B con cuantizacion Q4_K_M de 1,4 GB, permite iterar rapidamente en entornos de desarrollo sin necesidad de infraestructura en la nube.
- Procesamiento multimodal ligero: los archivos mmproj permiten incorporar imagenes en el pipeline, util para tareas de descripcion de imagenes o extraccion de informacion visual en entornos con recursos limitados.
- Evaluacion de modelos abliterated: investigadores interesados en estudiar el efecto de la abliteration sobre el comportamiento del modelo pueden usar esta version cuantizada para pruebas comparativas.
- Despliegue en dispositivos edge: con cuantizaciones Q2_K o Q3_K_S de ~1,1 GB, el modelo puede ejecutarse en dispositivos con poca memoria, como Raspberry Pi o mini-PCs, para tareas de generacion de texto basica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,5 GB (Q2_K) y 4,5 GB (f16), incluyendo overhead de contexto. Para Q4_K_M, aproximadamente 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores son adecuadas. En GPUs de datacenter (A100, H100) el modelo es sobredimensionado para su tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. El modelo base (no cuantizado) puede desplegarse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-MandarinAgent-GGUF | ~1,88 B | no disponible | Apache 2.0 | GGUF | Abliterated, agentic, coding, multimodal (mmproj) |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32K (segun documentacion oficial) | Apache 2.0 | safetensors, GGUF | Modelo base de referencia de la familia Qwen |
| Llama-3.2-1B-Instruct | 1,23 B | 128K | Llama 3.2 Community License | safetensors, GGUF | Modelo pequeno de Meta, con restricciones de licencia |
| Gemma-2-2B | 2,6 B | 8K | Gemma Terms of Use | safetensors, GGUF | Modelo de Google con licencia restrictiva |

La comparativa se basa en modelos de tamano similar de la misma categoria (LLM pequenos para ejecucion local). Los datos de contexto y rendimiento de los modelos comparados provienen de documentacion publica general y no de la informacion proporcionada en esta ficha.

## Limitaciones y advertencias

- La informacion sobre el modelo base es muy escasa: no se detallan datos de entrenamiento, contexto, benchmarks ni composicion del dataset, lo que dificulta evaluar su calidad de forma rigurosa.
- El modelo esta etiquetado como "abliterated", lo que implica que se han reducido los mecanismos de rechazo; esto puede aumentar el riesgo de generar contenido inapropiado o danino en produccion.
- Solo se declara soporte de ingles ("en"); el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: no disponible en la informacion proporcionada, pero es un riesgo inherente a modelos de este tamano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podria tener restricciones adicionales no reflejadas en la model card.
- Las cuantizaciones Q2_K y Q3_K_S tienen calidad reducida; para produccion se recomienda Q4_K_M o superior.
- No se han publicado versiones weighted/imatrix de las cuantizaciones, lo que puede afectar la calidad en comparacion con otras publicaciones de mradermacher.
- El modelo tiene 0 likes y 761 descargas, lo que sugiere una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/Qwen3.5-2B-MandarinAgent-GGUF
- Modelo base: https://huggingface.co/TheSlavvv/Qwen3.5-2B-MandarinAgent
- Pagina de overview de cuantizaciones: https://hf.tst.eu/model#Qwen3.5-2B-MandarinAgent-GGUF
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia de TheBloke sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
