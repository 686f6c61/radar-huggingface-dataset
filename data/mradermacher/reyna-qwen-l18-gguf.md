# mradermacher/reyna-qwen-l18-GGUF

## Resumen

reyna-qwen-l18-GGUF es la version cuantizada en formato GGUF del modelo kcoopermiller/reyna-qwen-l18, un merge de modelos construido con mergekit sobre una base de la familia Qwen. El modelo original ha sido empaquetado por mradermacher, un conocido publicador de cuantizaciones GGUF para la comunidad, en una bateria de variantes que van desde Q2_K (0,8 GB) hasta f16 (3,4 GB), pensadas para su uso con llama.cpp y derivados.

Con 1.643.491.328 parametros totales (aproximadamente 1,6 mil millones), se trata de un modelo pequeno orientado a conversacion en ingles. Su interes practico reside en que cabe holgadamente en GPUs de consumo e incluso en CPU, lo que lo hace util para prototipado rapido, despliegues en el borde y experimentacion con merges de la comunidad.

La informacion publicada por el autor es muy escasa: no se detallan datos de entrenamiento, contexto, licencia ni resultados de benchmarks. Esta ficha refleja unicamente lo que consta en la model card y en los metadatos de Hugging Face, marcando como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen; detalles del merge no disponibles) |
| Parametros totales | 1.643.491.328 (~1,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repo | 15,2 GB (incluye todas las variantes) |

## Arquitectura y entrenamiento

El modelo base kcoopermiller/reyna-qwen-l18 es un merge generado con mergekit, segun las etiquetas de la model card. No se especifica que modelos concretos se combinaron, ni la tecnica de merge empleada (SLERP, TIES, DARE, etc.), ni los hiperparametros. La denominacion "qwen" sugiere que la arquitectura subyacente es la de la familia Qwen, pero no se confirma la version ni el tamano del modelo de partida.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Las cuantizaciones de mradermacher son estaticas; el propio autor indica que las variantes ponderadas o con imatrix no estaban disponibles en el momento de publicar la model card.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Razonamiento basico y respuesta a instrucciones, heredado del modelo base (sin documentacion especifica).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que permite desplegarlo en infraestructuras de inferencia compatibles.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado de chatbots en ingles: con solo 1,6 B de parametros y cuantizaciones de 1 GB, permite levantar un asistente conversacional en una maquina de desarrollo sin GPU dedicada, usando llama.cpp u Ollama.
- Despliegue en el borde (edge computing): la variante Q4_K_M (1,2 GB) cabe en dispositivos con poca memoria, como Raspberry Pi o mini-PC, para tareas de generacion de texto offline.
- Pruebas de integracion en pipelines: al ser compatible con endpoints, sirve para validar flujos de orquestacion antes de migrar a modelos mayores.
- Experimentacion con merges: util para investigadores que quieran evaluar el comportamiento de un merge de la comunidad frente a su modelo base, comparando respuestas cualitativas.
- Generacion de texto creativo de baja latencia: en CPU o GPU de gama baja, la variante Q4_K_S ofrece respuestas rapidas para borradores o resumenes simples.
- Educacion y demos: su tamano reducido lo hace adecuado para talleres y demostraciones de cuantizacion GGUF y despliegue local con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB con cuantizaciones Q4-Q5; unos 3,5-4 GB con f16 (incluyendo overhead de contexto).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); tambien funciona en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con la API de endpoints; vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles; en CPU se espera un rendimiento de decenas de tokens por segundo con Q4, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| reyna-qwen-l18-GGUF | ~1,6 B | no disponible | no disponible | GGUF | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |
| Llama 3.2-1B-Instruct | 1,2 B | 128.000 tokens | Llama 3.2 Community | safetensors, GGUF | Hugging Face, Ollama |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de datos de rendimiento de reyna-qwen-l18 para confrontar resultados. Los modelos alternativos citados cuentan con documentacion completa y licencias claras, a diferencia de este merge.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre datos de entrenamiento, sesgos y evaluacion; no es posible estimar su calidad frente a alternativas consolidadas.
- Riesgo elevado de alucinacion y respuestas incoherentes, comun en modelos pequenos y en merges sin validacion publicada.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor del modelo base antes de usarlo en produccion.
- Solo soporta ingles; no se debe esperar un rendimiento aceptable en castellano.
- Longitud de contexto desconocida; los prompts largos pueden truncarse o degradar la calidad.
- Es una cuantizacion estatica sin imatrix, lo que puede implicar mayor perdida de calidad en las variantes de 2 y 3 bits.
- El modelo base es un merge de la comunidad con pocas descargas (21) y sin likes, lo que reduce la confianza en su robustez.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/reyna-qwen-l18-GGUF
- Modelo base: https://huggingface.co/kcoopermiller/reyna-qwen-l18
- Pagina de descargas del autor: https://hf.tst.eu/model#reyna-qwen-l18-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
