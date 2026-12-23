# bobmaster/Muse-Glimmer-1.5-30B-FITQ-3.80bpw-16GB

## Resumen

Muse-Glimmer-1.5-30B-FITQ-3.80bpw-16GB es una cuantizacion de 3,80 bits por peso (bpw) del modelo base Muse-Glimmer-1.5-30B de Meta, publicada por el usuario bobmaster en Hugging Face. El paquete emplea el formato propietario FITQ (version 1.0.5) para comprimir los pesos a un total de 16.241.949.824 bytes (unos 16,8 GB de repositorio), lo que permite cargar el modelo en GPUs de 16 GiB de VRAM con un payload principal de 12,0805 GiB.

El modelo base es un transformer de 30.000 millones de parametros con atencion global y local, torre de vision y proyeccion de salida t6, orientado a tareas agenticas, codigo, chat, contexto largo y multilingue. La cuantizacion se calibro con 600 prompts BF16 en 21 subdominios y mantiene una perplejidad global de 3,16459 frente a 3,14606 del modelo BF16 original, con un Top-1 del 96,456 % y un Top-5 del 99,803 % en la evaluacion de referencia.

Es relevante porque demuestra que un modelo de 30B puede ejecutarse en una GPU de consumo de 16 GiB con perdida de calidad marginal (KL directa de 0,0234 en la evaluacion global), aunque el autor advierte que el contexto largo requiere gestion separada de KV y no se ha evaluado en ese escenario. La licencia es Apache 2.0 con avisos adicionales de Meta (USAGE_POLICY.md, NOTICE y LICENSE-CC-BY-4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion global y local, torre de vision y proyeccion de salida t6 (segun model card) |
| Parametros totales | 30.000 millones (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; la evaluacion cubre 4K y 16K con longitudes reales de 4096 y 14595 tokens |
| Tipos de cuantizacion | FITQ 1.0.5 a 3,79991 bpw (matrices t3, t3p5, t4, t5 y t6); embedding int8row; torre de vision int8 |
| Idiomas soportados | no disponible (la evaluacion incluye subdominio multilingual) |
| Licencia | Apache 2.0, con avisos adicionales de Meta (USAGE_POLICY.md, NOTICE, LICENSE-CC-BY-4.0) |
| Formato de pesos | FITQ (`model.fitq`, 16.241.949.824 bytes); el modelo base usa BF16 |
| Tamano del repositorio | 16,8 GB |
| Payload principal en GPU | 12,0805 GiB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |

## Arquitectura y entrenamiento

El modelo base es un transformer de 30B con atencion global y local, torre de vision y proyeccion de salida t6. La cuantizacion FITQ 1.0.5 (commit 231bc88) se ejecuto en modo "quality max" con 2x effort, usando calibracion BF16 sobre 600 prompts a temperatura 1,0, top-p 0,95 y top-k 64. El conjunto de calibracion se compone de 120 prompts agenticos, 96 de codigo, 90 de chat, 84 multilingues, 78 de STEM, 72 de contexto largo y 60 estructurados; se aceptaron 600 de 627 intentos y se empaquetaron en 408 filas de documento unico de hasta 2048 tokens.

La cuantizacion usa estadisticas de entrada y salida para las 416 matrices del decodificador, con estadisticas de salida almacenadas sin perdida en segmentos de recomputacion de seis capas. El perfil Muse emplea una ruta de logits FP32 personalizada y redondeo bilateral para V. El planificador selecciono 3,7999 bpw antes de codificar y la distribucion final fue de 3,79991 bpw contando matrices. La asignacion por grupo de capas es: atencion global con 28 matrices t4, 24 t5 y 13 t6; MLP global con 8 t3, 9 t3p5 y 22 t4; atencion local con 8 t3p5, 74 t4 y 113 t5; MLP local con 28 t3, 40 t3p5 y 49 t4. El embedding int8row se presupuesta para mmap en host y la torre de vision int8 queda excluida de la residencia en GPU de texto.

El paquete incluye un draft companion (Muse-Glimmer-1.5-30B-DFlash2-FITQ) con tamano de bloque 16 que consume las entradas de las capas 1, 13, 25, 37 y 49 (numeradas desde cero), pensado para decodificacion especulativa. La model card advierte que el emparejamiento requiere coincidencia de `muse_glimmer` y del SHA-256 de configuracion `31b40c168a3f00c9ad4c4c480733b3329a11223fdd50b95d286350b3098cb30e`, independiente del digest de pesos principales.

## Capacidades

- Generacion de texto y razonamiento en dominios agenticos, chat, codigo, STEM, multilingue, contexto largo y salida estructurada, segun los subdominios evaluados.
- Torre de vision integrada (int8, excluida de la residencia en GPU de texto), lo que indica soporte multimodal de imagen.
- Capacidad de contexto largo: la evaluacion cubre longitudes reales de hasta 14595 tokens bajo limite de 16K.
- Soporte de decodificacion especulativa mediante el draft companion DFlash2 con tamano de bloque 16.
- Soporte multilingue (subdominio multilingual evaluado con 84 prompts de calibracion).
- Modo de esfuerzo configurable ("low" y "medium effort") en la plantilla de chat oficial usada durante la calibracion.
- No se documenta explicitamente tool calling, function calling ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 16K tokens; la evaluacion en el subdominio chat muestra una perplejidad FITQ de 4,23488 frente a 4,23189 en BF16, lo que indica degradacion minima para dialogos.
- Generacion de codigo en produccion: el subdominio code mantiene una perplejidad de 1,54747 (frente a 1,54829 en BF16) y un Top-1 del 97,667 %, adecuado para asistencia de codigo en pipelines de CI/CD, aunque no se documenta tool calling.
- Agentes autonomos y razonamiento multi-paso: el subdominio agentic obtiene el mejor Top-1 (97,321 %) y KL directa de 0,01386, lo que respalda su uso en flujos agenticos con 120 prompts de calibracion dedicados.
- Analisis de documentos largos: con contexto de hasta 16K tokens y un Top-5 del 99,928 % en el subdominio long_context, es apto para resumen y extraccion sobre documentos extensos, siempre que se gestione el KV por separado en GPUs de 16 GiB.
- Generacion estructurada (JSON, formularios): el subdominio structured alcanza un Top-1 del 97,660 % y Top-5 del 99,937 %, util para extraccion de datos y salidas validables.
- Razonamiento STEM y matematicas: el subdominio stem presenta la menor KL directa (0,00277) y un Top-5 del 99,996 %, adecuado para asistencia tecnica y resolucion de problemas cientificos.
- Despliegue en estaciones de trabajo con GPU de 16 GiB: el payload principal de 12,0805 GiB permite inferencia local en hardware de consumo, aunque el autor advierte que cache, activaciones, overhead del allocator y el draft requieren espacio adicional.
- Aplicaciones multimodales basicas: la torre de vision int8 permite procesar imagenes, aunque queda excluida de la residencia en GPU de texto y su evaluacion no se detalla.

## Benchmarks y rendimiento

Evaluacion FITQ frente al modelo BF16 original sobre 340 filas cortas y 80 largas retenidas, con ruta de activacion `a8`, longitudes reales de 4096 y 14595 tokens bajo limites de 4K y 16K, y 1.073.440 tokens puntuados en 21 subdominios. Top-5 mide si la prediccion top del BF16 original aparece en el top cinco del modelo cuantizado. Estas metricas no miden aceptacion especulativa.

| Dominio | KL directa | KL inversa | Top-1 | Top-5 | PPL BF16 | PPL FITQ |
|---|---:|---:|---:|---:|---:|---:|
| agentic | 0,01386316 | 0,01405359 | 97,321 % | 99,875 % | 2,09663 | 2,10094 |
| chat | 0,06934382 | 0,06783218 | 93,875 % | 99,203 % | 4,23189 | 4,23488 |
| code | 0,03471084 | 0,03713430 | 97,667 % | 99,760 % | 1,54829 | 1,54747 |
| long_context | 0,01330135 | 0,01404870 | 96,715 % | 99,928 % | 3,41481 | 3,44263 |
| multilingual | 0,08204517 | 0,08058443 | 93,447 % | 99,159 % | 5,09770 | 5,10694 |
| stem | 0,00276553 | 0,00278729 | 98,247 % | 99,996 % | 1,91397 | 1,91822 |
| structured | 0,01394034 | 0,01432835 | 97,660 % | 99,937 % | 2,05130 | 2,06867 |
| Overall | 0,02338447 | 0,02373913 | 96,456 % | 99,803 % | 3,14606 | 3,16459 |

El ruido de referencia del BF16 teacher sobre 16 filas fue de 8,798669e-05 de KL directa. El paquete de referencia BF16 incluye activaciones con proyeccion de salida FP32 en `golden_oracle/`, secuencias de 64 y 2560 tokens, todos los IDs de token, estados de normalizacion post-embedding, salidas de las capas 0 y 3, entradas del draft y puntuaciones top-64 de la ultima posicion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: payload principal de pesos de 12,0805 GiB; el autor indica que cache, activaciones, overhead del allocator y el draft requieren espacio adicional, por lo que el total debe caber en 16 GiB.
- GPU recomendadas: no se especifican modelos concretos; el objetivo declarado es una GPU de 16 GiB de VRAM.
- Cabe en GPU de consumo: si, en GPUs de 16 GiB (por ejemplo, clase RTX 4080/4090 en variantes de 16 GiB o superiores); el embedding int8row se presupuesta para mmap en host y la torre de vision int8 queda excluida de la residencia en GPU de texto.
- Opciones de despliegue: no se documentan servidores de inferencia concretos (vLLM, llama.cpp, Ollama, TGI) en la model card; el formato FITQ es propietario y requiere el runtime compatible con FITQ 1.0.5.
- Contexto largo: requiere gestion separada de KV y no se ha evaluado en 16 GiB, segun el autor.
- Latencia y throughput: no disponible; el draft companion DFlash2 (bloque 16) esta pensado para decodificacion especulativa, pero no se publican cifras de aceptacion ni de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ-3.80bpw-16GB | 30B | hasta 16K en evaluacion (no confirmado en model card) | FITQ 3,80 bpw | Apache 2.0 con avisos de Meta | Hugging Face (bobmaster) |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | BF16 | Apache 2.0 con avisos de Meta | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-DFlash2-FITQ | 30B + draft | no disponible | FITQ + draft DFlash2 | Apache 2.0 con avisos de Meta | Hugging Face (bobmaster) |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL directa global de 0,02338 y caida de Top-1 al 96,456 % frente al BF16 de referencia; el subdominio con mayor divergencia es multilingual (KL directa 0,08205, Top-1 93,447 %).
- El autor advierte que el contexto largo en 16 GiB requiere gestion separada de KV y no se ha evaluado en ese escenario.
- La torre de vision int8 queda excluida de la residencia en GPU de texto; su calidad y su evaluacion no se documentan.
- El formato FITQ es propietario (version 1.0.5, commit 231bc88) y requiere un runtime compatible; no se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- El emparejamiento con el draft companion exige coincidencia de `muse_glimmer` y del SHA-256 de configuracion `31b40c168a3f00c9ad4c4c480733b3329a11223fdd50b95d286350b3098cb30e`; un emparejamiento incorrecto invalida la decodificacion especulativa.
- Los pesos estan modificados respecto al modelo original de Meta; se aplican LICENSE, USAGE_POLICY.md, NOTICE, TEXT_NOTICE.md y LICENSE-CC-BY-4.0 ademas de la licencia Apache 2.0, por lo que el uso comercial debe revisar la politica de uso de Meta.
- No se documentan sesgos conocidos, riesgo de alucinacion ni idiomas soportados de forma explicita; no disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validacion por la comunidad.
- Las metricas publicadas (KL, Top-1, Top-5, PPL) no miden aceptacion especulativa ni rendimiento en tareas generativas estandar.

## Enlaces

- Hugging Face: https://huggingface.co/bobmaster/Muse-Glimmer-1.5-30B-FITQ-3.80bpw-16GB
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Companion (draft DFlash2): https://huggingface.co/bobmaster/Muse-Glimmer-1.5-30B-DFlash2-FITQ
- Ficheros de referencia citados en la model card: `reader2.json`, `preview.json`, `sensitivity.json`, `auto_width_map.json`, `result.json`, `oracle-hf.json`, `golden_oracle/`, `LICENSE`, `USAGE_POLICY.md`, `NOTICE`, `TEXT_NOTICE.md`, `LICENSE-CC-BY-4.0` (disponibles en el repositorio de Hugging Face)
