# mongic/Linly-AI-Chinese-Falcon-7B-gguf

## Resumen
Linly-AI-Chinese-Falcon-7B-gguf es la version cuantizada en formato GGUF del modelo chino Chinese-Falcon-7B, entrenado por el equipo Linly-AI (CVI-SZU) sobre la base de Falcon-7B. Esta publicada en el Hub bajo el usuario mongic y es una conversion realizada para ejecucion local con llama.cpp y software compatible con GGUF.

Se trata de un modelo autoregresivo de tipo transformer de 7,4 mil millones de parametros orientado a generacion de texto conversacional en chino, derivado de Falcon-7B y adaptado mediante entrenamiento adicional sobre datos chinos. La relevancia actual es limitada: la propia model card se declara como repositorio archivado y sin mantenimiento activo, con cuantizaciones eliminadas (Q2_K, Q3_K, Q4_1, Q5_1) y disponible solo en Q4_0, Q4_K_M, Q5_K_M, Q6_K y Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (Falcon-7B) |
| Parametros totales | 7.444.589.696 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (formats con K-quant parcial: solo una cuarta parte de las capas usa K-quants reales en Falcon 7B, con fallback a Q4_0/Q4_1/Q5_0/Q5_1) |
| Idiomas soportados | No disponible (el modelo original esta orientado al chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La arquitectura corresponde a Falcon-7B: un transformer denso autoregresivo de 7,4 mil millones de parametros con atencion causal paralelizada y sin normalizacion por capa en el bloque de atencion. Sobre esta base, Linly-AI realizo entrenamiento adicional con datos en chino (los detalles completos de composicion del dataset y del proceso de entrenamiento se remiten al repositorio de Linly: https://github.com/CVI-SZU/Linly). No se dispone en la informacion proporcionada del numero de tokens de entrenamiento ni de si hubo RLHF o DPO.

La cuantizacion a GGUF es obra de un tercero (mongic), no del autor original. Segun la model card, en Falcon 7B solo aproximadamente una cuarta parte de las capas puede cuantizarse con K-quants verdaderos, por lo que las variantes Q4_K_M, Q5_K_M y Q6_K emplean una solucion de fallback con tipos legacy Q4_0, Q4_1, Q5_0 y Q5_1 en el resto de capas, obteniendo una calidad superior a las cuantizaciones legacy puras al mismo tamano.

## Capacidades
- Generacion de texto autoregresiva en chino, orientada a conversacion multi-turno en formato "User: / Bot:".
- Razonamiento basico y respuesta a preguntas dentro de conversaciones de chat.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni de multi-step reasoning de forma explicita.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo original se centra en chino).
- Sin capacidad de vision, audio ni modo de razonamiento extendido documentado.

## Casos de uso
- Prototipado local de chatbots en chino: el modelo puede cargarse con llama.cpp u Ollama en formato GGUF para experimentar con conversaciones de chat de dominio general en un portatil con GPU consumer.
- Investigacion sobre cuantizacion en Falcon 7B: utilidad para comparar calidad entre Q4_0, Q4_K_M, Q5_K_M, Q6_K y Q8_0 en modelos Falcon, dado el interes tecnico de las K-quants parciales.
- Ejecucion en hardware legacy: las cuantizaciones Q4_0 y Q4_K_M permiten ejecutar un modelo de 7B en GPUs con 6-8 GB de VRAM o en CPU, escenario al que apunta explicitamente el repositorio archivado.
- Evaluacion comparativa de modelos chinos pre-Qwen/Llama 3: referencia historica para medir la evolucion de los modelos conversacionales en chino frente a arquitecturas posteriores.
- Generacion de texto en entornos sin acceso a API: despliegue offline con llama.cpp para tareas de texto generativo simples sin requisitos de latencia estrictos.
- Educacion y aprendizaje sobre inferencia GGUF: ejemplo practico para entender el formato GGUF y el uso de llama.cpp con un modelo de 7B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: en Q4_0 o Q4_K_M aproximadamente 4-5 GB; en Q5_K_M en torno a 5-6 GB; en Q6_K en torno a 6-7 GB; en Q8_0 aproximadamente 8-9 GB.
- GPU recomendadas: modelos consumer con 8 GB o mas (RTX 3060/4060 Ti 8 GB, RTX 3080/4070/4080/4090) para las cuantizaciones Q4_0 a Q6_K; GPU profesionales (A100, H100) solo si se requiere alto throughput, aunque el modelo tiene poco aprovechamiento de ese hardware por su tamano.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con cuantizacion Q4_0/Q4_K_M; en GPUs de 6 GB puede requerir ajustes de contexto o descarga parcial de capas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y cualquier software compatible con GGUF. La model card indica que el pipeline de transformers se usa con el modelo original en bfloat16, no con el GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Linly-AI-Chinese-Falcon-7B-gguf (este modelo) | 7,4B | No disponible | Apache 2.0 | Hugging Face (repositorio archivado, sin mantenimiento) |
| Linly-AI/Chinese-Falcon-7B (original) | 7,4B | No disponible | Apache 2.0 | Hugging Face, formato transformers en bfloat16 |
| Llama 3 8B | 8B | 8K | Licencia propia Llama 3 | Hugging Face, amplio soporte GGUF |
| Qwen 7B / Qwen2 7B | 7B | 8K a 32K (segun version) | Apache 2.0 | Hugging Face, soporte GGUF oficial y comunitario |

El modelo se posiciona como una alternativa legacy frente a Llama 3, Mistral y Qwen, tal como recomienda la propia model card a los usuarios que inicien nuevos proyectos.

## Limitaciones y advertencias
- Repositorio archivado: la model card declara explicitamente que no tiene mantenimiento activo y que los archivos se ofrecen "tal cual", solo para propositos de archivo y hardware legacy.
- Cuantizaciones eliminadas: Q2_K, Q3_K, Q4_1 y Q5_1 ya no estan disponibles.
- K-quants parciales: en Falcon 7B solo una cuarta parte de las capas usa K-quants reales, por lo que la calidad de las variantes K-quant puede ser inferior a la esperada frente a modelos completamente compatibles.
- Idiomas: no hay informacion sobre capacidades multilingues; siendo un modelo orientado al chino, el rendimiento en espanol u otros idiomas no esta garantizado.
- Sesgos y alucinaciones: no se documentan, pero el modelo carece de benchmarks publicados que permitan evaluar su fiabilidad.
- Longitud de contexto no documentada.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la falta de evaluaciones publicadas desaconseja su uso en produccion frente a alternativas mas recientes.
- Sin soporte documentado de tool calling ni agentes.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mongic/Linly-AI-Chinese-Falcon-7B-gguf
- Modelo original: https://huggingface.co/Linly-AI/Chinese-Falcon-7B
- Organizacion Linly-AI: https://huggingface.co/Linly-AI
- Repositorio de entrenamiento Linly: https://github.com/CVI-SZU/Linly
- llama.cpp: https://github.com/ggerganov/llama.cpp
- ggml: https://github.com/ggerganov/ggml
