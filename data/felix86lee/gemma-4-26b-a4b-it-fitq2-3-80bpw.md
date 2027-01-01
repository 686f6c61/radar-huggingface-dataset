# felix86lee/Gemma-4-26B-A4B-it-FITQ2-3.80bpw

## Resumen

Gemma-4-26B-A4B-it-FITQ2-3.80bpw es una cuantizacion de bajo rango de bits del modelo Gemma 4 26B A4B en su variante instruida (it), publicada por el usuario felix86lee en Hugging Face el 30 de diciembre de 2026. Se trata de un artefacto derivado, no de un modelo entrenado desde cero: el autor ha aplicado una cuantizacion FITQ (formato propietario de cuantizacion) a un promedio de aproximadamente 3,80 bits por peso, con el objetivo de reducir la huella de memoria del modelo original para facilitar su despliegue en hardware con VRAM limitada.

El modelo base pertenece a la familia Gemma 4 de Google y, segun la nomenclatura "26B-A4B", presenta una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token; sin embargo, los metadatos del repositorio declaran 5.204.518.958 parametros en los pesos completos, cifra que no coincide con la nomenclatura del nombre y que debe tomarse con cautela. El repositorio ocupa 14,4 GB en total y utiliza safetensors como formato de pesos.

La relevancia de esta publicacion es limitada pero practica: ofrece una alternativa comprimida del modelo base para escenarios de inferencia en memoria reducida. No obstante, la ficha del repositorio no aporta informacion sobre licencia, idiomas, pipeline ni resultados de evaluacion, y el modelo cuenta con 0 descargas y 1 like en el momento de la consulta, lo que indica que es una publicacion reciente y sin validacion comunitaria significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun nomenclatura del nombre; detalles internos no disponibles |
| Parametros totales | 5.204.518.958 (metadatos del Hub; el nombre sugiere 26B, discrepancia no aclarada) |
| Parametros activos | Aproximadamente 4B segun nomenclatura "A4B"; no confirmado en metadatos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ a ~3,80 bits por peso (bpw) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura del modelo base es, segun la denominacion "26B-A4B", una mezcla de expertos con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token, lo que se corresponde con el patron habitual de modelos MoE eficientes en inferencia. No obstante, los metadatos del repositorio reportan 5.204.518.958 parametros en los pesos completos, una cifra sustancialmente menor que los 26B del nombre, por lo que la arquitectura real y el numero de parametros efectivos no pueden determinarse con certeza a partir de la informacion disponible.

No se dispone de informacion sobre la composicion del dataset de entrenamiento, el numero de tokens utilizados, ni sobre si el modelo base fue ajustado mediante RLHF, DPO u otras tecnicas de alineacion. La unica transformacion documentada es la cuantizacion FITQ aplicada por el autor del repositorio para reducir el peso a ~3,80 bits por parametro, una tasa agresiva que tipicamente implica perdida de precision en la representacion de los pesos y, previsiblemente, alguna degradacion del rendimiento respecto al modelo original.

## Capacidades

- Generacion de texto en general, heredada del modelo base Gemma 4 instruido; no hay evaluacion publicada de su calidad tras la cuantizacion.
- Razonamiento, codigo y matematicas: capacidades esperables de un modelo de la familia Gemma 4, pero no verificadas en esta version cuantizada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: no disponibles; los idiomas del modelo no estan documentados en el repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Inferencia en hardware con VRAM reducida: la cuantizacion a 3,80 bpw reduce el peso del modelo a unos 14,4 GB, lo que permite desplegarlo en GPUs de consumo alto (por ejemplo, RTX 4090 de 24 GB) donde la version en precision completa no cabria.
- Prototipado local de aplicaciones de generacion de texto: util para desarrolladores que quieren probar el modelo Gemma 4 instruido en estaciones de trabajo sin acceso a clusters de GPU.
- Experimentacion academica con cuantizacion: el repositorio sirve como caso de estudio de la tecnica FITQ a tasas muy bajas de bits por peso, permitiendo evaluar la perdida de calidad frente al modelo original.
- Despliegue en entornos con restricciones de memoria: escenarios de edge computing o servidores con presupuesto de memoria limitado donde el modelo completo no es viable.
- Evaluacion de la degradacion por cuantizacion: investigadores pueden comparar las respuestas de esta version con el modelo Gemma 4 26B-A4B-it original para medir el impacto de los 3,80 bpw.
- Integracion en pipelines de prueba: dado su menor tamano, puede usarse en tests de integracion de aplicaciones basadas en Gemma 4 antes de pasar a la version completa en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, y tampoco hay datos sobre la degradacion del rendimiento introducida por la cuantizacion FITQ a 3,80 bpw respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,4 GB solo para los pesos en el formato cuantizado; con overhead de activaciones y cache KV, se recomienda disponer de al menos 16-18 GB de VRAM para contextos cortos.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A6000 (48 GB) o superiores para contextos largos; A100 y H100 sobradas.
- Cabe en GPU de consumo: si, en GPUs de 24 GB como la RTX 4090 o la RTX 3090, siempre que el contexto se mantenga moderado.
- Opciones de despliegue: el formato es safetensors, por lo que es compatible con vLLM, TGI y transformers; no se indica compatibilidad con llama.cpp u Ollama, que requeririan conversion a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-26B-A4B-it-FITQ2-3.80bpw (este) | 5.204.518.958 en metadatos (nombre sugiere 26B) | No disponible | No disponible | Hugging Face (0 descargas, 1 like) |
| Gemma 4 26B A4B-it (modelo base) | ~26B totales, ~4B activos segun nomenclatura | No disponible | No disponible | No disponible en la informacion proporcionada |
| Alternativas cuantizadas de la familia Gemma | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos similares; no hay informacion sobre benchmarks, contexto ni licencia en el repositorio consultado.

## Limitaciones y advertencias

- Discrepancia de parametros: el nombre indica 26B-A4B, pero los metadatos del Hub reportan 5.204.518.958 parametros; es necesario verificar la naturaleza real de los pesos antes de usarlos en produccion.
- Cuantizacion agresiva: con 3,80 bits por peso es previsible una degradacion del rendimiento respecto al modelo original, aunque no hay evaluaciones que la cuantifiquen.
- Licencia no disponible: no se ha especificado la licencia del repositorio, lo que impide determinar si el uso comercial esta permitido; debe consultarse la licencia del modelo base de Google.
- Idiomas no documentados: se desconoce que idiomas soporta el modelo, por lo que no se recomienda asumir cobertura multilingue.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y potencialmente agravado por la cuantizacion.
- Publicacion sin validacion: 0 descargas y 1 like indican que el artefacto no ha sido probado por la comunidad; no hay garantia de que los pesos se carguen correctamente en los frameworks habituales.
- Contexto desconocido: no se ha publicado la longitud de contexto soportada, lo que limita la planificacion de aplicaciones que requieran ventanas largas.
- Sin datos de benchmarks: no es posible evaluar la calidad relativa frente al modelo base ni frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/felix86lee/Gemma-4-26B-A4B-it-FITQ2-3.80bpw
- No se han encontrado otros enlaces relevantes (papers, blogs, repositorios o demos) en la informacion proporcionada.
