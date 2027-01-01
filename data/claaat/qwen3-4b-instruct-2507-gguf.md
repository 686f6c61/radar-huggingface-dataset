# claaat/Qwen3-4B-Instruct-2507-GGUF

## Resumen

`claaat/Qwen3-4B-Instruct-2507-GGUF` es una coleccion de cuantizaciones GGUF del modelo Qwen3-4B-Instruct-2507 de Qwen (Alibaba), publicada por el usuario claaat para su uso en llama.cpp, Ollama y LM Studio. El modelo base es un transformer de 4.022.468.096 parametros orientado a generacion de texto conversacional, y esta ficha describe los archivos cuantizados derivados, no el modelo original.

La relevancia de esta publicacion radica en su enfoque metodologico: el autor ha generado las cuantizaciones con una importance matrix propia y ha medido la distancia (divergencia KL) de cada archivo respecto al modelo original en un conjunto de 20.440 tokens. Segun los datos del autor, su Q4_K_M obtiene una distancia de 0,0210 frente a 0,0265 del Q4_K_M de unsloth, con el mismo tamano (2,50 GB), y una coincidencia del 93,9 % en la siguiente palabra.

El paquete incluye cinco tamanos de cuantizacion (Q3_K_M, Q4_K_M, Q5_K_M, Q6_K y Q8_0) con ficheros de entre 2,08 GB y 4,28 GB, lo que permite desplegar el modelo en GPU de consumo y en CPU con llama.cpp. El repositorio ocupa 15,0 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-4B-Instruct-2507; detalles de arquitectura del modelo original no disponibles) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | no disponibles en los metadatos; el conjunto de evaluacion incluye preguntas y respuestas en 7 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo original) |

## Arquitectura y entrenamiento

Esta publicacion no entrena un modelo nuevo: es una recuantizacion del modelo Qwen/Qwen3-4B-Instruct-2507. Los archivos se generaron con llama.cpp (build b13865) aplicando una importance matrix para todos los tamanos inferiores a Q8_0. Segun el autor, para los tamanos de la tabla se midio el dano de cada matriz y se asignaron mas bits a los tensores sensibles, en lugar de usar la mezcla estandar de llama.cpp.

La evaluacion de la cuantizacion se realizo sobre 20.440 tokens compuestos por articulos de Wikipedia, preguntas y respuestas en 7 idiomas, instrucciones en ingles y tareas de Python. La metrica empleada es la divergencia KL respecto al modelo original (menor es mejor) y el porcentaje de coincidencia en la siguiente palabra. No se proporcionan datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en modo instruct (pipeline `text-generation`, etiqueta `conversational`).
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- Ejecucion local mediante llama.cpp, Ollama y LM Studio.
- Capacidades multilingues inferidas del conjunto de evaluacion (preguntas y respuestas en 7 idiomas), aunque la lista oficial de idiomas no esta disponible.
- Soporte de tool calling, agentes, modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: con el archivo Q4_K_M (2,50 GB) el modelo cabe en GPU de consumo de 6-8 GB de VRAM y permite un chatbot privado sin conexion mediante llama.cpp u Ollama.
- Prototipado rapido en portatiles: el Q3_K_M (2,08 GB) permite ejecutar el modelo en CPU con llama.cpp para pruebas de prompts y evaluacion de calidad antes de escalar a un despliegue mayor.
- Generacion de codigo asistida en editor: el conjunto de evaluacion del autor incluye tareas de Python y el modelo base es de tipo instruct, por lo que es adecuado para autocompletado y explicacion de codigo en herramientas locales tipo LM Studio.
- Traduccion y respuesta multilingue: el autor evaluo el modelo con preguntas y respuestas en 7 idiomas, lo que sugiere un uso razonable en tareas de traduccion y atencion multilingue de baja latencia.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache-2.0 del modelo base permite uso comercial sin restricciones adicionales, lo que facilita su integracion en productos internos.
- Evaluacion comparativa de cuantizaciones: los datos de distancia KL y coincidencia de siguiente palabra publicados por el autor permiten elegir el tamano de cuantizacion segun la perdida de calidad aceptable en un pipeline concreto.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion respecto al modelo original (divergencia KL, menor es mejor; y porcentaje de coincidencia en la siguiente palabra) sobre 20.440 tokens:

| Archivo | Tamano | Distancia al original | Misma siguiente palabra |
|---|---|---|---|
| Qwen3-4B-Instruct-2507-Q3_K_M.gguf | 2,08 GB | 0,0519 | 90,5 % |
| Qwen3-4B-Instruct-2507-Q4_K_M.gguf | 2,50 GB | 0,0210 | 93,9 % |
| Qwen3-4B-Instruct-2507-Q5_K_M.gguf | 2,89 GB | 0,0096 | 95,8 % |
| Qwen3-4B-Instruct-2507-Q6_K.gguf | 3,31 GB | 0,0047 | 97,2 % |
| Qwen3-4B-Instruct-2507-Q8_0.gguf | 4,28 GB | 0,0009 | 98,6 % |

Comparativa con la mezcla estandar de llama.cpp (misma importance matrix, mismo tamano aproximado):

| Tamano | Archivo del autor | Mezcla estandar |
|---|---|---|
| Q3_K_M | 0,0519 | 0,0877 |
| Q4_K_M | 0,0210 | 0,0257 |
| Q5_K_M | 0,0096 | 0,0105 |
| Q6_K | 0,0047 | 0,0065 |

Comparativa con las cuantizaciones de unsloth/Qwen3-4B-Instruct-2507-GGUF, medidas en los mismos 20.440 tokens:

| Archivo | Tamano | Distancia al original | Misma siguiente palabra |
|---|---|---|---|
| Qwen3-4B-Instruct-2507-Q3_K_M.gguf | 2,08 GB | 0,0900 | 87,8 % |
| Qwen3-4B-Instruct-2507-Q4_K_M.gguf | 2,50 GB | 0,0265 | 93,4 % |
| Qwen3-4B-Instruct-2507-UD-Q4_K_XL.gguf | 2,55 GB | 0,0236 | 93,7 % |
| Qwen3-4B-Instruct-2507-Q5_K_M.gguf | 2,89 GB | 0,0104 | 95,5 % |
| Qwen3-4B-Instruct-2507-Q6_K.gguf | 3,31 GB | 0,0065 | 96,2 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (carga completa en GPU): aproximadamente 2,5-3 GB para Q3_K_M, 3-3,5 GB para Q4_K_M, 3,5-4 GB para Q5_K_M, 4-4,5 GB para Q6_K y 5-5,5 GB para Q8_0, considerando el peso del archivo mas la cache KV y overhead de llama.cpp (valores estimados; el autor no publica mediciones).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para los tamanos Q3_K_M a Q5_K_M; RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 24 GB, A100 40/80 GB y H100 80 GB son compatibles; las GPU de datacenter permiten ademas cargar varias instancias en paralelo.
- Cabe en GPU de consumo: si, en RTX 3060 o superiores para Q3-Q5; el Q8_0 requiere 8 GB o mas.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf claaat/Qwen3-4B-Instruct-2507-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/claaat/Qwen3-4B-Instruct-2507-GGUF:Q4_K_M`), LM Studio (buscar `claaat/Qwen3-4B-Instruct-2507-GGUF`) y servidores compatibles con GGUF. vLLM y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponible; el autor indica explicitamente que no midio velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Distancia KL (Q4_K_M) | Disponibilidad |
|---|---|---|---|---|---|
| claaat/Qwen3-4B-Instruct-2507-GGUF | 4.022.468.096 | no disponible | Apache-2.0 | 0,0210 | Hugging Face (0 descargas, 0 likes) |
| unsloth/Qwen3-4B-Instruct-2507-GGUF | 4.022.468.096 (modelo base) | no disponible | Apache-2.0 | 0,0265 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (original) | 4.022.468.096 | no disponible | Apache-2.0 | 0 (referencia) | Hugging Face |

Las tres opciones comparten el mismo modelo base y licencia; la diferencia esta en el formato (GGUF cuantizado frente a safetensors) y en la fidelidad de la cuantizacion. No se dispone de datos de comparacion con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- La metrica de distancia KL mide la fidelidad respecto al original, no la calidad de las respuestas; no debe interpretarse como una evaluacion de rendimiento.
- El autor no ha medido velocidad de inferencia ni comportamiento con textos largos; el rendimiento real en produccion puede diferir del modelo original.
- Solo texto: no hay archivos para imagenes ni audio.
- Los textos publicos de evaluacion del autor podrian haber sido vistos por el modelo durante su entrenamiento, lo que afectaria a la validez de las metricas.
- Es una publicacion no oficial de terceros; no existe aval de los autores originales de Qwen3.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las restricciones de la licencia del modelo original por si existieran condiciones adicionales no reflejadas en el README.
- Los metadatos del Hub no listan idiomas soportados; la cobertura multilingue solo esta sugerida por el conjunto de evaluacion.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/claaat/Qwen3-4B-Instruct-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cuantizaciones alternativas de unsloth: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF
