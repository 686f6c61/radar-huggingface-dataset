# AfriSpeech/africlassifier

## Resumen

africlassifier es un clasificador fundacional multitarea desarrollado por AfriSpeech, diseñado para operar sobre audio de voz y texto en mas de 100 lenguas africanas. Se construye sobre el modelo de embeddings `unsloth/embeddinggemma-2` mediante adaptadores LoRA de alto rango (r=64, alpha=128), entrenados sobre 796.481 pares multimodales de audio y texto alineados con frases naturales en ingles segun el principio de representacion CLIP. El resultado es un modelo de 744 millones de parametros que genera embeddings compartidos entre modalidades.

El modelo aborda seis dimensiones de clasificacion en modo zero-shot: dominio tematico (11 clases), sentimiento (3 clases), emocion (8 clases), deteccion de intencion (8 clases), moderacion de contenido y seguridad, e identificacion de lengua (100+ lenguas africanas mas ingles y frances). Su propuesta diferencial es ser "CPU-first": con el indice de taxonomias precalculado (`taxonomies_index.pt`) promete latencias inferiores a 15 ms en CPU, lo que lo hace apto para despliegues en edge y dispositivos moviles.

Es relevante ahora porque cubre un hueco historico en el ecosistema NLP: la mayoria de los clasificadores multilingues estan dominados por lenguas de altos recursos, mientras que las lenguas africanas carecen de infraestructura de evaluacion y modelos especializados. africlassifier ofrece pesos en safetensors (bf16), GGUF Q8_0 (~290 MB) y adaptadores LoRA, con licencia Apache 2.0, lo que facilita su adopcion comercial y su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multimodal (embeddinggemma-2 + proyector audio-texto), entrenado con LoRA de alto rango |
| Parametros totales | 744.371.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos completos), Q8_0 (GGUF, ~290 MB) |
| Idiomas soportados | ak, ee, yo, ha, sw, ig, am, om, ln, sn, zu, wo, multilingual; la model card declara 100+ lenguas africanas mas ingles y frances |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0 y mmproj bf16), LoRA adapters, taxonomies_index.pt |

## Arquitectura y entrenamiento

La arquitectura parte de un encoder de embeddings de texto (embeddinggemma-2) al que se anade un proyector multimodal que alinea audio de voz con el espacio de representacion del texto, siguiendo el principio CLIP. El entrenamiento se realizo con LoRA de alto rango (r=64, alpha=128) sobre GPU Hopper H200, usando 796.481 pares multimodales a nivel de frase. Cada par alinea audio en lengua africana con su correspondiente frase natural en ingles, lo que permite al modelo aprender representaciones compartidas entre voz y texto sin necesidad de transcripcion intermedia (ASR-free).

La innovacion tecnica principal es el uso de un indice de anclas de frases precalculado (`taxonomies_index.pt`, ~436 KB) que permite la clasificacion multitarea zero-shot mediante similitud coseno contra embeddings de taxonomia precomputados, con latencias declaradas inferiores a 15 ms en CPU. El modelo incluye ademas un proyector multimodal GGUF (`africlassifier-mmproj-bf16.gguf`, ~937 MB) para ejecucion en llama.cpp. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto en lenguas africanas, con normalizacion opcional, para similitud semantica y recuperacion.
- Generacion de embeddings de audio de voz alineados con el espacio de texto (representacion multimodal compartida).
- Clasificacion zero-shot de dominio tematico en 11 clases (agricultura, salud, gobernanza, negocios, educacion, religion, cultura/deporte, clima, legal, tecnologia, atencion al cliente).
- Clasificacion de sentimiento (positivo, negativo, neutro) en texto y audio.
- Clasificacion de emocion en 8 clases (alegria, tristeza, ira, miedo, sorpresa, esperanza, frustracion, neutro).
- Deteccion de intencion para atencion al cliente en 8 clases (saludo, consulta, queja, facturacion, soporte tecnico, reserva, reembolso/cancelacion, despedida).
- Moderacion de contenido y seguridad: deteccion de discurso de odio y violencia frente a contenido pacifico.
- Identificacion de lengua en mas de 100 lenguas africanas mas ingles y frances, directamente desde audio sin ASR.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo de embeddings y clasificacion, no generativo).
- Capacidad de thinking mode, vision o audio generativo: no disponible; solo clasificacion y extraccion de caracteristicas.

## Casos de uso

- Moderacion de contenido en plataformas africanas: el modelo clasifica audio y texto en busca de discurso de odio y violencia, con una recall declarada del 100% (8/8) en amenazas y hostilidad sobre el conjunto de evaluacion. Se integraria como filtro previo a la publicacion en foros, redes sociales o sistemas de mensajeria en lenguas como swahili, yoruba o hausa.

- Enrutamiento de intenciones en atencion al cliente: con deteccion de intencion zero-shot (reembolso y despedida al 100% en el benchmark, consulta al 75%), el modelo puede clasificar mensajes entrantes en un chatbot o centro de contacto y dirigirlos al flujo adecuado sin entrenamiento especifico por lengua. Su latencia sub-15 ms en CPU permite desplegarlo en servidores modestos.

- Analisis de sentimiento en encuestas de voz y texto: organizaciones de desarrollo y ONG pueden procesar respuestas abiertas en lenguas africanas para medir satisfaccion o percepcion publica, usando el modo texto (53,8% de accuracy) o audio (28,8%) segun la fuente de datos.

- Identificacion automatica de lengua en centros de llamadas: el modelo detecta la lengua del hablante desde audio crudo (47,5% top-1, 60% top-3 en 16 lenguas) sin necesidad de transcripcion, lo que permite enrutar llamadas al agente o al modelo de ASR adecuado.

- Clasificacion tematica de contenido para medios y bibliotecas digitales: con top-3 de 56,2% en audio y 38,8% en texto sobre 11 dominios, sirve para etiquetar archivos de audio (podcasts, radio comunitaria) y documentos por area tematica y facilitar la busqueda y el archivado.

- Investigacion en NLP de bajos recursos: el modelo y su suite de benchmarks (`benchmark_results.json`) proporcionan una base reproducible para evaluar clasificadores zero-shot en lenguas africanas, y los adaptadores LoRA permiten fine-tuning posterior sobre dominios especificos como salud publica o extension agricola.

- Despliegue en edge y movil: con pesos GGUF Q8_0 de ~290 MB y un proyector multimodal de ~937 MB, el modelo cabe en dispositivos con recursos limitados y puede ejecutarse con llama.cpp para clasificacion offline en zonas con conectividad intermitente.

## Benchmarks y rendimiento

Evaluacion sobre 80 clips de audio y textos nativos en 16 lenguas africanas (Google WaxalNLP y Google FLEURS), con etiquetas anotadas por Google Gemini 2.5 Flash:

| Modalidad / tarea | Metrica | Resultado |
|---|---|---|
| Identificacion de lengua en audio | Top-1 accuracy | 47,5% |
| Identificacion de lengua en audio | Top-3 accuracy | 60,0% |
| Dominio tematico en audio | Top-3 accuracy | 56,2% |
| Sentimiento en audio | Accuracy | 28,8% |
| Sentimiento en texto | Accuracy | 53,8% |
| Dominio tematico en texto | Top-1 accuracy | 21,2% |
| Dominio tematico en texto | Top-3 accuracy | 38,8% |
| Emocion en texto | Accuracy | 26,2% |
| Moderacion de seguridad (amenaza/hostilidad) | Recall | 100,0% (8/8) |
| Moderacion de seguridad (equilibrado global) | Accuracy | 68,8% (11/16) |
| Intencion de atencion al cliente (cancelacion/reembolso) | Accuracy | 100,0% (4/4) |
| Intencion de atencion al cliente (despedida) | Accuracy | 100,0% (4/4) |
| Intencion de atencion al cliente (consulta) | Accuracy | 75,0% (3/4) |
| Intencion de atencion al cliente | Top-2 accuracy | 67,9% (19/28) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en bf16 ocupan aproximadamente 1,4 GB, por lo que caben en cualquier GPU consumer con 4 GB o mas; la version GGUF Q8_0 (~290 MB) reduce el requisito a menos de 1 GB.
- GPU recomendadas: el modelo esta disenado para CPU-first; para GPU, cualquier tarjeta con 4 GB o mas (RTX 3050, RTX 4060, RTX 4090, A100, H100) es suficiente. El entrenamiento se realizo en H200, pero la inferencia no requiere hardware de gama alta.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: sentence-transformers y transformers (safetensors), llama.cpp (GGUF Q8_0 mas proyector mmproj), paquete Python `africlassifier` (CPU o CUDA). No se menciona soporte explicito para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: la model card declara clasificacion multitarea en menos de 15 ms en CPU con el indice de taxonomias precalculado. No se proporcionan cifras de throughput para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| africlassifier | 744 M | no disponible | Clasificacion zero-shot multimodal audio/texto en lenguas africanas | Apache 2.0 | Hugging Face, GGUF, paquete Python |
| embeddinggemma-2 (base) | no disponible | no disponible | Embeddings de texto multilingue | no disponible | Hugging Face |
| Modelos de embeddings multilingues genericos | variable | variable | Embeddings de texto, sin cobertura especifica de lenguas africanas | variable | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada. africlassifier se distingue por su cobertura explicita de lenguas africanas y su capacidad multimodal audio-texto, que los modelos de embeddings genericos no ofrecen.

## Limitaciones y advertencias

- Los resultados de benchmarks son modestos en varias tareas: sentimiento en audio (28,8%), emocion en texto (26,2%) y dominio tematico en texto top-1 (21,2%), lo que limita su uso en produccion sin validacion adicional.
- El conjunto de evaluacion es pequeno (80 clips en 16 lenguas) y las etiquetas fueron generadas por un modelo (Gemini 2.5 Flash), no por anotadores humanos, lo que introduce posible sesgo en la evaluacion.
- La identificacion de lengua en audio alcanza solo 47,5% top-1 en 16 lenguas; en el conjunto completo de 100+ lenguas el rendimiento podria ser inferior.
- Riesgo de alucinacion: al ser un modelo de embeddings y clasificacion, no genera texto libre, pero las clasificaciones zero-shot pueden asignar etiquetas incorrectas con alta confianza en dominios poco representados.
- Sesgos conocidos: no se documentan analisis de sesgo por genero, edad o variedad dialectal; el entrenamiento se apoya en frases en ingles como puente, lo que puede introducir sesgos de traduccion.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto soportada; las lenguas cubiertas en el benchmark son 16, aunque la model card declara 100+, sin evidencia publicada para el resto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base embeddinggemma-2 puede tener condiciones propias que conviene revisar antes de desplegar en produccion.
- La latencia sub-15 ms en CPU depende del indice de taxonomias precalculado y de la version cuantizada; no se garantiza en todos los entornos.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso; su uso esta acotado a clasificacion, extraccion de caracteristicas y similitud semantica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AfriSpeech/africlassifier
- Repositorio del paquete Python: https://github.com/AfriSpeech/africlassifier
- Modelo base: https://huggingface.co/unsloth/embeddinggemma-2
- Dataset Google WaxalNLP: no disponible en la informacion proporcionada
- Dataset Google FLEURS: no disponible en la informacion proporcionada
