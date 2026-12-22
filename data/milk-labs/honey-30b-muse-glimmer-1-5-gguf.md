# milk-labs/Honey-30B-Muse-Glimmer-1.5-GGUF

## Resumen

Honey-30B-Muse-Glimmer-1.5-GGUF es una conversión a formato GGUF del modelo de texto Honey 30B Muse-Glimmer 1.5 E8, desarrollado por Milk Labs y derivado a su vez del modelo multimodal Meta Muse-Glimmer 1.5. El repositorio contiene una única cuantización Q4_0 en un archivo de 15,86 GiB, pensada para ejecutar el modelo en entornos con recursos limitados mediante llama.cpp u Ollama.

El modelo subyacente tiene 27.854.794.240 parámetros (aproximadamente 27,85B) y es solo de texto: el codificador de imagen y el proyector del modelo original están ausentes. La conversión decodifica los pesos empaquetados en E8, invierte su rotación y cuantiza las proyecciones a Q4_0, manteniendo los embeddings y la cabeza de salida en Q8_0 y las normas en FP32. Se trata de una conversión con pérdida, por lo que las puntuaciones de calidad del modelo E8 original no son aplicables a este archivo.

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 28B parámetros en hardware de consumo o en CPU con memoria limitada, a costa de una pérdida de precisión no cuantificada. El autor solo ha validado generación de texto corta; el chat con roles, las herramientas, las imágenes, los contextos largos y el rendimiento en Metal no han sido verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Meta Muse-Glimmer 1.5; el adaptador de atención ya está fusionado) |
| Parametros totales | 27.854.794.240 (27,85B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el Modelfile incluido usa 512 tokens de contexto; el ejemplo de llama.cpp usa 256) |
| Tipos de cuantizacion | Q4_0 para las proyecciones, Q8_0 para embeddings y cabeza de salida, FP32 para las normas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo de 15,86 GiB; repositorio de 17,0 GB) |

## Arquitectura y entrenamiento

El modelo base es Honey 30B Muse-Glimmer 1.5 E8, una adaptación de texto de Meta Muse-Glimmer 1.5 con el adaptador de atención ya fusionado. El nombre "30B" procede del modelo multimodal original; tanto la release E8 como esta GGUF contienen el mismo modelo de texto de 27,855B parámetros. En la página E8 de Hugging Face el Hub muestra 12B porque cuenta elementos de tensor comprimidos (16 pesos comparten un código E8), mientras que GGUF describe las dimensiones completas de la matriz.

El dataset listado en los metadatos es HuggingFaceSwarms/FineSwarms-Math. No se dispone de información sobre el número de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacable de esta release es el proceso de conversión: decodificación de los pesos empaquetados E8, inversión de la rotación y cuantización posterior de las proyecciones a Q4_0. No se han documentado técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en modo completado (completion), validada con pruebas cortas de tipo "The capital of France is" → " Paris" y "The capital of Japan is" → " Tokyo".
- Razonamiento y matemáticas: el dataset de ajuste es FineSwarms-Math, aunque no se han publicado evaluaciones que lo confirmen.
- Soporte de tool calling / function calling: no validado según el autor.
- Soporte de agentes y razonamiento multi-paso: no validado.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no se documentan modo de razonamiento, visión ni audio; el codificador de imagen y el proyector del modelo original están ausentes.
- Chat con roles: no validado (el Modelfile incluido usa completado de texto plano y el ejemplo de llama.cpp usa `--no-conversation`).

## Casos de uso

- Completado de texto local en CPU: el autor ha probado llama.cpp (build b13581) en Linux CPU con 4 hilos y contexto de 256 tokens; adecuado para entornos sin GPU donde se necesite un modelo de ~28B parámetros.
- Despliegue con Ollama en máquinas de poca memoria: con `OLLAMA_NUM_PARALLEL=1`, `LLAMA_ARG_REPACK=0` y `use_mmap:true` el modelo carga en un host Linux de 9,7 GiB de RAM, aunque el propio autor advierte que puede ser lento.
- Pruebas de humo y validación de pipelines de inferencia: el repositorio incluye comandos reproducibles de llama.cpp y Ollama con temperatura 0 y `num_predict` 2, útiles como verificación rápida de que un runtime con soporte Muse Glimmer funciona correctamente.
- Experimentación con cuantización E8: el proceso de decodificación de pesos E8 y su conversión a GGUF documentado en la guía de conversión sirve como referencia para quienes trabajen con formatos de pesos comprimidos.
- Prototipado de generación de texto sin conexión: el ejemplo de llama.cpp usa `--offline`, por lo que encaja en entornos aislados de red.
- Evaluación comparativa de pérdida por cuantización: al ser una conversión con pérdida, puede usarse para medir el impacto de Q4_0 frente al modelo E8 original, aunque el autor no ha publicado esos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que las puntuaciones de calidad del modelo E8 original no miden este archivo y que la paridad con benchmarks no ha sido validada.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q4_0 ocupa 15,86 GiB; el autor recomienda dejar RAM extra para el runtime y el contexto. Ollama puede mantener una segunda copia en disco.
- GPU recomendadas: no disponible; solo se han publicado pruebas en Linux CPU.
- Cabe en GPU de consumo: no validado. Con 15,86 GiB de pesos, encajaría en GPUs con 24 GB o más de VRAM, pero el autor no ha verificado este escenario.
- Opciones de despliegue: llama.cpp (build con soporte Muse Glimmer, probado con b13581) y Ollama (probado con 0.40.25). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles. En el host de 9,7 GiB con memory mapping el autor advierte que la ejecución "puede ser lenta"; no se dan cifras.
- Configuración de bajo consumo: `OLLAMA_NUM_PARALLEL=1 LLAMA_ARG_REPACK=0 ollama serve` con `use_mmap:true` en las opciones de la petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Honey-30B-Muse-Glimmer-1.5-GGUF (Q4_0) | 27,85B | No disponible | Apache 2.0 | GGUF | Release de cuantización verificada solo en CPU |
| Honey-30B-Muse-Glimmer-1.5-E8 (modelo base) | 27,85B (12B contados por el Hub por compresión E8) | No disponible | Apache 2.0 | Pesos E8 originales | Modelo fuente con puntuaciones de calidad propias |
| Meta Muse-Glimmer 1.5 | No disponible | No disponible | No disponible | No disponible | Modelo multimodal original del que deriva |

No se dispone de datos suficientes sobre otros modelos de la misma categoría para una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- La conversión a Q4_0 es con pérdida: las puntuaciones de calidad del modelo E8 original no son aplicables a este archivo.
- Solo se ha verificado generación de texto corta; el chat con roles, las herramientas, las imágenes, los contextos largos, el rendimiento en Metal y la paridad con benchmarks no han sido validados.
- El codificador de imagen y el proyector del modelo multimodal original están ausentes: no hay capacidades de visión.
- Los idiomas soportados no están documentados.
- En hosts con menos de ~10 GiB de RAM es necesario usar memory mapping y desactivar repack, con posible penalización severa de velocidad.
- Ollama puede duplicar el espacio en disco al mantener una segunda copia del modelo.
- El repositorio tiene 304 descargas y 0 likes; el ecosistema de usuarios y el soporte comunitario son mínimos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio para las atribuciones exigidas.
- Sesgos conocidos y riesgo de alucinación: no documentados por el autor; al ser un modelo derivado de un ajuste sobre FineSwarms-Math, no hay evaluación publicada de su comportamiento fuera de ese dominio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/milk-labs/Honey-30B-Muse-Glimmer-1.5-GGUF
- Modelo base E8 (release fijada): https://huggingface.co/milk-labs/Honey-30B-Muse-Glimmer-1.5-E8/tree/7698363c2cfba38bbfa19438ca61043409a7cdb6
- Repositorio de runtime Milk Labs Honey: https://github.com/milk-labs-ai/honey
- Guía de conversión y runtimes: https://github.com/milk-labs-ai/honey/blob/224fb183793bc768d4854f01225d6eb13edfa356/docs/RUNTIMES.md
- Aviso de atribución (NOTICE): https://huggingface.co/milk-labs/Honey-30B-Muse-Glimmer-1.5-GGUF/blob/main/NOTICE
- Dataset de ajuste: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
