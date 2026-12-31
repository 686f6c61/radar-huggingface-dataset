# kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFPX-Q8_0-AGENT-GGUF

## Resumen

Mellum2-12B-A2.5B-Instruct-ROCmFPX-Q8_0-AGENT-GGUF es una cuantizacion en formato GGUF de 8 bits del modelo JetBrains/Mellum2-12B-A2.5B-Instruct, realizada por el usuario kingjones777 y optimizada especificamente para GPUs AMD gfx1151 (Ryzen AI MAX+ 395, tambien conocido como Strix Halo) mediante los tipos tensoriales propietarios ROCmFPX. El modelo base es un transformer de arquitectura MoE con 12.149.923.072 parametros totales, de los cuales 2.500 millones estan activos (segun la nomenclatura A2.5B), orientado a generacion de codigo y completado de codigo.

El principal motivo de relevancia de este repositorio es que resuelve un problema de despliegue local: permite ejecutar un modelo MoE de 12B con aproximadamente 8,4 bits por peso (11,88 GiB) en un SoC AMD Strix Halo con 74,93 tokens por segundo medidos en decodificacion. Sin embargo, presenta una restriccion critica: ni la arquitectura Mellum (pendiente en el PR #23966 de llama.cpp) ni los tipos ROCmFPX estan integrados en llama.cpp upstream, por lo que requiere obligatoriamente un fork especifico del runtime.

El repositorio cuenta con 257 descargas, 0 likes, licencia Apache 2.0 heredada del modelo base y soporte exclusivo para el idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura Mellum) |
| Parametros totales | 12.149.923.072 |
| Parametros activos | 2.500.000.000 (segun nomenclatura A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y ROCmFPX 8-bit (ftype 115, Q8_0_ROCMFPX_AGENT); 8.39 bits por peso |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (11,88 GiB, 12.754.956.960 bytes) |

## Arquitectura y entrenamiento

El modelo base presenta una arquitectura MoE (Mixture of Experts) de 12.149 millones de parametros totales con 2,5 mil millones activos en cada pasada. En esta cuantizacion concreta, los expertos, la atencion, la cabeza de salida y el embedding de entrada se almacenan en Q8_0 (8,5 bits por peso, 7,11 GB); los expertos y la atencion adicionales usan ROCmFPX de 8 bits (8,25 bits por peso, 5,62 GB); y los routers, normas y escalas se mantienen en FP32 (32 bits, 18 MB). La fuente de cuantizacion fue un GGUF BF16 de 24.311.968.416 bytes, verificado byte a byte contra el blob original, por lo que se trata de una fuente sin perdida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni procesos de RLHF o DPO del modelo base. Como innovacion tecnica destacable, el modelo base tiene capacidad de modo de razonamiento o thinking, que el autor de la cuantizacion menciona explicitamente: con presupuestos de generacion pequenos, el modelo puede consumir todo el cupo dentro de las etiquetas think y devolver contenido vacio. La cuantizacion AGENT se distingue de la variante plain por retener mas tensores en Q8_0 autentico en lugar del tipo empaquetado de 8 bits, algo relevante en modelos con cabeza MTP (multi-token prediction); segun el autor, Mellum2 no tiene cabeza MTP, por lo que la diferencia de rendimiento entre ambas variantes es marginal.

## Capacidades

- Generacion de texto conversacional y completado de codigo, segun los tags del repositorio (code, code-completion, text-generation, conversational).
- Razonamiento con modo thinking mediante etiquetas think, con soporte para presupuesto de tokens de razonamiento configurable.
- Resolucion de operaciones aritmeticas basicas y consulta de hechos memorizados, verificados por el autor (17x23 = 391, capital de Japon = Tokio, dias de 2024 = 366).
- Soporte parcial de tool calling y agentes segun la etiqueta AGENT del nombre, aunque el autor indica explicitamente que no se ha realizado ninguna evaluacion de tool calling.
- Capacidades multilingues limitadas al ingles.
- No se ha documentado soporte de vision, audio ni otras modalidades.

## Casos de uso

- Completado de codigo en IDE en equipos locales con Ryzen AI MAX+ 395: el modelo esta disenado y etiquetado para code-completion y su tamano de 11,88 GiB permite mantener el modelo residente en memoria unificada del SoC, obteniendo 74,93 tokens por segundo en decodificacion.
- Asistentes de codigo en el borde con presupuesto de RAM ajustado: la variante 4-bit del mismo autor (6,49 GiB) ofrece 104,99 tok/s, pero esta variante de 8 bits ofrece margen de precision extra para tareas sensibles a la calidad, a costa de unos 30 tok/s menos.
- Generacion de texto conversacional en ingles con calidad cercana a la fuente BF16: al venir de un GGUF BF16 verificado byte a byte y mantener los routers, normas y escalas en FP32, es adecuada para prototipos que requieren una referencia de alta Precision en formato compacto.
- Despliegue en servidores AMD gfx1151 en entornos controlados: mediante el fork kingjones30/ROCmFPX compilado con GGML_HIP=ON y GPU_TARGETS=gfx1151, se puede servir el modelo con llama-server para uso interno o en cluster de nodos Strix Halo.
- Experimentacion con arquitecturas MoE en un solo dispositivo sin GPU de datacenter: con 2,5 mil millones de parametros activos sobre 12,15 mil millones totales y 74,93 tok/s en un SoC de consumo, permite validar flujos de agentes antes de invertir en infraestructura mayor.
- Evaluacion comparativa de cuantizaciones (4-bit frente a 8-bit AGENT frente a 8-bit plain) con datos de referencia publicados por el autor en un mismo binario y baseline, util para decidir el compromiso velocidad-precision en pipelines de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos medicos publicados por el autor se refieren exclusivamente al rendimiento de inferencia:

| Variante | ftype | Tamano | bpw | Decodificacion (mediana) | Rango |
|---|---|---:|---:|---:|---:|
| 4-bit COHERENT | 102 | 6,49 GiB | 4,59 | 104,99 tok/s | 104,96 - 105,73 |
| 8-bit AGENT (esta) | 115 | 11,88 GiB | 8,39 | 74,93 tok/s | 74,93 - 74,97 |
| 8-bit plain | 111 | 11,70 GiB | 8,27 | 72,76 tok/s | 72,61 - 72,79 |

Todas las mediciones se realizaron en un Ryzen AI MAX+ 395 (gfx1151) con ROCm 7.2.4, un unico binario, mediana de 3 ejecuciones y warm-up descartado. Correctitud verificada por el autor: 17x23 = 391, capital de Japon = Tokio y dias en 2024 = 366, con presupuesto de 1024 tokens (uno menor produce salidas vacias por consumo completo del presupuesto en el razonamiento). El autor indica explicitamente que no se midieron perplexity, calidad frente al original, contexto largo ni tool calling.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 11,88 GiB para el archivo Q8_0_AGENT, mas el contexto y el overhead de llama-server; encaja en la memoria unificada de 128 GB de Ryzen AI MAX+ 395.
- GPU compatibles: especificamente AMD gfx1151 (Ryzen AI MAX+ 395, Strix Halo). No se ha validado en otras GPUs AMD ni en NVIDIA, y segun el autor la arquitectura Mellum no esta en llama.cpp upstream, por lo que la lista de hardware compatible se limita al entorno reportado.
- No cabe en GPU de consumo convencionales de 8-12 GB (como RTX 4070/4080) ni en consumer de 16 GB sin offload a RAM, y en cualquier caso requeriria los tipos ROCmFPX y el soporte de la arquitectura Mellum que no estan en upstream.
- Opciones de despliegue: llama-server del fork kingjones30/ROCmFPX (rama main), compilado con cmake -B build -DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON -DCMAKE_BUILD_TYPE=Release. llama.cpp stock, Ollama, vLLM o TGI no soportan los ftype 111/115 ni la arquitectura Mellum, y llama.cpp reporta "invalid ggml type 103".
- Latencia y rendimiento medidos: 74,93 tok/s de decodificacion en Ryzen AI MAX+ 395 con ROCm 7.2.4; no hay datos de latencia prefill ni de throughput por lotes publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento local gfx1151 |
|---|---|---|---|---|---|
| Mellum2-12B-A2.5B-Instruct-ROCmFPX Q8_0 AGENT (este) | 12,15B totales / 2,5B activos | no disponible | Apache 2.0 | GGUF, requiere fork ROCmFPX | 74,93 tok/s |
| Mellum2-12B-A2.5B-Instruct-ROCmFP4 (mismo autor) | 12,15B totales / 2,5B activos | no disponible | Apache 2.0 | GGUF, requiere fork ROCmFPX | 104,99 tok/s |
| JetBrains/Mellum2-12B-A2.5B-Instruct (base) | 12,15B totales / 2,5B activos | no disponible | Apache 2.0 | Pesos en BF16 (GGUF de 24,31 GB en la fuente de cuantizacion) | no aplica / no medido |
| Qwen3.8-27B (mencionado por el autor como ejemplo de MTP) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requisito duro de runtime: no es ejecutable en llama.cpp stock, Ollama, vLLM ni cualquier runtime sin los ftype ROCmFPX (111/115) y sin fenotipo de arquitectura Mellum; llama.cpp upstream falla con "invalid ggml type 103". Se requiere el fork kingjones30/ROCmFPX.
- Solo ingles: el repositorio declara unicamente el idioma en, por lo que no es apto para produccion multilenguaje.
- Contexto largo no probado: el autor no ha realizado pruebas de contexto largo, ni perplexity, ni comparativa de calidad frente al BF16 original; las unicas comprobaciones son prompts de hechos memorizados.
- Tool calling no evaluado: a pesar de la etiqueta AGENT, no existe ninguna evaluacion publicada del comportamiento con herramientas ni con agentes multi-paso.
- Riesgo de alucinacion y modo thinking: con presupuestos de generacion pequenos, el modelo puede gastar todo el presupuesto en el razonamiento y devolver contenido vacio; el autor recomienda al menos 1024 tokens para prompts simples.
- Sesgos del modelo base no documentados en la informacion disponible.
- Licencia Apache 2.0 heredada del modelo base: permisiva para uso comercial, pero el propio autor advierte de que los creditos del modelo corresponden a sus desarrolladores originales. La cuantizacion no anade restricciones adicionales conocidas.
- Repositorio con bajo respaldo comunitario: 257 descargas, 0 likes, lo que reduce la depuracion de incidencias y la garantia de mantenimiento.
