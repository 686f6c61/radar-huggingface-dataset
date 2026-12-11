# mradermacher/Mistral-portuguese-luana-7b-chat-GGUF

## Resumen

Mistral-portuguese-luana-7b-chat-GGUF es la distribucion en formato GGUF del modelo rhaymison/Mistral-portuguese-luana-7b-chat, un modelo conversacional de 7.241.732.096 parametros (aproximadamente 7,24 mil millones) afinado para portugues a partir de la arquitectura Mistral. La cuantizacion la realiza mradermacher, un conocido publicador de versiones GGUF de modelos abiertos, y ofrece un abanico de cuantizaciones estaticas que van desde Q2_K (2,8 GB) hasta f16 (14,6 GB), ademas de una variante i1 con cuantizacion ponderada/imatrix publicada en un repositorio separado.

El modelo resuelve el problema de desplegar un asistente conversacional en portugues en hardware modesto: al estar en formato GGUF, puede ejecutarse con llama.cpp, Ollama y otros runners compatibles en CPU o GPU de consumo, sin necesidad de infraestructura de servidor dedicada. El modelo base fue afinado sobre el dataset rhaymison/ultrachat-easy-use, un corpus conversacional en portugues, lo que lo orienta a tareas de chat multi-turno.

Es relevante ahora porque combina una licencia permisiva (Apache 2.0), un tamano manejable de 7B y un enfoque idiomatico especifico para portugues, un nicho con menos opciones pulidas que el ingles o el castellano. La ficha se centra en la version GGUF; los detalles de entrenamiento del modelo original no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral; detalles exactos no disponibles) |
| Parametros totales | 7.241.732.096 (aproximadamente 7,24 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; variantes i1 (imatrix) en repositorio aparte |
| Idiomas soportados | portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Mistral, un transformer decoder-only con atencion causal, aunque la model card no detalla configuracion de capas, dimensiones ocultas ni mecanismos de atencion especificos (por ejemplo, sliding window attention). El repositorio GGUF es una conversion de pesos realizada por mradermacher con convert_type hf y quantize_version 2, sin reentrenamiento: la cuantizacion preserva el comportamiento del modelo original.

El afinamiento del modelo base se realizo sobre el dataset rhaymison/ultrachat-easy-use, un corpus conversacional en portugues. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Las cuantizaciones i1 ponderadas/imatrix, que suelen ofrecer mejor calidad por bit que las estaticas equivalentes, estan disponibles en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en portugues, orientada a dialogos multi-turno.
- Respuesta a instrucciones y preguntas dentro del dominio del chat.
- Capacidad de razonamiento y codigo: no documentada especificamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al portugues segun la etiqueta de idioma del modelo.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Asistente conversacional en portugues para atencion al cliente: el modelo puede gestionar dialogos multi-turno en portugues y desplegarse en servidores modestos gracias a las cuantizaciones Q4_K_M (4,5 GB) o Q5_K_M (5,2 GB), adecuadas para entornos con recursos limitados.
- Chatbot de soporte en aplicaciones moviles o de escritorio: la variante Q4_K_S (4,2 GB) permite ejecucion local en equipos de consumo, habilitando asistentes sin conexion para usuarios lusofonos.
- Prototipado rapido de productos conversacionales: el formato GGUF se integra con llama.cpp y Ollama, lo que permite validar flujos de chat en portugues sin montar infraestructura de GPU dedicada.
- Generacion de contenido y resumenes en portugues: el modelo puede redactar respuestas, resumir conversaciones o reformular textos dentro de un pipeline de procesamiento de lenguaje natural en portugues.
- Educacion y tutoria automatizada: un asistente conversacional en portugues puede responder dudas de estudiantes en un entorno controlado, ejecutandose en laboratorios con GPUs de gama media o incluso en CPU.
- Investigacion sobre modelos idiomaticos: sirve como punto de partida para estudiar el rendimiento de modelos 7B afinados en portugues y comparar cuantizaciones (Q4 vs Q8 vs f16) en tareas conversacionales.
- Despliegue en entornos con restricciones de privacidad: al poder ejecutarse localmente con llama.cpp, los datos conversacionales no salen del dispositivo, lo que encaja en sectores con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 2,8 GB; Q4_K_M aproximadamente 4,5 GB; Q5_K_M aproximadamente 5,2 GB; Q8_0 aproximadamente 7,8 GB; f16 aproximadamente 14,6 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: para Q4_K_M y Q5_K_M basta una GPU de consumo con 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060); para Q8_0 se recomienda 10-12 GB (RTX 3080, RTX 4070); para f16 se recomienda 16 GB o mas (RTX 4080, RTX 4090, A100).
- Cabe en GPU de consumo: si, en todas las cuantizaciones hasta Q8_0 con GPUs de 8-12 GB; f16 requiere gama alta.
- Opciones de despliegue: llama.cpp, Ollama, y runners compatibles con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors. El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Mistral-portuguese-luana-7b-chat-GGUF (este) | 7,24B | no disponible | pt | Apache 2.0 | GGUF |
| Modelo base rhaymison/Mistral-portuguese-luana-7b-chat | 7,24B | no disponible | pt | Apache 2.0 | safetensors |
| Mistral-7B-Instruct-v0.2 (referencia generica) | 7,24B | 32k (segun documentacion publica de Mistral) | multilingue | Apache 2.0 | safetensors, GGUF |
| Modelos 7B afinados en portugues de otros autores | no disponible | no disponible | pt | variable | variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato. Las cifras de contexto de Mistral-7B-Instruct se citan como referencia general y no como dato verificado para este modelo concreto.

## Limitaciones y advertencias

- El modelo esta afinado exclusivamente para portugues; su rendimiento en castellano, ingles u otros idiomas no esta garantizado y probablemente sea deficiente.
- No se documentan sesgos conocidos, pero al derivar de un dataset conversacional (ultrachat-easy-use) puede heredar sesgos presentes en el corpus.
- Riesgo de alucinacion inherente a los modelos de 7B: puede generar informacion factica incorrecta con aparente seguridad, especialmente en tareas de conocimiento especializado.
- La longitud de contexto no esta documentada; no se debe asumir una ventana larga sin verificacion empirica.
- Las cuantizaciones agresivas (Q2_K, Q3_K_S) degradan la calidad; para produccion se recomienda Q4_K_M o superior, y las variantes i1 (imatrix) suelen ser preferibles a igual tamano.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base y del dataset de entrenamiento por si imponen restricciones adicionales.
- No hay evidencia de soporte de tool calling ni de modo agente; no debe asumirse para pipelines automatizados complejos.
- El repositorio tiene muy pocas descargas (252) y likes (1), lo que sugiere poca validacion comunitaria; conviene evaluar el modelo en el caso de uso concreto antes de desplegarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mistral-portuguese-luana-7b-chat-GGUF
- Modelo base: https://huggingface.co/rhaymison/Mistral-portuguese-luana-7b-chat
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/Mistral-portuguese-luana-7b-chat-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Mistral-portuguese-luana-7b-chat-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/rhaymison/ultrachat-easy-use
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
