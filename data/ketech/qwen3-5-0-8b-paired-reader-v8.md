# Ketech/qwen3.5-0.8b-paired-reader-v8

## Resumen

Ketech/qwen3.5-0.8b-paired-reader-v8 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B, desarrollado por el usuario Ketech y publicado en Hugging Face. Se trata de un "reader" especializado en RAG multi-salto (multi-hop RAG), es decir, un modelo entrenado para leer varios pasajes recuperados y responder preguntas que requieren combinar informacion de mas de un documento. El pipeline declarado es image-text-to-text, heredado del modelo base multimodal Qwen3.5-0.8B.

El modelo tiene 852.985.920 parametros (aproximadamente 0,85 mil millones) y un tamano de repositorio de 1,7 GB en formato safetensors. Su entrenamiento se ha realizado sobre salidas de recuperacion "classifier-free v8_bridge_v2" y sobre un conjunto de datasets japoneses de control de calidad y comprension lectora (JEMHopQA, JaQuAD, JSQuAD/JGLUE, NIILC QA, auto-wiki-qa y fragmentos de Wikipedia en japones), lo que sugiere un enfoque fuertemente orientado al idioma japones.

Es relevante ahora porque los modelos pequenos especializados en tareas concretas de lectura y razonamiento sobre documentos permiten desplegar pipelines RAG en hardware modesto, con costes reducidos y sin depender de APIs externas. La licencia cc-by-sa-4.0 impone condiciones de comparticion igual para usos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-0.8B |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los datasets de entrenamiento son mayoritariamente en japones) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17), un transformer multimodal de aproximadamente 0,85 mil millones de parametros con capacidad image-text-to-text. El fine-tune conserva esa arquitectura y anade un entrenamiento especifico como "paired multi-hop RAG reader": el modelo recibe pares de pasajes recuperados y debe producir respuestas que integren informacion de ambos.

Los datos de entrenamiento son mayoritariamente japoneses y de licencia CC BY-SA: JEMHopQA (preguntas multi-salto), JaQuAD (comprension lectora sobre Wikipedia japonesa), JSQuAD/JGLUE, NIILC QA, auto-wiki-qa (con cadenas de QA de 2 saltos generadas con Qwen3.5-0.8B y filtradas) y fragmentos de Wikipedia en japones. No se especifican el numero total de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que las salidas de recuperacion empleadas son "classifier-free v8_bridge_v2", un detalle del pipeline de recuperacion del autor que no se documenta en detalle.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre pasajes recuperados (lectura extractiva y generativa).
- Razonamiento multi-salto: combinar informacion de varios documentos para responder.
- Procesamiento image-text-to-text heredado del modelo base (entrada de imagenes junto a texto).
- Conversacional: el tag conversational indica soporte de dialogos multi-turno.
- Capacidades multilingues: no documentadas; el entrenamiento esta centrado en japones.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explicita, aunque la tarea de multi-hop RAG implica cierto razonamiento encadenado.
- Modo thinking: no documentado.

## Casos de uso

- RAG multi-salto sobre documentacion tecnica en japones: el modelo lee dos o mas pasajes recuperados y sintetiza una respuesta que requiere cruzar informacion, adecuado por su entrenamiento especifico en pares de pasajes.
- Atencion al cliente sobre bases de conocimiento japonesas: puede gestionar conversaciones multi-turno citando informacion de varios articulos de ayuda.
- Busqueda documental en entornos con hardware limitado: sus 0,85 mil millones de parametros permiten desplegarlo en una sola GPU consumer, reduciendo costes frente a modelos de mayor tamano.
- Extraccion de respuestas en pipelines de QA sobre Wikipedia japonesa: entrenado con JaQuAD y JSQuAD, encaja en tareas de comprension lectora sobre articulos enciclopedicos.
- Verificacion de hechos con multiples fuentes: al combinar pasajes recuperados, puede contrastar afirmaciones presentes en distintos documentos.
- Prototipado de asistentes multimodales: el pipeline image-text-to-text permite experimentar con entradas que combinan imagen y texto en un modelo pequeno.
- Investigacion academica sobre RAG multi-salto: util como baseline ligero para comparar estrategias de recuperacion y lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 3 y 5 GB dependiendo de la longitud de contexto y el batch.
- En cuantizacion de 8 bits: alrededor de 1 GB de pesos; en 4 bits, en torno a 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; tambien cabe en GPUs de gama baja con 6-8 GB.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 6 GB o mas.
- Opciones de despliegue: al ser un modelo multimodal con arquitectura qwen3_5, se puede servir con frameworks compatibles con transformers y, previsiblemente, con vLLM o TGI si soportan la arquitectura; llama.cpp/Ollama requeririan conversion a GGUF, no confirmada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Ketech/qwen3.5-0.8b-paired-reader-v8 | 852.985.920 | no disponible | cc-by-sa-4.0 | Reader RAG multi-salto (japones) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 mil millones | no disponible | Apache-2.0 | Modelo multimodal generalista |
| Otros readers RAG pequenos (p. ej. variantes de Qwen2.5-0.5B/1.5B) | 0,5-1,5 mil millones | variable | variable | QA / lectura sobre pasajes |

El modelo base Qwen3.5-0.8B es la referencia directa: comparte arquitectura y tamano, pero el fine-tune esta especializado en lectura multi-salto y tiene licencia mas restrictiva (cc-by-sa-4.0 frente a Apache-2.0). No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse con datasets japoneses de Wikipedia puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; al ser un reader, puede inventar respuestas si los pasajes recuperados no contienen la informacion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y el entrenamiento esta centrado en japones, por lo que el rendimiento en castellano u otros idiomas es incierto.
- Restricciones de licencia: cc-by-sa-4.0 obliga a compartir bajo la misma licencia las obras derivadas y a atribuir; no es apta para uso comercial cerrado sin cumplir estas condiciones. El modelo base es Apache-2.0, pero el fine-tune cambia la licencia.
- Caveats para produccion: solo 10 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados; debe validarse exhaustivamente antes de usarlo en entornos reales. La model card no detalla el pipeline de recuperacion "v8_bridge_v2", lo que dificulta reproducir el entorno de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Ketech/qwen3.5-0.8b-paired-reader-v8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
