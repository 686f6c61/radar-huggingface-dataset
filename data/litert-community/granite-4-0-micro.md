# litert-community/granite-4.0-micro

## Resumen

Granite-4.0-Micro en formato LiteRT-LM es la conversion del modelo base ibm-granite/granite-4.0-micro de IBM al formato `.litertlm` de Google, pensado para ejecucion en dispositivo (on-device) y entornos edge mediante el runtime LiteRT-LM. El modelo original es un transformer decoder-only denso de 3.402.836.480 parametros, con 40 capas, hidden size 2560, 40 cabezas de atencion con 8 KV heads (GQA), vocabulario de 100.352 tokens con embeddings atados y una ventana de contexto nativa de 128K tokens, aunque los ficheros publicados en este repositorio estan limitados a 4096 tokens.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 3B con capacidades de instrucciones y tool calling en telefonos Android, Macs y otras plataformas sin GPU dedicada, gracias a dos recetas de cuantizacion (int8 e int4). El repositorio incluye mediciones de rendimiento y precision en GSM8K sobre Mac M4 Max, Galaxy S26 y Pixel 8a, lo que facilita evaluar su viabilidad en produccion. La licencia Apache 2.0 y la disponibilidad de pesos en formato LiteRT-LM lo hacen adecuado para integracion en aplicaciones moviles y prototipos de agentes locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (GQA, RoPE, SwiGLU, RMSNorm) |
| Parametros totales | 3.402.836.480 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K nativa; 4096 en los ficheros LiteRT-LM publicados |
| Tipos de cuantizacion | int8 (dynamic en lineales, activaciones float) e int4 (blockwise-32 + OCTAV en lineales, embedding int8) |
| Idiomas soportados | 12 idiomas segun IBM (de ingles a chino); lista concreta no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); ficheros de 3.77 GB (int8) y 2.20 GB (int4) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso con 40 capas, hidden size 2560, 40 cabezas de atencion y 8 KV heads (GQA), vocabulario de 100.352 tokens con embeddings atados, y contexto nativo de 128K tokens. IBM lo describe como un modelo instruct de 3B ajustado a partir de Granite-4.0-Micro-Base, con mejoras en seguimiento de instrucciones y tool calling orientadas a asistentes y agentes que usan herramientas. El checkpoint original se publico bajo la clase hybrid-MoE con 40 capas de atencion y sin expertos; antes de la exportacion se reescribio a la clase plain Granite sin modificar los pesos.

La conversion a LiteRT-LM no reentrena el modelo: aplica cuantizacion int8 o int4 sobre los lineales y anade un grafo GPU-composite para acelerar la inferencia en GPU. Los ficheros int8 e int4 difieren en tamano (3.77 GB frente a 2.20 GB, un 41.6 % mas pequeno el int4) y en estrategia de cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo instruct.
- Tool calling y function calling, segun la descripcion de IBM del modelo base.
- Soporte para asistentes y agentes que usan herramientas (multi-step reasoning no confirmado explicitamente en la informacion disponible).
- Capacidades multilingues: IBM declara 12 idiomas, de ingles a chino (lista concreta no disponible).
- Ejecucion on-device en Android (Pixel 8a, Galaxy S26) y macOS (Mac M4 Max) mediante LiteRT-LM.
- Soporte de conversaciones multi-turno: la model card reporta pruebas de conversaciones de tres turnos en CPU y GPU.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistentes locales en Android: el fichero int4 (2.20 GB) cabe en telefonos como Pixel 8a o Galaxy S26 y permite respuestas a preguntas sencillas en el dispositivo sin conexion, con latencias de 16.70 s (Galaxy S26) y 47.92 s (Pixel 8a) para 1024 tokens de prefill mas 256 decodificados en GPU.
- Agentes con tool calling en edge: el modelo base esta ajustado para tool calling, por lo que puede integrarse en aplicaciones moviles que invocan APIs locales (calendario, contactos, busqueda) sin enviar datos a la nube.
- Extraccion de informacion estructurada en dispositivos: la model card incluye un ejemplo de extraccion de fechas con `litert-lm run`, adecuado para procesar documentos o notas en local.
- Prototipado rapido en Mac: con el runtime LiteRT-LM 0.18.0 en Mac M4 Max, el fichero int4 completa la carga de trabajo de referencia en 3.04 s en GPU, lo que permite iterar en local sin infraestructura cloud.
- Clasificacion y resumen de texto en entornos con privacidad estricta: al ejecutarse on-device, los datos no salen del dispositivo, lo que encaja en sectores regulados.
- Educacion y demos de IA local: el modelo cabe en GPUs consumer y en moviles, lo que facilita talleres y demostraciones de inferencia local con cuantizacion int4/int8.
- Evaluacion comparativa de cuantizacion: los datos de GSM8K (86 bf16, 84-90 int8, 84 int4) permiten usar el repositorio como referencia para medir el impacto de la cuantizacion en tareas de matematicas.

## Benchmarks y rendimiento

Precision en GSM8K (n=100, preguntas 0-99, greedy, maximo 1024 tokens de salida, proceso nuevo por pregunta, litert-lm 0.18.0; bf16 en transformers sobre MPS):

| Configuracion | GSM8K (n=100) |
|---|---|
| bf16 referencia (transformers, MPS) | 86 |
| int8, litert-lm CPU | 84 |
| int8, litert-lm Mac GPU | 90 |
| int4, litert-lm Mac GPU | 84 |

Tiempo para 1024 tokens de prefill mas 256 decodificados a contexto 2048 (segundos):

| Configuracion | Mac M4 Max | Galaxy S26 | Pixel 8a |
|---|---|---|---|
| int4 GPU | 3.04 | 16.70 | 47.92 |
| int8 GPU | 3.61 | 21.83 | no disponible |
| int8 CPU | 17.30 | 42.25 | 157.45 |
| int4 CPU | 20.84 | 46.03 | 167.05 |

Notas: el grafo GPU-composite reduce el tiempo un 17 % (int4) y un 16 % (int8) en Mac GPU, y un 13 % (int4) en Galaxy S26 GPU respecto a los ficheros del 2026-10-13; en Pixel 8a GPU el cambio esta dentro del 2 %. IFEval-lite no se ejecuto. Las puntuaciones solo son comparables dentro de esta tabla, no con el 85.45 de IBM (protocolo 8-shot distinto). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM/tamano en disco: 3.77 GB para int8 y 2.20 GB para int4 (tamano de fichero `.litertlm`).
- GPU recomendadas: no hay lista oficial; se han probado Mac M4 Max (GPU), Galaxy S26 (GPU OpenCL) y Pixel 8a (GPU OpenCL).
- Cabe en consumer GPU y en moviles de gama alta; en Pixel 8a el int4 en GPU tarda 47.92 s en la carga de trabajo de referencia.
- Opciones de despliegue: runtime LiteRT-LM (version 0.18.0 probada) mediante `litert-lm run`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de tiempos en la seccion de benchmarks; no se reportan tokens por segundo explicitos.
- iOS: no medido; el fichero int8 supera los 2 GiB en su seccion principal de pesos, aunque la tabla de embeddings va en una seccion separada de 265.343.328 bytes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| granite-4.0-micro (LiteRT-LM, este repo) | 3.40B | 4096 en ficheros (128K nativo) | `.litertlm` int8/int4 | Apache 2.0 | Conversion on-device de IBM Granite-4.0-Micro |
| ibm-granite/granite-4.0-micro (original) | 3.40B | 128K | safetensors (no confirmado en la informacion) | Apache 2.0 | Modelo base de IBM, referencia bf16 |
| litert-community/granite-4.1-3b | no disponible | no disponible | `.litertlm` | no disponible | Otra conversion LiteRT-LM mencionada en la model card |
| Gemma on-device (litert-community) | no disponible | no disponible | `.litertlm` | no disponible | Familia mencionada en la pagina de litert-community; datos no disponibles |

La comparativa detallada con alternativas de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 4096 tokens en los ficheros LiteRT-LM publicados, frente a los 128K del modelo original; no sirve para tareas que requieran ventanas largas.
- La cuantizacion int4 reduce el tamano un 41.6 % pero no mejora la precision en GSM8K (84 frente a 90 del int8 en GPU Mac); elegir segun el compromiso tamano/velocidad.
- En CPU, int8 es mas rapido que int4 en las tres plataformas medidas; en GPU ocurre lo contrario.
- No medido en iOS; el fichero int8 supera los 2 GiB en su seccion principal de pesos.
- IFEval-lite no se ejecuto; el seguimiento de instrucciones no esta evaluado en esta ficha.
- Las puntuaciones GSM8K no son comparables con el 85.45 publicado por IBM (protocolo 8-shot distinto).
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones por idioma mas alla de los 12 idiomas declarados por IBM.
- Licencia Apache 2.0 permite uso comercial, pero la model card no detalla restricciones adicionales del modelo base.
- El checkpoint original se publico bajo clase hybrid-MoE sin expertos y se reescribio a plain Granite antes de exportar; tener en cuenta si se compara con el modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/granite-4.0-micro
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-micro
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Conversion relacionada granite-4.1-3b: https://huggingface.co/litert-community/granite-4.1-3b
- Script de verificacion de calidad: https://github.com/john-rocky/hf-to-litertlm/blob/main/scripts/verify_quality.py
- Organizacion LiteRT Community: https://huggingface.co/litert-community
