# ghifi/tantular

## Resumen

Tantular es un asistente de texto orientado al indonesio que se ejecuta en local mediante Ollama. Lo publica el usuario ghifi y esta pensado como el modelo local de su proyecto Tantular Coder, con un uso inicial centrado en tareas de Word, Excel y PowerPoint.

No es un modelo entrenado desde cero: se trata de Qwen3.5 con un system prompt y unos ajustes propios. Los pesos proceden de Qwen, igual que las capacidades base. La pagina de Hugging Face contiene la receta (system prompt y configuracion), mientras que el modelo se descarga desde Ollama.

La version principal usa Qwen3.5 9B cuantizado en Q8_0 (unos 11 GB) y existe una variante lite basada en Qwen3.5 4B en Q4_K_M (3,4 GB). Su relevancia actual radica en que ofrece una configuracion local, ligera y orientada al indonesio para edicion de documentos de Office y tareas de coding-agent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5) |
| Parametros totales | Aproximadamente 9B (version principal); 4B en la version lite |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (version principal), Q4_K_M (version lite) |
| Idiomas soportados | Indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Modelo distribuido via Ollama; receta mediante Modelfile y Modelfile.lite |

## Arquitectura y entrenamiento

Tantular no incorpora entrenamiento nuevo: hereda la arquitectura y las capacidades de Qwen3.5, en concreto de las variantes de 9B y 4B. La aportacion del autor se limita al system prompt y a los ajustes de ejecucion, disenados para tareas de edicion en Word, Excel y PowerPoint y para su integracion en Tantular Coder.

La distribucion se hace mediante Ollama. La version `ghifidanukusumo/tantular:latest` parte de Qwen3.5 9B con cuantizacion Q8_0 y ocupa unos 11 GB, con una memoria sugerida de 24 GB. La version `ghifidanukusumo/tantular:lite` parte de Qwen3.5 4B con cuantizacion Q4_K_M, ocupa 3,4 GB y sugiere 8 GB de memoria. El autor indica que, al reconstruir el modelo desde los Qwen oficiales con el Modelfile, los archivos actuales de Ollama pueden diferir ligeramente de los de la version publicada.

## Capacidades

- Generacion de texto en indonesio e ingles.
- Edicion de documentos de Office (Word, Excel y PowerPoint) con salidas en JSON valido.
- Tareas de programacion sencillas a traves de Tantular Coder.
- Uso como coding-agent local con instrucciones propias enviadas por Tantular Coder.
- Ejecucion completamente local mediante Ollama.
- Control del modo de razonamiento: el autor recomienda desactivar las etiquetas think en respuestas cortas mediante el parametro `"think": false` en el endpoint `/api/chat`.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Edicion de documentos de Office automatizada: el modelo recibe instrucciones y devuelve cambios en JSON valido. En las pruebas del autor, 19 de 20 elementos de edicion produjeron JSON valido.
- Asistencia en Word, Excel y PowerPoint en local: el system prompt esta escrito especificamente para trabajo de Office, lo que lo hace adecuado para entornos de escritorio sin conexion.
- Coding-agent local con Tantular Coder: el proyecto envia sus propias instrucciones para tareas de programacion; en 12 tareas sencillas se resolvieron 11 en 52 minutos sobre un Mac.
- Asistente en indonesio para usuarios locales: el modelo esta orientado al indonesio; en la prueba del autor sobre 40 elementos de indonesio natural obtuvo 38.
- Automatizacion de tareas de oficina en equipos con poca memoria: la variante lite (3,4 GB, 8 GB sugeridos) permite ejecutar un asistente sobre documentos en portatiles con recursos limitados.
- Generacion de texto general en ingles e indonesio en flujos locales a traves de Ollama.
- Integracion en aplicaciones mediante el endpoint `/api/chat` de Ollama, con `"think": false` para respuestas cortas. El autor observo que el endpoint estilo OpenAI `/v1/chat/completions` ignoro ese ajuste y devolvio una respuesta vacia tras 512 segundos, mientras que `/api/chat` respondio en 2 segundos.

## Benchmarks y rendimiento

Los unicos datos disponibles son pruebas propias del autor, de tamano pequeno y con una sola ejecucion, por lo que deben tomarse como indicativos.

| Prueba | `latest` (9B, Q8_0) |
|---|---|
| Indonesio natural, 40 elementos | 38 |
| Ediciones de Office como JSON valido, 20 elementos | 19 |
| Tareas de programacion sencillas con Tantular Coder, 12 tareas | 11, en 52 minutos sobre un Mac |

- El unico fallo de programacion se debio a un error en la comprobacion, ya corregido.
- Las tareas de programacion dificiles y la version lite no se han medido.
- Las pruebas de Office se hicieron con documentos inventados, no reales.

## Requisitos de hardware

- VRAM/memoria para la version `latest` (9B, Q8_0): descarga de 11 GB; memoria sugerida por Tantular Coder de 24 GB.
- VRAM/memoria para la version `lite` (4B, Q4_K_M): descarga de 3,4 GB; memoria sugerida de 8 GB.
- GPU recomendadas: no disponible. El autor menciona ejecucion en Mac; no se especifican modelos de GPU concretos.
- Cabe en GPU de consumo: si, al menos la version lite (4B, Q4_K_M). No se detallan modelos concretos.
- Opciones de despliegue: Ollama (`ollama run ghifidanukusumo/tantular`); tambien se puede construir desde un Modelfile con `ollama create`. vLLM, llama.cpp y TGI: no disponible.
- Latencia y throughput: en la prueba del autor, `/api/chat` respondio en 2 segundos con `"think": false`; `/v1/chat/completions` llego a 512 segundos y respuesta vacia. 12 tareas de programacion sencillas tardaron 52 minutos en un Mac (11 correctas). El autor advierte de que en un portatil un cambio pequeno de codigo puede tardar minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tantular (ghifi/tantular) | ~9B (principal), 4B (lite) | No disponible | Pruebas propias del autor: 38/40 indonesio, 19/20 JSON Office, 11/12 coding sencillo | Apache 2.0 | Ollama |
| Qwen3.5-9B | 9B | No disponible | No disponible | Apache 2.0 | Hugging Face, Ollama |
| Qwen3.5-4B | 4B | No disponible | No disponible | Apache 2.0 | Hugging Face, Ollama |

El modelo base Qwen3.5-9B es el referente directo de la version principal y Qwen3.5-4B el de la lite. No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos y capacidades basicas proceden de Qwen3.5; la aportacion se limita a system prompt y ajustes.
- Puede cometer errores y afirmar que un trabajo esta hecho cuando no lo esta; se recomienda revisar respuestas y codigo.
- Es lento en portatiles: un cambio pequeno de codigo puede tardar minutos.
- Cuando se piden varias ediciones a la vez, a veces devuelve una edicion muy larga en lugar de varias (1 de 20 elementos en las pruebas).
- El system prompt esta escrito para trabajo de Office; Tantular Coder envia sus propias instrucciones para programacion.
- En el endpoint estilo OpenAI `/v1/chat/completions` se observo una respuesta vacia tras 512 segundos al intentar desactivar el modo de razonamiento; se recomienda usar `/api/chat`.
- La version lite y las tareas de programacion dificiles no se han medido.
- Las pruebas de Office usaron documentos inventados, no reales.
- Sesgos conocidos, riesgos de alucinacion detallados y restricciones adicionales de licencia: no disponible en la informacion proporcionada.
- Licencia Apache 2.0, compatible con uso comercial, igual que Qwen3.5-9B.
- Proyecto independiente no afiliado al equipo de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/ghifi/tantular
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Ollama: https://ollama.com
- Tantular Coder (repositorio GitHub): https://github.com/ghifiardi/tantular-coder
- Ejecucion en local: `ollama run ghifidanukusumo/tantular` y `ollama run ghifidanukusumo/tantular:lite`
