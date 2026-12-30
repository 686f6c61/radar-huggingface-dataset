# GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16

## Resumen

LFM3-1.7B-Uncensored-GGUF-BF16 es una version modificada y cuantizada a BF16 en formato GGUF del modelo LiquidAI/LFM3-1.7B, publicada por GCSA-AiLab. El modelo original, disenado por Liquid AI, es una arquitectura hibrida de 1,73 mil millones de parametros con 24 capas que combina 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atencion de ventana deslizante y 6 capas de atencion global, con una ventana de contexto de 262.144 tokens compartida entre entrada y salida.

La variante "Uncensored" se distribuye via Abliterix, una tecnica de abliteracion que reduce el comportamiento de rechazo del modelo original: de 100 prompts fijos, el modelo base rechazo 15. El resultado es un modelo que responde a un espectro mas amplio de peticiones, orientado a despliegue en el borde (edge deployment) y experimentacion. Su relevancia actual radica en ofrecer un modelo compacto con contexto muy largo (256K) y capacidad de tool calling, empaquetado en GGUF para ejecutarse en entornos ligeros y hardware modesto.

El repositorio contiene un unico archivo de ~3,229 GiB en BF16, con licencia LFM Open License v1.0 y soporte declarado de chino e ingles (aunque el modelo base soporta 16 idiomas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas con 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartida entre entrada y salida |
| Tipos de cuantizacion | BF16 (unica variante publicada en este repo) |
| Idiomas soportados | zh, en (el modelo base declara soporte de 16 idiomas, incluido japones) |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-1.7B emplea una arquitectura hibrida no completamente transformer: de sus 24 capas, 13 son convoluciones cortas con compuerta (gated short convolutions), 5 son capas de atencion de ventana deslizante y 6 son capas de atencion global. Esta combinacion reduce el coste computacional de la atencion a contexto completo mientras mantiene capacidad de modelado secuencial, y explica que un modelo de solo 1,73B parametros pueda sostener una ventana de 256K tokens.

El entrenamiento del modelo original enfatizo el uso de herramientas (tool use) y la generacion de salida estructurada, de modo que el modelo puede extraer campos de una conversacion y generar argumentos conformes a una definicion de funcion. Tambien puede ajustarse con datos de dominio para terminologia y formatos especificos. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La version de GCSA-AiLab se obtuvo mediante abliterix, una tecnica de eliminacion de la direccion de rechazo; se evaluo la fidelidad frente al original midiendo la divergencia KL de las distribuciones de siguiente token a una posicion por prompt en 100 prompts benignos, con un valor medio de ~0,022028. Esta metrica no mide diferencias de respuesta completa ni el porcentaje de capacidad retenida.

## Capacidades

- Generacion de texto conversacional y salida estructurada (por ejemplo, JSON a partir de instrucciones).
- Tool calling y function calling: puede producir argumentos que coinciden con una definicion de funcion.
- Extraccion de campos e informacion estructurada a partir de conversaciones o texto.
- Capacidad multilingue limitada en la practica a chino e ingles (el base declara 16 idiomas).
- Manejo de contexto muy largo (256K tokens) para documentos o conversaciones extensas.
- Ajuste fino (fine-tuning) sobre datos de dominio para terminologia y formatos propios.
- Comportamiento de rechazo reducido: responde a un rango mas amplio de peticiones que el modelo base.

## Casos de uso

- Extraccion de datos estructurados: el modelo convierte instrucciones y texto libre en JSON con campos definidos (propietario, tarea, fecha), util para pipelines de ingestion y normalizacion de datos.
- Generacion de argumentos para tool calling: integrar el modelo en un agente ligero que llame a funciones a partir de una definicion de herramienta y un contexto acotado.
- Procesamiento de documentos largos: su ventana de 256K permite resumir o consultar contratos, informes o transcripciones extensas sin fragmentar en trozos.
- Asistentes conversacionales en el borde: al ser un modelo de 1,73B en GGUF, puede ejecutarse en dispositivos con recursos limitados para chatbots locales en ingles o chino.
- Ajuste de dominio: fine-tuning para terminologia especifica (legal, tecnica) y formatos de salida concretos, aprovechando su tamano reducido.
- Experimentacion y evaluacion de seguridad: investigar el efecto de la abliteracion sobre el comportamiento del modelo, comparacion con la version base y analisis de calidad y refusals.
- Prototipado de agentes multi-turno acotados: tareas de alcance limitado como clasificacion, extraccion y planificacion simple, donde el modelo base muestra un rendimiento razonable segun la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta datos de evaluacion de la abliteracion: en el conjunto fijo Abliterix de 100 prompts, el modelo base rechazo 15; y en 100 prompts benignos separados comparo distribuciones de siguiente token a una posicion por prompt, con una divergencia KL media de ~0,022028 frente al original. No se indica que esta metrica mida capacidad retenida.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo BF16 ocupa ~3,229 GiB en disco; la memoria efectiva depende del runtime y de la longitud de contexto seleccionada (a 256K tokens el coste de KV/estado crece notablemente).
- GPU recomendadas: no disponible (la model card no especifica GPU). Por tamano, cabria en GPUs consumer de gama media-alta y en GPUs de datacenter.
- Cabe en GPU consumer: si, al ser un modelo de 1,73B en BF16 (~3,2 GiB de pesos), pero el contexto completo de 256K exige evaluar la memoria real del runtime.
- Opciones de despliegue: runtime de texto con soporte explicito de LFM3; el formato GGUF es compatible con motores que aceptan este formato (por ejemplo, llama.cpp) siempre que soporten la arquitectura LFM3. El repo se etiqueta como endpoints_compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modificacion | Licencia | Formato |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16 | 1,73B | 256K | Abliterado (rechazo reducido) | LFM Open License v1.0 | GGUF BF16 |
| LiquidAI/LFM3-1.7B (base) | 1,73B | 256K | Sin modificar | LFM Open License v1.0 | Safetensors / original |
| Otros modelos de ~1-2B | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

El unico comparador directo disponible es el modelo base LiquidAI/LFM3-1.7B, del que esta variante difiere por la abliteracion; los datos de rendimiento comparativo entre ambos no estan publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: el propio autor advierte que es un modelo pequeno, adecuado para tareas acotadas, y que puede fallar en razonamiento complejo multi-paso o programacion autonoma.
- Seguridad reducida: la abliteracion reduce el filtrado, por lo que puede generar contenido sensible, controvertido o inapropiado; se recomienda monitoreo en tiempo real y revision manual.
- Uso comercial: la licencia es LFM Open License v1.0 y es necesario cumplir los terminos upstream; el autor recomienda uso de investigacion, pruebas o entornos controlados, evitando uso directo en produccion o aplicaciones publicas sin evaluacion.
- Idiomas: aunque el modelo base declara 16 idiomas, esta ficha solo declara chino e ingles; no hay garantia para otros idiomas.
- Contexto: los 256K son especificaciones upstream; el contexto utilizable depende de los archivos, el runtime y la memoria.
- Autorresponsabilidad: el autor declara no haber realizado optimizacion de seguridad rigurosa y no asumir responsabilidad por las consecuencias de su uso.
- La divergencia KL reportada (~0,022) no cuantifica la capacidad retenida ni la calidad de las respuestas completas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Licencia (LICENSE): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16/blob/main/docs/zh-CN.md
- Tablas tecnicas de evaluacion: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Guia original: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/0d4a72bead862f4d8af4b887877e41c0c9e616ef/README.md
- Repositorio de archivos originales: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/tree/0d4a72bead862f4d8af4b887877e41c0c9e616ef
