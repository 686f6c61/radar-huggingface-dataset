# MultAI/Llama-3.1-8B-Instruct-HPTQ

## Resumen

MultAI/Llama-3.1-8B-Instruct-HPTQ es una version cuantizada a INT4 del modelo meta-llama/Llama-3.1-8B-Instruct, generada por MultAI con su motor NEXUS Edge y su esquema de cuantizacion HPTQ-INT4 (EC-GPTQ). El modelo base es un transformer denso de la familia Llama 3.1 en su variante Instruct de 8B parametros, orientado a generacion de texto, razonamiento e instrucciones, y aqui se distribuye en formato GGUF para ejecucion en el borde (edge) con un runtime propio (`multai-nexus-edge`).

El objetivo de esta publicacion es reducir el peso de los pesos de 15.316,5 MiB en BF16 a 4.918,5 MiB con la configuracion HPTQ-INT4, manteniendo una divergencia KLD media frente a BF16 de aproximadamente 0,108–0,112 segun la GPU, a cambio de un descenso claro en el prefill respecto a BF16. El repositorio ocupa 4,7 GB y declara 4.122.344.240 parametros de pesos completos, coherente con un 8B denso cuantizado a 4 bits.

Es relevante ahora por dos motivos: primero, porque aparece en un momento en el que el despliegue local de modelos Llama 3.1 en GPUs de consumo (RTX 4090/5090) es un escenario real; y segundo, porque la model card publica una tabla comparativa de rendimiento (prefill, decode, energia, VRAM y KLD) entre variantes propias y llama.cpp en las mismas GPUs, lo que permite evaluar el coste/beneficio de la cuantizacion con datos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.1, decodificador autorregresivo con RoPE) |
| Parametros totales | 4.122.344.240 (metadatos de pesos del Hub; el modelo base se denomina 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No consta en la model card; el ejemplo de ejecucion usa `--max-seq 8192` (el modelo base Llama 3.1 admite hasta 128k) |
| Tipos de cuantizacion | HPTQ-INT4 (EC-GPTQ), variantes `HPTQ-INT4` y `HPTQ-INT4-SpecNgram`; tambien se referencia `SmoothRot-NVFP4` en la tabla; vector KV `k8v4` en el quickstart |
| Idiomas soportados | no disponibles en los metadatos; hereda los del modelo base Llama 3.1 Instruct |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (`Llama-3.1-8B-Instruct-HPTQ.gguf`) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base, Llama 3.1 8B Instruct, es un transformer denso de tipo decodificador con atencion por capas y RoPE. Esta publicacion no reentrena el modelo: aplica una cuantizacion de pesos a INT4 mediante el esquema HPTQ-INT4 (EC-GPTQ) del motor NEXUS Edge de MultAI. No se detalla en la informacion disponible el conjunto de calibracion empleado, el numero de tokens de calibracion ni si el proceso incluye penalizaciones de error por capa; solo se reporta el resultado agregado en forma de divergencia KLD media frente al modelo BF16.

Las innovaciones destacables se refieren a la inferencia, no al modelo en si: el motor NEXUS Edge soporta una variante con decodificacion especulativa basada en n-gramas (`SpecNgram`), y el quickstart usa una configuracion de KV cache mixta (`k8v4`). La tabla de la model card reporta medidas de prefill, decode, energia por token y VRAM en RTX 4090 y RTX 5090, tanto para BF16 con PyTorch 2.8 + SDPA como para las variantes cuantizadas y para `llama.cpp` en Q4_K_M e IQ4_XS.

## Capacidades

- Generacion de texto e instrucciones en un solo turno y en multi-turno, heredada del modelo Instruct.
- Razonamiento de tipo cadena de pensamiento cuando se solicita, con soporte de etiquetas think mediante plantilla de chat de Llama 3.1.
- Generacion de codigo, completado de texto y tareas de edicion guiada por instrucciones (el modelo base conoce lenguajes de programacion habituales).
- Tool calling / function calling: el modelo base Llama 3.1 Instruct soporta formato estructurado de llamadas a herramientas; no se aporta validacion especifica en la model card.
- Uso como componente de agentes y flujos multi-paso, limitado por la longitud de contexto configurada en el runtime (el quickstart usa 8192 tok).
- Capacidades multilingues: las del modelo base (Llama 3.1 está orientado a 8 idiomas oficiales), aunque en esta ficha no se listan idiomas verificados especificamente para la cuantizada.
- Modo concurso/deployment en el borde: decodificacion especulativa opcional (`SpecNgram`) y KV cache mixta (`k8v4`).

## Casos de uso

- Asistente local en GPU de consumo: el modelo cuantizado ocupa 4.918,5 MiB de VRAM segun la model card, por lo que puede ejecutarse en una RTX 4090 de 24 GB o incluso en GPUs compartidas con margen amplio para KV cache, a diferencia de la version BF16 (15.316,5 MiB).
- Atencion al cliente automatizada: al ser un modelo Instruct con rol de sistema y plantilla de chat, es adecuado para conversaciones multi-turno en el borde, siempre configurando el contexto (por ejemplo 8192 tok) y teniendo en cuenta la degradacion documentada por cuantizacion (KLD ~0,11 frente a BF16).
- Generacion de codigo asistida en entornos sin cloud: la variante INT4 reduce los requisitos de memoria en un factor cercano a 3 con respecto a BF16 (4.918,5 frente a 15.316,5 MiB), haciendo viable el autocompletado y explicacion de codigo localmente.
- Prototipado de pipelines con tool calling: el modelo base soporta llamadas estructuradas a funciones; ademas, la ejecucion con `nexus-cli` permite levantar un servicio de generacion con contexto y KV cache ajustados por linea de comandos.
- Investigacion sobre cuantizacion: la model card publica metricas de KLD frente a BF16 por variante, permitiendo evaluar el impacto de INT4 frente a NVFP4 y frente a `llama.cpp` en un mismo modelo base.
- Evaluacion de decodificacion especulativa: la variante `SpecNgram` proporciona datos comparativos de decode (por ejemplo 44,18 tok/s frente a 52,26 tok/s en RTX 4090) para estudiar cuando compensa la especulacion.
- Despliegue en entornos con restriccion energetica: los datos de energia por token (0,2559 tok/J en HPTQ-INT4 en RTX 4090 frente a 0,2183 tok/J en BF16 o 0,1347 tok/J en SmoothRot-NVFP4 en RTX 5090) permiten elegir variante segun el presupuesto de vatios.

## Benchmarks y rendimiento

Cifras publicadas en la model card (verificadas por el autor segun su propia denominacion). No se reportan benchmarks academicos tipo MMLU, HumanEval o GSM8K.

| GPU | Engine / formato | Prefill (tok/s) | Decode (tok/s) | Energia (tok/J) | VRAM (MiB) | KLD medio vs BF16 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| RTX 4090 (24 GB) | PyTorch-2.8-BF16-SDPA | 587,02 | 43,09 | 0,2183 | 15.316,5 | n/a |
| RTX 4090 (24 GB) | NEXUS-Edge-v050-HPTQ-INT4 | 226,25 | 52,26 | 0,2559 | 4.918,5 | 0,10762 |
| RTX 4090 (24 GB) | NEXUS-Edge-v050-HPTQ-INT4-SpecNgram | 226,1 | 44,18 | 0,2393 | 4.918,5 | n/a |
| RTX 5090 (32 GB) | PyTorch-2.8-BF16-SDPA | 904,19 | 81,58 | 0,2573 | 15.316,5 | n/a |
| RTX 5090 (32 GB) | NEXUS-Edge-v050-HPTQ-INT4 | 219,63 | 54,81 | 0,222 | 4.918,5 | 0,11158 |
| RTX 5090 (32 GB) | NEXUS-Edge-v050-HPTQ-INT4-SpecNgram | 219,39 | 43,09 | 0,1847 | 4.918,5 | n/a |
| RTX 5090 (32 GB) | NEXUS-Edge-v050-SmoothRot-NVFP4 | 209,17 | 37,35 | 0,1347 | 5.518,3 | 0,65575 |
| RTX 5090 (32 GB) | NEXUS-Edge-v050-SmoothRot-NVFP4-SpecNgram | 208,97 | 33,73 | 0,1345 | 5.518,3 | n/a |
| RTX 5090 (32 GB) | llama.cpp-Q4_K_M | 12.350,43 | 284,97 | 1,6117 | n/a | n/a |
| RTX 5090 (32 GB) | llama.cpp-IQ4_XS | 13.643,86 | 305,33 | 1,9301 | n/a | n/a |

Lectura rapida: la cuantizada INT4 de NEXUS Edge reduce el uso de VRAM a aproximadamente un tercio respecto a BF16, mejora el decode en RTX 4090 (52,26 frente a 43,09 tok/s) pero empeora el prefill de forma marcada (226,25 frente a 587,02 tok/s). Las cifras de `llama.cpp` son muy superiores en prefill y decode en la tabla, aunque el bloque `llama.cpp` no es directamente comparable en VRAM ni en KLD (n/a).

## Requisitos de hardware

- VRAM: aproximadamente 4.918,5 MiB para HPTQ-INT4 (medido en RTX 4090/5090) y 5.518,3 MiB para SmoothRot-NVFP4. La version BF16 requiere 15.316,5 MiB.
- Cabe sin problema en GPU de consumo: RTX 4090 (24 GB) y RTX 5090 (32 GB) son los equipos con datos publicados; por memoria tambien es compatible con GPUs consumer con 8 GB o intermedios de 12–16 GB, aunque no hay mediciones publicadas para esas configuraciones.
- Despliegue: el formato de pesos es GGUF con tokenizer.json , ejecutable con `nexus-cli --model Llama-3.1-8B-Instruct-HPTQ.gguf --tokenizer tokenizer.json --max-seq 8192 --kv k8v4`. La model card incluye una comparacion con `llama.cpp` (Q4_K_M, IQ4_XS), lo que sugiere compatibilidad con pipelines llama.cpp, aunque la biblioteca declarada es `multai-nexus-edge`.
- Latencia y throughput publicados: en RTX 4090, 226,25 tok/s de prefill y 52,26 tok/s de decode para HPTQ-INT4; en RTX 5090, 219,63 y 54,81 tok/s respectivamente. Energia: 0,2559 tok/J (RTX 4090) y 0,222 tok/J (RTX 5090) en HPTQ-INT4.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / formato | Contexto | Licencia | Observaciones de rendimiento |
| :--- | :---: | :--- | :---: | :--- | :--- |
| MultAI/Llama-3.1-8B-Instruct-HPTQ (este) | 4,12B pesos reportados (base 8B) | HPTQ-INT4 / GGUF | 8192 en el quickstart (base hasta 128k) | llama3.1 | 52,26 tok/s decode y 4.918,5 MiB en RTX 4090; KLD 0,10762 |
| Llama-3.1-8B-Instruct en BF16 (alemán) | ~8B | BF16 / safetensors | 128k (modelo base) | llama3.1 | 43,09 tok/s decode y 15.316,5 MiB en RTX 4090 (medido por el autor) |
| `llama.cpp-Q4_K_M` de Llama 3.1 8B | ~8B | Q4_K_M / GGUF | no disponible | llama3.1 | 284,97 tok/s decode y 12.350,43 tok/s prefill en RTX 5090 segun la tabla del autor |
| `llama.cpp-IQ4_XS` de Llama 3.1 8B | ~8B | IQ4_XS / GGUF | no disponible | llama3.1 | 305,33 tok/s decode y 13.643,86 tok/s prefill en RTX 5090 segun la tabla del autor |
| NEXUS-Edge-v050-SmoothRot-NVFP4 (MultAI, misma base) | 8B | NVFP4 | no disponible | llama3.1 | Menor consumo (0,1347 tok/J en RTX 5090) pero KLD 0,65575, ~6 veces peor que HPTQ-INT4 |

Nota: los valores de `llama.cpp` recogidos en la model card no indican VRAM ni KLD, por lo que la comparacion es parcial. No se han incluido otros modelos de terceros porque la informacion proporcionada no aporta sus datos.

## Limitaciones y advertencias

- Alucinaciones: el modelo base Instruct y la cuantizacion INT4 pueden incrementar el riesgo de generacion de contenido incorrecto, especialmente con KLD medio de ~0,108–0,112 frente a BF16.
- Sesgos: no hay evaluacion de sesgos publicada en la informacion disponible; hereda los del modelo base Llama 3.1 Instruct.
- Contexto e idioma: la quantization no altera el contexto teorico del base, pero el quickstart fija `--max-seq 8192`; el uso de contextos muy largos sin verificar con el runtime `multai-nexus-edge` es un riesgo. La model card no lista idiomas soportados.
- Licencia: llama3.1 (Llama 3.1 Community License). Requiere aceptar los terminos del titular (Meta) y cumplir las clausulas de uso aceptable; hay obligaciones adicionales para despliegues con mas de 700 millones de usuarios activos mensuales. No es una licencia open source strictu sensu.
- Dependencia de runtime: el modelo se distribuye para `multai-nexus-edge` (`nexus-cli`), una herramienta propia; la interoperabilidad con `llama.cpp`, vLLM o TGI no esta garantizada por la model card, aunque se compara con llama.cpp.
- Reproducibilidad: KLD reportado solo para HPTQ-INT4 y NVFP4, sin detalle de dataset de calibracion ni de muestra de evaluacion. Los valores de throughput se midieron en dos GPUs concretas; extrapolar a otras configuraciones puede no ser valido.
- Dificultad de ejecucion: no hay demo ni pipeline declarado; descargas y likes registrados son practicamente nulos (0 descargas, 1 like), lo que limita la senal de uso real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MultAI/Llama-3.1-8B-Instruct-HPTQ
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Perfil del autor: https://huggingface.co/MultAI
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados a este modelo.
