# mradermacher/Sage-Decision-1.5-2B-GGUF

## Resumen
Sage-Decision-1.5-2B-GGUF es la version cuantizada en formato GGUF del modelo internlm/Sage-Decision-1.5-2B, un modelo de 1.881.825.088 parametros (aproximadamente 1,88 mil millones) orientado a la toma de decisiones, la prediccion estructurada y tareas multimodales. La cuantizacion la publica mradermacher, un autor conocido en el ecosistema por generar versiones GGUF de modelos populares para su uso en llama.cpp y otras herramientas de inferencia local.

El modelo base esta etiquetado con los dominios decision-making, multimodal y structured-prediction, y esta publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas. Su tamano reducido (menos de 2B parametros) lo hace especialmente interesante para despliegues en hardware modesto, incluyendo GPU de consumo y entornos de CPU, donde modelos mas grandes no caben.

Este repositorio concreto ofrece 13 variantes de cuantizacion, desde Q2_K (1,1 GB) hasta f16 (3,9 GB), ademas de dos ficheros mmproj para el proyector multimodal (Q8_0 de 0,5 GB y f16 de 0,8 GB). La disponibilidad de cuantizaciones de baja precision y de un proyector multimodal permite ejecutar un modelo de decision multimodal en portatiles o mini-PCs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.881.825.088 (aprox. 1,88B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
No se ha publicado informacion sobre la arquitectura interna del modelo en la informacion disponible. La model card del repositorio GGUF no detalla si se trata de un transformer denso, un MoE, un modelo hibrido o una arquitectura SSM. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Los tags del modelo indican que es de tipo multimodal y que soporta structured-prediction y decision-making. La existencia de ficheros mmproj (proyector multimodal) confirma que el modelo combina un componente de lenguaje con un codificador visual, aunque no se detalla que tipo de vision encoder utiliza ni si admite audio. El modelo base es internlm/Sage-Decision-1.5-2B, del que no se proporcionan detalles tecnicos adicionales en esta ficha.

## Capacidades
- Generacion de texto en ingles con soporte conversacional (tag conversational).
- Toma de decisiones y prediccion estructurada (decision-making, structured-prediction).
- Capacidades multimodales: el repositorio incluye ficheros mmproj, lo que indica soporte de entrada de imagenes junto a texto.
- Formato de salida estructurado, adecuado para tareas de clasificacion, seleccion de acciones o generacion de decisiones en pipelines automatizados.
- Soporte de inferencia via llama.cpp y ecosistema GGUF (compatible con endpoints).
- No se documenta soporte explicito de tool calling, function calling ni de agentes multi-paso.
- No se documenta modo thinking ni capacidades de audio.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso
- Enrutamiento y clasificacion de solicitudes en pipelines de atencion al cliente: el modelo puede recibir el texto de una consulta y devolver una decision estructurada (categoria, prioridad, accion), aprovechando su entrenamiento especifico en structured-prediction y su bajo coste de inferencia.
- Toma de decisiones en agentes ligeros: integrado en un bucle de control donde el modelo elige la siguiente accion a partir de un estado textual y, opcionalmente, una captura de pantalla, gracias al soporte multimodal.
- Clasificacion de imagenes con justificacion textual: usando el proyector mmproj, el modelo puede recibir una imagen y devolver una etiqueta o decision estructurada junto a una breve explicacion, util en triaje de documentos o control de calidad visual.
- Despliegue en dispositivos de borde: al caber en cuantizaciones de 1,1-1,5 GB, puede ejecutarse en mini-PCs, Raspberry Pi con suficiente RAM o portatiles sin GPU dedicada mediante llama.cpp.
- Prototipado rapido de sistemas de decision: investigadores pueden validar pipelines de decision multimodal en local antes de escalar a modelos mayores, gracias a la licencia Apache 2.0 y a la ausencia de costes de API.
- Filtrado y moderacion de contenido: el modelo puede clasificar entradas de texto e imagen en categorias predefinidas y devolver la decision en formato estructurado, integrándose en un pipeline de moderacion previo a un modelo generativo mayor.
- Extraccion de decisiones en formularios o documentos escaneados: combinando la entrada visual y la capacidad de salida estructurada, puede extraer campos y decidir la accion siguiente en flujos de tramitacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 1,1 GB (Q2_K) y 2,1 GB (Q8_0) para los pesos; anadir aproximadamente 0,5-0,8 GB si se usa el proyector multimodal mmproj. La variante f16 requiere unos 3,9 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M o Q5_K_M con margen; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes. En GPU de gama alta el modelo queda limitado por latencia de kernel mas que por memoria.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6GB en adelante) e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion de GGUF), llama-cpp-python, y servidores compatibles con la API de OpenAI que acepten GGUF. No se documenta soporte directo en vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano (1,88B) y las cuantizaciones Q4, es razonable esperar decenas de tokens por segundo en CPU moderna y cientos en GPU consumer, pero no hay datos publicados que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-Decision-1.5-2B-GGUF | 1,88B | no disponible | Si (mmproj) | Apache 2.0 | GGUF en HF |
| Qwen2-VL-2B | aprox. 2B | no disponible en esta ficha | Si | Apache 2.0 | HF (safetensors, GGUF comunitario) |
| SmolVLM-2B | aprox. 2B | no disponible en esta ficha | Si | Apache 2.0 | HF |
| InternVL2-2B | aprox. 2B | no disponible en esta ficha | Si | Apache 2.0 | HF |

La comparativa se ofrece a nivel de categoria (modelos multimodales de aproximadamente 2B parametros con licencia permisiva). No se dispone de datos de rendimiento comparativos en la informacion proporcionada, por lo que la eleccion entre ellos debe basarse en pruebas propias sobre la tarea concreta.

## Limitaciones y advertencias
- El modelo solo declara soporte de ingles; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- No se dispone de informacion sobre la longitud de contexto, lo que impide planificar tareas que requieran ventanas largas.
- Al ser un modelo de 1,88B parametros, la capacidad de razonamiento complejo y de conocimiento factual es limitada en comparacion con modelos de mayor tamano; el riesgo de alucinacion en tareas abiertas es alto.
- Las cuantizaciones Q2_K y Q3_K sacrifican calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- La model card no documenta sesgos conocidos, pero al estar entrenado principalmente en ingles y sin detalles del dataset, no se pueden descartar sesgos culturales y linguisticos.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base internlm/Sage-Decision-1.5-2B deberia verificarse por si impone condiciones adicionales no reflejadas en esta ficha.
- No se documenta soporte de tool calling ni de agentes multi-paso; si se necesita, habra que implementarlo en la capa de orquestacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y sin validacion comunitaria extensa.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Sage-Decision-1.5-2B-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Decision-1.5-2B
- Pagina de descargas del autor: https://hf.tst.eu/model#Sage-Decision-1.5-2B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
