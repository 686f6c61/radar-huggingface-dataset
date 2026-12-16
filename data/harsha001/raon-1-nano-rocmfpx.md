# Harsha001/Raon-1-nano-ROCmFPX

## Resumen

Raon-1-nano-ROCmFPX es una cuantización en formato GGUF de 8 bits del modelo Raon-1-nano, desarrollado originalmente por KRAFTON AI y redistribuido por el usuario Harsha001. Se trata de un modelo pequeno (3,18 mil millones de parametros, de los cuales aproximadamente 1,5 mil millones corresponden a una tabla de embeddings por capa) orientado a conversacion, seguimiento de instrucciones y tool calling, con soporte para coreano e ingles.

La particularidad de esta version es que emplea el formato de cuantizacion ROCmFPX, una variante experimental de 8 bits disenada para hardware AMD (incluido Strix Halo) y Vulkan. El archivo mezcla pesos en Q8_0 estandar con 23 pesos en ROCmFPX 8-bit seleccionados por menor error de cuantizacion, logrando una calidad practicamente identica a un Q8_0 convencional con un tamano ligeramente inferior (3,45 GB).

Es relevante ahora porque ofrece una alternativa de despliegue para usuarios de GPUs AMD que buscan ejecutar modelos conversacionales pequenos con soporte de tool calling y contexto de 32K tokens en hardware de consumo o APUs Strix Halo, aunque requiere una rama especifica de llama.cpp (ROCmFPX) y no ha sido probado todavia en hardware AMD real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Raon-1-nano, con cabeza de prediccion multi-token de una capa) |
| Parametros totales | 3.185.653.961 (aproximadamente 3,18B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el comando de ejemplo con `-c 32768`) |
| Tipos de cuantizacion | Q8_0 mixto con ROCmFPX 8-bit (23 pesos en ROCmFPX 8-bit, resto Q8_0) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Raon-1-nano es un transformer de 3,18 mil millones de parametros, de los cuales aproximadamente 1,5 mil millones corresponden a una tabla de embeddings por capa, un diseno poco habitual que reduce el coste computacional del resto de la red. Incluye una cabeza de prediccion multi-token (MTP) de una capa, aunque el autor de la cuantizacion indica que no la ha probado.

La cuantizacion ROCmFPX se construyo comparando cada peso del modelo en formato Q8_0 estandar con su equivalente en ROCmFPX 8-bit y conservando la version ROCmFPX alli donde el error era menor. El resultado fueron 23 pesos en ROCmFPX 8-bit: la proyeccion de salida de atencion en 16 capas y la proyeccion descendente del feed-forward en 7 capas. La medicion se realizo con `llama-perplexity --kl-divergence` en llama.cpp frente a un GGUF F16, sobre 40 fragmentos de 512 tokens de Wikipedia en ingles (wikitext-2), obteniendo una perplejidad de 19,22 frente a 19,20 del F16 y una divergencia KL de 0,000341. No se dispone de informacion detallada sobre el dataset de entrenamiento original, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Seguimiento de instrucciones (instruction following).
- Soporte de tool calling / function calling, segun la model card del modelo base.
- Razonamiento aritmetico basico y respuesta a preguntas factuales (verificado con 17 x 23 = 391 y la capital de Australia).
- Generacion de codigo (verificado con una funcion iterativa de Fibonacci en Python).
- Capacidad multilingue limitada a coreano e ingles.
- Cabeza de prediccion multi-token (MTP) de una capa presente en el archivo, no probada.
- No se indica soporte de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en coreano e ingles: el modelo puede gestionar dialogos multi-turno con un contexto de hasta 32.768 tokens, adecuado para chatbots de atencion al cliente en mercados coreano-parlantes o bilingues.
- Integracion en pipelines de agentes con tool calling: al soportar function calling, puede conectarse a APIs externas y ejecutar tareas multi-paso en flujos automatizados.
- Generacion de codigo asistida en entornos ligeros: con 3,18B de parametros cabe en GPUs de consumo y puede ejecutarse en local para autocompletado o generacion de funciones sencillas.
- Despliegue en APUs Strix Halo y GPUs AMD: es el caso de uso principal de esta cuantizacion, pensada para hardware AMD con soporte ROCmFPX y Vulkan.
- Prototipado rapido de aplicaciones LLM en local: el tamano de 3,45 GB permite cargar el modelo en memoria de forma rapida para experimentacion.
- Traduccion y asistencia bilingue coreano-ingles: util para tareas de traduccion basica o resumenes en ambos idiomas.
- Educacion y demostraciones tecnicas: modelo pequeno con tool calling para ensenar integracion de LLMs en aplicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona unicamente metricas de calidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Perplejidad F16 (referencia) | 19,20 |
| Perplejidad de este archivo | 19,22 |
| Divergencia KL frente a F16 | 0,000341 |
| Coincidencia de token top con F16 | 98,90% |
| Tamano del archivo | 3,45 GB |

Comparativa de cuantizaciones medida por el autor (mismo metodo):

| Cuantizacion | Tamano | KL a F16 | Mismo token top |
|---|---:|---:|---:|
| Este archivo (Q8_0 + ROCmFPX mix) | 3,45 GB | 0,000341 | 98,90% |
| Q8_0 estandar | 3,45 GB | 0,000344 | 98,95% |
| ROCmFPX 8-bit en todos los pesos | 3,42 GB | 0,000363 | 98,84% |
| Q6_K estandar | 2,70 GB | 0,0034 | 96,2% |
| ROCmFPX 6-bit | 2,70 GB | 0,0037 | 95,8% |
| Q4_K_M estandar | 2,13 GB | 0,0197 | 91,7% |
| ROCmFPX 4-bit (FP4) | 2,14 GB | 0,0221 | 91,2% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB con la cuantizacion Q8_0 publicada; el contexto de 32K anade memoria para la cache KV.
- GPU recomendadas: hardware AMD con soporte ROCmFPX (incluido Strix Halo) o Vulkan; tambien funciona en CPU.
- Cabe en GPUs de consumo con 6 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060, RX 7600).
- Opciones de despliegue: llama.cpp con la rama `raon-1-nano` de ROCmFPX (`llama-server -m Raon-1-nano-Q8_0-ROCmFPX-mix.gguf -ngl 99 -c 32768 --jinja`). No es compatible con llama.cpp estandar ni con la rama propia de KRAFTON, porque 23 pesos usan el tipo ROCmFPX 8-bit.
- Alternativa oficial: los GGUF de KRAFTON (`KRAFTON/Raon-1-nano-gguf`), cuyo Q8_0 ofrece la misma calidad.
- Latencia y throughput: no disponibles; el autor indica que no ha probado el modelo en hardware AMD y solicita reportes en la pestana Community.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Raon-1-nano-ROCmFPX (este) | 3,18B | 32.768 | Apache-2.0 | GGUF via ROCmFPX (rama especifica) |
| KRAFTON/Raon-1-nano-gguf (Q8_0) | 3,18B | 32.768 | Apache-2.0 | GGUF oficial, llama.cpp estandar |
| KRAFTON/Raon-1-nano (original) | 3,18B | 32.768 | Apache-2.0 | Pesos originales en Hugging Face |

## Limitaciones y advertencias

- No probado en hardware AMD: el autor lo indica explicitamente y pide reportes de velocidad y calidad.
- Compatibilidad restringida: requiere la rama `raon-1-nano` de ROCmFPX; llama.cpp estandar y la rama de KRAFTON no cargan el archivo.
- Aviso de borrado: la model card indica que los archivos del repositorio se eliminaran en una o dos semanas (aviso del 13 de diciembre de 2026), dejando solo el README como documentacion. Hay que descargar el archivo antes de esa fecha.
- La evaluacion de calidad se hizo solo con texto en ingles (wikitext-2), por lo que no dice nada directo sobre coreano ni tool calling.
- La cabeza MTP incluida en el archivo no ha sido probada.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card proporcionada.
- Cobertura idiomatica limitada a coreano e ingles.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio.
- No es una release oficial de KRAFTON AI; todo el credito del modelo base corresponde a KRAFTON.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Raon-1-nano-ROCmFPX
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- GGUF oficial de KRAFTON: https://huggingface.co/KRAFTON/Raon-1-nano-gguf
- Rama ROCmFPX para Raon-1-nano: https://github.com/HarshaVardhan3002/ROCmFPX/tree/raon-1-nano
- Repositorio ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Otro modelo del mismo autor para Strix Halo: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
