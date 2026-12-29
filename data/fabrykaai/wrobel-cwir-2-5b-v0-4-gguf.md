# FabrykaAI/Wrobel-Cwir-2.5B-v0.4-GGUF

## Resumen

Wrobel-Cwir-2.5B-v0.4-GGUF es la version cuantizada en formato GGUF del modelo SlayerLab/Wrobel-Cwir-2.5B-v0.4, un modelo de lenguaje local de 2.458.992.960 parametros desarrollado por Fabryka AI / SlayerLab (Arkadiusz Słota). Se trata de un modelo orientado al polaco (polish-first) diseñado para operar como agente autonomo de programacion y uso de herramientas dentro de Oh-My-Pi (OMP), LM Studio y llama-server. La arquitectura combina 36 capas hibridas de ShortConv y atencion Grouped-Query Attention (GQA), con un contexto declarado de 65536 tokens.

La relevancia de esta publicacion es doble: por un lado, pone a disposicion de la comunidad una cuantizacion Q8_0 de 2.44 GiB que cabe en GPU de consumo; por otro, el propio autor advierte explicitamente de que es un checkpoint de investigacion en progreso (WIP) que no supero su umbral interno de calidad. En un bucle real de agentes OMP sobre 10 tareas, el modelo resolvio 3 de 10 con 2 loops, frente al umbral de 7/10 sin loops, y muestra regresion en el eje D (reaccion a errores de herramienta) del benchmark NARZĘDZIA-PL.

El repo acumula 483 descargas y 0 likes en el momento de redactar esta ficha, y fue publicado el 26 de diciembre de 2026. Su utilidad practica principal es la experimentacion en entornos locales de agentes con tool calling en polaco e ingles, siempre con ejecucion en sandbox.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 36 capas de ShortConv + Grouped-Query Attention (GQA) |
| Parametros totales | 2.458.992.960 (2.46B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65536 tokens (configuracion recomendada de llama-server) |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | GGUF (generado desde pesos bf16 con llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida de 36 capas que combinan ShortConv (convoluciones de estado corto) con atencion Grouped-Query Attention, dentro de la familia de arquitecturas LFM3 (liquid/lfm3 segun los tags). El checkpoint deriva de SlayerLab/Wrobel-Cwir-2.5B-v0.4 mediante depth up-scaling heredado de la version v0.3, y se entreno con multi-turn SFT en la version v0.4.

La cuantizacion GGUF se convirtio con llama.cpp a partir de los pesos bf16 del modelo base. Ademas de la cuantizacion, la unica diferencia respecto al repositorio bf16 es la plantilla Jinja embebida: el prompt de generacion emite siempre un prefijo cerrado de etiquetas think (con enable_thinking por defecto en false) y los argumentos de llamadas a herramientas en formato JSON string se parsean mediante fromjson, lo que permite bucles multi-turno compatibles con OpenAI sin flags adicionales en el cliente. El numero de tokens de entrenamiento, la composicion exacta del dataset, y si se aplicaron tecnicas de RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en polaco e ingles.
- Soporte de tool calling y function calling en formato compatible con OpenAI, con bucle multi-turno.
- Operacion como agente de programacion dentro de Oh-My-Pi (OMP), incluyendo uso de herramientas glob y grep.
- Razonamiento de multiples pasos con control de pensamiento mediante etiquetas think (desactivado por defecto via enable_thinking).
- Integracion nativa con llama.cpp (release b11960 o superior con soporte LFM3) y LM Studio.
- Ejecucion local en entornos de navegacion por repositorios limitada al directorio de trabajo.

## Casos de uso

- Agentes de programacion locales en polaco: el modelo puede ejecutarse con ollama/llama-server y conectarse a OMP dentro de un repositorio para tareas de edicion y exploracion de codigo, aprovechando el contexto de 65536 tokens para mantener la sesion completa.
- Automatizacion de tareas de busqueda en repositorios: mediante las herramientas glob y grep expuestas por OMP, el modelo puede localizar archivos y patrones en arboles de codigo acotados al directorio de trabajo.
- Asistentes conversacionales en polaco: la ventana de contexto de 65536 tokens permite mantener conversaciones multi-turno largas con historial persistente sin segmentacion agresiva.
- Prototipos de tool calling compatibles con OpenAI: la plantilla Jinja con fromjson simplifica la integracion en clientes existentes sin modificar el esquema de argumentos.
- Evaluacion comparativa de arquitecturas hibridas ShortConv/GQA: util como checkpoint de referencia para investigadores que comparan latencia y calidad frente a transformers densos de tamano similar.
- Despliegues de bajo presupuesto en GPU de consumo: la cuantizacion Q8_0 (2.44 GiB) permite servir el modelo en tarjetas de 8 GB o 12 GB para equipos de desarrollo.
- Entornos de experimentacion en investigacion NLP en polaco: adecuado para iterar prompts y plantillas sin depender de APIs externas.

## Benchmarks y rendimiento

Los resultados publicados en la model card del autor son escasos y en su mayoria negativos:

| Benchmark | Resultado | Referencia |
|---|---|---|
| OMP-VAL (delta) | +0.116 [+0.027; +0.212] | Mejora reportada frente a baseline |
| Bucle real OMP (10 tareas) | 3/10 con 2 loops | Umbral interno: >= 7/10 sin loops |
| NARZĘDZIA-PL eje D (reaccion a error de herramienta) | 16/40 | Regresion reportada |
| Veredicto interno | NOT A WIN | Checkpoint liberado aun sin pasar umbral |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2.5 GB en Q8_0 para el archivo de pesos; sumando overhead de contexto de 65536 tokens y buffers de llama.cpp, el consumo efectivo ronda los 4-6 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores para el contexto completo; A100/H100 no son necesarios.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizacion Q8_0 y contexto reducido; para 65536 tokens de contexto se recomienda al menos 12 GB.
- Opciones de despliegue: llama-server con --jinja y --n-gpu-layers 99 (release b11960 o posterior con soporte LFM3), LM Studio con versiones recientes que incluyan LFM3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-Cwir-2.5B-v0.4-GGUF | 2.46B | 65536 | pl, en | LFM Open License v1.0 | Hugging Face (GGUF) |
| Modelos comparables de 2-3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (misma arquitectura, mismo tamano o misma tarea de agente polaco), por lo que la comparativa cuantitativa figura como no disponible. Como referencia generica del segmento, otros modelos abiertos de ~2-3B publican benchmarks estandar, pero no se dispone de datos que permitan una comparacion directa con el presente modelo.

## Limitaciones y advertencias

- Checkpoint WIP: el autor lo describe como un checkpoint de investigacion liberado deliberadamente pese a no pasar el umbral interno de calidad (3/10 en OMP, veredicto NOT A WIN).
- Regresion conocida en el eje D de NARZĘDZIA-PL (reaccion a errores de herramienta, 16/40), lo que implica riesgo de fallos en bucles de agente ante respuestas de error.
- Riesgo de alucinacion en tool calling y generacion de codigo: los outputs deben ejecutarse en sandbox.
- Cobertura linguistica limitada a polaco e ingles; rendimiento fuera de estos idiomas no disponible.
- Restriccion de licencia: la LFM Open License v1.0 permite uso comercial solo a usuarios o entidades legales con ingresos anuales no superiores a 10 millones de USD.
- Requiere runtime llama.cpp con soporte LFM3 (b11960 o posterior); versiones antiguas de LM Studio devuelven el error "unsupported architecture".
- La ejecucion debe lanzarse dentro del directorio del repositorio objetivo (no en %TEMP%) para acotar los escaneos de glob/grep.
- No constituye asesoramiento profesional segun indicacion explicita del autor.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/FabrykaAI/Wrobel-Cwir-2.5B-v0.4-GGUF
- Hugging Face (modelo base bf16): https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.4
- Licencia LFM Open License v1.0: archivo LICENSE en el repositorio del modelo.
- Repositorio llama.cpp (para la version b11960 o superior, no disponible la URL exacta en la informacion proporcionada).
