# F3edo/qwen4-35b-a3b-polish-merged

## Resumen

Qwen4-35B-A3B Polish merged GGUF es una variante refinada para polaco del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario F3edo. Consiste en el tronco original de Qwen combinado con un adaptador LoRA especializado en polaco (KamoDrzewiecki/Qwen4-35B-A3B-Polish-LoRA) mediante un script de fusión offline, y posteriormente cuantizado al formato UD-IQ3_XXS para su uso en llama.cpp y otros runtimes compatibles con GGUF.

El modelo resuelve un problema concreto: disponer de un checkpoint ligero (16,7 GB en el repositorio) que mantenga buena calidad en polaco sin necesidad de cargar el adaptador LoRA por separado en tiempo de ejecución. La nomenclatura "35B-A3B" del modelo base sugiere una arquitectura MoE con aproximadamente 35 000 millones de parámetros totales y unos 3000 millones activos, aunque estos datos no están verificados en la información proporcionada. La licencia Apache 2.0 del tronco facilita su uso comercial, con la salvedad de la atribución requerida por el adaptador LoRA (CC-BY-4.0).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura del modelo base; no verificado) |
| Parámetros totales | ~35B (según nomenclatura del ID; no verificado) |
| Parámetros activos | ~3B (según nomenclatura del ID; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | UD-IQ3_XXS (formato GGUF) |
| Idiomas soportados | Polaco (principal) y otros idiomas (no especificados) |
| Licencia | Apache 2.0 (tronco); adaptador LoRA CC-BY-4.0 con atribución |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del tronco Qwen/Qwen4-35B-A3B, que por su nomenclatura corresponde a un transformer con mezcla de expertos (MoE) de aproximadamente 35 000 millones de parámetros totales y unos 3000 millones activos por token. Sobre ese tronco se aplicó un adaptador LoRA entrenado específicamente para polaco, desarrollado por KamoDrzewiecki. La fusión se realizó offline mediante el script `merge_lora_into_gguf.py` del repositorio drzewkoKamil/qwen4-35b-polish-lora, con un factor de escala de 0,65.

Tras la fusión, el checkpoint resultante se cuantizó a UD-IQ3_XXS, una cuantización de tipo "imatrix" (importancia matricial) orientada a preservar calidad en polaco con un tamaño reducido. La model card menciona que el tronco soporta MTP (multi-token prediction), una técnica de decodificación especulativa que acelera la generación; si el runtime no la soporta, debe desactivarse en la configuración. No se dispone de datos sobre el número de tokens de entrenamiento del tronco ni del adaptador, ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto en polaco como idioma principal, con soporte adicional para otros idiomas no especificados.
- Conversación multi-turno (etiqueta `conversational` en los metadatos).
- Compatibilidad con llama.cpp, Strata y otros runtimes que acepten GGUF.
- Decodificación especulativa mediante MTP si el runtime lo soporta.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni razonamiento agéntico en la información disponible.

## Casos de uso

- Generación de contenido editorial en polaco: el modelo puede redactar artículos, descripciones de producto o resúmenes en polaco con calidad mejorada respecto al tronco base, gracias al adaptador LoRA fusionado.
- Chatbots de atención al cliente en polaco: la etiqueta `conversational` y la ventana de contexto del tronco (no especificada) permiten gestionar diálogos multi-turno con usuarios polacos.
- Traducción y localización: al combinar el tronco multilingüe con el adaptador polaco, resulta adecuado para traducir contenido hacia y desde el polaco en flujos de localización.
- Despliegue en hardware modesto: la cuantización UD-IQ3_XXS reduce el peso a un tamaño manejable (repositorio de 16,7 GB) para ejecución local con llama.cpp en equipos con VRAM limitada.
- Prototipado de asistentes conversacionales en entornos de investigación: la licencia Apache 2.0 del tronco y el bajo coste de despliegue facilitan experimentación académica con modelos MoE en polaco.
- Integración en pipelines de generación de texto en producción: la compatibilidad con endpoints y runtimes GGUF permite servirlo mediante infraestructura estándar de inferencia sin cargar adaptadores adicionales.
- Evaluación comparativa de cuantizaciones: el modelo sirve como referencia para medir la pérdida de calidad de UD-IQ3_XXS frente al tronco en tareas en polaco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El tamaño del repositorio es de 16,7 GB, lo que da una cota superior aproximada del peso en disco del GGUF cuantizado; la VRAM necesaria para inferencia depende del runtime y del contexto, y no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del archivo (16,7 GB) sugiere que podría requerir GPUs con más de 16 GB de VRAM o el uso de offloading a CPU/RAM.
- Opciones de despliegue: llama.cpp, Strata y otros runtimes compatibles con GGUF; también se indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles. La model card menciona que MTP (multi-token prediction) puede acelerar la generación si el runtime lo soporta.
- Parámetros de muestreo recomendados: `temperature`: 0.7, `min_p`: 0.05.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones verificadas de modelos comparables de la misma categoría (MoE de ~35B con especialización en polaco).

## Limitaciones y advertencias

- Los parámetros totales y activos (35B/A3B) provienen únicamente de la nomenclatura del ID y no están verificados; el recuento de parámetros del repositorio está marcado como no verificado.
- La cuantización UD-IQ3_XXS es agresiva (3 bits), por lo que puede introducir degradación de calidad frente al tronco en tareas complejas, aunque esté optimizada para polaco.
- La licencia del adaptador LoRA es CC-BY-4.0: es obligatorio mantener la atribución a KamoDrzewiecki al redistribuir el modelo, aunque el tronco sea Apache 2.0.
- El modelo está especializado en polaco; su rendimiento en otros idiomas puede degradarse respecto al tronco original.
- Si el runtime no soporta MTP, debe desactivarse en la configuración para evitar errores.
- No se documentan capacidades de tool calling, visión ni agentes; no deben asumirse en producción.
- No hay datos publicados de benchmarks, sesgos ni evaluación de alucinación.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/F3edo/qwen4-35b-a3b-polish-merged
- Modelo base (tronco): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador LoRA: https://huggingface.co/KamoDrzewiecki/Qwen4-35B-A3B-Polish-LoRA
- Repositorio de fusión: https://github.com/drzewkoKamil/qwen4-35b-polish-lora
