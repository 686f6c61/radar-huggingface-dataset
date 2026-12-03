# chuckb10/qwen3.5-0.8b-rag-hop2

## Resumen

qwen3.5-0.8b-rag-hop2 es un ajuste fino por LoRA del modelo Qwen/Qwen3.5-0.8B (873.438.784 parametros) desarrollado por el usuario chuckb10 para una tarea muy concreta: actuar como "modelo de salto" (hop model) en un pipeline de generacion aumentada por recuperacion (RAG) de dos saltos sobre Wikipedia en japones. Dado un par formado por una pregunta y los cinco documentos recuperados en la primera etapa de busqueda, el modelo emite el nombre de un unico articulo que conviene consultar en una segunda etapa, o la cadena "なし" (ninguno) si la pregunta ya se responde con los documentos disponibles.

El modelo no genera la respuesta final: su salida se usa exclusivamente para dirigir la segunda busqueda, mientras que la respuesta la produce un modelo hermano, chuckb10/qwen3.5-0.8b-rag-sft. Ambos se combinaron en la entrega final del concurso de RAG para QA multi-salto en japones del curso LLM講座2 2026, donde obtuvieron una puntuacion de 0.7309. Se trata, por tanto, de una pieza especializada dentro de una arquitectura RAG, no de un asistente generalista.

El interes de la ficha es doble: por un lado, documenta un caso real de adaptacion de un modelo pequeno (menos de mil millones de parametros) a una subtarea de recuperacion con un dataset minimo (entre 1.042 y 1.800 ejemplos) y sin sintesis de datos mediante LLM; por otro, muestra el uso de LoRA con rango 16 sobre un modelo multimodal de la familia Qwen3.5, con licencia Apache-2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), ajuste fino con LoRA fusionado en los pesos |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa un maximo de 7.000 tokens por ejemplo) |
| Tipos de cuantizacion | no disponible (el repo solo distribuye safetensors) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17), un transformer decoder-only de la familia Qwen3.5. Sobre la capa lineal del modelo de lenguaje se aplico un adaptador LoRA con rango 16, alpha 32 y dropout 0.05, optimizado con AdamW (weight decay 0), batch efectivo de 8, longitud maxima de 7.000 tokens y semilla 42. La perdida se calcula solo sobre los tokens de la respuesta correcta (nombre del articulo o "なし"). Tras el entrenamiento, el adaptador se fusiono en los pesos base, de modo que el repositorio contiene un modelo denso estandar cargable con transformers.

El entrenamiento se realizo en dos etapas. La primera (hop2w01) partio del modelo base, uso la version 3 del dataset con 1.042 ejemplos de entrenamiento y 111 de validacion, learning rate 1e-4 y 2 epochs. La segunda (hop2w02, revision 4a5a3dcbcfc7312471e0c4a5d4ffdcab85537798) partio de hop2w01, uso la version 4 con hasta 1.800 ejemplos, learning rate 5e-5 y 1 epoch. Los datos derivan de JEMHopQA, cl-nagoya/auto-wiki-qa, JSQuAD/JGLUE v1.3 y el conjunto de fragmentos del concurso, todos bajo CC BY-SA 4.0; las preguntas y respuestas se filtraron y transformaron mediante reglas y plantillas fijas, sin sintesis por LLM. El prompt de inferencia es fijo y en produccion se duplica el bloque completo de entrada, mientras que en entrenamiento se uso una sola copia.

## Capacidades

- Prediccion del siguiente articulo a consultar en un RAG de dos saltos: recibe pregunta mas cinco documentos (600 caracteres cada uno) y devuelve un nombre de entidad o "なし".
- Generacion determinista: decodificacion voraz (greedy), sin muestreo, lo que favorece la reproducibilidad.
- Razonamiento multi-salto acotado: identifica la entidad intermedia necesaria para responder cuando la primera busqueda no basta.
- Deteccion de suficiencia: emite "なし" cuando la pregunta se responde solo con los documentos de la primera etapa.
- Capacidad multimodal heredada del modelo base (pipeline image-text-to-text), aunque el ajuste se centra en texto japones.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible; el modelo cubre un unico paso dentro de un pipeline orquestado externamente.
- Capacidades multilingues: limitadas al japones segun la model card.

## Casos de uso

- Recuperacion multi-salto en Wikipedia japonesa: el modelo se inserta entre dos etapas de busqueda; con la pregunta y los cinco primeros documentos decide que articulo consultar despues, lo que permite responder preguntas encadenadas (por ejemplo, obra, autor y lugar de nacimiento) sin reformular manualmente la consulta.
- Pipeline RAG en produccion para bases de conocimiento corporativas: combinado con un modelo de respuesta como qwen3.5-0.8b-rag-sft, reduce las busquedas innecesarias al filtrar con "なし" los casos en que el contexto inicial ya es suficiente.
- Enrutado de consultas en sistemas de atencion al cliente con documentacion extensa: el modelo selecciona el siguiente documento o seccion a recuperar cuando la primera respuesta no cubre la pregunta, con un coste computacional minimo por su tamano inferior a mil millones de parametros.
- Investigacion academica sobre RAG multi-salto: sirve como linea base reproducible para experimentos de hop prediction en japones, con hiperparametros y datasets documentados y sin datos sinteticos.
- Evaluacion de estrategias de recuperacion iterativa: al ser un modelo pequeno y determinista, permite medir el impacto de la seleccion del siguiente documento aislado del modelo generador.
- Despliegue en entornos con recursos limitados: su tamano permite ejecutarlo en una unica GPU de consumo o incluso en CPU con cuantizacion, aunque el repo no distribuya pesos cuantizados.
- Prototipado rapido de asistentes documentales en japones: integrado con transformers, se puede montar un bucle de dos saltos en pocas lineas de codigo.

## Benchmarks y rendimiento

La model card solo reporta la puntuacion final del concurso para la combinacion de este modelo con el de respuesta: 0.7309. No se desglosan metricas por componente ni se publican resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar.

| Metrica | Resultado |
|---|---|
| Puntuacion final del concurso (sistema completo, hop2 + respuesta) | 0.7309 |
| Metricas individuales del modelo de salto | no disponible |
| Benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,7 GB solo para pesos (873 millones de parametros), mas overhead de activaciones y cache KV; en la practica, entre 2 y 3 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,9 GB para pesos; en 4 bits, unos 0,5 GB. El repositorio no incluye pesos GGUF, por lo que habria que generarlos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes. Tambien cabe en CPU para inferencia por lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas.
- Opciones de despliegue: transformers (libreria declarada en la model card); llama.cpp, Ollama o vLLM requeririan conversion previa a GGUF o verificacion de soporte de la arquitectura qwen3_5, no confirmada en la informacion disponible.
- Latencia y throughput estimados: no disponible; al usar decodificacion voraz y salidas de pocos tokens (un nombre de articulo), la latencia esperada es baja, pero no se publican mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada. La comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-rag-hop2 | 873.438.784 | no disponible | Hop prediction en RAG japones | Apache-2.0 | Hugging Face (70 descargas) |
| Qwen/Qwen3.5-0.8B (base) | no disponible | no disponible | Modelo generalista multimodal | Apache-2.0 | Hugging Face |
| chuckb10/qwen3.5-0.8b-rag-sft | no disponible | no disponible | Generacion de respuesta en el mismo pipeline | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo no responde preguntas: solo emite un nombre de articulo o "なし". Usarlo fuera de ese rol produce salidas sin sentido.
- Esta entrenado exclusivamente en japones; su rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera deficiente.
- El ajuste se hizo con entre 1.042 y 1.800 ejemplos, un volumen muy reducido que limita la generalizacion a dominios distintos de Wikipedia y a preguntas fuera de la distribucion de JEMHopQA y auto-wiki-qa.
- Depende de un formato de prompt fijo y de documentos truncados a 600 caracteres; desviarse de ese formato degrada la salida.
- Riesgo de alucinacion de nombres de articulo: el modelo puede inventar entidades que no existen en el indice, lo que provoca recuperaciones vacias en la segunda etapa.
- No se han publicado evaluaciones de sesgo; al derivar de Wikipedia japonesa, puede heredar sesgos de cobertura y de redaccion de esa fuente.
- La licencia Apache-2.0 del modelo no cubre los datos de entrenamiento subyacentes (JEMHopQA, auto-wiki-qa, JSQuAD/JGLUE y fragmentos del concurso), que estan bajo CC BY-SA 4.0 y exigen atribucion y compartir igual en obras derivadas.
- El repositorio ocupa 3,5 GB pese a los 873 millones de parametros, probablemente por incluir artefactos adicionales; conviene revisar los archivos antes de descargarlo.
- No hay garantia de soporte en vLLM, llama.cpp u Ollama para la arquitectura qwen3_5; la unica via confirmada es transformers.
- El modelo tiene 0 likes y 70 descargas, por lo que no cuenta con validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chuckb10/qwen3.5-0.8b-rag-hop2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo de respuesta del mismo pipeline: https://huggingface.co/chuckb10/qwen3.5-0.8b-rag-sft
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JSQuAD / JGLUE v1.3: https://github.com/yahoojapan/JGLUE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
