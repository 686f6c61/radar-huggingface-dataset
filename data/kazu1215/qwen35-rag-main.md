# kazu1215/qwen35-rag-main

## Resumen

kazu1215/qwen35-rag-main es un ajuste fino del modelo Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 853 millones de parametros, entrenado mediante LoRA e integrado de vuelta en el modelo base. Lo publica el usuario kazu1215 en Hugging Face como un modelo orientado a tareas de generacion aumentada por recuperacion (RAG) en japones, entrenado con pares pregunta-respuesta derivados de JSQuAD y JEMHopQA a los que se anadio, de forma mecanica, la documentacion recuperada por el mismo sistema de busqueda usado en produccion.

Su relevancia practica es acotada pero clara: demuestra un flujo completo de adaptacion de un modelo pequeno (menos de 1000 millones de parametros) a un dominio RAG concreto, con datos abiertos y una licencia compatible (CC BY-SA 4.0), de modo que otros equipos pueden reproducir la pipeline o reutilizarlo como componente barato de un sistema de preguntas y respuestas sobre documentacion. El repositorio pesa 6,8 GB, un tamano llamativamente grande para 853 millones de parametros en pesos completos en bf16/fp16 (que rondarian 1,7 GB), lo que sugiere que contiene artefactos adicionales de entrenamiento o cuantizaciones, pero la informacion disponible no detalla su composicion.

No hay resultados de evaluacion, descripcion de arquitectura interna ni datos sobre el proceso de entrenamiento (tokens, epocas, hiperparametros) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tags del Hub: safetensors, qwen3_5); detalles internos no disponibles |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (los datasets de entrenamiento son en japones) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen3.5-0.8B, un transformer denso de 0,853 mil millones de parametros. Sobre ese base se aplico un ajuste fino con LoRA (low-rank adaptation) y posteriormente se fusionaron los adaptadores con los pesos del modelo original para producir un checkpoint unico en safetensors. La model card no especifica rango, modulos objetivo del LoRA, epocas, tasa de aprendizaje ni composicion exacta del corpus, por lo que estos detalles no estan disponibles.

Los datos de entrenamiento son el elemento mas destacado de la ficha: se construyeron mecanica y automaticamente a partir de las preguntas de JSQuAD (obtenido via JGLUE) y JEMHopQA (corpus ver 1.2, repositorio aiishii/JEMHopQA), ambas con licencia CC BY-SA 4.0. Para cada pregunta se anadio la documentacion recuperada por el mismo sistema de busqueda que se usa en produccion, y se selecciono como contexto la documentacion que contenia la cadena de respuesta. Es decir, el modelo se entrena para responder preguntas extractivas sobre pasajes recuperados, alineando la distribucion de entrenamiento con la del despliegue real. No se menciona RLHF, DPO ni una fase de instruction tuning independiente de este proceso.

## Capacidades

- Generacion de texto en japones orientada a responder preguntas sobre contexto recuperado (grounded generation).
- Respuesta extractiva a partir de pasajes que contienen la evidencia, el formato exacto con el que se construyo el conjunto de entrenamiento.
- Manejo de preguntas de distintos niveles de complejidad, ya que se usan tanto JSQuAD (preguntas sobre un unico documento) como JEMHopQA (preguntas multihop).
- Adaptado a la distribucion de pasajes que devuelve un indice de busqueda concreto, por lo que puede integrarse mejor en ese pipeline que en otros.
- Tool calling y function calling: no disponible.
- Razonamiento multi-paso agente: no disponible.
- Capacidades multilingues: no disponibles (el entrenamiento se limita a japones).
- Modo de razonamiento, vision o audio: no disponibles.

## Casos de uso

- Preguntas y respuestas sobre documentacion interna en japones: el modelo recibe como contexto los pasajes devueltos por un motor de busqueda y se ha entrenado especificamente con ese formato, por lo que puede usarse como generador de respuestas grounded con 853 millones de parametros y coste de inferencia muy bajo.
- Pipeline RAG de extremo a extremo con control de citas: al haberse entrenado con pasajes etiquetados mecanicamente como "documentacion que contiene la respuesta", el modelo tiende a apoyarse en el contexto recuperado; es util para generar respuestas extractivas con el pasaje citado en un sistema de soporte documental.
- Clasificacion de FAQ sobre corpus fijo: para conjuntos de preguntas conocidas sobre JSQuAD o JEMHopQA, el ajuste permite respuestas directas sin necesidad de un modelo mayor y, al estar registrado con licencia CC BY-SA 4.0, se puede integrar en publicaciones derivadas manteniendo la misma licencia.
- Asistente de busqueda para catálogos y documentacion tecnica en japonés: el modelo puede recibir los 3-5 fragmentos top-k de un retriever y producir una respuesta concisa en un nodo con poca VRAM.
- Base para experimentos academicos sobre RAG: sirve como punto de partida reproducible (arquitectura Qwen3.5-0.8B, datos publicos JGLUE/JEMHopQA, licencia permisiva) para comparar estrategias de recuperacion sobre un modelo pequeno.
- Proteccion de datos sensibles en entornos locales: al ser un modelo de 0,85B, se puede ejecutar en una workstation sin GPU dedicada (via llama.cpp u Ollama una vez convertido) y procesar documentos con restricciones de confidencialidad.
- Generacion de respuestas para motores de QA en intranet japoneses: la alineacion con un retriever concreto reduce la brecha entre entrenamiento y despliegue frente a usar el base Qwen3.5-0.8B sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: ~1,7 GB de pesos mas overhead de activaciones (orientativamente 3-4 GB en ventanas moderadas).
- Cuantizacion de 8 bits: ~1 GB; de 4 bits: ~0,5-0,7 GB.
- GPU recomendadas: RTX 3060 (12 GB), RTX 4060 Ti, RTX 4090; también cabria en A10/L4 si se quiere mayor throughput. El modelo cabe en cualquier GPU consumer reciente con 8 GB o mas, e incluso en integradas con 8 GB de memoria compartida en cuantizacion 4 bits.
- Opciones de despliegue: vLLM o TGI para servido en GPU; llama.cpp u Ollama para CPU o consumer GPU tras conversion a GGUF; tambien es posible cargarlo con la libreria transformers de Hugging Face.
- Con 853 millones de parametros, el throughput esperado es alto (decenas a cientos de tokens por segundo en GPU consumer) y la latencia de primera respuesta es baja, pero no hay cifras medidas publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| kazu1215/qwen35-rag-main | 852.985.920 | no disponible | CC BY-SA 4.0 | Ajuste LoRA para RAG en japones sobre Qwen3.5-0.8B |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | no disponible | Modelo generalista sin ajuste a un retriever concreto |
| Otros modelos RAG pequeños en japones | no disponible | no disponible | no disponible | no disponible |

Datos comparativos de rendimiento frente a modelos similares: no disponibles.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente en japones (datasets JSQuAD y JEMHopQA), por lo que los idiomas de salida y la calidad fuera del japones no estan garantizados.
- Es probable que responda restringiendose a la distribucion de pasajes de un retriever concreto usado en produccion; fuera de ese entorno puede degradarse el estilo de respuesta o la capacidad de citar correctamente.
- Posible sesgo de "contexto presente": al haberse construido las respuestas a partir de pasajes que contienen la respuesta, el modelo puede verse sesgado hacia responder incluso cuando el contexto recuperado no contiene la evidencia (riesgo de alucinacion en entornos RAG).
- Licencia CC BY-SA 4.0: cualquier obra derivada debe compartirse bajo la misma licencia y con atribucion, lo que puede ser incompatible con productos propietarios.
- El modelo base Qwen/Qwen3.5-0.8B no tiene licencia indicada en la informacion disponible; conviene revisar la licencia del base antes de uso comercial.
- El repositorio de 6,8 GB es desproporcionado para 853 millones de parametros, por lo que conviene inspeccionar los archivos incluidos antes de descargar.
- No hay evaluacion publicada: no existen garantias cuantificadas de calidad frente al modelo base.
- Riesgo de sobreajuste a los datasets JSQuAD y JEMHopQA; el comportamiento en dominios distintos no ha sido medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kazu1215/qwen35-rag-main
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset JEMHopQA (aiishii/JEMHopQA, corpus ver 1.2): https://huggingface.co/datasets/aiishii/JEMHopQA
- JGLUE (incluye JSQuAD): https://github.com/yahoojapan/JGLUE
- No se han encontrado otros enlaces (paper, blog, demo o repositorio del adaptador) en la informacion disponible.
