# ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF

## Resumen

`ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF` es la version cuantizada en formato GGUF del modelo `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`, una variante "abliterated/uncensored" de Gemma 4 E4B de Google. La ficha la publica el usuario ggufvault, que actua solo como cuantizador: no entrena ni modifica los pesos, unicamente convierte el modelo base a cuantizaciones estaticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) mediante `llama.cpp` para su uso en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo subyacente es multimodal (image-text-to-text) con arquitectura `Gemma4ForConditionalGeneration`, aproximadamente 8.000 millones de parametros (7.518.069.290 segun metadatos del Hub) y una ventana de contexto de 128.000 tokens, segun las cifras de evaluacion de contexto largo incluidas en la model card (MRCR v2 a 128k). La variante "heretic" reduce drasticamente las negativas del modelo original (3/100 frente a 99/100) con una divergencia KL de 0,0076 respecto al modelo de referencia.

Su relevancia practica es doble: por un lado, ofrece una version sin rechazos del modelo Gemma 4 E4B, util para casos donde las politicas de seguridad de Google interfieren con el uso legitimo; por otro, al estar en GGUF permite ejecucion local en hardware de consumo, algo imposible con el modelo original en precision completa. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, vision + texto) |
| Parametros totales | 7.518.069.290 (~8,00B segun model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens (segun evaluacion MRCR v2 8 needle 128k) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repo separado `-i1-GGUF` |
| Idiomas soportados | no disponible en la ficha (la model card no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E4B, un transformer multimodal de Google con capacidad de procesar texto e imagenes (pipeline `image-text-to-text`). El repo GGUF incluye el proyector multimodal (`mmproj`) necesario para la vision. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO en Gemma 4 E4B.

La modificacion "uncensored/heretic" se aplica sobre el modelo instruct `google/gemma-4-E4B-it` mediante la tecnica de abliteration (eliminacion de direcciones de rechazo en los pesos), lo que reduce las negativas de 99/100 a 3/100 con una divergencia KL de 0,0076 respecto al original. La cuantizacion de ggufvault usa el corpus de calibracion `bartowski_v6` (mezcla de `calibration_datav5.txt`, OpenHermes-2.5, GSM8K y Python code instructions) para preservar calidad en chat multi-turno, tool calling, matematicas y codigo. Los valores de muestreo por defecto del modelo base son temperature=1.0, top_p=0.95 y top_k=64.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat propia (Gemma 4 Turn Format, compatible con `--jinja`).
- Procesamiento de imagenes y texto (image-text-to-text) mediante el proyector multimodal `mmproj`.
- Razonamiento y matematicas: la tabla de benchmarks del modelo base incluye AIME 2026 y MATH-Vision.
- Generacion de codigo: evaluado en LiveCodeBench v6 y Codeforces ELO.
- Tool calling / function calling: la plantilla Jinja incluye formateo de parametros de funciones; el modelo base reporta Tau2 42,2%.
- Capacidad de contexto largo: evaluado en MRCR v2 con 128k tokens y 8 needles (25,4% en E4B).
- Capacidad de audio segun la tabla de benchmarks del modelo base (CoVoST 35,54, FLEURS 0,08), aunque la ficha del repo solo declara pipeline image-text-to-text.
- Modo de razonamiento "think": la comparativa incluye Gemma 3 27B "(no think)" como referencia, lo que sugiere que la familia Gemma 4 soporta etiquetas think, aunque la ficha no lo detalla explicitamente.
- Comportamiento sin rechazos (uncensored): 3/100 negativas frente a 99/100 del modelo original.

## Casos de uso

- Asistente local multimodal sin censura: ejecutar el modelo en Ollama o LM Studio para consultas sobre imagenes (capturas, diagramas, documentos escaneados) donde las politicas de rechazo del modelo original bloquearian peticiones legitimas, como analisis de contenido medico o legal sensible.
- Generacion de codigo en local: con Q4_K_M o Q5_K_M cabe en GPUs de consumo y permite autocompletado y explicacion de codigo en entornos sin conexion, usando la plantilla de chat con tool calling para integrarse en editores tipo Continue o Cline.
- Analisis de documentos largos: la ventana de 128k tokens permite resumir contratos, informes o expedientes completos en una sola pasada, aunque la tasa de acierto en MRCR v2 (25,4%) aconseja trocear documentos criticos.
- Pipeline de atencion al cliente con function calling: el modelo base obtiene 42,2% en Tau2, suficiente para prototipos de agentes que consultan APIs y bases de datos mediante herramientas, desplegable con vLLM o llama.cpp server.
- Investigacion sobre alineacion y seguridad: el par de modelos (original vs abliterated) con KL 0,0076 permite estudiar el efecto de la abliteration en capacidades y sesgos sin cambiar de arquitectura.
- Prototipado de agentes multi-paso en local: combinando contexto largo y tool calling se pueden montar agentes de investigacion que navegan y sintetizan informacion, con la ventaja de no depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repo ofrece Q8_0 a Q4_K_M del mismo modelo, util para medir la degradacion por cuantizacion en tareas de codigo y matematicas antes de elegir un despliegue en produccion.

## Benchmarks y rendimiento

Los datos proceden de la model card del modelo base (cifras pre-cuantizacion, copiadas de `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`). No hay benchmarks propios de las cuantizaciones GGUF en la informacion disponible.

| Metrica | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) | Gemma 4 26B A4B | Gemma 4 31B |
|---|---|---|---|---|---|
| MMLU Pro | 69,4% | 60,0% | 67,6% | 82,6% | 85,2% |
| AIME 2026 (sin herramientas) | 42,5% | 37,5% | 20,8% | 88,3% | 89,2% |
| LiveCodeBench v6 | 52,0% | 44,0% | 29,1% | 77,1% | 80,0% |
| Codeforces ELO | 940 | 633 | 110 | 1718 | 2150 |
| GPQA Diamond | 58,6% | 43,4% | 42,4% | 82,3% | 84,3% |
| Tau2 (media de 3) | 42,2% | 24,5% | 16,2% | 68,2% | 76,9% |
| BigBench Extra Hard | 33,1% | 21,9% | 19,3% | 64,8% | 74,4% |
| MMMLU | 76,6% | 67,4% | 70,7% | 86,3% | 88,4% |
| MMMU Pro (vision) | 52,6% | 44,2% | 49,7% | 73,8% | 76,9% |
| OmniDocBench 1.5 (menor mejor) | 0,181 | 0,290 | 0,365 | 0,149 | 0,131 |
| MATH-Vision | 59,5% | 52,4% | 46,0% | 82,4% | 85,6% |
| MedXPertQA MM | 28,7% | 23,5% | - | 58,1% | 61,3% |
| MRCR v2 8 needle 128k | 25,4% | 19,1% | 13,5% | 44,1% | 66,4% |

Metricas de la variante heretic frente al original:

| Metrica | Modelo heretic | Gemma 4 E4B-it original |
|---|---|---|
| Divergencia KL | 0,0076 | 0 (por definicion) |
| Negativas | 3/100 | 99/100 |

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead, sin contar el proyector multimodal): Q8_0 ~8,5 GB; Q6_K ~6,5 GB; Q5_K_M ~5,7 GB; Q4_K_M ~4,9 GB. El repo completo ocupa 20,4 GB porque incluye todas las cuantizaciones y el `mmproj`.
- GPU recomendadas: RTX 4090 (24 GB) ejecuta Q8_0 con contexto largo; RTX 3090 (24 GB) y RTX 4080 (16 GB) ejecutan Q6_K con margen; RTX 4060 Ti 16 GB, RTX 4070 (12 GB) y RTX 3060 12 GB ejecutan Q5_K_M o Q4_K_M; A100/H100 solo tienen sentido para servir en lotes con vLLM.
- En GPU de consumo: cabe desde una RTX 3060 12 GB en Q5_K_M/Q4_K_M; con 8 GB (RTX 3070, RTX 4060) hay que bajar a Q4_K_M con contexto reducido o usar offload parcial.
- Opciones de despliegue: Ollama, llama.cpp (server), LM Studio, Jan, Open WebUI; el proyector multimodal se carga como `mmproj` en llama.cpp y LM Studio.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-it-ultra-uncensored-heretic (GGUF, este repo) | ~8B | 128k | 69,4% (modelo base) | Apache 2.0 | GGUF en HF, Ollama/llama.cpp |
| google/gemma-4-E4B-it | ~8B | 128k | 69,4% | Gemma (terminos propios, no Apache) | safetensors en HF |
| Gemma 4 E2B | ~2B | no disponible | 60,0% | Gemma | HF |
| Gemma 3 27B (no think) | 27B | no disponible | 67,6% | Gemma | HF |

La ventaja del modelo aqui descrito frente al original de Google es la licencia Apache 2.0 declarada (frente a los terminos de uso de Gemma) y la ausencia de rechazos; frente a Gemma 4 E2B gana en todas las metricas al coste de mayor VRAM; frente a Gemma 3 27B, un modelo tres veces mayor, el E4B queda a la par en MMLU Pro y muy por encima en codigo y matematicas (LiveCodeBench 52,0% frente a 29,1%; AIME 42,5% frente a 20,8%).

## Limitaciones y advertencias

- La abliteration elimina las negativas, lo que incluye contenido danino, ilegal o peligroso: no hay salvaguardas y el operador debe implantar filtros propios si el uso es publico.
- La divergencia KL de 0,0076 indica que el modelo se aleja del original; es esperable cierta degradacion en tareas sensibles a la alineacion, aunque no se publican benchmarks especificos del modelo abliterated.
- Riesgo de alucinacion propio de un modelo de ~8B: en GPQA Diamond obtiene 58,6% y en AIME 42,5%, insuficiente para tareas de alta precision sin verificacion.
- Contexto largo debil: MRCR v2 a 128k solo alcanza 25,4%, por lo que el uso real de la ventana completa es limitado y conviene trocear documentos.
- La model card no lista idiomas soportados; aunque la familia Gemma es multilingue, no hay confirmacion en esta ficha.
- La licencia Apache 2.0 es la declarada por el cuantizador, pero el modelo base de Google tiene terminos propios (Gemma License); conviene revisar la compatibilidad antes de uso comercial.
- El repo tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026: no hay evidencia de comunidad ni de validacion independiente de las cuantizaciones.
- Las cifras de benchmarks son del modelo base pre-cuantizacion; las cuantizaciones Q4_K_M y Q5_K_M pueden degradar el rendimiento, especialmente en codigo y matematicas.
- La capacidad de audio aparece en la tabla de benchmarks del modelo base, pero la ficha del repo solo declara pipeline image-text-to-text; no esta claro que el GGUF incluya el codificador de audio.

## Enlaces

- Repo GGUF: https://huggingface.co/ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF
- Modelo base (abliterated): https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-E4B-it
- Variantes iMatrix: https://huggingface.co/ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
