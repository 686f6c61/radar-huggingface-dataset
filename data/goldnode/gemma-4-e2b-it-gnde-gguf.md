# goldnode/gemma-4-E2B-it-gnde-GGUF

## Resumen

Gemma 4 E2B (it) gnde GGUF es una recopilación de cuantizaciones GGUF del modelo instructivo google/gemma-4-E2B-it, publicada por el usuario goldnode. El modelo original pertenece a la familia Gemma 4 de Google y está orientado a generación de texto conversacional en contextos donde los recursos de hardware son limitados.

La particularidad de esta publicación es que las cuantizaciones no siguen las recetas fijas habituales de llama.cpp: el autor elige el formato de cada tensor mediante medición específica para este modelo y tamaño, lo que produce ficheros más pequeños y con menor divergencia KL respecto al modelo en precisión completa que las cuantizaciones estándar equivalentes.

Es relevante porque permite ejecutar un modelo de aproximadamente 4.650 millones de parámetros en GPU de 3 o 4 GB (o íntegramente en CPU) manteniendo una tasa de coincidencia de siguiente token superior al 93 % frente al original en BF16, según las medias reportadas por el autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; no se detalla variante concreta en la información disponible) |
| Parametros totales | 4.647.450.147 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como máximo oficial; el autor publica mediciones a 8k de contexto |
| Tipos de cuantizacion | Q3_K_M, Q4_K_S, Q4_K_M (gnde, selección por tensor con imatrix) |
| Idiomas soportados | no disponible en la model card; se menciona evaluación en español |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E2B-it es un transformer instructivo de la familia Gemma 4 de Google, con 4.647.450.147 parámetros según los metadatos del Hub. La model card de esta publicación no documenta detalles del entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO): esa información no está disponible aquí y correspondería a la model card de Google.

La innovación técnica de esta publicación reside en el proceso de cuantización. El autor emplea una matriz de importancia (imatrix) y elige el formato de cada tensor por medición, en lugar de aplicar las reglas fijas de las cuantizaciones estándar. Las herramientas indicadas son tenspile, un paquete de Python que convierte una carpeta de modelo en un GGUF con el formato deseado por tensor, y tensrun, un runtime propio. Según el autor, el fichero gnde Q4_K_M (3,35 GB) alcanza una divergencia KL media de 0,0088 y un 97,5 % de coincidencia de siguiente token con el modelo original, frente a 0,084 y 91,8 % del Q4_K_M estándar (3,43 GB); el gnde Q4_K_S (2,45 GB) obtiene 0,0556 y 93,4 %, frente a 0,095 y 91,3 % del Q4_K_S estándar (3,37 GB). Las mediciones se hicieron sobre 120 conversaciones propias con ventanas de 512 tokens.

## Capacidades

- Generación de texto conversacional en inglés y español (la batería de evaluación incluye conocimiento general en español y seguimiento de instrucciones).
- Razonamiento básico y aritmética, evaluados con preguntas de respuesta comprobable con el modo de razonamiento desactivado ("thinking off").
- Seguimiento de instrucciones, medido en la batería de 1.600 preguntas del autor.
- Modo de razonamiento activable, mencionado en la model card como "thinking" (se puede desactivar).
- Compatible con endpoints y con el pipeline text-generation del Hub.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni uso como agente.

## Casos de uso

- Asistente conversacional local en equipos sin GPU: con el fichero Q4_K_S (2,45 GB) el modelo genera unas 19 palabras por segundo en un Intel i7-10700K de 8 núcleos con 8 hilos, lo que permite desplegar un chatbot instructivo en portátiles o mini-PC.
- Despliegue en GPU de gama de entrada (3 GB): el Q4_K_S ocupa 1,6 GB de VRAM a 8k de contexto (1,9 GB medido en tensrun) y alcanza unas 203 palabras por segundo en una RTX 5060 Ti, adecuado para prototipos y aplicaciones de escritorio.
- Inferencia en GPU de 4 GB con mayor precisión: el Q4_K_M ocupa 2,2 GB a 8k de contexto (2,5 GB en tensrun) y se recomienda cuando hay GPU de 4 GB o más, con unas 155 palabras por segundo en RTX 5060 Ti.
- Integración rápida con Ollama o LM Studio: el autor proporciona el comando `ollama run hf.co/goldnode/gemma-4-E2B-it-gnde-GGUF:Q4_K_M`, lo que permite tener el modelo en marcha sin pasos intermedios de conversión.
- Servidor HTTP ligero con llama-server: `llama-server -hf goldnode/gemma-4-E2B-it-gnde-GGUF:Q4_K_M` expone el modelo como API compatible con el formato de llama.cpp para tareas de generación de texto.
- Evaluación comparativa de cuantizaciones: la publicación incluye datos de divergencia KL y de coincidencia de siguiente token frente al modelo BF16, útil para investigadores que quieran validar el impacto de la cuantización en un modelo de ~4,6B parámetros.
- Ejecución en Raspberry Pi o dispositivos ARM con llama.cpp (la model card menciona "any program that reads GGUF files"), aunque no se aportan cifras de rendimiento para ese hardware.

## Benchmarks y rendimiento

| Fichero | Tamano | Divergencia KL media | Mismo siguiente token | Preguntas correctas (1.600) |
|---|---|---|---|---|
| Original (BF16) | 9,31 GB | – | – | 75,8 % |
| gnde Q3_K_M | 2,84 GB | 0,0187 | 96,1 % | 76,0 % |
| gnde Q4_K_S | 2,45 GB | 0,0556 | 93,4 % | 76,1 % |
| gnde Q4_K_M | 3,35 GB | 0,0088 | 97,5 % | 76,1 % |

| Fichero estándar | Tamano | Divergencia KL media | Mismo siguiente token |
|---|---|---|---|
| Q3_K_M | 3,20 GB | 0,347 | 83,2 % |
| Q4_K_S | 3,37 GB | 0,095 | 91,3 % |
| Q4_K_M | 3,43 GB | 0,084 | 91,8 % |

Rendimiento medido por el autor en llama.cpp:

| Fichero | Tokens/s sin GPU (i7-10700K, 8 hilos) | Tokens/s en RTX 5060 Ti | VRAM a 8k (llama.cpp / tensrun) |
|---|---|---|---|
| Q4_K_S | 19 | 203 | 1,6 GB / 1,9 GB |
| Q4_K_M | 14 | 155 | 2,2 GB / 2,5 GB |
| Q3_K_M | 16 | no disponible | no disponible |

Nota del autor: las diferencias de menos de unos 2 puntos en la batería de preguntas pueden deberse al azar, y las preguntas son cortas, por lo que estos datos no informan sobre conversaciones largas ni sobre calidad de redacción.

## Requisitos de hardware

- VRAM estimada a 8k de contexto: 1,6 GB para Q4_K_S y 2,2 GB para Q4_K_M (llama.cpp); 1,9 GB y 2,5 GB en tensrun.
- El autor indica que cada fichero deja aproximadamente 1 GB libre para el escritorio a 8k de contexto.
- GPU recomendadas por el autor: 3 GB para Q4_K_S; 4 GB para Q4_K_M. No se citan modelos concretos más allá de la RTX 5060 Ti usada en las pruebas.
- Cabe en GPU de consumo de 3 GB y 4 GB (y superiores); el Q3_K_M de 2,84 GB también es una opción para tarjetas muy limitadas.
- Ejecutable en CPU sin GPU: ~19 tokens/s en Q4_K_S y ~14 tokens/s en Q4_K_M en un i7-10700K de 8 núcleos.
- Opciones de despliegue: llama.cpp, llama-server, LM Studio, Ollama, tensrun y cualquier runtime compatible con GGUF.
- Latencia y throughput: 203 y 155 tokens/s respectivamente en RTX 5060 Ti; no se dan cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Divergencia KL (Q4_K_M) | Mismo siguiente token (Q4_K_M) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| goldnode/gemma-4-E2B-it-gnde-GGUF (Q4_K_M) | 4,65 B | no disponible | gnde Q4_K_M, 3,35 GB | 0,0088 | 97,5 % | apache-2.0 | GGUF, Hugging Face |
| Cuantizacion estandar Q4_K_M del mismo modelo base | 4,65 B | no disponible | Q4_K_M, 3,43 GB | 0,084 | 91,8 % | apache-2.0 | GGUF |
| goldnode/gemma-4-E4B-it-gnde-GGUF | no disponible | no disponible | gnde IQ3_XXS / Q4_K_M | no disponible | no disponible | apache-2.0 | GGUF, Hugging Face |
| goldnode/gemma-4-12B-it-gnde-GGUF | no disponible | no disponible | gnde Q3_K_M / Q4_K_M | no disponible | no disponible | apache-2.0 | GGUF, Hugging Face |
| goldnode/gemma-4-26B-A4B-it-gnde-GGUF | no disponible | no disponible | gnde IQ3_XXS / IQ4_XS / Q4_K_M | no disponible | no disponible | apache-2.0 | GGUF, Hugging Face |

Alternativa de la misma casa familia, según la guía del autor: con GPU de 4 GB, el E2B es más rápido y el E4B más capaz; con 8 GB, el E4B es más rápido y el 12B más capaz; el 26B-A4B (MoE) es la opción más capaz para 12 GB o más.

## Limitaciones y advertencias

- La batería de evaluación del autor se limita a 1.600 preguntas cortas con respuestas comprobables y modo thinking desactivado; no evalúa conversaciones largas ni calidad de redacción.
- Las diferencias de menos de ~2 puntos porcentuales en esa batería pueden ser estidísticamente casuales (el propio autor lo advierte).
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantización en la información disponible.
- Riesgo de alucinación inherente a un modelo instructivo de ~4,6B parámetros; no se aporta evidencia específica de mitigación en esta publicación.
- La longitud máxima de contexto oficial no se indica; las mediciones se hicieron a 8k, por lo que no hay garantías documentadas por encima de esa ventana.
- Idiomas soportados no documentados formalmente; solo se menciona evaluación en español.
- La licencia declarada es apache-2.0, pero la model card enlaza a los términos de licencia de Gemma 4 de Google; conviene revisar ese documento antes de uso comercial, ya que Gemma suele tener términos propios (uso comercial permitido con condiciones).
- El fichero Q4_K_M es el predeterminado cuando no se especifica etiqueta; hay que pedir `:Q4_K_S` explícitamente.
- La cuantización introduce errores frente al BF16: incluso el Q4_K_M deja un 2,5 % de tokens siguientes distintos del original, lo que puede afectar a tareas sensibles a la precisión.
- El autor señala que los ficheros tardan en publicarse y solo se publican los tamaños que se benefician de la metodología; el resto de tamaños (Q8_0, Q6_K, etc.) no están cubiertos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/gemma-4-E2B-it-gnde-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Variante E4B: https://huggingface.co/goldnode/gemma-4-E4B-it-gnde-GGUF
- Variante 12B: https://huggingface.co/goldnode/gemma-4-12B-it-gnde-GGUF
- Variante 26B-A4B (MoE): https://huggingface.co/goldnode/gemma-4-26B-A4B-it-gnde-GGUF
- tenspile (cuantización): https://github.com/tenslib/tenspile-python
- tensrun (runtime): https://github.com/goldnode/tensrun
