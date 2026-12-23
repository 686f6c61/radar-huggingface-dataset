# bobmaster/Muse-Glimmer-1.5-30B-DFlash2-FITQ

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-FITQ es un paquete de cuantizacion FITQ del modelo base Muse-Glimmer-1.5-30B-assistant, publicado por el usuario bobmaster. No se trata de un modelo nuevo, sino de una version cuantizada a 3.8 bits por peso (bpw) que incluye un drafter DFlash-2 para decodificacion especulativa, con un peso principal de 12,08 GiB y un archivo `drafter.fitq` de 1,54 GB.

El paquete esta disenado para reducir el peso del modelo de 30.000 millones de parametros hasta un tamano que pueda ejecutarse en GPUs de 16 GiB, manteniendo una fidelidad alta frente al modelo original en BF16. La evaluacion publicada cubre 21 subdominios y 1.073.440 tokens, con una divergencia KL directa global de 0,0234 y un Top-1 del 96,456%.

Es relevante porque muestra una aproximacion practica a la cuantizacion extrema (3,8 bpw) con calibracion especifica por tipo de capa (atencion global, MLP global, atencion local, MLP local), y porque documenta de forma inusual los detalles del proceso: planificador de sensibilidad, mapas de anchura automatica, codebooks de seleccion en BF16 y verificacion bit a bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse-Glimmer-1.5-30B-assistant); el paquete anade un drafter DFlash-2 para decodificacion especulativa |
| Parametros totales | 30B (segun el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion usa limites de 4K y 16K; el modelo base no especifica contexto en la informacion proporcionada) |
| Tipos de cuantizacion | FITQ 1.0.5, 3.79991 bpw (distribucion t3, t3.5, t4, t5, t6 por grupo de capas) |
| Idiomas soportados | no disponible (la evaluacion incluye un dominio "multilingual" pero no se listan idiomas) |
| Licencia | Apache 2.0 (pesos modificados de Meta; ver LICENSE, USAGE_POLICY.md, NOTICE, TEXT_NOTICE.md y LICENSE-CC-BY-4.0) |
| Formato de pesos | FITQ (`drafter.fitq` de 1.542.506.624 bytes; pesos principales empaquetados en FITQ) |

## Arquitectura y entrenamiento

El modelo subyacente es Muse-Glimmer-1.5-30B-assistant, un transformer de 30.000 millones de parametros desarrollado por meta-models. Sobre el se aplica una cuantizacion FITQ 1.0.5 (commit 231bc88) en modo "quality max" con "2x effort". La calibracion se realizo en BF16 con 600 prompts (de 627 intentos, 600 aceptados) a temperatura 1,0, top-p 0,95 y top-k 64. El conjunto de calibracion se compone de 120 prompts agenticos, 96 de codigo, 90 de chat, 84 multilingues, 78 de STEM, 72 de contexto largo y 60 estructurados. FITQ empaqueto los datos en 408 filas de documento unico de hasta 2048 tokens.

La cuantizacion usa estadisticas de entrada y salida para las 416 matrices del decodificador, con estadisticas de salida almacenadas sin perdida en segmentos de recomputacion de seis capas. El perfil Muse emplea una ruta de logits en FP32 personalizada y redondeo bilateral para V. El planificador selecciono 3,7999 bpw antes de codificar. La distribucion final por grupo de capas es: atencion global con 28 matrices en t4, 24 en t5 y 13 en t6; MLP global con 8 en t3, 9 en t3.5 y 22 en t4; atencion local con 8 en t3.5, 74 en t4 y 113 en t5; MLP local con 28 en t3, 40 en t3.5 y 49 en t4.

El drafter DFlash-2 usa proyecciones t4, conserva dos codebooks de seleccion en BF16 (verificados bit a bit frente a los tensores originales), toma taps de las entradas de las capas 1, 13, 25, 37 y 49 (numeradas desde cero) y emplea un tamano de bloque de 16. El emparejamiento requiere coincidencia de `muse_glimmer` y del SHA-256 de configuracion `31b40c168a3f00c9ad4c4c480733b3329a11223fdd50b95d286350b3098cb30e`, independiente del digest de los pesos principales.

## Capacidades

- Generacion de texto en dominios agenticos, chat, codigo, contexto largo, multilingue, STEM y datos estructurados (los siete dominios evaluados).
- Razonamiento multi-paso y flujos agenticos: la evaluacion incluye 120 prompts agenticos con un Top-1 del 97,321% frente al BF16.
- Generacion de codigo: dominio "code" con PPL BF16 de 1,54829 y FITQ de 1,54747 (practicamente identica).
- Contexto largo: evaluacion con longitudes reales de 4096 y 14595 tokens bajo limites de 4K y 16K.
- Capacidad multilingue: dominio "multilingual" evaluado, aunque no se listan idiomas concretos.
- Decodificacion especulativa mediante el drafter DFlash-2 incluido en el paquete.
- No se documenta soporte de tool calling, function calling ni vision en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de 16 GiB: el peso principal ocupa 12,0805 GiB, lo que permite cargar el modelo en tarjetas consumer de gama alta (por ejemplo RTX 4090 de 24 GiB o GPUs de 16 GiB con gestion separada de KV cache). Es el caso de uso principal declarado por el autor.
- Atencion al cliente automatizada: el dominio "chat" mantiene un Top-1 del 93,875% y Top-5 del 99,203% frente al BF16, con PPL de 4,23488, lo que lo hace viable para conversaciones multi-turno aunque el contexto maximo no este documentado.
- Asistentes agenticos: los 120 prompts agenticos de calibracion y evaluacion muestran un Top-1 del 97,321%, adecuado para flujos de razonamiento multi-paso donde la fidelidad de la prediccion top-1 es critica.
- Generacion de codigo en produccion: el dominio "code" es el de mejor comportamiento relativo (PPL FITQ ligeramente inferior a BF16), por lo que es apto para autocompletado y generacion de codigo en pipelines.
- Procesamiento de documentos largos: la evaluacion con 14.595 tokens reales y Top-5 del 99,928% en contexto largo respalda tareas de resumen y extraccion sobre documentos extensos, siempre que se gestione el KV cache por separado.
- Investigacion en cuantizacion: el paquete incluye `preview.json`, `sensitivity.json`, `auto_width_map.json`, `result.json`, `reader2.json` y `oracle-hf.json`, lo que lo convierte en un caso de estudio reproducible para tecnicas FITQ y decodificacion especulativa.
- Evaluacion de decodificacion especulativa: el drafter DFlash-2 con bloque de 16 y taps en capas 1, 13, 25, 37 y 49 permite medir tasas de aceptacion sobre el modelo cuantizado.

## Benchmarks y rendimiento

La model card publica una evaluacion completa de la cuantizacion frente al modelo BF16 original sobre 340 filas cortas y 80 largas (1.073.440 tokens puntuados en 21 subdominios). Las metricas son divergencia KL directa e inversa, Top-1, Top-5 y perplejidad. El ruido de referencia del teacher BF16 sobre 16 filas fue de 8,798669e-05 de KL directa.

| Dominio | Forward KL | Reverse KL | Top-1 | Top-5 | BF16 PPL | FITQ PPL |
|---|---:|---:|---:|---:|---:|---:|
| agentic | 0,01386316 | 0,01405359 | 97,321% | 99,875% | 2,09663 | 2,10094 |
| chat | 0,06934382 | 0,06783218 | 93,875% | 99,203% | 4,23189 | 4,23488 |
| code | 0,03471084 | 0,03713430 | 97,667% | 99,760% | 1,54829 | 1,54747 |
| long_context | 0,01330135 | 0,01404870 | 96,715% | 99,928% | 3,41481 | 3,44263 |
| multilingual | 0,08204517 | 0,08058443 | 93,447% | 99,159% | 5,09770 | 5,10694 |
| stem | 0,00276553 | 0,00278729 | 98,247% | 99,996% | 1,91397 | 1,91822 |
| structured | 0,01394034 | 0,01432835 | 97,660% | 99,937% | 2,05130 | 2,06867 |
| Overall | 0,02338447 | 0,02373913 | 96,456% | 99,803% | 3,14606 | 3,16459 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las puntuaciones anteriores miden fidelidad de la cuantizacion frente al BF16, no calidad absoluta ni tasa de aceptacion especulativa.

## Requisitos de hardware

- Peso principal en GPU: 12,0805 GiB. El paquete completo del repositorio ocupa 1,5 GB en disco, pero el peso cuantizado desplegado es de 12,0805 GiB.
- El drafter `drafter.fitq` ocupa 1.542.506.624 bytes (aproximadamente 1,44 GiB) adicionales.
- Cache KV, activaciones y overhead del allocator requieren espacio adicional no cuantificado en la model card.
- Contexto largo en 16 GiB requiere gestion separada del KV cache y no ha sido evaluado por el autor.
- GPU recomendadas: no se especifican modelos concretos; por tamano de peso, encaja en RTX 4090 (24 GiB) con margen y en GPUs de 16 GiB solo con gestion cuidadosa del KV cache.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DFlash2-FITQ (este) | 30B (base) | no disponible | FITQ 3,79991 bpw | Apache 2.0 | Incluye drafter DFlash-2; 12,0805 GiB de peso |
| Muse-Glimmer-1.5-30B-FITQ-3.80bpw-16GB | 30B (base) | no disponible | FITQ 3,80 bpw | Apache 2.0 | Paquete companion sin drafter; mismo base |
| Muse-Glimmer-1.5-30B-assistant | 30B | no disponible | BF16 | Apache 2.0 (pesos de Meta) | Modelo base original sin cuantizar |

No se dispone de datos de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas publicadas miden fidelidad frente al BF16, no calidad absoluta; no hay benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.
- Las puntuaciones no miden la tasa de aceptacion de la decodificacion especulativa del drafter.
- El dominio "multilingual" presenta la mayor divergencia KL (0,0820 directa) y el peor Top-1 (93,447%), por lo que el rendimiento multilingue es el mas degradado por la cuantizacion.
- El dominio "chat" tambien muestra KL elevada (0,0693) y Top-1 del 93,875%, con PPL de 4,23488.
- El contexto maximo del modelo no esta documentado; la evaluacion se limita a 4K y 16K.
- El contexto largo en 16 GiB requiere gestion separada del KV cache y no ha sido evaluado por el autor.
- El emparejamiento del drafter exige coincidencia exacta de `muse_glimmer` y del SHA-256 de configuracion; un desajuste invalida el paquete.
- Los pesos son modificados respecto a los originales de Meta; deben respetarse LICENSE, USAGE_POLICY.md, NOTICE, TEXT_NOTICE.md y LICENSE-CC-BY-4.0 ademas de la licencia Apache 2.0 declarada.
- No se documentan sesgos conocidos, riesgo de alucinacion ni restricciones adicionales de uso comercial en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bobmaster/Muse-Glimmer-1.5-30B-DFlash2-FITQ
- Paquete companion: https://huggingface.co/bobmaster/Muse-Glimmer-1.5-30B-FITQ-3.80bpw-16GB
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
