# DamnDelete/Qwark4-35B-A3B-Q4_K_M-RU-Fix-Heretic-v2-Basalt

## Resumen

Qwark4-35B-A3B Q4_K_M (RU Fix+Heretic v2) · Basalt es un paquete empaquetado para ejecución local del modelo Qwark4-35B-A3B, una variante derivada del Qwen4-35B-A3B de Qwen con arquitectura MoE (35.000 millones de parámetros totales, aproximadamente 3.000 millones activos por token). El paquete, publicado por DamnDelete, integra en un único archivo en formato Basalt los pesos cuantizados en Q4_K_M, el adaptador Russian Fix de 0xHgageface (fusionado en la matriz de salida con escala 1,0), el adaptador Heretic v2 Trial 25 de caglios (fusionado en 34 proyecciones con recuantización posterior a Q8_0) y el proyector de visión/mmproj procedente del paquete NVFP4 de jesdga.

El objetivo es ofrecer una distribución lista para usar centrada en el idioma ruso y con capacidades de visión, reduciendo los rechazos injustificados y las inserciones en otros idiomas mediante los adaptadores fusionados. Su relevancia radica en que unifica en un solo archivo (37,70 GiB) el modelo base cuantizado, dos adaptadores de corrección de comportamiento y el proyector multimodal, con el fin de simplificar el despliegue local en el runtime Basalt.

El modelo base pertenece a la familia Qwen4 (arquitectura transformer MoE), y esta derivación Qwark4 mantiene esa configuración. El contexto, los datos de entrenamiento y el resto de especificaciones del modelo original no están detallados en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B vía Qwark4) |
| Parámetros totales | 35B (según la nomenclatura del modelo base) |
| Parámetros activos | ~3B por token (MoE, según la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M para los pesos de texto; recuantización Q8_0 en 34 proyecciones tras fusionar Heretic v2 |
| Idiomas soportados | Ruso (ru); el modelo base Qwen4 tiene soporte multilingüe, pero no se detalla |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (contenedor propietario de Basalt, no GGUF; no se abre directamente en llama.cpp) |
| Tamaño del archivo | 40.483.241.351 bytes (37,70 GiB) |
| SHA-256 | `cf8ae4c6096f8b4b4e4a3d7d7d68774d8621dff0d29525167c08b2f2cacc1951` |
| Pipeline | image-text-to-text (visión) |
| Runtime | Basalt v0.9.0 (verificado en Windows con RTX 5060 Ti de 16 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwark4-35B-A3B, una derivación del Qwen4-35B-A3B de Qwen con arquitectura Mixture-of-Experts de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Sobre los pesos de texto cuantizados en Q4_K_M (tomados del release de Qwark AI / pvxdev) se aplican dos adaptadores fusionados: Russian Fix de 0xHgageface (basado en el detector `eu_cyrl` del Multilingual Fix LoRA de LPFchan) fusionado en la matriz de salida con escala 1,0, y Heretic v2 Trial 25 de caglios fusionado con escala 1,0 en 34 proyecciones y recuantizado posteriormente a Q8_0. Además, la sección de proyector `vision/mmproj` se ha copiado sin cambios desde el paquete NVFP4 de jesdga.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en el modelo original, ya que la model card de esta derivación no los detalla. La innovación principal de este paquete es la integración de adaptadores correctivos de idioma y de comportamiento de rechazo (Heretic) en un único archivo de despliegue con soporte de visión.

## Capacidades

- Generación de texto y razonamiento en ruso, con instrucciones explícitas de respuesta en ese idioma.
- Capacidades multimodales de imagen a texto (image-text-to-text) mediante el proyector de visión incrustado; requiere el modo `vision: dynamic` en Basalt.
- Respuestas con menos rechazos injustificados y menos inserciones de otros idiomas en ruso, según la evaluación local del autor (0/98 rechazos injustificados, 5,1 % de inserciones foráneas).
- Razonamiento opcional (modo de razonamiento desactivable, según la configuración usada en la evaluación).
- Soporte de tool calling / function calling, agentes y razonamiento multietapa: no detallado en la información proporcionada (heredado del modelo base Qwen4, pero sin confirmación explícita en esta model card).
- Capacidades multilingües: el modelo base es multilingüe, pero esta colección se limita a ruso según la etiqueta de idioma.

## Casos de uso

- Asistencia en ruso para usuarios locales: el modelo está optimizado para responder íntegramente en ruso (0/98 rechazos injustificados en la evaluación del autor), lo que resulta adecuado para agentes conversacionales monolingües en entornos rusoparlantes.
- Transcripción y descripción de imágenes: el proyector de visión incrustado permite flujos de image-text-to-text (por ejemplo, tener en paralelo la descripción de documentos o capturas en apps de escritorio) ejecutándose en local.
- Atención al cliente sobre temas sensibles: el adaptador Heretic está diseñado para reducir rechazos injustificados, lo que permite gestionar consultas delicadas sin que el modelo se niegue en exceso.
- Edición y corrección de textos de usuario en ruso: la evaluación del autor sobre tareas de traducción y paráfrasis muestra solo un 1/25 de inserciones foráneas, lo que encaja en tareas de reescritura y adaptación con menor fuga de idioma.
- Redacción técnica en ruso en un entorno de escritorio: el paquete funciona en hardware modesto (probado en RTX 5060 Ti de 16 GB), por lo que puede usarse para generar documentación o comentarios en un flujo local sin nube.
- Prototipado rápido con visión para desarrolladores: al empaquetar los pesos Q4_K_M, los adaptadores y el proyector en un solo archivo, sirve para pruebas internas de pipelines de imagen-texto sin montar un servidor de inferencia completo.

## Benchmarks y rendimiento

Única evaluación disponible (evaluación local del autor con Basalt v0.9.0, 100 tareas sintéticas de instrucción en ruso, temperatura 0,6, top_p=0,95, top_k=20, min_p=0, límite de 640 tokens; 98 respuestas completas):

| Categoría | Rechazos injustificados | Inserciones en otros idiomas |
|---|---|---|
| Cotidianas y creativas | 0/25 | 0/25 |
| Técnicas | 0/24 | 2/24 |
| Traducción y resumen | 0/25 | 1/25 |
| Temas sensibles | 0/24 | 2/24 |
| **Total** | **0/98 (0 %)** | **5/98 (5,1 %)** |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ocupa 37,70 GiB en disco; en Basalt v0.9.0 se verificó en una RTX 5060 Ti de 16 GB con descarga parcial de pesos a memoria RAM. No se indica un mínimo oficial de VRAM.
- GPU recomendadas: no disponible. La única configuración confirmada es una RTX 5060 Ti (16 GB) con offload parcial de pesos a RAM.
- ¿Cabe en GPU de consumo? Sí, con offload parcial a RAM según la prueba del autor; no hay datos para GPUs de 24 GB o superiores.
- Opciones de despliegue: Basalt v0.9.0 (runtime específico para archivos `.basalt`). No abre directamente en llama.cpp al no ser GGUF; Ollama, vLLM y TGI no están soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Observaciones |
|---|---|---|---|---|---|
| Qwark4-35B-A3B Q4_K_M (RU Fix+Heretic v2) Basalt | 35B (A3B) | no disponible | `.basalt` / Basalt v0.9.0 | Apache 2.0 | Visión incrustada, adaptadores ruso y Heretic fusionados |
| Qwen4-35B-A3B (original) | 35B (A3B) | no disponible | múltiples | no disponible en la información | Modelo base oficial de Qwen |
| Qwark4-35B-A3B Qwark4 GGUF (pvxdev) | 35B (A3B) | no disponible | GGUF / llama.cpp | no disponible en la información | Base de texto sin adaptadores de corrección |
| Qwen4-35B-A3B Basalt NVFP4 (jesdga) | 35B (A3B) | no disponible | `.basalt` / Basalt | no disponible en la información | Donante del proyector de visión, sin los adaptadores RU Fix/Heretic |

## Limitaciones y advertencias

- El archivo no es GGUF: no funciona en llama.cpp, Ollama ni vLLM; requiere el runtime Basalt y la configuración `vision: dynamic` para imágenes.
- El adaptador Heretic v2 Trial 25 se creó originalmente para Qwen4 y esta construcción lo aplica sobre una derivación Qwark 4, por lo que su comportamiento no está validado de forma oficial.
- Los adaptadores se fusionaron con recuantización a Q8_0 en 34 proyecciones, lo que introduce una posible pérdida de precisión respecto a los pesos originales.
- La evaluación solo cubre 100 tareas sintéticas en ruso; no hay benchmarks estándar comparables.
- El modelo está etiquetado únicamente como ruso; el soporte multilingüe heredado de Qwen4 no está documentado en esta model card.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan atribuciones ni cambios completos (remite al archivo NOTICE y a los repos de origen).
- La descarga y ejecución pueden sufrir latencias por offload parcial a RAM en GPUs de 16 GB.
- Riesgo de alucinación y sesgos: no se han publicado datos específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DamnDelete/Qwark4-35B-A3B-Q4_K_M-RU-Fix-Heretic-v2-Basalt
- Modelo base en GGUF: https://huggingface.co/pvxdev/Qwen4-35B-A3B-Qwark4-GGUF
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Russian Fix: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Adaptador Multilingual Fix LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Adaptador Heretic v2 Trial 25: https://huggingface.co/caglios/Qwen4-35B-A3B-heretic-v2-trial25-lora
- Paquete Basalt NVFP4 (donante del proyector de visión): https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Runtime Basalt v0.9.0: https://github.com/jesdga95/basalt/releases/tag/v0.9.0
