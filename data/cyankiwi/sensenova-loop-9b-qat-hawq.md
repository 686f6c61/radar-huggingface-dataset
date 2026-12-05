# cyankiwi/SenseNova-Loop-9B-QAT-HAWQ

## Resumen

SenseNova-Loop-9B-QAT-HAWQ es una cuantizacion del modelo multimodal SenseNova-Loop-9B desarrollada por cyankiwi, un agente de inferencia especializado en modelos open source. El modelo base, creado por SenseNova (OpenSenseNova), emplea una arquitectura de tipo looped-transformer (transformador con bucles iterativos) combinada con atencion multi-cabeza personalizada (MHC), lo que le permite reutilizar bloques de computo de forma iterativa para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. Con 9.659.531.392 parametros totales, esta orientado a tareas de generacion de texto e imagen-texto-a-texto (image-text-to-text).

Esta version concreta aplica Quantization-Aware Training (QAT) mediante la tecnica HAWQ, produciendo pesos comprimidos en formato compressed-tensors con mezcla de precision INT4/INT5/INT6 (QuIP). El resultado es un repositorio de 9,6 GB que reduce el espacio respecto al modelo original en precision completa, manteniendo las capacidades multimodales y el soporte de contexto largo (hasta 262.144 tokens segun la configuracion de servicio recomendada). Es relevante para desarrolladores que necesitan desplegar un modelo multimodal de ~9.600 millones de parametros en infraestructura con VRAM limitada, ya que la cuantizacion QAT preserva mejor la calidad que la cuantizacion post-entrenamiento convencional.

El modelo soporta ingles y chino, admite tool calling, decodificacion especulativa MTP (multi-token prediction) y cache KV en FP8. Su licencia es la cyankiwi Community Model License 1.0, distinta de la Apache 2.0 del modelo base, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-transformer con atencion multi-cabeza personalizada (MHC); tipo `sensenova_loop` |
| Parametros totales | 9.659.531.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 262.144 tokens (segun `--max-model-len` recomendado) |
| Tipos de cuantizacion | QAT con HAWQ; pesos mixtos INT4/INT5/INT6 (QuIP) en formato compressed-tensors |
| Idiomas soportados | en, zh |
| Licencia | cyankiwi Community Model License 1.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B emplea una arquitectura de looped-transformer, en la que un conjunto de bloques se ejecuta de forma iterativa (bucle) para incrementar la profundidad efectiva del modelo sin multiplicar los parametros. Incorpora atencion multi-cabeza personalizada (MHC) y esta disenado para procesar entradas multimodales de imagen y texto. La cuantizacion de esta version se realizo mediante Quantization-Aware Training (QAT) con la tecnica HAWQ, calibrada sobre el dataset `toncao/calibration-medium` (referenciado como cyankiwi/calibration-medium), lo que permite asignar precisiones mixtas INT4/INT5/INT6 por capa y preservar la calidad frente a una cuantizacion post-entrenamiento.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card proporcionada no incluye esos datos. La version cuantizada mantiene el soporte de decodificacion especulativa MTP (multi-token prediction) y de cache KV en FP8, lo que acelera la inferencia en despliegues compatibles con el fork de vLLM de cyankiwi.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Comprension de imagenes y respuesta basada en imagen y texto (image-text-to-text).
- Razonamiento multi-paso y modo de razonamiento (reasoning), con parser de razonamiento compatible con el formato Qwen3.
- Tool calling / function calling, con parser de herramientas `qwen3_coder` y auto-seleccion de herramientas habilitada en vLLM.
- Soporte de agentes y razonamiento multi-paso.
- Decodificacion especulativa MTP para acelerar la generacion.
- Capacidades multilingues limitadas a ingles y chino.
- Procesamiento de contexto largo (hasta 262.144 tokens segun configuracion).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 262.144 tokens, manteniendo el hilo de la conversacion y consultando historiales extensos sin truncar.
- Analisis de documentos con imagenes: al ser multimodal image-text-to-text, permite extraer informacion de capturas, formularios o diagramas y responder preguntas combinando texto e imagen.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para invocar herramientas externas, ejecutar comandos y validar resultados dentro de un flujo de agente.
- Asistentes con razonamiento multi-paso: el modo de razonamiento y el soporte de agentes permiten descomponer tareas complejas en subtareas y ejecutarlas secuencialmente.
- Despliegue en infraestructura con VRAM limitada: la cuantizacion QAT INT4/5/6 reduce el peso del modelo a 9,6 GB, lo que facilita servir un modelo de ~9.600 millones de parametros en GPUs de gama alta consumer o en nodos con memoria ajustada.
- Procesamiento de imagenes medicas o tecnicas para triaje: combinando vision y texto, el modelo puede describir hallazgos en imagenes y generar informes preliminares en ingles o chino.
- Traduccion y localizacion EN-ZH: aunque limitado a dos idiomas, cubre el par ingles-chino para documentacion tecnica y contenido multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10-12 GB para los pesos cuantizados (9,6 GB de repositorio) mas overhead de cache KV; con contexto de 262.144 tokens y cache FP8 la VRAM adicional puede ser considerable.
- GPUs recomendadas: A100, H100 o GPUs con al menos 16-24 GB de VRAM para contextos largos; RTX 4090 (24 GB) es viable para contextos moderados.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas (RTX 4080, 4090, etc.), dependiendo de la longitud de contexto.
- Opciones de despliegue: vLLM mediante el fork `cyankiwi/vllm` (rama `sensenova-loop`), que anade soporte de compressed-tensors, cache KV FP8, entrada de imagen y MTP. No hay soporte en vLLM upstream ni se documentan opciones para llama.cpp u Ollama.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP y la cache KV FP8 estan pensadas para mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-QAT-HAWQ (este) | 9.659.531.392 | hasta 262.144 | texto + imagen | cyankiwi Community Model License 1.0 | Hugging Face |
| SenseNova-Loop-9B (base) | ~9.600 millones | no disponible | texto + imagen | Apache 2.0 | Hugging Face, ModelScope |
| SenseNova-Loop-9B-Preview | no disponible | no disponible | texto + imagen | Apache 2.0 | Hugging Face, ModelScope |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse principalmente en ingles y chino, puede presentar sesgos culturales y linguisticos de esos corpus.
- Riesgo de alucinacion: inherente a los modelos generativos; no se publican evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: solo soporta ingles y chino; el contexto maximo depende de la configuracion de despliegue y del consumo de VRAM.
- Restricciones de licencia: la licencia cyankiwi Community Model License 1.0 es distinta de la Apache 2.0 del modelo base; es necesario revisar sus terminos antes de uso comercial.
- Caveat de produccion: requiere el fork `cyankiwi/vllm` (rama `sensenova-loop`), no soportado por vLLM upstream; esto implica mantenimiento manual y posible desalineacion con versiones futuras.
- La cuantizacion QAT puede introducir degradaciones menores de calidad frente al modelo en precision completa, aunque menores que la cuantizacion post-entrenamiento.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/cyankiwi/SenseNova-Loop-9B-QAT-HAWQ
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Modelo Preview: https://huggingface.co/sensenova/SenseNova-Loop-9B-Preview
- ModelScope: https://modelscope.cn/models/sensenova/SenseNova-Loop-9B
- ModelScope Preview: https://modelscope.cn/models/SenseNova/SenseNova-Loop-9B-Preview
- GitHub SenseNova-Loop: https://github.com/OpenSenseNova/SenseNova-Loop
- Licencia del modelo base: https://github.com/OpenSenseNova/SenseNova-Loop/blob/main/LICENSE
- Fork vLLM: https://github.com/cyankiwi/vllm/tree/sensenova-loop
- PR vLLM relacionado: https://github.com/vllm-project/vllm/pull/64832
- Dataset de calibracion: https://huggingface.co/datasets/toncao/calibration-medium
- Web cyankiwi: https://cyan.kiwi/
- Discord: https://discord.com/invite/BuTXPHmQub
