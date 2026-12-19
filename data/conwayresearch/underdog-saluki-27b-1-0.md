# ConwayResearch/Underdog-Saluki-27B-1.0

## Resumen

Underdog Saluki 27B 1.0 es una cuantización agresiva a 2 bits del modelo Qwen3.8-27B, publicada por ConwayResearch (Loyal AI) y distribuida como un único fichero GGUF de 7,89 GB. El objetivo declarado es comprimir un modelo de 27B parámetros (54 GB en precisión completa) por debajo de los 8 GB manteniendo intacta la capacidad de tool calling y function calling, que suele ser la primera habilidad en degradarse con cuantizaciones de muy baja precisión. Está pensado para ejecutarse en llama.cpp estándar sin parches ni forks.

La propuesta es relevante porque permite desplegar un modelo de razonamiento y agentes de 27B en hardware de consumo (GPU con 8-12 GB de VRAM o Apple silicon), con una ventana de contexto configurable de hasta 32.768 tokens y modo thinking activado por defecto. El autor reporta una retención media del 96% en nueve benchmarks frente al modelo completo y resultados superiores en tool calling (88/120 frente a 84/120 en Underdog Bench) y en llamadas paralelas (42 frente a 35).

La arquitectura subyacente es la de Qwen3.8-27B (transformer denso, 26.895.998.464 parámetros), cuantizada con un esquema mixto IQ2 y calibrada con imatrix. La licencia es CC BY-NC 4.0, por lo que el uso comercial requiere una licencia separada del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B) |
| Parametros totales | 26.895.998.464 (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo (`-c 32768`); no se especifica el maximo nativo |
| Tipos de cuantizacion | GGUF IQ2 mixto (fichero principal `IQ2-mix`); add-on de vision en F16 y Q8_0 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC BY-NC 4.0 (uso no comercial; comercial bajo licencia aparte) |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales: tamano del fichero principal 7,89 GB; tamano del repo 9,5 GB; add-on de vision `mmproj-Underdog-Saluki-27B-1.0-F16.gguf` (928 MB) o `-Q8_0.gguf` (629 MB); runtime stock llama.cpp; descargas 498.773; likes 694.

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento desde cero. Parte de Qwen3.8-27B (Qwen team) y de la cuantizacion intermedia Qwen3.8-27B-GSQ-RCO-GGUF de ISTA-DASLab, ambos bajo Apache 2.0. Sobre esa base, ConwayResearch aplica una cuantizacion mixta de 2 bits con calibracion imatrix, ajustada especificamente para preservar el comportamiento de tool calling y function calling. No se proporcionan datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica destacable es el propio esquema de cuantizacion: en lugar de una cuantizacion uniforme a 2 bits, se usa una mezcla de precisiones por capa/tensor (IQ2-mix) calibrada con imatrix, lo que permite mantener las capacidades de llamada a herramientas con una reduccion de tamano de 54 GB a 7,89 GB (factor aproximado de 6,8x). El modelo conserva el modo thinking de Qwen3.8, activado por defecto y desactivable por peticion mediante `chat_template_kwargs` con `enable_thinking: false`. El chat template de Qwen3.8 se activa con `--jinja` en llama.cpp y gestiona tanto las llamadas a herramientas como el razonamiento. La vision es un add-on separado (proyector multimodal `mmproj`), no forma parte del fichero principal.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, con modo thinking activado por defecto y desactivable por peticion.
- Tool calling y function calling, con soporte de llamadas paralelas; el autor reporta 88/120 en Underdog Bench y 42/100 en tareas paralelas de BFCL v4.
- Razonamiento multi-paso y uso en agentes, con resultados en SWE-bench Verified (30/50 issues resueltos), MuSR (67,5) y tareas de matemáticas de competición (AIME 2025: 79,2 avg@4; AIME 2026: 80,0 avg@4).
- Generacion de codigo: MBPP+ 78,0.
- Cumplimiento de instrucciones: IFEval 93,5 e IFBench 72,7 en configuracion prompt-loose.
- Capacidades multilingues limitadas al ingles segun los metadatos del Hub.
- Vision opcional mediante add-on `mmproj` (F16 o Q8_0), enviando imagenes por la API de chat compatible con OpenAI.
- Compatible con la API de chat de OpenAI a traves de `llama-server` en el puerto 8080, y con Ollama (probado con Ollama 0.40.4 en Apple silicon).

## Casos de uso

- Agentes de tool calling en local: el modelo puede gestionar bucles de llamadas a herramientas con llamadas paralelas (42/100 en BFCL v4 paralelo) y ejecutarse en llama.cpp estandar con `--jinja`, lo que permite montar agentes sobre hardware de consumo sin depender de APIs externas.
- Asistente de codigo en IDE o CLI: con MBPP+ 78,0 y SWE-bench Verified 30/50, es adecuado para autocompletado, generacion de funciones y resolucion de issues acotadas en un entorno local con 8-12 GB de VRAM.
- Automatizacion de flujos con function calling en produccion interna: al hablar la API de chat de OpenAI, se integra en pipelines existentes cambiando solo la URL base; el modo thinking off con temperatura 0 da respuestas rapidas y deterministas para llamadas a herramientas.
- Razonamiento y resolucion de problemas matematicos en entornos educativos o de investigacion no comercial: AIME 2025 79,2 y AIME 2026 80,0 avg@4 lo sitúan como alternativa local a modelos mayores, con la salvedad de la licencia no comercial.
- Procesamiento de documentos con imagenes en local: con el add-on `mmproj` (629-928 MB) se pueden enviar imagenes por la API de chat para tareas de extraccion o descripcion, manteniendo todo el pipeline en una sola maquina.
- Despliegue en Apple silicon con Ollama: el autor reporta que chat, thinking y tool calling funcionan en Ollama 0.40.4 sobre Apple silicon, lo que permite usar el modelo en portatiles Mac sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: al ser una cuantizacion de 2 bits con benchmarks publicados frente al modelo completo, sirve como referencia para estudiar el impacto de la cuantizacion agresiva en tool calling y razonamiento.

## Benchmarks y rendimiento

Los datos provienen del autor (ConwayResearch), ejecutados en llama.cpp estandar. Underdog Bench son 120 tareas de BFCL v4 congeladas antes de evaluar, con thinking off y temperatura 0. Las puntuaciones publicas del modelo completo provienen de un harness distinto.

| Benchmark | Saluki 27B 1.0 | Qwen3.8-27B completo | Notas |
|---|---|---|---|
| Underdog Bench (tool calling, 120 tareas) | 88 | 84 | Thinking off, temp 0 |
| BFCL v4 paralelo (100 tareas) | 42 | 35 | Checker oficial, thinking off |
| SWE-bench Verified (50 issues) | 30 | 33 | Mismo harness |
| IFEval (prompt-loose) | 93,5 | 91,5 | Publico |
| IFBench (prompt-loose) | 72,7 | 71,0 | Publico |
| MBPP+ | 78,0 | 83,9 | Publico |
| MuSR | 67,5 | 79,6 | Publico |
| AIME 2025 (avg@4) | 79,2 | 96,7 | Publico |
| AIME 2026 (avg@4) | 80,0 | 94,6 | Publico |

Comparativa adicional en tool calling: Bonsai 2 (5,95 GB) obtiene 70/120 frente a 88/120 de Saluki. Retencion media reportada: 96% en nueve benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero principal ocupa 7,89 GB; con contexto de 32.768 tokens y overhead de KV cache, se recomienda un minimo de 10-12 GB de VRAM o memoria unificada. Con el add-on de vision F16 (928 MB) o Q8_0 (629 MB), sumar ese espacio.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para contexto largo y vision; RTX 4070/4080 (12-16 GB) para texto con contexto moderado. En datacenter, A100/H100 funcionan pero son sobredimensionadas para un modelo de 8 GB.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con contexto reducido, y en Apple silicon con memoria unificada de 16 GB o mas (probado en Ollama 0.40.4).
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -ngl 99 -fa on -c 32768`), Ollama (creando un Modelfile desde el GGUF), y cualquier aplicacion construida sobre llama.cpp. No se menciona soporte de vLLM ni TGI para este fichero GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Ajustes recomendados por el autor: uso general con thinking on, temperature 0,6, top_p 0,95, top_k 20; tool calls rapidos con thinking off (`enable_thinking: false`) y temperature 0.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Tool calling (Underdog Bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Underdog Saluki 27B 1.0 | 27B (denso) | 7,89 GB (IQ2-mix) | 32.768 tokens (config. ejemplo) | 88/120 | CC BY-NC 4.0 | GGUF en Hugging Face |
| Qwen3.8-27B (completo) | 27B (denso) | 54 GB | No disponible | 84/120 | Apache 2.0 | Pesos completos |
| Bonsai 2 | No disponible | 5,95 GB | No disponible | 70/120 | No disponible | No disponible |

Saluki se posiciona como una alternativa de 2 bits que iguala o supera al modelo completo en tool calling y llamadas paralelas, con una huella 6,8x menor, a costa de perder entre un 15 y un 20% en matemáticas de competicion y en MuSR, y de una licencia no comercial.

## Limitaciones y advertencias

- Retiene aproximadamente el 82-85% de la puntuacion del modelo completo en matematicas de competicion (AIME 2025: 79,2 frente a 96,7).
- Punto debil en acertijos de instrucciones a nivel de letra (palindromos, reglas de vocales, orden alfabetico).
- Aproximadamente una quinta parte de las respuestas con llamadas paralelas presentan pequenos errores de formato.
- Con thinking activado, tiende a razonar de forma extensa antes de responder, lo que aumenta la latencia.
- La vision es un add-on separado: el fichero principal es solo texto y requiere descargar el `mmproj` (629-928 MB) para procesar imagenes.
- Idioma limitado al ingles segun los metadatos; no se garantiza rendimiento en castellano.
- Licencia CC BY-NC 4.0: el uso comercial requiere licencia separada (contacto: license@conway.tech). Los modelos base Qwen3.8-27B y Qwen3.8-27B-GSQ-RCO-GGUF son Apache 2.0.
- Riesgo de alucinacion inherente a modelos de 27B cuantizados a 2 bits; no se han publicado evaluaciones de calibracion ni de tasas de alucinacion.
- Los benchmarks de Underdog Bench son 120 tareas, una muestra modesta; el propio autor advierte que diferencias de pocas tareas pueden ser variacion entre ejecuciones.
- No se dispone de datos de latencia, throughput ni consumo energetico para planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Model overview: https://loyal.ai/saluki
- Loyal AI: https://loyal.ai/
- Modelo base: Qwen/Qwen3.8-27B (no se proporciona URL directa en la informacion disponible)
- Cuantizacion base: ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF (no se proporciona URL directa en la informacion disponible)
- Contacto de licencia comercial: license@conway.tech
