# MABA-Studios-AI/Affan-AI-Engine-3-Mini

## Resumen

Affan AI Engine 3 Mini es un modelo de generacion de texto de 1.700 millones de parametros desarrollado por MABA Studios (Muhammad Affan Bin Adnan), un estudio centrado en compresion y optimizacion de modelos de IA. Su caracteristica principal es que se distribuye comprimido en cuantizacion de 1 bit (formato `Q1_0`), lo que reduce el fichero a aproximadamente 215 MB, un tamano que permite ejecutarlo en telefonos moviles, portatiles antiguos y dispositivos embebidos sin GPU dedicada.

El modelo sigue una arquitectura decoder de estilo Qwen3 con 28 capas, 2048 de dimension oculta, 16 cabezas de atencion y 8 cabezas KV, con un vocabulario de 49.152 tokens. Esta disenado para razonar antes de responder: genera su cadena de pensamiento dentro de etiquetas think y despues emite la respuesta final, con especial enfasis en codigo y matematicas. Soporta una ventana de contexto de 32.768 tokens mediante escalado YaRN (contexto nativo de 8.192).

Su relevancia actual reside en la tendencia hacia modelos de razonamiento ultraligeros que puedan desplegarse en el borde (edge computing) con requisitos de memoria minimos. Frente a otras propuestas de modelos pequenos en 4 u 8 bits, este lleva la compresion al extremo de 1 bit, lo que plantea un compromiso claro entre huella de memoria y calidad de salida. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer estilo Qwen3 (28 capas, 2048 hidden size, 16 cabezas de atencion, 8 cabezas KV) |
| Parametros totales | 1.510.073.344 (1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens con YaRN; nativo 8.192 tokens |
| Tipos de cuantizacion | 1 bit `Q1_0` (group size 128, escalas alineadas a FP8) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico, ~215 MB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder densa de estilo Qwen3, con 28 capas, dimension oculta de 2048, 16 cabezas de atencion y 8 cabezas KV (lo que implica una relacion de atencion agrupada, GQA). El vocabulario es de 49.152 tokens. La innovacion tecnica central no esta en la arquitectura sino en la compresion: los pesos se almacenan en cuantizacion de 1 bit con formato `Q1_0`, agrupando pesos en bloques de 128 con escalas alineadas a FP8, lo que permite reducir el modelo de ~3 GB en precision completa a ~215 MB.

El autor no detalla en la model card el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica si el modelo base es un Qwen3 oficial o un entrenamiento propio con esa arquitectura; la model card solo indica "estilo Qwen3". El soporte de contexto largo se consigue mediante escalado YaRN sobre el contexto nativo de 8.192 tokens. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento paso a paso con modo de pensamiento: genera su cadena de razonamiento dentro de etiquetas think antes de la respuesta final, visible en la caja de razonamiento de LM Studio.
- Generacion y explicacion de codigo, con salida en bloques de codigo delimitados.
- Resolucion de problemas matematicos y logicos de forma secuencial.
- Contexto largo de hasta 32.768 tokens mediante YaRN, util para documentos o conversaciones extensas.
- Ejecucion en CPU y en chips moviles, sin necesidad de GPU.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Asistente de codigo offline en portatiles: con 215 MB, el modelo cabe en cualquier disco y puede ofrecer explicaciones de codigo y sugerencias basicas sin conexion, adecuado para entornos con conectividad limitada o por privacidad.
- Tutoria de matematicas embebida en aplicaciones educativas: el modo de razonamiento paso a paso permite mostrar al estudiante el desarrollo del problema, no solo el resultado, en un movil o tableta sin GPU.
- Chatbot de atencion al cliente en dispositivos de bajo consumo: su ventana de 32.768 tokens permite mantener conversaciones multi-turno con contexto de historial amplio dentro de un telefono o terminal de punto de venta.
- Prototipado rapido y pruebas de concepto: al ser un GGUF de un solo fichero compatible con llama.cpp y LM Studio, se puede integrar en demos y validar flujos de razonamiento en minutos.
- Automatizacion en sistemas embebidos y hardware antiguo: con los flags de bajo consumo recomendados (`-t 2 -c 2048 -ctk q8_0 -ctv q4_0 -fa --no-mmap --mlock`), puede ejecutarse en pequenos servidores o dispositivos IoT con memoria limitada.
- Filtrado y resumen de texto en el borde: para pipelines que necesitan clasificar o resumir contenido sin enviar datos a la nube, el modelo ofrece una opcion local de bajo coste.
- Educacion y experimentacion con cuantizacion extrema: util para investigadores que estudian el impacto de la compresion a 1 bit en la calidad del razonamiento y la generacion de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ha publicado cifras de rendimiento y recomienda evaluar el modelo en las tareas propias del usuario.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el fichero ocupa ~215 MB y en ejecucion se recomienda reservar entre 512 MB y 1 GB de RAM segun el contexto configurado.
- GPU recomendadas: no aplica; cualquier GPU con soporte de llama.cpp puede acelerar la inferencia, pero el modelo esta disenado para CPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna, aunque su uso previsto es CPU y movil.
- Opciones de despliegue: llama.cpp (build reciente con soporte `Q1_0`), LM Studio, y cualquier runtime compatible con GGUF y `Q1_0`. Requiere versiones actualizadas del runtime; versiones antiguas pueden no cargar el fichero.
- Latencia y throughput: no disponibles. El autor describe el modelo como "rapido" en CPU y chips moviles, sin cifras concretas.
- Flags recomendados para moviles y baja memoria: `-t 2 -c 2048 -ctk q8_0 -ctv q4_0 -fa --no-mmap --mlock`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Affan AI Engine 3 Mini | 1,7B | 32.768 (YaRN) | 1 bit `Q1_0` (~215 MB) | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | 4-8 bits (GGUF) | Apache 2.0 | Muy extendido |
| Llama 3.2 1B Instruct | 1,2B | 128.000 | 4-8 bits (GGUF) | Licencia comunitaria Llama | Amplia |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 | 4-8 bits (GGUF) | Apache 2.0 | Amplia |

La ventaja diferencial de Affan AI Engine 3 Mini es el tamano en disco (~215 MB frente a ~1 GB en cuantizaciones de 4 bits de modelos comparables) y su modo de razonamiento explicito. Como contrapartida, la cuantizacion a 1 bit puede degradar la calidad frente a los modelos citados en precision superior, y el autor no publica benchmarks que permitan una comparacion objetiva.

## Limitaciones y advertencias

- La compresion a 1 bit puede degradar la calidad respecto a versiones en mayor precision; el autor no publica benchmarks y recomienda validar en tareas propias.
- Riesgo de alucinacion y de errores en codigo y calculos; conviene verificar cualquier salida relevante antes de usarla.
- Sesgos potenciales heredados de los datos de entrenamiento, no documentados en la model card.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- No esta destinado a decisiones medicas, legales o de alto riesgo sin revision humana.
- Requiere runtimes actualizados con soporte del formato `Q1_0`; versiones antiguas de llama.cpp o LM Studio pueden fallar al cargar el modelo.
- La model card no detalla el dataset de entrenamiento ni el proceso de alineacion, lo que limita la evaluacion de sesgos y robustez.
- El contexto extendido a 32.768 tokens depende de YaRN; el rendimiento en contextos muy largos no esta verificado publicamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MABA-Studios-AI/Affan-AI-Engine-3-Mini
- Pagina de la organizacion MABA Studios: https://huggingface.co/MABA-Studios-AI
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- llama.cpp (runtime recomendado): https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai
