# HilbertRaum/gemma-4-12B-it-qat-q4_0-GGUF

## Resumen

Gemma 4 12B Instruct en cuantización QAT Q4_0 es un fichero GGUF de 7,0 GB que empaqueta el modelo instructivo de Google `google/gemma-4-12B-it`, cuantizado mediante Quantization-Aware Training (QAT) por el propio equipo de Google. El repositorio analizado, publicado por HilbertRaum, no introduce modificaciones: es una copia espejo del fichero original `google/gemma-4-12B-it-qat-q4_0-gguf` (revisión `29d0977734`), verificable por SHA-256, que la aplicación de escritorio HilbertRaum descarga automáticamente para ejecución local totalmente offline.

El modelo resuelve el problema de desplegar un LLM instructivo de ~12 000 millones de parámetros en hardware de consumo (tarjetas gráficas de 12 o 16 GB) manteniendo una calidad de respuesta alta gracias a que la cuantización Q4_0 se aplicó durante el entrenamiento y no a posteriori. Con 11 907 350 576 parámetros totales y un fichero de 7,0 GB, encaja en el segmento de GPUs de gama alta para consumidor y en estaciones de trabajo modestas.

Su relevancia actual radica en la combinación de licencia Apache 2.0, formato GGUF listo para llama.cpp y un pipeline de calidad verificado por un tercero (HilbertRaum) sobre 29 ficheros de modelo y 5 700 peticiones por modelo en tareas en alemán e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 11 907 350 576 (~11,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso de llama.cpp emplea `-c 8192` |
| Tipos de cuantizacion | Q4_0 con Quantization-Aware Training (QAT); el repositorio solo aloja esta variante |
| Idiomas soportados | no disponibles oficialmente; el benchmark de HilbertRaum evalua aleman e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico `gemma-4-12b-it-qat-q4_0.gguf`, 7,0 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-12B-it`, un transformer decoder-only de la cuarta generacion de la familia Gemma de Google, ajustado para instrucciones (sufijo `-it`). La model card del repositorio no detalla la composicion del dataset de preentrenamiento, el numero de tokens, ni si se aplicaron fases de RLHF o DPO; esa informacion corresponderia a la model card oficial de Google, no incluida en la informacion proporcionada.

La innovacion tecnica relevante en este fichero concreto es el uso de Quantization-Aware Training: los pesos se entrenaron simulando la cuantizacion a 4 bits (formato Q4_0 de llama.cpp), de modo que el modelo aprende a compensar el error de redondeo durante el ajuste. Esto suele producir una perdida de calidad menor que la cuantizacion post-entrenamiento a la misma profundidad de bits. El resultado es un GGUF de 7,0 GB que conserva un rendimiento cercano al del modelo en precision completa, segun la propia naturaleza del metodo QAT (no se aportan metricas comparativas directas en la informacion disponible).

## Capacidades

- Generacion de texto conversacional multi-turno en modo instructivo.
- Razonamiento y respuesta a preguntas en aleman e ingles, segun el benchmark de HilbertRaum.
- Generacion de codigo y matematicas: capacidad esperable en un modelo instructivo de esta familia, aunque no se documenta explicitamente en la informacion proporcionada.
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp, lo que habilita el formato de conversacion del modelo.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que permite exponerlo como API compatible con clientes OpenAI.
- Capacidades multilingues: no documentadas oficialmente; el unico dato empirico disponible cubre aleman (87,5/100) e ingles (92,0/100).
- Tool calling, function calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional offline en escritorio: la aplicacion HilbertRaum descarga el fichero, verifica su SHA-256 y lo ejecuta localmente sin conexion, adecuado para entornos con requisitos de privacidad donde los datos no pueden salir del equipo.
- Despliegue en GPU de consumo de 12 o 16 GB: con 10 GB de VRAM minimos segun el autor, cabe en tarjetas como RTX 4070 Ti, RTX 4080 o RTX 4090, permitiendo inferencia local con latencia aceptable para uso interactivo.
- Servicio de API interno con llama.cpp: `llama-server -m gemma-4-12b-it-qat-q4_0.gguf --jinja -c 8192` expone el modelo como endpoint HTTP, integrable en herramientas internas que consuman APIs compatibles.
- Generacion de codigo en pipelines de desarrollo: por su tamano y su condicion de modelo instructivo, puede asistir en autocompletado, revision de parches o generacion de tests dentro de flujos locales de CI, sin depender de servicios en la nube.
- Procesamiento de documentos y resumen en ingles y aleman: el benchmark propio del autor situa la calidad en 92,0 y 87,5 sobre 100 respectivamente, lo que respalda tareas de extraccion y sintesis en esos idiomas.
- Base para ajuste fino ligero o evaluacion comparativa: al ser un GGUF QAT de referencia con SHA-256 publico, sirve como artefacto reproducible en experimentos de cuantizacion y comparativas de calidad entre modelos.
- Prototipado rapido de aplicaciones de chat: la ventana de contexto de 8192 tokens usada en el ejemplo de llama.cpp es suficiente para conversaciones multi-turno con historial moderado y documentos cortos.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del benchmark interno de HilbertRaum, que evalua calidad de respuesta (no velocidad) con siete tareas en aleman e ingles, 5 700 peticiones por modelo y una ejecucion por modelo sobre 29 ficheros:

| Metrica | Resultado |
|---|---|
| Calidad global (0 a 100) | 89,5 |
| Aleman | 87,5 |
| Ingles | 92,0 |
| Ranking entre 29 ficheros | 10 |

El propio autor advierte que una diferencia de uno o dos puntos no constituye una clasificacion fiable, dado que solo hay una ejecucion por modelo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 10 GB minimos para ejecucion completa en GPU con los ajustes de inicio de la aplicacion HilbertRaum.
- RAM del sistema: 14 GB minimos, 24 GB recomendados para una experiencia comoda.
- GPU recomendadas: tarjetas de 12 o 16 GB (RTX 4070 Ti, RTX 4080, RTX 4090, RTX 5080/5090); en el segmento profesional, A100 o H100 lo ejecutan con holgura, aunque el modelo no las necesita.
- Cabe en GPU de consumo: si, en cualquier tarjeta con al menos 10-12 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), aplicacion HilbertRaum; otros runtimes compatibles con GGUF como Ollama o LM Studio son tecnicamente viables al tratarse de un GGUF estandar, aunque no se citan explicitamente en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de benchmarks estandar que permitan una comparacion cuantitativa fiable. A continuacion se comparan caracteristicas objetivas con alternativas de la misma categoria (modelos instructivos de ~12 B en GGUF de 4 bits):

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 4 12B IT QAT Q4_0 (este) | ~11,9 B | no disponible (ejemplo a 8192) | Q4_0 con QAT | Apache 2.0 | GGUF |
| Gemma 3 12B IT (generacion anterior) | ~12 B | no disponible | Q4_0 post-entrenamiento | Gemma license | GGUF |
| Mistral Nemo 12B Instruct | ~12 B | no disponible | Q4_K_M habitual | Apache 2.0 | GGUF |

La ventaja diferencial de este fichero es la cuantizacion QAT, que reduce la perdida de calidad frente a la cuantizacion post-entrenamiento. La comparacion de rendimiento real entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; cabe esperar los sesgos propios del corpus de preentrenamiento de Gemma, no detallado aqui.
- Riesgo de alucinacion: no cuantificado; como todo LLM generativo, puede producir afirmaciones plausibles pero falsas, especialmente en dominios especializados.
- Limitaciones de contexto e idioma: la longitud de contexto oficial no se indica; el ejemplo de llama.cpp usa 8192 tokens, insuficiente para documentos muy largos. El soporte multilingue solo esta verificado empiricamente en aleman e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene conservar el fichero `LICENSE` incluido en el repositorio.
- Repositorio espejo: el autor no creo ni modifico el fichero; es una copia de respaldo de `google/gemma-4-12B-it-qat-q4_0-gguf`. Para produccion conviene verificar el SHA-256 (`93567e57a8fe10b23569b9d9ec38cd005deedf71e29477c421a4b83f418a538b`) y considerar descargar de la fuente original de Google.
- Cero descargas y un solo like en el momento de la consulta: el repositorio no tiene traccion ni validacion comunitaria amplia.
- El benchmark de HilbertRaum es propio, con una sola ejecucion por modelo y sin significacion estadistica declarada; no debe tomarse como comparacion definitiva frente a otros modelos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HilbertRaum/gemma-4-12B-it-qat-q4_0-GGUF
- Fichero original de Google: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Aplicacion HilbertRaum: https://hilbertraum.ai
- Metodologia y resultados del benchmark: https://hilbertraum.ai/en/benchmark/
