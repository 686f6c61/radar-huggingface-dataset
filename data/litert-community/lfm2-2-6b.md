# litert-community/LFM2-2.6B

## Resumen

LFM2-2.6B es un modelo de lenguaje de 2.569 millones de parametros desarrollado por Liquid AI, disenado especificamente para ejecucion en dispositivo (on-device) y entornos edge. Su arquitectura hibrida combina 22 capas de convolucion con 8 capas de atencion en un total de 30 capas, lo que reduce el coste computacional frente a un transformer puro manteniendo capacidades de generacion de texto y razonamiento.

Esta ficha corresponde a la conversion del modelo original al formato LiteRT-LM (`.litertlm`) realizada por la comunidad litert-community para el runtime LiteRT-LM de Google. La relevancia de esta version radica en que permite desplegar el modelo en moviles Android, Macs con GPU y otros dispositivos con aceleracion GPU/CPU mediante un runtime ligero, con cuantizaciones int4 e int8 que reducen el peso a 1,53 GB y 2,73 GB respectivamente.

Liquid AI posiciona LFM2 para tareas agenticas, extraccion de datos, RAG, escritura creativa y conversaciones multiturno, y desaconseja su uso en tareas intensivas en conocimiento o programacion. Es el unico modelo de la familia LFM2 que incorpora razonamiento hibrido dinamico mediante etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 22 capas de convolucion + 8 capas de atencion (30 capas totales) |
| Parametros totales | 2.569.272.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens segun Liquid AI; 4.096 tokens en estos archivos LiteRT-LM |
| Tipos de cuantizacion | int4 (blockwise-32 + OCTAV) e int8 (dinamica en linears + embedding int8) |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, japones, coreano y espanol |
| Licencia | lfm1.0 (other) |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que alterna capas de convolucion (ShortConv) con capas de atencion, lo que reduce el coste de atencion cuadratica en secuencias largas. La version LiteRT-LM mantiene los 2.569 millones de parametros distribuidos en 30 capas. Los archivos de cuantizacion aplican recetas especificas: el int4 usa cuantizacion blockwise-32 con OCTAV en las capas lineales, int8 en lm_head y embedding; el int8 usa cuantizacion dinamica en linears con embedding int8 y convoluciones en float.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card original de Liquid AI no se incluye en la informacion proporcionada. Como innovacion destacable, Liquid AI indica que LFM2-2.6B es el unico modelo de la familia que usa razonamiento hibrido dinamico, generando una traza entre etiquetas think para prompts complejos o multilingues.

## Capacidades

- Generacion de texto en ocho idiomas (ingles, arabe, chino, frances, aleman, japones, coreano y espanol).
- Razonamiento hibrido dinamico con etiquetas think para prompts complejos o multilingues.
- Extraccion de datos estructurados (fechas, entidades) a partir de texto.
- Conversaciones multiturno con contexto de hasta 4.096 tokens en estos archivos.
- Tareas agenticas y RAG segun las recomendaciones de Liquid AI.
- Escritura creativa.
- No se menciona soporte explicito de tool calling ni function calling en la informacion disponible.
- No se menciona soporte de vision ni audio.

## Casos de uso

- Extraccion de fechas y entidades en dispositivo: el modelo puede procesar texto libre y devolver campos estructurados, como demuestra el ejemplo de la model card extrayendo fechas de una frase sobre una reunion. Es adecuado por su tamano reducido (1,53 GB en int4) y su capacidad de ejecucion local sin conexion.
- Asistente conversacional en moviles Android: con 4.096 tokens de contexto y cuantizacion int4, cabe en telefonos de gama alta (probado en Galaxy S26) y permite conversaciones multiturno sin depender de la nube.
- RAG local en edge: Liquid AI recomienda LFM2 para RAG; el modelo puede responder preguntas sobre documentos recuperados localmente en dispositivos con recursos limitados.
- Escritura creativa asistida en aplicaciones de escritorio: en Mac M4 Max con GPU, el archivo int4 v0200 alcanza 219,9 tok/s, lo que permite generacion interactiva de texto en tiempo real.
- Clasificacion y etiquetado de texto multilingue: al soportar ocho idiomas, puede usarse para tareas de clasificacion o extraccion en pipelines locales sin enviar datos a servidores externos.
- Prototipado rapido de agentes con LiteRT-LM: el runtime permite ejecutar el modelo via `uvx` con un solo comando, lo que facilita pruebas de conceptos agenticos en entornos de desarrollo.

## Benchmarks y rendimiento

La model card proporciona resultados parciales de evaluacion en GSM8K (n=100) e IFEval-lite (n=120), indicando que los archivos int8 e int4 quedan a menos de dos items del modelo bf16. No se incluyen los valores numericos concretos en la informacion proporcionada.

| Metrica | Resultado |
|---|---|
| GSM8K (n=100) | int8 e int4 a menos de 2 items del bf16 (valores no disponibles) |
| IFEval-lite (n=120) | int8 e int4 a menos de 2 items del bf16 (valores no disponibles) |
| Throughput Mac M4 Max GPU (int4 v0200) | 219,9 tok/s |
| Throughput Mac M4 Max GPU (int4 anterior) | 174,0 tok/s |
| Throughput Galaxy S26 GPU (int4 _v0190) | 31,1 tok/s |
| Throughput Galaxy S26 GPU (int4 anterior) | 26,8 tok/s |

## Requisitos de hardware

- VRAM/almacenamiento: 1,53 GB para los archivos int4 y 2,72-2,73 GB para los int8.
- GPU recomendadas: Mac M4 Max (GPU), Snapdragon Galaxy S26 (GPU). No se especifican otras GPU de escritorio.
- Cabe en consumer GPU y en moviles de gama alta; probado en Galaxy S26 y Mac M4 Max.
- Opciones de despliegue: LiteRT-LM 0.20.0 (GPU y CPU), LiteRT-LM 0.19.0-0.19.2 (GPU con archivo `_v0190`, CPU con int8/int4). Se ejecuta via `uvx --from litert-lm==0.20.0 litert-lm run`.
- Latencia y throughput: 219,9 tok/s en Mac M4 Max GPU con int4 v0200; 31,1 tok/s en Galaxy S26 GPU con int4 _v0190.
- Requisito de Python: 3.10 o superior para litert-lm 0.20.0 desde PyPI.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, el modelo base es LiquidAI/LFM2-2.6B, del que esta version es una conversion cuantizada al formato LiteRT-LM.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| litert-community/LFM2-2.6B | 2.569 M | 4.096 (en estos archivos) | lfm1.0 | LiteRT-LM |
| LiquidAI/LFM2-2.6B | 2.569 M | 32.768 | lfm1.0 | safetensors (no confirmado) |

## Limitaciones y advertencias

- Liquid AI desaconseja su uso en tareas intensivas en conocimiento y programacion; recomienda fine-tuning para casos de uso concretos.
- El contexto en estos archivos LiteRT-LM esta limitado a 4.096 tokens, frente a los 32.768 del modelo original.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Restricciones de licencia: licencia lfm1.0 (other); es necesario revisar los terminos en el enlace de licencia antes de uso comercial.
- Problemas conocidos del runtime: en litert-lm 0.19.2 con GPU, los archivos `_v0200` imprimen texto corrupto sin error; en 0.19.0-0.19.2 debe usarse `LFM2-2.6B_int4_gpu_composite_v0190.litertlm` en GPU; en 0.17.1 el int8 respondio de forma incorrecta a una pregunta sobre la capital de Francia.
- `LFM2-2.6B_int4_v0200.litertlm` no se ha probado en iOS ni en telefonos con LiteRT-LM 0.20.0; en Galaxy S26 GPU respondio 7 de 8 preguntas de control con un build main que incluye LiteRT #11565.
- El archivo int8 de 2026-12-13 no se ha probado en GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2-2.6B
- Modelo base: https://huggingface.co/LiquidAI/LFM2-2.6B
- Licencia: https://huggingface.co/LiquidAI/LFM2-2.6B/blob/main/LICENSE
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- PR LiteRT #11565: https://github.com/google-ai-edge/LiteRT/pull/11565
