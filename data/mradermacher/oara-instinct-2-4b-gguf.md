# mradermacher/OAra-Instinct-2-4B-GGUF

## Resumen

OAra-Instinct-2-4B-GGUF es la distribucion en formato GGUF del modelo OAra-Instinct-2-4B, publicada por mradermacher a partir de los pesos originales de OAraLabs. El modelo base es un transformer de 4.205.751.296 parametros (aproximadamente 4,2 B) orientado a lo que el autor denomina "System-1": enrutamiento de agentes, tool calling y conversacion, con un enfoque en respuestas rapidas y decision rapida en lugar de razonamiento extendido.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 4B en hardware de consumo mediante cuantizacion GGUF. El repositorio ofrece 12 variantes estaticas que van desde Q2_K (2,1 GB) hasta f16 (8,5 GB), lo que facilita el despliegue en CPU, en GPUs consumer o en entornos con VRAM limitada utilizando llama.cpp y derivados.

El modelo base esta licenciado bajo Apache 2.0, soporta unicamente ingles segun los metadatos, y su model card declara capacidades de tool calling y agent routing. No obstante, el repositorio GGUF no aporta datos de entrenamiento, benchmarks ni longitud de contexto, por lo que estos extremos quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante en la informacion disponible) |
| Parametros totales | 4.205.751.296 (aprox. 4,2 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio derivado); pesos originales en formato transformers del modelo base |

## Arquitectura y entrenamiento

La informacion disponible confirma que OAra-Instinct-2-4B es un modelo de tipo transformer con 4,2 B de parametros, cuantizado en GGUF con `convert_type: hf` y `output_tensor_quantised: 1`. Los tags de la model card lo etiquetan como "system-1", "tool-calling" y "agent-routing", lo que sugiere un diseno orientado a inferencia de baja latencia para decisiones de enrutamiento y llamadas a herramientas, en contraposicion a los modelos "system-2" de razonamiento deliberado.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Tampoco se documenta si el modelo base fue entrenado con datos sinteticos para tool calling o con trayectorias de agentes. Todos estos datos deben considerarse no disponibles en esta ficha.

## Capacidades

- Generacion de texto conversacional en ingles, segun el tag `conversational` y el pipeline de transformers del modelo base.
- Tool calling y function calling: el tag `tool-calling` indica soporte para invocar herramientas externas.
- Agent routing: el tag `agent-routing` y la etiqueta "system-1" apuntan a la seleccion rapida de agentes o herramientas en pipelines multi-paso.
- Razonamiento multi-paso limitado: orientado a decisiones rapidas mas que a cadenas de razonamiento largas.
- Capacidades multilingues: restringidas al ingles segun los metadatos (`language: en`).
- Vision, audio y otras modalidades: no disponibles.
- Modo "thinking" explicito: no disponible (no se mencionan etiquetas think en la model card).

## Casos de uso

- Enrutamiento de agentes en un orquestador multi-agente: el modelo puede clasificar la intencion del usuario y decidir que agente o herramienta debe atenderla, aprovechando el tag `agent-routing` y su tamano de 4B para latencias bajas.
- Preprocesado de llamadas a funciones en asistentes de codigo: dado un mensaje en ingles, el modelo genera la llamada JSON a la API o funcion correspondiente, integrándose como primer salto en un pipeline de tool calling.
- Clasificacion de tickets de soporte: con 4,2 B de parametros y cuantizacion Q4_K_M (2,8 GB), el modelo se puede desplegar en una GPU consumer para etiquetar y enrutar consultas entrantes en tiempo real.
- Chatbot interno de baja latencia: para conversaciones de soporte en ingles donde no se requiere razonamiento profundo, el modelo ofrece respuestas rapidas con huella de memoria reducida.
- Filtrado y moderacion preliminar: el modelo puede actuar como primer filtro de intenciones o deteccion de solicitudes fuera de dominio antes de invocar modelos mayores o herramientas de pago.
- Prototipado de agentes en portatil: al disponer de cuantizaciones Q2_K (2,1 GB) y Q4_K_S (2,7 GB), permite probar pipelines de agentes en un portatil sin GPU dedicada usando llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB con Q2_K, 2,7-2,8 GB con Q4_K_S/Q4_K_M, 3,2 GB con Q5_K_M, 4,6 GB con Q8_0 y 8,5 GB con f16, sin contar el overhead del context window.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para Q4_K_M o superior (por ejemplo, RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070, RTX 4090). No se requiere A100/H100 salvo para despliegues en lote.
- Cabe en GPU consumer: si, incluso en GPUs de 4-6 GB con cuantizaciones Q4 o Q3; con Q2_K puede ejecutarse en GPUs de 2-3 GB o en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama (previo empaquetado), LM Studio, y servidores compatibles con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API. vLLM y TGI no estan indicados para este formato GGUF concreto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card solo etiqueta las cuantizaciones Q4_K_S, Q4_K_M y Q8_0 como "fast" y Q6_K como "very good quality".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OAra-Instinct-2-4B-GGUF | 4,2 B | No disponible | No disponible | Apache 2.0 | Hugging Face (GGUF) |
| Qwen2.5-3B-Instruct (referencia) | ~3 B | No disponible en esta ficha | No disponible | Apache 2.0 (Qwen) | Hugging Face |
| Llama-3.2-3B-Instruct (referencia) | ~3,2 B | No disponible en esta ficha | No disponible | Llama 3.2 Community License | Hugging Face |
| Gemma-2-2B-it (referencia) | ~2,6 B | No disponible en esta ficha | No disponible | Gemma Terms of Use | Hugging Face |

Los modelos de referencia anteriores se incluyen a modo de categoria por tamano; no se dispone de datos comparativos de rendimiento en la informacion proporcionada, por lo que no se puede afirmar superioridad ni inferioridad frente a ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un modelo entrenado predominantemente en ingles, es esperable sesgo hacia contenido angloparlante, aunque no hay evidencia publicada en la informacion disponible.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje de 4B; especialmente relevante en tool calling, donde una llamada erronea puede ejecutar acciones no deseadas. Se recomienda validar los argumentos generados antes de invocar herramientas.
- Limitaciones de idioma: los metadatos indican solo ingles (`language: en`); no hay garantia de rendimiento en castellano u otros idiomas.
- Limitacion de contexto: no disponible; no debe asumirse una ventana larga sin verificar el config del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, siempre que se conserve el aviso de licencia y se indique la procedencia del modelo base.
- Caveat de produccion: al ser un derivado cuantizado por un tercero (mradermacher), conviene validar la fidelidad de las cuantizaciones Q2_K y Q3 frente a f16 antes de desplegar en produccion; el autor advierte que las cuantizaciones ponderadas/imatrix no estan disponibles.
- El repositorio tiene 0 descargas y 1 like en el momento del registro, lo que indica un modelo muy reciente sin validacion comunitaria extensa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OAra-Instinct-2-4B-GGUF
- Modelo base: https://huggingface.co/OAraLabs/OAra-Instinct-2-4B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#OAra-Instinct-2-4B-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafo de cuantizaciones (imagen de la model card): https://www.nethype.de/huggingface_embed/quantpplgraph.png
