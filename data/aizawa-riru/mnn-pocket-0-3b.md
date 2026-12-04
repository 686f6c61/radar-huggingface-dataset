# aizawa-riru/MNN-Pocket-0.3B

## Resumen

MNN-Pocket-0.3B es un modelo de lenguaje compacto de aproximadamente 300 millones de parametros, desarrollado por el equipo taobao-mnn (Alibaba) y disenado conjuntamente con la pila de inferencia MNN para despliegue en dispositivo (on-device). Se trata de la variante de proposito general ajustada por instrucciones de la familia MNN-Pocket, construida sobre una arquitectura tipo Qwen3 con 28 capas, hidden size de 896, atencion GQA con 2 cabezas KV y un vocabulario de 65.536 tokens. Su interes radica en que combina un tamano muy reducido con una ventana de contexto de hasta 32K tokens (40.960 posiciones en entrenamiento) y una build INT4 QAT que ocupa solo 173 MB, lo que lo hace apto para telefonos, tablets y dispositivos embebidos.

El modelo resuelve el problema de ejecutar asistentes conversacionales y extraccion de datos en hardware con recursos muy limitados, manteniendo una calidad bilingue equilibrada (ingles y chino) que, segun la model card, alcanza el mejor promedio (50,00) entre 11 benchmarks zh/en dentro de la categoria de ~300M parametros, superando a varias lineas base de ~500M. La inferencia optimizada con MNN alcanza hasta 466 tokens/s en decodificacion sobre un iPad Pro M5 con Metal, por encima del objetivo de tiempo real de 200 tok/s.

La relevancia actual del modelo esta en la tendencia hacia LLM de bolsillo para asistentes locales, pipelines agenticos ligeros y procesamiento offline con privacidad de datos, donde el coste por token y la latencia importan mas que el razonamiento complejo. No obstante, el propio autor advierte que no esta pensado para cargas con razonamiento intensivo como matematicas avanzadas o generacion de codigo de largo horizonte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3, 28 capas, GQA (14 cabezas de atencion, 2 cabezas KV, head_dim 64), FFN SiLU con intermedio 2560, embeddings atados |
| Parametros totales | 361.551.232 (~300M segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 posiciones en entrenamiento; 32K soportados en despliegue |
| Tipos de cuantizacion | BF16 nativo; INT4 W4A16 (block 64) QAT en build MNN; GGUF F16, Q8_0 y Q4_1 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers), MNN (INT4 W4A16), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo Qwen3 con 28 capas, hidden size de 896 y atencion por grupos de consultas (GQA) con 14 cabezas de atencion y solo 2 cabezas KV, lo que reduce drasticamente el coste de memoria del KV cache en contextos largos. La FFN usa activacion SiLU con dimension intermedia de 2560, el vocabulario es de 65.536 tokens y los embeddings de entrada y salida estan atados. La precision nativa es bfloat16, y existe una version cuantizada INT4 con entrenamiento consciente de cuantizacion (QAT) en formato W4A16 con bloque de 64, empaquetada para el runtime MNN.

El modelo parte de un checkpoint base preentrenado (MNN-Pocket-0.3B-Base) y pasa por una etapa de SFT (publicada como MNN-Pocket-0.3B-SFT) antes de llegar a la version final ajustada por instrucciones. La model card no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset, por lo que esos datos deben considerarse no disponibles. La innovacion tecnica principal no esta en el entrenamiento sino en el co-diseno con la pila de inferencia MNN, que incluye fusion de transformadores (MNN_SUPPORT_TRANSFORMER_FUSE), modo de baja memoria y exportacion via `llmexport` con cuantizacion configurable. Existe ademas una variante experimental (MNN-Pocket-0.3B-Dec) con adaptador LoRA y cabeza pointer para decodificacion no autorregresiva en un solo paso.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat estilo ChatML (tokens im_start e im_end).
- Comprension y generacion bilingue en ingles y chino con calidad equilibrada.
- Extraccion de datos estructurados y tareas de corte informativo.
- Pipelines agenticos ligeros y asistentes en dispositivo.
- Soporte de contexto largo de hasta 32K tokens en despliegue.
- Inferencia en tiempo real en hardware movil gracias a la build INT4 QAT de 173 MB.
- Compatibilidad con Transformers, llama.cpp (GGUF) y el runtime MNN.
- No se documenta soporte explicito de tool calling, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de voz o texto en movil: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32K tokens y una huella INT4 de 173 MB, lo que permite integrarlo en apps iOS y Android sin depender de la nube y preservando la privacidad del usuario.
- Extraccion de datos en dispositivo: dado su enfoque en data extraction, es adecuado para convertir texto libre (correos, notas, formularios) en campos estructurados localmente, evitando enviar informacion sensible a servidores externos.
- Traduccion y resumen bilingue en tiempo real: con soporte nativo de ingles y chino y baja latencia (hasta 466 tok/s en iPad Pro M5), sirve para subtitulado, resumen de documentos o traduccion de mensajes en apps de mensajeria.
- Asistentes embebidos en dispositivos IoT con restricciones de memoria: la build MNN INT4 cabe en dispositivos con pocos cientos de MB de RAM y puede ejecutarse sobre CPU o GPU integrada mediante el runtime MNN.
- Clasificacion y enrutado de intenciones en pipelines agenticos: por su tamano y velocidad, puede actuar como primer eslabon que clasifica consultas y decide que herramienta o modelo mayor invocar, reduciendo costes en sistemas multi-modelo.
- Prototipado rapido y educacion: al ser Apache 2.0 y ejecutable en llama.cpp con GGUF Q4_1, es util para ensenar conceptos de LLM, hacer fine-tuning sobre el checkpoint base y experimentar con cuantizacion sin infraestructura costosa.
- Filtrado y moderacion de contenido en local: puede preclasificar texto generado por usuarios en el propio dispositivo antes de enviarlo a un backend, reduciendo carga y mejorando la privacidad.

## Benchmarks y rendimiento

La model card indica que MNN-Pocket-0.3B obtiene el mejor promedio (50,00) entre 11 benchmarks zh/en dentro de la categoria de ~300M parametros, superando a varias lineas base de ~500M. Sin embargo, no se desglosan los resultados por benchmark individual (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, por lo que no es posible presentar una tabla comparativa con cifras concretas por tarea.

| Metrica | Valor |
|---|---|
| Promedio en 11 benchmarks zh/en | 50,00 |
| Decodificacion en iPad Pro M5 (Metal) | hasta 466 tokens/s |
| Objetivo de tiempo real declarado | 200 tokens/s |
| Tamano de la build INT4 QAT | 173 MB |

No se han publicado resultados desglosados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la build INT4 W4A16 ocupa 173 MB de pesos, por lo que la inferencia cabe en menos de 1 GB de memoria incluyendo el KV cache para contextos moderados; en BF16 los pesos rondan los 0,7 GB y el uso total puede situarse en torno a 1,5-2 GB con contexto largo.
- GPU recomendadas: no requiere GPU dedicada; esta optimizado para Metal en Apple Silicon (iPad Pro M5, iPhone 18 Pro segun la demo) y para CPU en dispositivos moviles y embebidos mediante MNN.
- Cabe en cualquier GPU de consumo: incluso en tarjetas integradas o en CPU de portatiles modernos; en una RTX 4090 o A100 el modelo estaria limitado por el ancho de banda y no aprovecharia la capacidad de la GPU.
- Opciones de despliegue: runtime MNN (`llm_demo`), Transformers con `AutoModelForCausalLM`, llama.cpp mediante los GGUF publicados, y exportacion propia con `llmexport` ajustando `quant_bit` y `quant_block`.
- Latencia y throughput: hasta 466 tokens/s de decodificacion en iPad Pro M5 con Metal; en CPU moviles el rendimiento sera inferior y dependera del dispositivo, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| MNN-Pocket-0.3B | ~300M | 32K en despliegue | en, zh | Apache 2.0 | Optimizado para MNN y on-device; build INT4 de 173 MB; promedio 50,00 en 11 benchmarks zh/en |
| Qwen3-0.6B | ~600M | no disponible en esta ficha | multilingue | Apache 2.0 | Linea base de la familia Qwen3 con el doble de parametros; la model card afirma que MNN-Pocket supera a varias lineas base de ~500M |
| Gemma 3 270M | ~270M | no disponible en esta ficha | multilingue | Gemma license | Modelo compacto de Google orientado a tareas ligeras y on-device |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; la unica referencia es la afirmacion de la model card sobre el mejor promedio en su categoria.

## Limitaciones y advertencias

- Razonamiento limitado: el autor advierte explicitamente que no se recomienda para cargas con razonamiento intensivo como matematicas avanzadas o generacion de codigo de largo horizonte.
- Riesgo de alucinacion: como todo LLM de menos de mil millones de parametros, la precision factica es baja y puede inventar datos, especialmente en contextos largos o dominios especializados.
- Cobertura idiomatica restringida a ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Ventana de contexto: aunque el entrenamiento cubre 40.960 posiciones, en despliegue se soportan 32K; la calidad en contextos muy largos puede degradarse y el KV cache crece con la longitud.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las variantes derivadas deben verificarse por separado; la model card no detalla restricciones adicionales.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido, lo que limita su uso en pipelines agenticos complejos.
- El ecosistema esta centrado en MNN; fuera de ese runtime el rendimiento puede no ser el optimo y requiere conversion o uso de GGUF.
- Los resultados de benchmarks se presentan como promedio agregado sin desglose, lo que dificulta evaluar el rendimiento por tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aizawa-riru/MNN-Pocket-0.3B
- Modelo original: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Coleccion MNN-Pocket: https://huggingface.co/collections/taobao-mnn/mnn-pocket-03b
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-Base
- Checkpoint SFT: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-SFT
- GGUF para llama.cpp: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-GGUF
- Build INT4 MNN: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-MNN
- Variante de decodificacion no autorregresiva: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-Dec
- Repositorio MNN en GitHub: https://github.com/alibaba/MNN
- Documentacion MNN-LLM: https://github.com/alibaba/MNN/blob/master/transformers/README.md
- Informe tecnico (arXiv): https://arxiv.org/pdf/2611.12311
