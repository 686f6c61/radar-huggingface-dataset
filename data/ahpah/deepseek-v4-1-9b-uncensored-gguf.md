# ahpah/DeepSeek-V4.1-9B-Uncensored-GGUF

## Resumen

DeepSeek-V4.1-9B-Uncensored-GGUF es un modelo de generacion de texto experimental publicado por el usuario ahpah en Hugging Face, que pese a su nombre no es un modelo oficial de DeepSeek. Se trata de un hibrido independiente construido sobre Qwen3.5: el decodificador, los 32 bloques transformer, el tokenizador y la plantilla de chat provienen de Qwen3.5-9B-Uncensored-HauhauCS-Aggressive, mientras que DeepSeek-V4.1-Flash-1214 solo aporto pesos proyectados de embedding y de salida. No contiene expertos ni capas de atencion de DeepSeek.

El modelo tiene 8.953.803.264 parametros y se distribuye en formato GGUF cuantizado Q8_0 (9,5 GB), orientado a inferencia local con llama.cpp. Su rasgo diferencial es un ajuste mediante aprendizaje por refuerzo (RL) con recompensas verificables que congela el transformer y entrena unicamente 14 filas de la matriz de salida (57.344 valores de peso) para los tokens Yes, No, True, False y los digitos 0-9.

Es relevante ahora como ejemplo de experimento reproducible de RL de bajo coste sobre un modelo ya entrenado, con metricas publicadas y codigo de entrenamiento incluido, aunque su alcance es muy limitado y sus resultados solo cubren tareas sinteticas de respuesta corta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido basado en Qwen3.5 (32 bloques transformer, decodificador Qwen3.5) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa -c 4096) |
| Tipos de cuantizacion | Q8_0 (unica publicada en el repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con aviso MIT para las contribuciones de DeepSeek) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido de 32 bloques heredado integramente de Qwen3.5-9B-Uncensored-HauhauCS-Aggressive (Q8_0). Sobre esa base se injertaron pesos proyectados procedentes de DeepSeek-V4.1-Flash-1214: 81.920 filas de sus matrices de embedding y de salida, de las que solo se descargaron 1.677.721.600 bytes por rangos. La transferencia se realizo con dos mapas de regresion ridge de 5.120 a 4.096 dimensiones, usando cadenas de tokens compartidas como anclas y 6.144 tokens objetivo elegidos por frecuencia en Magicoder y GSM8K; se consideraron 256 direcciones ordenadas por energia de senal y alineacion, con un umbral de desacuerdo de 0,24 desviaciones tipicas. Esto modifico 546.240 coordenadas de entrada y 719.467 de salida antes de la recuantizacion y el RL.

El entrenamiento por refuerzo optimizo una politica de un paso con recompensas verificables: el transformer permanece congelado y solo se entrenan 14 filas de salida (57.344 valores) para Yes, No, True, False y los digitos 0-9. El generador produjo 1.800 prompts de entrenamiento, 300 de validacion y 600 de test; el colector cacheo estados ocultos finales y logits, agrupando el resto de tokens en una accion de logit fijo mediante log-sum-exp con recompensa cero. A temperatura 1 se muestrearon 32 acciones por prompt y ronda, con recompensa 1 para respuestas exactas y 0 en el resto, estandarizacion de recompensas por grupo, dos pasos de gradiente de politica recortados por ronda (clip 0,2, penalizacion KL 0,05, penalizacion L2 y tope de norma relativa de fila del 10% antes de cuantizar). La ejecucion final uso Adam a 0,000035 durante 160 rondas, con actualizaciones Q8_0 simuladas cada cinco rondas en validacion; se selecciono la ronda 70 (190/300 frente a 181/300 iniciales) antes de evaluar el GGUF exportado. Un primer intento exploratorio con temperatura y tasa de aprendizaje mas altas no supero la linea base de validacion.

## Capacidades

- Generacion de texto conversacional mediante plantilla de chat Qwen3.5 (con etiquetas think y opcion de desactivar el razonamiento).
- Razonamiento logico acotado: implicacion logica y comparaciones decimales, donde el RL produjo las mayores mejoras.
- Evaluacion de expresiones booleanas y bucles en Python en tareas sinteticas de respuesta corta.
- Soporte de llama.cpp con Jinja para plantillas y razonamiento desactivable (--reasoning off).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision o audio: no documentados en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de RL de bajo coste: el modelo sirve como banco de pruebas reproducible para estudiar como afecta el ajuste de 14 filas de salida a tareas de clasificacion booleana y numerica, con codigo de entrenamiento y metricas incluidas.
- Investigacion sobre transferencia de pesos entre modelos: los scripts de proyeccion ridge y el manifiesto con hashes SHA-256 permiten replicar el injerto de embeddings y matriz de salida desde DeepSeek-V4.1-Flash a una base Qwen3.5.
- Inferencia local en GPU de consumo: con 9,5 GB en Q8_0 y 33 capas descargables, cabe en una RTX 5070 de 12 GB usando llama-server con -ngl 99, -c 4096, -b 256, -ub 128, -fa on y cache KV en q8_0, a unos 59,9 tokens por segundo en generacion greedy.
- Pruebas de regresion de respuestas cortas: util para validar pipelines de evaluacion de next-token prediction (Yes/No/True/False/digitos) frente a un modelo base sin RL.
- Experimentos de cuantizacion y perplexity: el repo incluye metricas de perplexity (4,502 antes frente a 4,507 despues del RL en 2.976 predicciones) que permiten comparar el efecto de la cuantizacion Q8_0 y del ajuste.
- Demostraciones educativas de hibridacion de modelos: documenta de forma transparente que un modelo etiquetado "DeepSeek" puede no contener capas de DeepSeek, util como caso de estudio sobre nomenclatura y atribucion en el ecosistema open source.

## Benchmarks y rendimiento

| Tarea | Antes de RL | Despues de RL |
|---|---:|---:|
| Total (test sintetico de 600 preguntas) | 363/600 (60,5%) | 379/600 (63,2%) |
| Implicacion logica | 84/100 | 91/100 |
| Comparaciones decimales | 100/100 | 100/100 |
| Expresiones booleanas en Python | 62/100 | 72/100 |
| Pertenencia a listas en Python | 70/100 | 64/100 |
| Slicing en Python | 33/100 | 29/100 |
| Bucles en Python | 14/100 | 23/100 |

El test compara el token siguiente de mayor probabilidad en todo el vocabulario con la respuesta exacta, usando la plantilla de chat con razonamiento desactivado e ignorando tokens posteriores. Los prompts de test son distintos de los de entrenamiento y validacion, pero comparten los mismos seis generadores, por lo que la medida refleja un comportamiento estrecho y dentro de distribucion. En total, el RL corrigio 37 respuestas y perdio 21.

En una comprobacion separada de 2.976 predicciones de next-token, la perplexity global aumento un 0,13% (de 4,502 a 4,507; menor es mejor): codigo de 2,8924 a 2,8923, matematicas de 2,637 a 2,648 y prosa de 11,962 a 11,956. La muestra reutiliza ventanas de un experimento previo de transferencia con Magicoder, GSM8K y WikiText. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 9,5 GB para los pesos Q8_0, mas cache KV; el ejemplo del autor cabe integramente en 12 GB con cache KV cuantizada en q8_0 y contexto de 4096.
- GPU recomendadas: RTX 5070 de 12 GB (medido por el autor, 59,9 tokens/s en generacion greedy con ocho ejemplos de chat, excluyendo el procesamiento del prompt); cualquier GPU con 12 GB o mas deberia poder ejecutarlo con los mismos ajustes; no hay datos para A100, H100 o RTX 4090.
- GPU de consumo: si, cabe en tarjetas de 12 GB como la RTX 5070 con las 33 capas descargables (-ngl 99).
- Opciones de despliegue: llama.cpp con soporte qwen35 (llama-server con --jinja y --reasoning off); no se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: 59,9 tokens generados por segundo en RTX 5070 con los ajustes indicados; latencia de prompt no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-9B-Uncensored-GGUF (este) | 8.953.803.264 | No disponible | 379/600 en test sintetico propio | Apache 2.0 (MIT para contribuciones DeepSeek) | GGUF Q8_0 en Hugging Face |
| HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | No disponible | No disponible | No disponible | No disponible | Base del modelo, en Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | No disponible | No disponible | Donante de pesos, en Hugging Face |

No hay datos publicados para comparar con alternativas de la misma categoria en benchmarks estandar.

## Limitaciones y advertencias

- El nombre induce a confusion: no es un modelo oficial de DeepSeek ni tiene afiliacion con DeepSeek o Qwen; no contiene expertos ni capas de atencion de DeepSeek.
- "Uncensored" se hereda del nombre del modelo base; el comportamiento de rechazo no se entreno ni se evaluo en esta publicacion.
- Los resultados del RL solo demuestran mejoras en tareas sinteticas y dentro de distribucion; no hay evidencia de mejora general en proyectos de codigo, razonamiento largo o conversacion.
- El RL empeoro el slicing (de 33/100 a 29/100) y la pertenencia a listas (de 70/100 a 64/100) en Python.
- La perplexity global aumento un 0,13% tras el RL.
- La heuristica de transferencia de pesos no establece importancia global de parametros.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; el autor menciona que el modelo se contradijo en una pregunta sobre "daxes and lins".
- Los scripts de entrenamiento requieren NumPy, PyTorch y Python 3.11+, y el colector ctypes solo funciona con el backend llama.cpp 2.87.1 de LM Studio CUDA 12 en Windows x64; las estructuras binarias dependen de la version.
- Reproducir el experimento necesita unos 10 GB adicionales de espacio para recuperar el hibrido.
- Licencia Apache 2.0 permite uso comercial, pero las contribuciones de DeepSeek tienen aviso MIT separado; revisar ambos archivos de licencia antes de produccion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 20 de diciembre de 2026, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ahpah/DeepSeek-V4.1-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive/tree/0a41c68809d375475f954be12ba7c40efa56c2a9
- Modelo donante: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- Metricas: ./metrics.json (en el repositorio)
- Conversaciones de ejemplo: ./rl-chat-tests.json (en el repositorio)
- Historial de entrenamiento: ./training/learning.json (en el repositorio)
- Generador de tareas: ./training/tasks.py (en el repositorio)
- Entrenador: ./training/train.py (en el repositorio)
- Manifiesto con hashes: ./manifest.json (en el repositorio)
- Rangos de pesos donantes: ./ds-ranges.json (en el repositorio)
- Licencia Apache 2.0: ./Qwen-LICENSE (en el repositorio)
- Aviso MIT de DeepSeek: ./ds-LICENSE (en el repositorio)
