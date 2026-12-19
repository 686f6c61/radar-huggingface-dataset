# JonaszPotoniec/gemma-4-E2B-dowcipy-pl

## Resumen

Gemma 4 E2B – Polish jokes from tags es un ajuste fino completo del modelo base google/gemma-4-E2B, realizado por el usuario JonaszPotoniec, especializado en la generacion de chistes en polaco a partir de una lista de etiquetas tematicas. El modelo parte de una arquitectura multimodal de Google (etiquetada como gemma4, con torres de vision y audio) y ha sido reentrenado en dos fases sobre datos en polaco: primero con un corpus de historias anonimas y despues con un conjunto de 9.280 chistes etiquetados.

El interes de esta ficha es doble: por un lado, documenta un caso real de ajuste fino completo (no LoRA) de un modelo de aproximadamente 5.100 millones de parametros totales en hardware de consumo (4x RTX 5090 con FSDP); por otro, muestra las limitaciones practicas de usar un modelo de 2B parametros activos para una tarea creativa y culturalmente dependiente como el humor. El propio autor advierte de que se trata de un experimento, no de un producto, y de que los chistes generados suelen respetar la forma y las etiquetas pero fallan en el remate.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con la libreria transformers. No dispone de plantilla de chat: requiere un formato de prompt plano especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta gemma4; incluye torres de vision y audio congeladas durante el ajuste) |
| Parametros totales | 5.104.297.539 (segun metadatos del Hub); 2.280 millones entrenados en el ajuste |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de la model card usa bfloat16) |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache 2.0 (siguiendo la licencia Gemma 4 del modelo base) |
| Formato de pesos | safetensors (tamano del repositorio: 10,2 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-4-E2B, un transformer multimodal con torres de vision y audio y una tabla de embeddings por capa (`embed_tokens_per_layer`, 2.35B parametros). Durante el ajuste fino se congelaron las torres de vision y audio y esa tabla de embeddings por capa para ajustarse a la memoria disponible; se entrenaron todas las capas del decodificador de texto y los embeddings principales del tokenizador, lo que suma 2.28B parametros entrenables. El ajuste se hizo en dos etapas, ambas con ajuste fino completo (sin LoRA) sobre 4x RTX 5090 con FSDP:

| | Preentrenamiento continuado | Ajuste fino de chistes |
|---|---|---|
| Datos | anonimowe-polish-stories: 27,5k historias, 9,6M tokens | dowcipy-polish-jokes-tagged: 9.280 chistes tras deduplicacion |
| Epocas | 1 (empaquetado, 2048 tokens) | 2 |
| Learning rate | 2e-5, coseno | 1e-5, coseno |
| Batch global | 64 x 2048 tokens | 64 chistes |
| Loss final de evaluacion | 2.15 | 2.03 |

Dos decisiones tecnicas destacables: la loss se calcula solo sobre el chiste y no sobre las etiquetas, y cada chiste pondera su loss segun su valoracion en la comunidad de origen (intervalo de confianza de Wilson sobre votos positivos y negativos, convertido a percentil, con pesos lineales de 0,25 a 1,75, de modo que los mejores chistes cuentan 7 veces mas que los peores). Ademas, se elimino la etiqueta `absurd` de las entradas porque el etiquetador la asignaba al 83% de los chistes. No se reporta el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en polaco con formato de chiste: dialogos, estructuras tipo "Przychodzi kon do...", "buena y mala noticia", puk-puk y one-liners.
- Condicionamiento por etiquetas: acepta una lista libre de palabras o frases en polaco (minusculas, nominativo), como jasio, szkola, blondynka, tesciowa, lekarz, baca, polityka, gra slow, czarny humor o suchar.
- Reproduccion de la forma estructural del chiste polaco, aunque el remate suele carecer de sentido segun el propio autor.
- No dispone de plantilla de chat: el prompt debe seguir el formato plano `Tagi: ...` / `Dowcip:`.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.
- Aunque el modelo base es multimodal (image-text-to-text), las torres de vision y audio quedaron congeladas y la model card no documenta capacidades multimodales tras el ajuste.

## Casos de uso

- Generacion de chistes por tematica para aplicaciones de entretenimiento en polaco: el modelo recibe una lista de etiquetas y produce un chiste en el formato aprendido; es adecuado para prototipos y demos, no para produccion sin revision humana.
- Estudio de ajuste fino completo en hardware de consumo: sirve como referencia reproducible de un pipeline de dos fases (preentrenamiento continuado y ajuste fino) con FSDP sobre 4x RTX 5090 y pesos ponderados por valoracion.
- Investigacion sobre humor y modelos pequenos: permite analizar hasta que punto un modelo de 2B parametros activos captura la estructura frente al remate de un chiste, con la advertencia del autor de que "un modelo de 2B no entiende realmente el humor".
- Generacion de borradores para curaduria humana: un editor puede usar el modelo para producir candidatos a partir de etiquetas y descartar los remates sin sentido, aprovechando la velocidad de un modelo pequeno.
- Experimentos de condicionamiento por etiquetas: el formato libre de etiquetas permite medir la adherencia del modelo a temas concretos (por ejemplo, comparar `lekarz, pacjent` frente a `baca, turysta`).
- Docencia y divulgacion tecnica: como ejemplo de las diferencias entre ajuste fino completo y LoRA, y de como la ponderacion de la loss por calidad de los datos afecta al resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la loss de evaluacion final de las dos fases de entrenamiento (2.15 en el preentrenamiento continuado y 2.03 en el ajuste fino de chistes), que no son comparables con metricas estandar como MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 10,2 GB y el ejemplo oficial carga el modelo en bfloat16 con `device_map="auto"`, lo que sugiere un requisito del orden de 10-11 GB en bfloat16 solo para pesos, mas el overhead de activaciones y cache.
- GPU recomendadas: no disponible en la documentacion; el entrenamiento se realizo en 4x RTX 5090, lo que indica que el modelo cabe en GPU de consumo de gama alta para ajuste fino distribuido.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 12 GB o mas en bfloat16, aunque no se documenta una tabla de requisitos por cuantizacion.
- Opciones de despliegue: transformers (unico metodo documentado en la model card, con `AutoTokenizer` y `AutoModelForCausalLM`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el repositorio no publica pesos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de alternativas comparables en la informacion proporcionada. Como referencia estructural, el unico punto de comparacion documentado es el modelo base google/gemma-4-E2B, del que este ajuste hereda arquitectura, licencia y aproximadamente 5.100 millones de parametros totales, pero no se han publicado metricas que permitan comparar su calidad en generacion de chistes con otros modelos.

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| JonaszPotoniec/gemma-4-E2B-dowcipy-pl | 5.104.297.539 | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| google/gemma-4-E2B (base) | no disponible | no disponible | Gemma 4 license | Hugging Face |
| Alternativas de generacion de chistes en polaco | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los chistes de entrenamiento no fueron curados: el modelo puede producir salidas ofensivas, vulgares o simplemente sin gracia, segun advierte el propio autor.
- Alta probabilidad de remates sin sentido: el modelo aprende bien la forma del chiste y respeta las etiquetas, pero las punchlines suelen fallar; es un experimento, no un producto.
- Riesgo de alucinacion estructural: al ser un modelo de 2B parametros activos, no "entiende" el humor y puede generar asociaciones incoherentes entre etiquetas y contenido.
- Sin plantilla de chat: usar formatos conversacionales estandar puede degradar la calidad; es obligatorio el formato plano `Tagi: ...` / `Dowcip:`.
- Idioma limitado al polaco; no se documenta soporte multilingue tras el ajuste.
- Las torres de vision y audio estan congeladas y no se documenta su uso tras el ajuste.
- Restricciones de licencia: Apache 2.0 con enlace a la licencia Gemma 4 del modelo base; conviene revisar los terminos de la licencia Gemma 4 antes de uso comercial.
- Procedencia de los datos: los chistes provienen de la comunidad de jeja.pl, lo que puede introducir sesgos y contenido no apto para todos los publicos.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de redactar esta ficha, por lo que no hay evidencia de uso en produccion ni validacion externa.
- No se han publicado benchmarks estandar, por lo que no es posible comparar su rendimiento con alternativas de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JonaszPotoniec/gemma-4-E2B-dowcipy-pl
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset de historias: https://huggingface.co/datasets/JonaszPotoniec/anonimowe-polish-stories
- Dataset de chistes etiquetados: https://huggingface.co/datasets/JonaszPotoniec/dowcipy-polish-jokes-tagged
- Origen de los chistes: https://dowcipy.jeja.pl/
