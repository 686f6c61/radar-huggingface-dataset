# abooka8/Nanbeige4.3-3B-BitSurgeon-GGUF

## Resumen

Nanbeige4.3-3B-BitSurgeon-GGUF es una cuantizacion experimental en formato GGUF del modelo Nanbeige 4.3 3B, desarrollado por el usuario abooka8 mediante la herramienta BitSurgeon. El modelo base pertenece a Nanbeige y se distribuye bajo licencia Apache 2.0. Esta publicacion no es un modelo nuevo, sino un artefacto de cuantizacion mixta de precision que busca reducir el peso del modelo manteniendo la fidelidad respecto al original en BF16.

La relevancia de esta ficha reside en su caracter experimental: incluye dos variantes (Control V2 y V3) generadas con estrategias distintas de asignacion de precision por tensor, acompanadas de metricas de divergencia KL y perplejidad frente al modelo original. El modelo base cuenta con 4.169.800.704 parametros segun los safetensors del repositorio, lo que lo situa en la categoria de modelos pequenos aptos para inferencia local.

El repositorio ocupa 5,6 GB e incluye los pesos GGUF, sumas de verificacion SHA256, recetas de cuantizacion y prompts de evaluacion. Esta pensado para usuarios de llama.cpp que necesiten ejecutar un modelo conversacional de ~4B parametros en hardware modesto, aceptando las limitaciones de una evaluacion de calidad reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (segun modelo base Nanbeige 4.3 3B; detalles no disponibles) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; la configuracion de prueba usa 8.192 tokens y dos slots de 65.536 tokens en el servidor de evaluacion |
| Tipos de cuantizacion | GGUF mixta: Q4_K, Q5_K, Q6_K, Q8_0, F32 (distribucion por tensor segun variante) |
| Idiomas soportados | no disponible (los prompts de evaluacion Hermes son en ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Nanbeige 4.3 3B es un transformer de aproximadamente 4,17 mil millones de parametros. La model card de esta cuantizacion no detalla la arquitectura interna del modelo original (numero de capas, dimensiones, tipo de atencion ni composicion del dataset de entrenamiento). Se menciona que el modelo conserva la arquitectura, el tokenizer y la plantilla de chat originales, y que los pesos se cuantizaron sin fine-tuning posterior.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion BitSurgeon. La variante V3 estima la sensibilidad diagonal directamente desde el GGUF en BF16 usando seis ventanas de calibracion de 128 tokens, acumulando contribuciones de los dos pasos a traves de los 22 bloques compartidos de forma separada e ignorando terminos cruzados (una aproximacion). El perfilado evalua todas las matrices de pesos (156 matrices) con ggml_ffi y despues ejecuta un solver de calidad con suelos Q6_K para embeddings y salida. Ambas variantes comparten la misma importance matrix, construida a partir de una mezcla de WikiText, codigo, texto en ruso y ejemplos sinteticos de tool calling.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Soporte de tool calling / function calling: la evaluacion incluye seis llamadas simuladas con argumentos y cuatro decisiones de omitir llamada, con resultado 10/10 en ambas variantes.
- Razonamiento multi-paso: las pruebas Hermes usan un presupuesto de razonamiento de 1.536 tokens con maximo esfuerzo de razonamiento.
- Capacidades multilingues: se evaluo con ocho prompts en ruso, aunque no se documenta la lista oficial de idiomas.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con APIs de inferencia.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Inferencia local en equipos de desarrollo: el modelo cuantizado a ~2,79 GB por archivo permite ejecutar un modelo de ~4B parametros en portatiles y estaciones de trabajo sin GPU dedicada, usando llama.cpp con contexto moderado (8.192 tokens en la configuracion de prueba).
- Prototipado de asistentes conversacionales: al conservar la plantilla de chat original y soportar tool calling, sirve para validar flujos de atencion al cliente o asistentes internos antes de migrar a modelos mayores.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye recetas, scores por tensor y sumas SHA256, lo que lo convierte en un banco de pruebas reproducible para investigadores que comparen estrategias de precision mixta.
- Despliegue en entornos con VRAM limitada: con cuantizacion Q4_K/Q5_K mixta y cache KV en Q8_0, puede servirse en GPUs de 16-24 GB con contexto largo, o en CPU con contexto reducido.
- Integracion en pipelines de agentes con tool calling: las pruebas de seleccion de herramienta (10/10) indican que el modelo puede enrutar llamadas a funciones en flujos automatizados, aunque solo se midio el enrutamiento sin ejecutar acciones externas.
- Experimentacion multilingue en ruso: los prompts Hermes en ruso permiten evaluar el comportamiento del modelo en ese idioma, util para proyectos que requieran soporte de lenguas eslavas.
- Servicio de endpoints compatibles: la etiqueta `endpoints_compatible` facilita su uso detras de servidores tipo llama-server con API compatible con OpenAI.

## Benchmarks y rendimiento

Los datos proceden de la model card y comparan las dos variantes con el GGUF Q4_K_M original. Las metricas de KL y perplejidad se calcularon con llama-perplexity en modo KL sobre 64 fragmentos de WikiText y 32 del README del servidor de llama.cpp (512 tokens cada uno).

| Modelo | Bytes del archivo | WikiText KL ↓ | Docs KL ↓ | WikiText PPL ↓ | Docs PPL ↓ | Hermes | Tool choice |
|---|---:|---:|---:|---:|---:|---:|---:|
| Upstream Q4_K_M | 2.793.675.360 | 0,077191 | 0,168504 | 30,52 | 10,89 | 7/8 | 10/10 |
| Control V2 | 2.793.282.368 | 0,078405 | 0,200058 | 30,31 | 11,76 | 8/8 | 10/10 |
| V3 | 2.793.257.792 | 0,076658 | 0,169849 | 31,16 | 12,58 | 7/8 | 10/10 |

Las diferencias de KL entre V3 y el modelo original estan dentro de la incertidumbre reportada. El modelo original obtuvo la mejor perplejidad en la muestra de documentacion. La evaluacion Hermes uso ocho prompts en ruso, temperatura 0, semilla 42 y presupuesto de razonamiento de 1.536 tokens; en la tarea 5 el inventario correcto era 305, y Control V2 devolvio 305, V3 devolvio 205 y el original 233. La prueba de tool choice solo mide enrutamiento, sin ejecutar acciones externas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: cada archivo GGUF ocupa aproximadamente 2,79 GB; con cache KV en Q8_0 y contexto de 8.192 tokens se necesita algo mas de VRAM para las capas de atencion.
- La evaluacion se ejecuto en una Tesla V100 de 32 GB con dos slots de 65.536 tokens y cache KV Q8_0, lo que indica que el modelo soporta contextos muy largos en GPUs de datacenter.
- GPU consumer: con ~2,8 GB de pesos, cabe en GPUs de 8 GB o mas (RTX 3060, RTX 4060, RTX 3070) con contexto moderado; en 16-24 GB (RTX 4080, RTX 4090) se puede ampliar el contexto.
- Despliegue: llama.cpp (llama-server, llama-cli) con soporte de bucles Nanbeige; la build de prueba se identifico como 64812a72b. No se documenta soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Recomendacion practica de la model card: empezar con contexto corto e incrementarlo segun la memoria disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-BitSurgeon (este) | 4,17 B | no disponible | Apache 2.0 | GGUF mixto | Cuantizacion experimental con evaluacion KL/PPL |
| Nanbeige 4.3 3B (original) | 4,17 B | no disponible | Apache 2.0 | BF16 / GGUF | Referencia de calidad; PPL WikiText 30,52 en Q4_K_M |
| Upstream Q4_K_M | 4,17 B | no disponible | Apache 2.0 | GGUF Q4_K_M | Cuantizacion estandar de llama.cpp, 7/8 en Hermes |
| Otros modelos ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita a las variantes del mismo modelo base porque la model card no incluye referencias a modelos de otros desarrolladores.

## Limitaciones y advertencias

- La evaluacion de calidad es reducida: 64 fragmentos de WikiText, 32 de documentacion y ocho prompts Hermes; los propios autores indican que no puede establecer un ganador general.
- La variante V3 usa una aproximacion que ignora terminos cruzados entre bloques, lo que puede introducir sesgos en la asignacion de precision.
- La cuantizacion no incluye fine-tuning; cualquier sesgo del modelo base se conserva intacto.
- Riesgo de alucinacion: inherente al modelo base y no evaluado en esta publicacion.
- Idiomas: solo se documenta evaluacion en ruso; no hay lista oficial de idiomas soportados ni evaluacion en castellano.
- Contexto: la longitud nativa no se documenta; la configuracion de prueba usa 8.192 tokens en llama-server y slots de 65.536 en la evaluacion, pero no se confirma cual es el maximo real del modelo.
- Licencia Apache 2.0 permite uso comercial, pero el autor del modelo base (Nanbeige) debe ser citado segun los terminos de dicha licencia.
- Requiere una build de llama.cpp con soporte de bucles Nanbeige; no funciona con builds genericas sin ese parche.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- La fecha de creacion indicada (2026-12-13) es futura respecto a la fecha habitual de consulta; conviene verificar la integridad de los archivos con las sumas SHA256 incluidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abooka8/Nanbeige4.3-3B-BitSurgeon-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF original del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Proyecto BitSurgeon y notas del experimento: https://github.com/samatkurbankul501-rgb/bitsurgeon/tree/main/experiments/nanbeige-4.3-3b
- Sumas de verificacion: https://huggingface.co/abooka8/Nanbeige4.3-3B-BitSurgeon-GGUF/blob/main/SHA256SUMS
- Checksums del modelo original: https://huggingface.co/abooka8/Nanbeige4.3-3B-BitSurgeon-GGUF/blob/main/upstream.sha256
- Scores de sensibilidad por tensor: https://huggingface.co/abooka8/Nanbeige4.3-3B-BitSurgeon-GGUF/blob/main/scores.json
- Prompts Hermes: https://huggingface.co/abooka8/Nanbeige4.3-3B-BitSurgeon-GGUF/blob/main/prompts.txt
- Receta V3: https://huggingface.co/abooka8/Nanbeige4.3-3B-BitSurgeon-GGUF/blob/main/recipe.yaml
