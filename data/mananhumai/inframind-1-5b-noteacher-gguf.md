# Mananhumai/inframind-1.5b-noteacher-GGUF

## Resumen

InfraMind-1.5B (variante noteacher, en formato GGUF) es un ajuste fino supervisado de Qwen/Qwen2.5-1.5B-Instruct orientado a diagnostico de infraestructura de GPU y despliegue de LLM. El modelo recibe una consulta operativa y devuelve un unico objeto JSON con campos estructurados: categoria del problema (taxonomia de 31 clases), diagnostico, evidencias, causas posibles, acciones recomendadas, estimacion de memoria en GiB, viabilidad, informacion faltante, metricas de verificacion, incertidumbre y abandono (abstain). Lo desarrolla el autor independiente Mananhumai como parte del estudio InfraMind-1.5B, sin afiliacion con GMI Cloud, NVIDIA, Alibaba/Qwen ni DeepSeek.

El ajuste se realizo con QLoRA de 4 bits sobre 3.000 respuestas generadas por plantilla y verificadas con calculadora (ejecucion de control, sin modelo profesor), durante 1 epoca y 94 pasos de optimizador con semilla 42, en una GPU de portatil de 2 GB (NVIDIA MX330). El checkpoint se distribuye en tres cuantizaciones GGUF (Q8_0, Q5_K_M y Q4_K_M) para llama.cpp, ademas de un repositorio con pesos fp16 fusionados en safetensors y otro con el adaptador LoRA de 74 MB.

Su relevancia es sobre todo metodologica: es un ejemplo transparente de ajuste de dominio con recursos minimos, con evaluacion preregistrada y telemetria sintetica. Los propios resultados publicados por el autor muestran que el modelo no alcanza los objetivos fijados y queda por debajo de un sistema de reglas determinista en precision dentro de distribucion, por lo que debe tratarse como material de investigacion y no como software de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct); no disponible el detalle interno en la informacion proporcionada |
| Parametros totales | 1,5B (segun el identificador del modelo y el modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de inferencia usa `-c 4096` |
| Tipos de cuantizacion | GGUF Q8_0, Q5_K_M y Q4_K_M |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repositorio); safetensors fp16 fusionados y adaptador LoRA en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parametros, y se ajusta mediante QLoRA de 4 bits con un adaptador de rango no especificado en la informacion disponible. El conjunto de entrenamiento consta de 3.000 respuestas generadas por plantilla y verificadas con calculadora, correspondientes a una ejecucion de control sin modelo profesor. El entrenamiento se limito a 1 epoca y 94 pasos de optimizador, con semilla 42, sobre una GPU NVIDIA MX330 de 2 GB de VRAM.

Los pesos resultantes se fusionaron en fp16 y se convirtieron a GGUF con llama.cpp build b13335. La tarea de salida es estrictamente estructurada: un objeto JSON con once claves fijas. El prompt de sistema recomendado por el autor define el rol de asistente de diagnostico de infraestructura de GPU y despliegue de LLM, exige colocar solo hechos del enunciado en `evidence` y las hipotesis en `possible_causes`, y prohibe inventar cifras. No se mencionan innovaciones como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido; la model card no incluye etiquetas think.

## Capacidades

- Generacion de texto con salida restringida a un objeto JSON de esquema fijo con once claves: `problem_category`, `diagnosis`, `evidence`, `possible_causes`, `recommended_actions`, `estimated_memory_gib`, `feasible`, `missing_information`, `verification_metrics`, `uncertainty` y `abstain`.
- Clasificacion de problemas de infraestructura de GPU y serving de LLM dentro de una taxonomia de 31 categorias.
- Diagnostico asistido con separacion explicita entre evidencia observada y causas hipoteticas.
- Estimacion de memoria en GiB y evaluacion de viabilidad de despliegue (con precision muy baja segun los propios resultados).
- Mecanismo de abandono (`abstain`) y campo de incertidumbre declarada.
- Sugerencia de metricas de verificacion para validar el diagnostico.
- Retencion parcial de instrucciones generales: 70,0 % en Q8_0 y 65,0 % en Q4_K_M sobre 40 casos.
- No dispone de tool calling, function calling, capacidades de agente multi-paso, vision, audio ni soporte multilingue: solo ingles.

## Casos de uso

- Triage de incidencias de serving en un panel interno: el modelo recibe la descripcion de un fallo (OOM al cargar un modelo, latencia alta, error de arranque de servidor) y devuelve un JSON con categoria, diagnostico y acciones sugeridas que un operador humano revisa antes de actuar. Es adecuado porque el formato de salida es consumible directamente por una interfaz de triage.
- Generacion de borradores de runbook: a partir de una consulta sobre un sintoma concreto, el modelo produce una lista de acciones recomendadas y metricas de verificacion que el equipo de SRE edita y valida antes de incorporarlas a la documentacion.
- Filtrado previo de tickets de soporte: se usa para clasificar consultas en las 31 categorias de la taxonomia y descartar las que no pertenecen al dominio, aprovechando el campo `missing_information` para pedir datos adicionales al usuario.
- Extraccion estructurada de evidencia: el campo `evidence` obliga a citar solo hechos presentes en el enunciado, lo que permite usar el modelo como paso previo de normalizacion de informes de incidencia antes de pasarlos a un sistema de reglas o a un calculador deterministico.
- Evaluacion comparativa de tecnicas de ajuste: al publicar resultados preregistrados frente al modelo base, al modelo base con prompt optimizado y a un sistema de reglas, sirve como referencia reproducible para estudiar el efecto de QLoRA en dominios tecnicos con pocos datos.
- Prototipado en CPU o hardware muy limitado: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo con llama.cpp en equipos sin GPU, lo que facilita demos y pruebas de concepto de asistentes de diagnostico en entornos de laboratorio.
- Investigacion sobre calibracion y abandono: los campos `uncertainty` y `abstain`, junto con la metrica de F1 de abandono (50,0 % en Q8_0), lo convierten en un banco de pruebas para estudiar cuando un modelo pequeno deberia rechazar una consulta.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un subconjunto preregistrado de 280 elementos de InfraMind-Bench-V1 con escenarios simulados. Sistemas comparados: A = Qwen2.5-1.5B-Instruct base en Q8_0 con prompt simple; B = base con prompt optimizado; C = sistema de reglas determinista con calculadora de memoria.

| Metrica | Este modelo Q8_0 | Este modelo Q4_K_M | Base (A) | Base + prompt (B) | Sistema de reglas (C) |
|---|---:|---:|---:|---:|---:|
| Precision de diagnostico en test (n=150) | 34,0 % | 30,0 % | 0,0 % | 8,0 % | 45,3 % |
| Precision de diagnostico fuera de distribucion (n=50) | 18,0 % | 2,0 % | 0,0 % | 2,0 % | 40,0 % |
| JSON estricto en test | 90,0 % | 92,7 % | 0,0 % | 39,3 % | 100,0 % |
| Esquema valido en test | 66,0 % | 58,0 % | 0,0 % | 92,0 % | 100,0 % |
| Correccion numerica en test (n=63) | 4,8 % | 1,6 % | 0,0 % | 0,0 % | 69,8 % |
| F1 de abandono en test | 50,0 % | 51,4 % | 21,3 % | 12,9 % | 36,4 % |
| Tasa de recomendaciones no respaldadas en test | 0,0 % | 0,0 % | 0,0 % | 1,4 % | 0,0 % |
| Consistencia contrafactual (20 pares) | 15,0 % | 0,0 % | 5,0 % | 0,0 % | 85,0 % |
| Retencion de instrucciones generales (40) | 70,0 % | 65,0 % | 62,5 % | 62,5 % | 0,0 % |

Bootstrap emparejado con 5.000 remuestreos (Q8_0, test salvo indicacion):

| Comparacion | Diferencia (pp) | IC 95 % emparejado |
|---|---:|---|
| Este modelo Q8_0 menos A, precision en test | +34,0 | [+26,7, +41,3] |
| Este modelo Q8_0 menos A, precision fuera de distribucion | +18,0 | [+8,0, +28,0] |
| Este modelo Q8_0 menos B, precision en test | +26,0 | [+17,3, +34,7] |
| Este modelo Q8_0 menos B, precision fuera de distribucion | +16,0 | [+4,0, +28,0] |
| Este modelo Q8_0 menos C, precision en test | -11,3 | [-23,3, +0,7] |
| Este modelo Q8_0 menos C, precision fuera de distribucion | -22,0 | [-40,0, -2,0] |
| Profesor F Q8_0 menos este modelo Q8_0, precision en test | -6,7 | [-12,7, -0,7] |
| Profesor F Q8_0 menos este modelo Q8_0, precision fuera de distribucion | +30,0 | [+16,0, +44,0] |

Ninguno de los objetivos preregistrados se cumplio: precision mayor o igual al 85 %, correccion numerica mayor o igual al 90 %, F1 de abandono mayor o igual al 85 %, consistencia contrafactual mayor o igual al 85 % y fuera de distribucion mayor o igual al 75 %. El modelo no supera a un sistema de reglas simple en precision dentro de distribucion. Los experimentos preregistrados de LoRA r64 en la nube y de ajuste completo no se ejecutaron por falta de acceso al GMI Cluster Engine. En el conjunto suplementario Challenge-V1 (100 escenarios nuevos generados por IA y no revisados), la correccion semantica fue del 19,0 % y ninguna de las 25 estimaciones de memoria quedo dentro de tolerancia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. El repositorio ocupa 3,8 GB en total porque contiene las tres cuantizaciones; el autor no publica el tamano de cada archivo. El recuento de parametros figura como no verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- GPU recomendadas: no disponibles. El entrenamiento se realizo en una NVIDIA MX330 de 2 GB, lo que da una referencia del orden de magnitud del ajuste, no de la inferencia.
- Compatibilidad con GPU de consumo: el autor indica que los GGUF son aptos para llama.cpp en CPU y que se puede anadir `-ngl 99` para descargar capas en GPU, sin especificar modelos concretos.
- Opciones de despliegue: llama.cpp mediante `llama-server` con API compatible con OpenAI; el ejemplo del autor arranca en CPU con 4 hilos y contexto de 4096 (`-c 4096 -t 4 --port 8080`). El repositorio esta marcado como compatible con endpoints. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion recomendada es voraz (greedy).
- Descarga: `hf download Mananhumai/inframind-1.5b-noteacher-GGUF inframind-1.5b-noteacher-q4_k_m.gguf --local-dir .` con `huggingface_hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InfraMind-1.5B noteacher (Q8_0) | 1,5B | No disponible (ejemplo con 4096) | 34,0 % de precision en test; 18,0 % fuera de distribucion | Apache 2.0 | GGUF, safetensors fp16 y LoRA en Hugging Face |
| Qwen2.5-1.5B-Instruct (base, A) | 1,5B | No disponible en la informacion proporcionada | 0,0 % de precision en test con prompt simple; 8,0 % con prompt optimizado | Apache 2.0 | Hugging Face |
| Sistema de reglas determinista con calculadora (C) | No aplica | No aplica | 45,3 % en test; 40,0 % fuera de distribucion; 100 % de JSON estricto | No disponible | Interno del estudio, no liberado |
| Modelo profesor F (sibling asistido) | No disponible | No disponible | 6,7 pp menos en test y 30,0 pp mas fuera de distribucion que este modelo | No disponible | No liberado |

Frente al modelo base, el ajuste aporta una mejora clara en precision de diagnostico y en adherencia al JSON estricto, pero degrada el esquema valido (66,0 % frente al 92,0 % del base con prompt optimizado). Frente al sistema de reglas, pierde en precision dentro y fuera de distribucion, en correccion numerica y en consistencia contrafactual, aunque gana en retencion de instrucciones generales.

## Limitaciones y advertencias

- El propio autor lo etiqueta como checkpoint de investigacion y no como software de produccion. Los resultados de entrenamiento y evaluacion son telemetria sintetica y simulada.
- Cifras incorrectas con alta confianza: el 57,0 % de las respuestas de test contiene un numero no trazable al enunciado ni a la calculadora; en una auditoria del autor sobre 40 de esas afirmaciones, 30 eran erroneas (por ejemplo, recuentos de parametros o tamanos de memoria de GPU incorrectos). Toda cifra debe recalcularse con una calculadora deterministica.
- Banderas de CLI inventadas en el 18,0 % de las respuestas de test.
- Categorias fuera de la taxonomia, abandonos espurios y JSON truncado, segun el informe tecnico citado por el autor.
- En el conjunto Challenge-V1, solo el 19,0 % de las respuestas fue semanticamente correcto y ninguna de las 25 estimaciones de memoria quedo dentro de tolerancia.
- Consistencia contrafactual muy baja (15,0 % en Q8_0, 0,0 % en Q4_K_M): el modelo cambia de respuesta de forma poco fiable ante variaciones menores del enunciado.
- La cuantizacion Q4_K_M degrada notablemente el rendimiento fuera de distribucion (2,0 % frente al 18,0 % de Q8_0).
- Solo ingles; no hay soporte multilingue declarado.
- Uso previsto limitado a sugerencias de triage revisadas por humanos. Queda fuera de alcance la operacion no supervisada, la planificacion de capacidad sin calculo independiente y cualquier consulta ajena a infraestructura de GPU.
- Las salidas son generadas por IA y pueden ser erroneas; si se muestran a usuarios finales debe indicarse y toda decision operativa debe pasar por revision humana.
- No hay datos publicados sobre sesgos sociales o de otro tipo, ni sobre latencia y throughput.
- Los experimentos de LoRA r64 en la nube y de ajuste completo no se ejecutaron, por lo que no existen resultados para esas configuraciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Mananhumai/inframind-1.5b-noteacher-GGUF
- Pesos fp16 fusionados en safetensors: https://huggingface.co/Mananhumai/inframind-1.5b-noteacher
- Adaptador LoRA (74 MB): https://huggingface.co/Mananhumai/inframind-1.5b-noteacher-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Binarios de llama.cpp (la evaluacion uso el build b13335): https://github.com/ggml-org/llama.cpp/releases
- Informe tecnico y InfraMind-Bench-V1: referenciados en la model card, sin URL disponible en la informacion proporcionada
