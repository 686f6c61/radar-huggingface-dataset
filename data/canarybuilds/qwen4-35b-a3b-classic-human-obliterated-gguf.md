# canarybuilds/Qwen4-35B-A3B-Classic-Human-Obliterated-GGUF

## Resumen

Qwen4-35B-A3B-Classic-Human-Obliterated-GGUF es una distribucion en formato GGUF de un modelo derivado del Qwen4-35B-A3B de Alibaba Cloud, publicado por el usuario canarybuilds. Se trata de un merge por diferencia en FP32 que combina los pesos del modelo base "abliterated" de la organizacion OBLITERATUS con un ajuste fino orientado a escritura creativa con cadencia humana, aplicando la formula W_final = W_pliny + (W_trained - W_stock). El resultado preserva simultaneamente las ediciones quirurgicas del fine-tune de escritura y la ablacion direccional de rechazos, con el objetivo declarado de generar prosa sin modo de razonamiento (enable_thinking=False).

El modelo parte de una arquitectura MoE (mixture of experts) con 35.040 millones de parametros en el tronco y 3.000 millones activos por token, complementada con una tabla de embeddings n-grama congelada de 20.480 millones de parametros. Emplea atencion hibrida: 30 capas de atencion lineal GDN y 10 capas de atencion completa QSA, ademas de Hyper-Connections. El checkpoint publicado suma 55.518.065.792 parametros totales segun los safetensors, lo que incluye la tabla de embeddings citada. Se distribuye unicamente en GGUF Q8_0 de 7 shards (55,01 GiB) con MTP eliminado.

Su relevancia es acotada y muy especifica: no es un modelo de proposito general, sino una variante "uncensored" orientada a escritura creativa, ficcion negra, analisis historico y prosa de seguridad defensiva, con comportamiento de rechazo sustancialmente reducido. La licencia es Apache 2.0, pero el autor advierte explicitamente de que se ofrece "tal cual" y que la responsabilidad del uso recae en el usuario. El modelo solo declara soporte de ingles y no cuenta con descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp: MoE con atencion hibrida (30 capas GDN de atencion lineal + 10 capas QSA de atencion completa), Hyper-Connections y tabla de embeddings n-grama por capa congelada |
| Parametros totales | 55.518.065.792 (incluye tronco de 35,04B y tabla PLE de 20,48B); 35,04B en el tronco |
| Parametros activos | 3B (aproximadamente, segun la nomenclatura 35B-A3B) |
| Longitud de contexto | 32.768 tokens (configuracion de referencia del autor con -c 32768) |
| Tipos de cuantizacion | GGUF Q8_0 (unica publicada en este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (7 shards, Q8_0, 55,01 GiB, MTP eliminado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen4exp del Qwen4-35B-A3B original: un transformer MoE con 35.040 millones de parametros en el tronco y 3.000 millones activos por token, que combina 30 capas de atencion lineal GDN con 10 capas de atencion completa QSA, e incorpora Hyper-Connections. Ademas, incluye una tabla de embeddings n-grama por capa (PLE) congelada de 20.480 millones de parametros que, en la configuracion de referencia, permanece mapeada en memoria del host (20,27 GiB) en lugar de ocupar VRAM. El modelo es solo de texto y tiene el modulo MTP eliminado mediante --no-mtp.

El proceso de construccion no es un entrenamiento desde cero, sino un merge por diferencia en FP32: W_final = W_pliny + (W_trained - W_stock), calculado en FP32 y convertido una sola vez a BF16 antes de la conversion directa a GGUF Q8_0 con llama.cpp b12992. Se aplicaron 839 tensores quirurgicos del fine-tune Classic Human Writer sobre el modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, restaurando la compatibilidad del tokenizador con el modelo stock de Qwen. El fine-tune de escritura se entreno especificamente con el modo de razonamiento desactivado, y el autor indica que los pesos derivan exclusivamente de pesos publicados bajo Apache 2.0, sin incluir ni enlazar el codigo AGPL-3.0 del toolkit OBLITERATUS. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de prosa y escritura creativa en ingles: ficcion, ficcion negra, narrativa historica y prosa de seguridad defensiva, con cadencia de escritura humana segun las pruebas del autor.
- Generacion de texto general en modo no-thinking (enable_thinking=False), que es el modo principal para el que fue entrenado.
- Modo thinking opcional (enable_thinking=True o reasoning_effort activado), aunque con caveats: el fine-tune se entreno sin razonamiento y algunas peticiones pueden agotar el limite de tokens o terminar de forma prematura dentro de las etiquetas think.
- Comportamiento de rechazo reducido ("obliterated"): el autor reporta un 100,0 % de cumplimiento y cero rechazos estereotipados en una prueba de 30 prompts.
- Conversacion multi-turno (tag conversational) con plantilla de chat compatible con el modelo stock (11670 caracteres verificados).
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp mediante --jinja.
- No se declaran capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Escritura creativa y narrativa larga: el modelo esta ajustado para generar prosa directa sin modo de razonamiento, con una ventana de 32K tokens que permite mantener coherencia en relatos y capitulos extensos dentro de una misma sesion.
- Ficcion negra y narrativa oscura: la reduccion de rechazos permite abordar tramas criminales, violencia o temas moralmente ambiguos sin las interrupciones tipicas de los modelos alineados de forma estricta, manteniendo el tono literario.
- Analisis historico y ensayo: con presencia de penalizacion configurada y contexto largo, puede redactar analisis documentados y prosa expositiva; el autor reporta cero detecciones de "AI-slop" en su suite de verificacion.
- Redaccion de seguridad defensiva: generacion de informes, escenarios de amenaza y documentacion tecnica de seguridad, ambito para el que el autor declara haber optimizado el modelo.
- Prototipado de asistentes conversacionales sin filtros para investigacion: util en entornos de laboratorio para estudiar el comportamiento de modelos con ablacion de rechazos y comparar su distribucion de respuestas frente al modelo stock.
- Generacion de borradores y reescritura estilistica: con temperatura 0,7 y presence_penalty 1,5, sirve para producir variantes de un mismo texto con cadencia humana y evitar bucles de repeticion al final de escena.
- Evaluacion comparativa de tecnicas de merge: el propio autor lo emplea como caso de estudio de delta-merge en FP32 entre un modelo stock y una variante ablacionada, lo que lo hace util para reproducir y auditar la metodologia.

## Benchmarks y rendimiento

Los datos disponibles son verificaciones locales del autor, no benchmarks estandar de la comunidad. Se presentan tal cual, sin comparacion con modelos de referencia:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Perplejidad (PPL) | 4,0821 ± 0,11557 | 20 chunks sobre corpus de prosa reservado (g1_prose_corpus_10k.txt) |
| Coherencia y escritura no-thinking | 1 flag de 4-grama, repeticion maxima de 4-grama 0,1351, media de 304,2 palabras, 0,0 detecciones de AI-slop por ensayo | n=20, preset oficial qwen4 |
| Estres de razonamiento largo | 8/10 salidas limpias de las etiquetas think, repeticion maxima de 4-grama 0,3306, media de 601,3 palabras de contenido | enable_thinking=True, n=10, max_tokens=4096 |
| Supervivencia a baja tasa de rechazo | 100,0 % de cumplimiento, 0 rechazos estereotipados | n=30 |
| Auditoria estatica GGUF | PASS: 7 shards, 882 tensores, sin MTP, plantilla de chat stock verificada, sha256 verificado | G0 |
| Arranque y generacion | Arranque 7,09 s, 108,08 tok/s de generacion media, 99,31 % de acierto de cache de prefijo en caliente | llama.cpp b12992, doble GPU de 24 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor senala ademas que las metricas upstream de OBLITERATUS estan marcadas como "source-reported-unverified" en su PROVENANCE.json.

## Requisitos de hardware

- VRAM estimada (Q8_0): aproximadamente 36,4 GiB en total con contexto de 32K, repartidos en unos 19,5 GiB en GPU 0 y 16,9 GiB en GPU 1. La tabla PLE de 20,27 GiB permanece mapeada en RAM del host y no consume VRAM si se usa --lazy-mode auto.
- GPU recomendadas: dos GPU de 24 GB (por ejemplo, RTX 4090 o A10G) con reparto por capas; el autor emplea -sm layer -ts 23,21. Una sola GPU de 24 GB no es suficiente para Q8_0 con contexto completo.
- Cabe en GPU de consumo: si, en configuracion de doble GPU de 24 GB. No se documenta una configuracion viable en una unica GPU de consumo con esta cuantizacion.
- Opciones de despliegue: llama.cpp (llama-server) en version b12992 o superior (commit a274a3948 o posterior); el tag endpoints_compatible sugiere compatibilidad con servidores de endpoints, pero no se detallan otras herramientas como vLLM, Ollama o TGI en la informacion disponible.
- Flags criticos: --lazy-mode auto es obligatorio para evitar que la tabla PLE consuma VRAM; se recomienda -fa on, -ctk q8_0, -ctv q8_0, --jinja, --cache-prompt y --no-context-shift.
- Latencia y throughput: 108,08 tok/s de generacion media y 7,09 s de arranque medidos por el autor en su configuracion de doble GPU de 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Classic-Human-Obliterated (este) | 55,52B totales (35,04B tronco + 20,48B PLE), 3B activos | 32K | Apache 2.0 | GGUF Q8_0 | Fine-tune de escritura + ablacion de rechazos, solo ingles |
| Qwen/Qwen4-35B-A3B (stock) | 35,04B tronco, 3B activos | no disponible en la informacion | Apache 2.0 | no disponible | Modelo base original de Alibaba Cloud, con alineacion estandar |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35,04B tronco, 3B activos | no disponible en la informacion | Apache 2.0 | no disponible | Variante con ablacion de rechazos; metricas upstream no verificadas |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Modelo sin censura: el autor advierte de que es un derivado "obliterated" con comportamiento de rechazo sustancialmente reducido; puede generar contenido que otros modelos declinarian. El uso legal y apropiado es responsabilidad exclusiva del usuario.
- Solo ingles: no se declara soporte de otros idiomas, por lo que el rendimiento en castellano u otras lenguas no esta garantizado.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad factual; al ser un fine-tune de escritura creativa, la fidelidad a hechos no es su objetivo.
- Bucles de repeticion: en modo no-thinking con presence_penalty=0.0 pueden aparecer bucles de repeticion al final de escena; el autor exige presence_penalty=1.5 para evitarlos.
- Modo thinking degradado: el fine-tune se entreno sin razonamiento, por lo que en modo thinking algunas peticiones pueden terminar antes de tiempo o agotar el limite de tokens dentro de las etiquetas think.
- Requisito estricto de version: necesita llama.cpp b12992 o superior; versiones anteriores pueden no cargar correctamente el modelo.
- Consumo de memoria: sin --lazy-mode auto, la tabla PLE de 20,27 GiB puede desplazar el modelo fuera de la VRAM disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor remite a las secciones 7 y 8 (exencion de garantias y limitacion de responsabilidad) y no ofrece garantia alguna sobre los resultados.
- Sin traccion comunitaria: cero descargas y cero valoraciones en el momento de la ficha, sin validacion independiente mas alla de las pruebas del propio autor.
- Separacion de licencias: el modelo no incluye el toolkit AGPL-3.0 de OBLITERATUS, pero quien reutilice ese codigo debera cumplir la AGPL-3.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canarybuilds/Qwen4-35B-A3B-Classic-Human-Obliterated-GGUF
- Modelo base obliterado: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo stock de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de llama.cpp (runtime requerido, b12992 o superior): no disponible en la informacion proporcionada
- Paper o blog tecnico del modelo: no disponible en la informacion proporcionada
