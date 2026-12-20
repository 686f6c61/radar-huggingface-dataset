# 1bit-MONSTER/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Qwen2.5-0.5B-Instruct-GGUF es un re-host del archivo GGUF cuantizado en Q4_K_M publicado originalmente por Qwen para su modelo Qwen2.5-0.5B-Instruct, el modelo instructivo mas pequeno de la familia Qwen2.5. El repositorio pertenece al usuario 1bit-MONSTER y no introduce ninguna modificacion en los pesos: se limita a redistribuir los bytes de Qwen en una revision concreta (`9217f5db`) junto con mediciones de rendimiento propias sobre hardware AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S) usando su motor llama.cpp.

El modelo base es un transformer denso de 0,5B parametros (630.167.424 pesos segun los metadatos del Hub) con licencia Apache 2.0, orientado a generacion de texto conversacional en un formato compacto (0,5 GB de repositorio) que cabe en cualquier equipo. Su relevancia practica radica en que permite ejecutar un modelo instructivo en CPU o en GPU integrada con tasas de generacion de cientos de tokens por segundo, lo que lo hace util para prototipado rapido, entornos con recursos limitados y pipelines de agentes donde la latencia prima sobre la calidad.

La model card incluye una advertencia explicita del propio autor: el archivo Q4_K_M mide un 92,3 % de coincidencia top-1 (KLD medio de 0,0293) frente al FP16 de referencia, por debajo del umbral de calidad del 95 % que el autor considera aceptable para una cuantizacion anunciada. Recomienda usar Q8_0 o superior si la calidad es prioritaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) |
| Parametros totales | 630.167.424 (0,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer denso de la familia Qwen2.5 con 630 millones de parametros. Al tratarse de un re-host, el repositorio no documenta detalles de arquitectura interna, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde a la model card original de Qwen, que no se incluye en la informacion disponible. La unica innovacion tecnica documentada en este repositorio es la cuantizacion Q4_K_M aplicada por Qwen (no por 1bit-MONSTER) y la medicion de calidad frente al FP16 de referencia mediante `llama-perplexity --kl-divergence` sobre 8 ventanas de 512 tokens de wikitext-2 en CPU.

El autor reporta tambien mediciones de rendimiento del motor 1bit sobre Strix Halo: pp512 de 11.679 ± 52 tok/s y tg128 de 294 ± 1,7 tok/s con `llama-bench -p 512 -n 128 -r 3` y `--device HRX0 -ngl 99`. En una medicion anterior con backend Vulkan (ya retirado) se obtuvieron 14.483 tok/s en pp512 y 348 tok/s en tg128.

## Capacidades

- Generacion de texto conversacional en formato instructivo (etiquetas de chat de Qwen2.5).
- Razonamiento basico y respuesta a preguntas; el modelo es de 0,5B, por lo que su profundidad de razonamiento es limitada.
- Generacion de codigo y matematicas basicas, sin datos de benchmarks en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Prototipado rapido de chatbots: el modelo puede gestionar conversaciones multi-turno en formato instructivo y, gracias a su tamano de 0,5 GB en Q4_K_M, arranca en segundos en CPU o GPU integrada, lo que permite iterar sobre prompts y flujos sin infraestructura dedicada.
- Clasificacion y etiquetado de texto a gran escala: con 294 tok/s de generacion en Strix Halo, se pueden procesar miles de documentos por hora en local para tareas de categorizacion, extraccion de entidades simples o resumenes cortos.
- Generacion de codigo asistida en entornos sin GPU: el modelo cabe en cualquier portatil y puede integrarse en editores o scripts de linea de comandos para autocompletado y explicacion de fragmentos, aceptando la menor calidad frente a modelos mayores.
- Filtrado y enrutado previo en pipelines de agentes: por su baja latencia, puede usarse como primera etapa para decidir si una consulta requiere un modelo mayor, reduciendo coste y tiempo de respuesta en el resto del pipeline.
- Educacion y demos locales: permite mostrar el funcionamiento de un LLM instructivo en aulas o talleres sin conexion a internet ni hardware especializado, con la licencia Apache 2.0 facilitando su redistribucion.
- Pruebas de cuantizacion y benchmarking: el repositorio incluye mediciones reproducibles (KLD, pp512, tg128) que sirven como referencia para evaluar el impacto de Q4_K_M frente a FP16 y para comparar motores de inferencia (llama.cpp, Vulkan, HRX).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de calidad de cuantizacion y de velocidad de inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs FP16 | 92,3 % | 8 x 512 wikitext-2, CPU, 2026-12-16 |
| KLD medio vs FP16 | 0,0293 | `llama-perplexity --kl-divergence` |
| pp512 (prefill) | 11.679 ± 52 tok/s | Strix Halo, HRX, llama.cpp build 5776842df |
| tg128 (generacion) | 294 ± 1,7 tok/s | Strix Halo, HRX, misma ejecucion |
| pp512 (Vulkan, retirado) | 14.483 tok/s | Medicion 2026-09 |
| tg128 (Vulkan, retirado) | 348 tok/s | Medicion 2026-09 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 GB para el archivo Q4_K_M; cabe en cualquier GPU consumer y en memoria unificada de APUs.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el autor mide sobre AMD Ryzen AI Max+ 395 (Radeon 8060S) con memoria unificada.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050, RTX 3060, RTX 4090, iGPU modernas).
- Opciones de despliegue: llama.cpp (ruta usada por el autor), motor 1bit (`1bit serve -m qwen2.5-0.5b-instruct-q4_k_m.gguf --device hrx`), y en general cualquier runtime compatible con GGUF (Ollama, llama-cpp-python); vLLM y TGI no estan documentados para este archivo en la informacion disponible.
- Latencia y throughput: 294 tok/s de generacion y 11.679 tok/s de prefill en Strix Halo con el motor 1bit; en CPU convencional el rendimiento sera menor y no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/Qwen2.5-0.5B-Instruct-GGUF (este) | 0,5B | no disponible | Q4_K_M | Apache 2.0 | Hugging Face, 601 descargas |
| Qwen/Qwen2.5-0.5B-Instruct-GGUF (original) | 0,5B | no disponible | Q4_K_M, Q8_0 y otros | Apache 2.0 | Hugging Face (fuente de este re-host) |
| Qwen/Qwen2.5-0.5B-Instruct (pesos completos) | 0,5B | no disponible | safetensors (FP16/BF16) | Apache 2.0 | Hugging Face |

El repositorio de 1bit-MONSTER se diferencia del original de Qwen unicamente por incluir mediciones de calidad y velocidad propias para su motor; para obtener Q8_0 o cuantizaciones mayores hay que acudir al repositorio de Qwen.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del autor: 92,3 % de coincidencia top-1 frente a FP16, con recomendacion explicita de usar Q8_0 o superior si la calidad importa.
- El modelo base tiene solo 0,5B parametros, por lo que su capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones complejas es limitada en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion elevado en un modelo de este tamano, especialmente en preguntas factuales y generacion de codigo.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto en la informacion proporcionada; conviene consultar la model card original de Qwen2.5-0.5B-Instruct.
- Licencia Apache 2.0: permite uso comercial y redistribucion, pero el autor no ofrece garantias sobre el archivo re-hostado.
- El repositorio es un mirror sin modificaciones; cualquier problema de calidad proviene de la cuantizacion Q4_K_M original de Qwen, no del re-host.
- Las mediciones de rendimiento corresponden a un hardware concreto (Strix Halo) y a un motor concreto (1bit engine); no son extrapolables a otras configuraciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- GGUF original de Qwen: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
