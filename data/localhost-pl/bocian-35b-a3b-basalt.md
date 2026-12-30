# localhost-pl/Bocian-35B-A3B-Basalt

## Resumen

Bocian-35B-A3B-Basalt es la empaquetación en formato `.basalt` del modelo Bocian S 1.02, un modelo de lenguaje de arquitectura MoE (mixture of experts) con 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos, orientado a generación de texto, uso de herramientas y razonamiento en polaco e inglés. Lo publica la organización `localhost-pl` y está pensado para ejecutarse sobre GPU NVIDIA Blackwell (RTX 50xx y RTX PRO) mediante el motor Basalt, licenciado bajo MIT y con servidor compatible con la API de OpenAI.

La relevancia de esta versión reside en la combinación de cuantización NVFP4 para los expertos, capas densas en INT8 y embeddings por capa (PLE) en IQ4_NL leídos desde disco, lo que permite ejecutar el modelo en tarjetas de 8 GB de VRAM con hasta 32 GB de RAM del sistema, a costa de descargar parte del cómputo a la CPU. Incluye además una cabeza MTP para decodificación especulativa.

El modelo deriva del repositorio principal `localhost-pl/Bocian-35B-A3B` (NVFP4 en safetensors, para SGLang) y dispone de variantes GGUF y MLX para otros entornos. El paquete tiene un tamaño de 33,9 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con capas densas, embeddings por capa PLE y cabeza MTP |
| Parametros totales | 35B (según el nombre del modelo; la model card no detalla el desglose) |
| Parametros activos | A3B, aproximadamente 3B activos (según el nombre del modelo) |
| Longitud de contexto | Hasta 16 384 tokens (medido con kv int8); 8 192 en el ejemplo de configuración para tarjeta de 8 GB |
| Tipos de cuantizacion | Expertos NVFP4, capas densas INT8, embeddings PLE en IQ4_NL; KV cache int8 |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | Apache-2.0 (modelo); MIT (motor Basalt) |
| Formato de pesos | `.basalt` (archivo único `Bocian-S-1.02-NVFP4.basalt`, 33,9 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con expertos cuantizados en NVFP4, capas densas en INT8 y embeddings por capa (PLE) en IQ4_NL que se leen desde disco en lugar de residir íntegramente en VRAM. Incorpora una cabeza MTP (multi-token prediction) que permite decodificación especulativa, y el motor soporta caché KV cuantizada en int8. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

Según las mediciones del autor, con el motor Basalt v0.12.0 sobre una RTX PRO 6000 (96 GB) el modelo genera a 384 tok/s con MTP, con un contexto de 16 384 tokens y un consumo de 19,4 GB de VRAM más 3,4 GB de RAM. En una tarjeta de 8 GB simulada, el motor mantiene 7,5 GB en la GPU y 15,3 GB de expertos en RAM calculados en la CPU. La perplejidad medida en la Wikipedia polaca es de 5,23 (frente a 5,46 para la versión GGUF en llama.cpp).

## Capacidades

- Generación de texto en polaco e inglés.
- Modo de razonamiento (thinking) activado por defecto; el razonamiento se devuelve en el campo `reasoning_content` y la respuesta final en `content`. Se puede desactivar con `"chat_template_kwargs": {"enable_thinking": false}`.
- Soporte de tool calling / function calling: en las pruebas del autor, 4 de 4 llamadas a herramientas fueron correctas.
- Orientado a agentes y razonamiento multi-paso (etiqueta `agent` en el repositorio).
- Decodificación especulativa mediante cabeza MTP.
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:8080/v1` (nombre de modelo `bocian`).
- Ejecución parcial en CPU cuando la VRAM es insuficiente, descargando expertos a RAM.

## Casos de uso

- Asistentes conversacionales en polaco: el modelo maneja conversaciones multi-turno con hasta 16 384 tokens de contexto, adecuado para atención al cliente en ese idioma.
- Agentes con uso de herramientas: la integración con function calling y el etiquetado como modelo de agentes permiten construir flujos que invocan APIs y encadenan pasos.
- Razonamiento con trazas auditables: el modo thinking separa el razonamiento (`reasoning_content`) de la respuesta final, útil en entornos donde se necesita revisar el proceso de decisión.
- Despliegue en estaciones de trabajo con GPU de 8 GB: gracias a la descarga de expertos a RAM, el modelo puede ejecutarse en equipos domésticos o de oficina con al menos 32 GB de RAM, aunque la velocidad dependerá de la CPU.
- Servicios compatibles con OpenAI: el servidor Basalt expone un endpoint estándar, lo que facilita sustituir modelos por la API en aplicaciones existentes sin reescribir clientes.
- Inferencia de baja latencia en Blackwell: con 384 tok/s en RTX PRO 6000 y decodificación especulativa MTP, es viable para tareas interactivas o generación de código en pipelines.
- Pruebas de cuantización NVFP4: el paquete sirve como referencia para evaluar el impacto de la cuantización NVFP4 frente a GGUF (perplejidad 5,23 frente a 5,46 en Wikipedia polaca).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta las siguientes métricas:

| Metrica | Valor |
|---|---|
| Perplejidad en Wikipedia polaca (paquete Basalt) | 5,23 |
| Perplejidad en Wikipedia polaca (GGUF en llama.cpp) | 5,46 |
| Llamadas a herramientas correctas | 4/4 |
| Respuestas correctas en forma (18 preguntas, 3 modos de thinking) | 18/18 |
| Velocidad de generación en RTX PRO 6000 (96 GB) | 384 tok/s con MTP |

## Requisitos de hardware

- VRAM: 19,4 GB en GPU más 3,4 GB de RAM para contexto de 16 384 en RTX PRO 6000; en tarjeta de 8 GB, 7,5 GB de VRAM más 15,3 GB de RAM con contexto de 8 192.
- GPU recomendadas: NVIDIA Blackwell (RTX 50xx, RTX PRO); el motor Basalt está diseñado para esa arquitectura.
- Consumer GPU: una tarjeta de 8 GB puede ejecutar el modelo con descarga de expertos a RAM, siempre que el equipo tenga al menos 32 GB de RAM y una CPU adecuada.
- Opciones de despliegue: motor Basalt (Linux, Windows, imagen Docker) con servidor compatible con OpenAI; para otras plataformas existen variantes GGUF (llama.cpp, LM Studio, PolyStrata) y MLX (Apple Silicon).
- Latencia y throughput: 384 tok/s en RTX PRO 6000 con MTP; en tarjeta de 8 GB la velocidad no se midió en un PC doméstico y depende de CPU y RAM.

## Comparativa con modelos similares

No disponible. La model card no proporciona comparaciones con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Idiomas limitados a polaco e inglés; no se declara soporte para castellano u otros idiomas.
- Solo se han publicado mediciones de calidad limitadas (perplejidad y pruebas internas); no hay resultados de benchmarks estándar que permitan comparar con otros modelos.
- El formato `.basalt` está ligado al motor Basalt y a GPU NVIDIA Blackwell; en otras arquitecturas o plataformas hay que usar las variantes GGUF o MLX.
- En tarjetas de menos de 20 GB de VRAM, parte de los expertos se calculan en CPU; el rendimiento depende de la CPU y la RAM y no se ha medido en equipos domésticos.
- Riesgo de alucinación no evaluado en la información disponible.
- La licencia Apache-2.0 permite uso comercial del modelo; el motor Basalt es MIT, pero las restricciones de redistribución de software deben revisarse en su repositorio.
- La model card no detalla sesgos ni datos de entrenamiento, por lo que no se puede evaluar su comportamiento en dominios sensibles.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/localhost-pl/Bocian-35B-A3B-Basalt
- Repositorio principal (NVFP4, safetensors): https://huggingface.co/localhost-pl/Bocian-35B-A3B
- Variante GGUF: https://huggingface.co/localhost-pl/Bocian-35B-A3B-GGUF
- Variante MLX: https://huggingface.co/localhost-pl/Bocian-35B-A3B-MLX
- Motor Basalt: https://github.com/jesdga95/basalt
