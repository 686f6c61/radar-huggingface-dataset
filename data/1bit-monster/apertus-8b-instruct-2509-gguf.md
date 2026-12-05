# 1bit-MONSTER/Apertus-8B-Instruct-2509-GGUF

## Resumen

Apertus-8B-Instruct-2509-GGUF es la distribucion en formato GGUF del modelo Apertus-8B-Instruct-2509, desarrollado originalmente por Swiss AI (swiss-ai) y cuantizado por Unsloth. El repositorio analizado, publicado por 1bit-MONSTER, no contiene una cuantizacion propia: re-aloja sin modificaciones los bytes de Unsloth en una revision concreta y anade mediciones de rendimiento para su propio motor de inferencia (1bit engine) sobre hardware Strix Halo. Se trata, por tanto, de un espejo con instrumentacion, no de un modelo nuevo.

El modelo base es un transformer denso de 8.053.338.176 parametros (unos 8B), orientado a uso conversacional y publicado bajo licencia Apache 2.0. La relevancia de Apertus en el ecosistema open source radica en su enfoque de entrenamiento con datos completamente abiertos, un planteamiento poco habitual frente a modelos que no revelan la composicion de su corpus. Esta version GGUF permite ejecutar el modelo en CPU y en GPUs de consumo mediante llama.cpp y motores compatibles.

El punto critico de esta ficha es la advertencia del propio autor: el fichero Q4_K_M incluido no alcanza su umbral de calidad declarado. La model card reporta un 84,6 % de coincidencia en top-1 (KLD media de 0,1673) frente al BF16 del modelo original, cuando su criterio para una cuantizacion publicitada es del 95 %. Para uso en produccion donde importe la fidelidad, el propio autor recomienda un GGUF Q8_0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la del modelo base swiss-ai/Apertus-8B-Instruct-2509; detalles internos de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 8.053.338.176 (~8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M incluido en el repo; el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (un unico fichero: `Apertus-8B-Instruct-2509-Q4_K_M.gguf`) |
| Tamano del repositorio | 5,1 GB |
| Cuantizacion de origen | Unsloth, revision `61c32783830424ac7a6d0fd80d4166e29dbaee06` |
| Metodo de cuantizacion | imatrix (segun tags del repo) |
| Compatibilidad de endpoints | endpoints_compatible (segun tags) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de un transformer denso de aproximadamente 8B parametros. No se especifican el numero de capas, la dimension oculta, el tipo de atencion (completa, lineal o hibrida), ni el esquema de posiciones. Tampoco se documentan en esta ficha el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; la model card del espejo no los reproduce.

Lo que si es caracteristico de la familia Apertus es el entrenamiento con datos totalmente abiertos, rasgo que Swiss AI destaca como diferenciador. El sufijo "Instruct" y "2509" indica una version afinada para instrucciones con fecha de septiembre de 2025. La cuantizacion aplicada por Unsloth emplea imatrix (matriz de importancia) para Q4_K_M, tecnica que busca preservar los pesos mas sensibles al reducir a 4 bits con escalas mixtas.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational` del repositorio.
- Ajuste para instrucciones (variante Instruct), orientado a seguir directrices del usuario.
- Ejecucion local en CPU y GPU mediante el formato GGUF y motores compatibles con llama.cpp.
- Integracion con endpoints compatibles con la API de OpenAI, segun el tag `endpoints_compatible`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada (los idiomas no estan listados).
- Vision, audio o modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU integrada: el modelo Q4_K_M ocupa unos 5 GB y se ejecuta con llama.cpp o el 1bit engine sobre hardware tipo Strix Halo (AMD Ryzen AI Max+ 395), lo que permite tener un asistente conversacional sin conexion a servicios externos.
- Prototipado rapido de aplicaciones conversacionales: al ser un modelo Instruct de 8B con licencia Apache 2.0, sirve para validar flujos de chat multi-turno antes de escalar a modelos mayores, sin coste de licencia.
- Sustitucion de API en entornos con requisitos de soberania del dato: el tag `endpoints_compatible` permite apuntar clientes que esperan la API de OpenAI hacia una instancia local del modelo, manteniendo las conversaciones dentro de la infraestructura propia.
- Evaluacion comparativa de motores de inferencia: el repositorio incluye mediciones reproducibles con `llama-bench`, util para comparar el rendimiento de distintos backends (CPU, Vulkan retirado, HRX) sobre el mismo fichero.
- Fine-tuning y experimentacion academica: la licencia Apache 2.0 y el origen de datos abiertos del modelo base lo hacen apto para investigacion reproducible y para derivar variantes ajustadas.
- Generacion de texto por lotes en CPU: con un throughput de generacion de unos 28 tok/s en el hardware medido, es viable para tareas de resumen o clasificacion no interactivas donde la latencia no sea critica.
- Base para pipelines de retrieval-augmented generation ligeros: un modelo de 8B cuantizado a 4 bits encaja en equipos con VRAM limitada, aunque para produccion con requisitos de fidelidad el autor recomienda Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos numericos son mediciones de throughput y de fidelidad de la cuantizacion:

| Metrica | Valor | Entorno |
|---|---|---|
| Fidelidad top-1 vs BF16 | 84,6 % de coincidencia | 16 x 512 wikitext-2, CPU, 2026-11-29 |
| KLD media vs BF16 | 0,1673 | 16 x 512 wikitext-2, CPU, 2026-11-29 |
| Umbral de calidad declarado por el autor | 95 % | Criterio interno |
| pp512 (prefill) | 888 ± 201 tok/s | AMD Ryzen AI Max+ 395 (Radeon 8060S), llama.cpp build `5776842df`, `--device HRX0 -ngl 99` |
| tg128 (generacion) | 28 ± 0,4 tok/s | Mismo entorno, `llama-bench -p 512 -n 128 -r 3` |
| pp512 (backend Vulkan, retirado) | 1152 tok/s | Medicion de 2026-09 |
| tg128 (backend Vulkan, retirado) | 39,7 tok/s | Medicion de 2026-09 |

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M pesa aproximadamente 5 GB; con overhead de contexto y cache KV, un presupuesto de 6-8 GB de memoria es razonable para contextos moderados. Una variante Q8_0 se acercaria a los 8-9 GB.
- GPU recomendadas: el autor mide sobre AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada). Cualquier GPU con 8 GB o mas de VRAM puede alojar el Q4_K_M; para Q8_0 conviene partir de 10-12 GB.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (gama RTX xx60/xx70 recientes y equivalentes AMD) para Q4_K_M. Tambien es viable en CPU pura, a menor velocidad.
- Opciones de despliegue: llama.cpp (ruta usada en las mediciones), el 1bit engine del autor (`1bit serve -m ... --device hrx`), y por compatibilidad de formato cualquier runtime que consuma GGUF (Ollama, LM Studio, servidores basados en llama.cpp). vLLM y TGI no estan documentados para este fichero en la informacion disponible.
- Latencia y throughput: 888 tok/s de prefill y 28 tok/s de generacion en el hardware medido con backend HRX; con el backend Vulkan retirado se alcanzaron 1152 tok/s y 39,7 tok/s. Las mediciones se tomaron en una maquina compartida, con una sola ventana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Apertus-8B-Instruct-2509 (este repo, Q4_K_M) | 8,05B | No disponible | GGUF | Apache 2.0 | Fidelidad top-1 del 84,6 % vs BF16; autor recomienda Q8_0 |
| Apertus-8B-Instruct-2509 (BF16, swiss-ai) | 8,05B | No disponible | safetensors | Apache 2.0 | Referencia de calidad; requiere ~16 GB en BF16 |
| Apertus-8B-Instruct-2509-GGUF (unsloth) | 8,05B | No disponible | GGUF | Apache 2.0 | Origen exacto de los bytes re-alojados en este repo |
| Alternativas de 8B con licencia permisiva | ~7-9B | No disponible | GGUF/safetensors | Variable | No se dispone de datos comparativos verificados en la informacion proporcionada |

No se dispone de resultados de benchmarks que permitan una comparacion de rendimiento con modelos de la misma categoria. La comparativa se limita a parametros, formato, licencia y trazabilidad del artefacto.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del autor: el Q4_K_M logra un 84,6 % de coincidencia top-1 frente al BF16, lejos del 95 % que el publicador considera aceptable. Para produccion, usar Q8_0 o superior.
- El repositorio no es una cuantizacion original: es un espejo de los bytes de Unsloth en una revision fija. Cualquier problema de la cuantizacion de origen se hereda sin cambios.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado con datos abiertos, cabe esperar los sesgos presentes en el corpus, pero no se cuantifican.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; es un riesgo inherente a modelos de 8B en tareas factuales.
- Limitaciones de contexto e idioma: la longitud de contexto y la lista de idiomas no estan disponibles, lo que impide garantizar un comportamiento adecuado en castellano o en contextos largos sin verificacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican clausulas adicionales en la informacion disponible.
- Mediciones de rendimiento en una maquina compartida y con una sola ventana: la varianza del prefill (±201 tok/s) es alta y los numeros no deben extrapolarse a otros entornos sin repetir la prueba.
- Dependencia del 1bit engine para las cifras publicadas: el rendimiento con llama.cpp estandar u otros runtimes puede diferir.
- Repositorio con muy poca traccion (112 descargas, 0 likes) y sin pipeline declarado: menor senal de validacion comunitaria frente al repositorio de Unsloth o al modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Apertus-8B-Instruct-2509-GGUF
- Modelo base: https://huggingface.co/swiss-ai/Apertus-8B-Instruct-2509
- Cuantizacion de origen (Unsloth): https://huggingface.co/unsloth/Apertus-8B-Instruct-2509-GGUF
- Revision concreta re-alojada: `61c32783830424ac7a6d0fd80d4166e29dbaee06`
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del publicador: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del publicador: https://huggingface.co/1bit-MONSTER#start-here
