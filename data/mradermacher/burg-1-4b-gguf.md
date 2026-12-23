# mradermacher/Burg-1-4B-GGUF

## Resumen

Burg-1-4B-GGUF es la version cuantizada en formato GGUF del modelo ObscuroStudio/Burg-1-4B, un modelo de lenguaje conversacional de aproximadamente 4.326 millones de parametros (4,3B) desarrollado por Obscuro Studio. Esta orientado a tareas agenticas y de tool calling, con especial enfasis en el bilingueismo ingles-hindi y en el manejo de hinglish (mezcla de hindi e ingles), lo que lo posiciona como una opcion especifica para el mercado indio y para aplicaciones que requieren function calling fiable en un tamano reducido.

El modelo base emplea una arquitectura derivada de la familia Qwen 3.5 (segun las etiquetas del repositorio), afinada mediante tecnicas de DPO (Direct Preference Optimization) y rslora, sobre un conjunto de datos que combina instrucciones generales (smoltalk), datos de tool calling (ToolACE, agentic-tool-call-dataset-12k) y datasets especificos de hindi e hinglish. La version GGUF, producida por mradermacher, ofrece cuantizaciones desde Q2_K hasta f16, ademas de ficheros mmproj para suplementos multimodales, lo que facilita su despliegue en entornos con recursos limitados mediante llama.cpp u Ollama.

Su relevancia actual radica en la combinacion de un tamano compacto (apto para GPU de consumo), licencia Apache 2.0 permisiva y un enfoque claro en agentes y tool calling en un idioma poco cubierto por los modelos mainstream como es el hindi y el hinglish.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.5, segun etiquetas del repo) |
| Parametros totales | 4.326.350.848 (4,3B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, hi (con soporte de hinglish) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base ObscuroStudio/Burg-1-4B se construye sobre una arquitectura transformer de tipo decoder-only, presumiblemente derivada de Qwen 3.5 segun las etiquetas del repositorio, con 4.326 millones de parametros. El ajuste se realizo mediante DPO (Direct Preference Optimization) y rslora, tecnicas de alineacion que buscan mejorar la calidad de las respuestas y el seguimiento de instrucciones sin necesidad de un RLHF completo.

Los datos de entrenamiento combinan seis conjuntos: sarvamai/samvaad-hi-v1 (conversacion en hindi), DSMJ910/hinglish-instruct-10k y prakharb01/Synthetic-Hinglish-Finetuning-Dataset (instrucciones en hinglish), pyromind/agentic-tool-call-dataset-12k y Team-ACE/ToolACE (tool calling agentico) y HuggingFaceTB/smoltalk (instrucciones generales). Esta mezcla indica un diseno deliberado hacia la conversacion bilingue ingles-hindi y hacia el uso como agente con llamadas a herramientas. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre la composicion exacta del dataset.

La version GGUF ha sido generada por mradermacher mediante conversion desde el modelo Hugging Face original, con cuantizaciones estaticas (no se ofrecen, por el momento, cuantizaciones ponderadas ni imatrix). Se incluyen ficheros mmproj (multi-modal projection) que sugieren capacidad de vision en el modelo base, aunque no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles y hindi, con manejo de hinglish.
- Tool calling y function calling, entrenado explicitamente con datasets agenticos (ToolACE, agentic-tool-call-dataset-12k).
- Razonamiento multi-paso y uso como agente en flujos que requieren invocar herramientas externas.
- Capacidades multimodales potenciales gracias a los ficheros mmproj incluidos (Q8_0 y f16), aunque no se especifica el tipo de modalidad soportada.
- Conversacion multi-turno (etiqueta "conversational" en el repositorio).
- Alineacion mediante DPO para mejorar la calidad de las respuestas.
- No se menciona soporte explicito de modo thinking ni de audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en hindi e ingles: el modelo puede gestionar conversaciones multi-turno bilingues en un unico modelo compacto, adecuado para mercados indios donde el hinglish es habitual.
- Agentes de automatizacion con tool calling: integrable en pipelines que requieren invocar APIs o funciones externas, gracias a su entrenamiento especifico con datasets agenticos como ToolACE.
- Asistentes de codigo o consulta tecnica en entornos con GPU limitada: con cuantizaciones Q4_K_M (2,9 GB) puede ejecutarse en GPUs de consumo y servir como asistente local.
- Prototipado rapido de aplicaciones conversacionales: su licencia Apache 2.0 y su tamano permiten desplegar en portatiles o estaciones de trabajo sin infraestructura dedicada.
- Sistemas de clasificacion o extraccion de informacion con function calling: el modelo puede estructurar respuestas en llamadas a herramientas para tareas de extraccion de datos.
- Educacion y tutoria en hindi/ingles: el modelo puede actuar como tutor conversacional en ambos idiomas, con capacidad de mantener contexto en conversaciones largas (longitud exacta no disponible).
- Despliegue en edge o dispositivos con llama.cpp/Ollama: la disponibilidad de cuantizaciones desde Q2_K (2,1 GB) permite ejecucion en CPUs o GPUs integradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~2,1 GB; Q4_K_M ~2,9 GB; Q8_0 ~4,7 GB; f16 ~8,8 GB. A estos valores hay que sumar el overhead de contexto y del runtime (tipicamente 1-2 GB adicionales).
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para cuantizaciones Q4/Q5 (RTX 3060, RTX 4060, RTX 4070); para f16 se recomienda al menos 12 GB (RTX 3060 12GB, RTX 4070 Ti, A10). En A100/H100 no es necesario por el tamano del modelo, pero puede ejecutarse.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6 GB o mas usando Q4_K_M o inferiores. Tambien en CPU mediante llama.cpp con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y en general cualquier runtime compatible con GGUF. Para el modelo base en safetensors: transformers, vLLM, TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Burg-1-4B-GGUF | 4,3B | no disponible | Apache 2.0 | Agentic, tool calling, hindi/hinglish | GGUF (este repo) y safetensors (base) |
| Qwen2.5-3B-Instruct | 3B | 32K (segun documentacion publica de Qwen) | Apache 2.0 | Generalista, multilingue | GGUF y safetensors |
| Llama-3.2-3B-Instruct | 3B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | Generalista, multilingue | GGUF y safetensors |
| SmolLM2-1.7B-Instruct | 1,7B | 8K (segun documentacion publica) | Apache 2.0 | Generalista, ligero | GGUF y safetensors |

Nota: los datos de contexto de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta ficha; se incluyen como referencia orientativa. Burg-1-4B destaca por su especializacion en hindi/hinglish y tool calling frente a alternativas mas generalistas del mismo rango de tamano.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con datasets de hindi e hinglish, puede presentar sesgos culturales o linguisticos propios de esas fuentes.
- Riesgo de alucinacion: como todo modelo de 4B, presenta riesgo de alucinacion, especialmente en tareas de conocimiento factual o razonamiento complejo; no se han publicado evaluaciones al respecto.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte se limita a ingles e hindi (con hinglish), por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base y los datasets subyacentes pueden tener sus propias condiciones que conviene revisar.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_M estan marcadas como de menor calidad por el autor; para produccion se recomienda Q4_K_M o superior. No hay cuantizaciones ponderadas/imatrix disponibles por el momento. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La capacidad multimodal (mmproj) no esta documentada en detalle, por lo que no debe asumirse su funcionamiento sin pruebas.
- El repositorio ocupa 41,3 GB en total por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Burg-1-4B-GGUF
- Modelo base: https://huggingface.co/ObscuroStudio/Burg-1-4B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Burg-1-4B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Datasets utilizados: https://huggingface.co/datasets/sarvamai/samvaad-hi-v1, https://huggingface.co/datasets/DSMJ910/hinglish-instruct-10k, https://huggingface.co/datasets/prakharb01/Synthetic-Hinglish-Finetuning-Dataset, https://huggingface.co/datasets/pyromind/agentic-tool-call-dataset-12k, https://huggingface.co/datasets/Team-ACE/ToolACE, https://huggingface.co/datasets/HuggingFaceTB/smoltalk
