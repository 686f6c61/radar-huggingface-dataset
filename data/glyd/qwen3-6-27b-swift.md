# glyd/Qwen3.6-27B-swift

## Resumen

Qwen3.6-27B-swift es una cuantizacion del modelo Qwen/Qwen3.6-27B publicada por el usuario glyd bajo el nivel de compresion que el autor denomina "linnet". Se trata de un checkpoint de aproximadamente 5,5 bits por peso generado en un unico paso a partir de los pesos bf16 originales, con un tamano de descarga de 18,6 GB frente a los 53,8 GB del modelo sin cuantizar, lo que supone una reduccion del 65%. El autor declara explicitamente que la cuantizacion es con perdida (lossy), con una divergencia KL de 0,0302 respecto a bf16 medida sobre WikiText-2.

El modelo base es un transformer de la familia Qwen3.5 (tag `qwen3_5` en el Hub) con 26.895.998.464 parametros segun la model card, aunque el recuento real de safetensors del repositorio es de 18.525.438.770 parametros, diferencia atribuible al empaquetado de pesos cuantizados. La relevancia de esta publicacion es practica: permite ejecutar un modelo de clase 27B con contexto de 32k en una unica GPU de consumo como la RTX 4090, a 46 tokens por segundo y con 20,8 GB de memoria en uso.

La limitacion principal es de ecosistema: el checkpoint solo funciona con el motor propietario de Glyd (`glyd run`, version 0.35.1 o superior), sobre Linux con GPU NVIDIA y driver 580 o superior, y no es compatible con vLLM ni con transformers. Ademas, la parte de vision del modelo original no esta incluida, por lo que el checkpoint es exclusivamente de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 26.895.998.464 segun model card; 18.525.438.770 segun safetensors del repo |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k tokens (verificado en RTX 4090, L40S y RTX A6000) |
| Tipos de cuantizacion | Unica variante "linnet", ~5,5 bits por peso, cuantizada desde bf16 en un solo paso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos derivados de Qwen/Qwen3.6-27B) |
| Formato de pesos | safetensors (empaquetado propietario para el motor Glyd) |

## Arquitectura y entrenamiento

El checkpoint no introduce entrenamiento propio: es una cuantizacion post-entrenamiento de Qwen/Qwen3.6-27B (commit `6a9e13bd`), generada una sola vez desde los pesos bf16 originales. El autor no documenta el algoritmo de cuantizacion mas alla de la etiqueta "linnet" y de la metrica de calidad asociada, la divergencia KL de 0,0302 frente a bf16 sobre WikiText-2. No se especifican datos de calibracion, granularidad de los grupos de cuantizacion ni tratamiento diferencial de capas.

La arquitectura subyacente corresponde a un transformer de la familia Qwen3.5, con 26.895.998.464 parametros en el modelo original. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base; esa informacion corresponderia a la model card de Qwen/Qwen3.6-27B, que no forma parte de la informacion proporcionada. La innovacion tecnica destacable de esta publicacion es la propia compresion: 5,5 bits por peso con un coste de fidelidad declarado, empaquetado en un motor de inferencia propio.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y conocimiento general heredados del modelo base Qwen3.6-27B, aunque no se documentan capacidades especificas en esta model card.
- Procesamiento de contexto largo: ventana de 32k tokens confirmada en las tres GPU probadas por el autor.
- Solo texto: la parte de vision del modelo original no esta incluida en el checkpoint.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el Hub no declara idiomas para este repositorio.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional autoalojado: el checkpoint permite desplegar un modelo de clase 27B en una unica RTX 4090 con 20,8 GB de memoria en uso, adecuado para equipos que quieren evitar costes de API y mantener los datos en infraestructura propia.
- Procesamiento de documentos largos: con 32k tokens de contexto verificados, se pueden pasar contratos, informes o expedientes completos en una sola llamada sin troceado ni recuperacion externa.
- Generacion de codigo en local: al ser un modelo de proposito general de la familia Qwen, encaja en flujos de autocompletado y generacion de fragmentos en entornos de desarrollo con GPU unica; conviene validar la calidad tras la cuantizacion antes de usarlo en produccion.
- Analisis y resumen por lotes: el throughput de 46 tokens/s en RTX 4090 y 36 tokens/s en L40S permite procesar volumenes moderados de texto en pipelines offline sin recurrir a hardware de centro de datos.
- Prototipado e investigacion: util para experimentar con modelos de 27B en una estacion de trabajo, comparando el comportamiento frente a bf16 con una metrica de deriva conocida (KL 0,0302).
- Despliegue en servidores con L40S o RTX A6000: el autor reporta soporte de 32k de contexto en ambas GPU, lo que facilita montar un servicio interno de texto sobre hardware de gama profesional ya existente.
- Evaluacion de cuantizaciones: sirve como referencia practica para medir el impacto de una compresion agresiva (65% menos que bf16) en tareas concretas antes de adoptar el nivel "kestrel" (22,0 GB, KL 0,0137) o el "penguin" sin perdida (37,0 GB).

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros). La unica metrica de calidad reportada es la divergencia KL frente a bf16 sobre WikiText-2, junto con las cifras de velocidad y memoria medidas con glyd 0.29.4 el 2026-10-09.

| Metrica | Valor |
|---|---|
| Divergencia KL vs bf16 (WikiText-2) | 0,0302 |
| Tamano de descarga | 18,6 GB (65% menor que bf16, 53,8 GB) |
| Bits por peso | ~5,5 |
| RTX 4090: tokens/s | 46 |
| RTX 4090: primer token | 471 ms |
| RTX 4090: memoria a 4k | 20,8 GB |
| L40S: tokens/s | 36 |
| L40S: primer token | 424 ms |
| L40S: memoria a 4k | 20,9 GB |
| RTX A6000: tokens/s | 34 |
| RTX A6000: primer token | 729 ms |
| RTX A6000: memoria a 4k | 20,7 GB |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 20,8 GB en RTX 4090, 20,9 GB en L40S y 20,7 GB en RTX A6000, medidos a 4k de contexto; el autor confirma que cabe un contexto de 32k en las tres GPU.
- GPU recomendadas: RTX 4090, L40S y RTX A6000 son las unicas validadas por el autor.
- GPU de consumo: cabe en una RTX 4090 (24 GB). No se documenta compatibilidad con GPU de 16 GB o menos.
- Sistema operativo y driver: Linux con GPU NVIDIA y driver 580 o superior.
- Opciones de despliegue: exclusivamente el motor Glyd (`glyd run Qwen/Qwen3.6-27B:linnet`, Glyd 0.35.1 o superior). No es compatible con vLLM ni con transformers "todavia", segun el autor.
- Latencia y throughput: primer token de 424 a 729 ms y entre 34 y 46 tokens/s segun GPU, con contexto de 4k.

## Comparativa con modelos similares

Comparativa de los niveles de cuantizacion publicados por el mismo autor para el mismo modelo base:

| Variante | Tamano | Reduccion vs bf16 | KL vs bf16 | RTX 4090 |
|---|---|---|---|---|
| bf16 (original) | 53,8 GB | – | 0 | – |
| Qwen FP8 | 29,5 GB | 45% | no disponible | – |
| penguin (sin perdida) | 37,0 GB | 31% | 0 | – |
| kestrel | 22,0 GB | 59% | 0,0137 | 40 tok/s |
| linnet (este repo) | 18,6 GB | 65% | 0,0302 | 46 tok/s |

Frente a alternativas de otros autores para el mismo modelo base no hay datos disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion con perdida: la divergencia KL de 0,0302 frente a bf16 implica una desviacion medible en las distribuciones de siguiente token; el impacto en tareas concretas no esta evaluado.
- Ecosistema cerrado: solo funciona con el motor Glyd, lo que descarta vLLM, TGI, llama.cpp, Ollama y transformers por el momento; esto limita la portabilidad y ata el despliegue a una herramienta concreta.
- Requisitos estrictos de plataforma: Linux, GPU NVIDIA y driver 580 o superior; no hay soporte documentado para otros sistemas.
- Sin vision: la parte multimodal del modelo original no esta incluida, por lo que no puede procesar imagenes.
- Idiomas no declarados: el repositorio no especifica que lenguas soporta; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de factualidad para este checkpoint.
- Sesgos: no disponible; la model card no documenta evaluaciones de sesgo.
- Licencia: Apache-2.0 para los pesos, lo que permite uso comercial, pero el motor Glyd tambien es Apache-2.0 segun el autor; verificar los terminos del modelo base Qwen3.6-27B antes de un despliegue comercial.
- Cifras de parametros discrepantes: la model card indica 26.895.998.464 parametros y el Hub reporta 18.525.438.770 en safetensors; la diferencia se explica por el empaquetado cuantizado, pero conviene tenerlo en cuenta al planificar memoria.
- Adopcion muy baja: 240 descargas y 1 like en el momento de la consulta, sin validacion independiente conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/glyd/Qwen3.6-27B-swift
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Commit del modelo base referenciado: https://huggingface.co/Qwen/Qwen3.6-27B/tree/6a9e13bd6fc8f0983b9b99948120bc37f49c13e9
- Variante sin perdida (penguin): https://huggingface.co/glyd/Qwen3.6-27B-penguin
- Variante intermedia (kestrel): https://huggingface.co/glyd/Qwen3.6-27B-kestrel
- Motor Glyd (codigo fuente): https://github.com/surya-koritala/Glyd
- Instalador del motor Glyd: https://getglyd.com/install.sh
