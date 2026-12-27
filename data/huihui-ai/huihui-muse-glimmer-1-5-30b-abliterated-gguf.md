# huihui-ai/Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF

## Resumen
Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF es una version "abliterated" (sin censura) del modelo multimodal Muse-Glimmer-1.5-30B, mantenida por huihui-ai. El modelo base procede de unsloth/Muse-Glimmer-1.5-30B-GGUF y tiene 27.854.794.240 parametros de pesos completos segun los metadatos del Hub. La abliteracion se ha realizado directamente sobre el GGUF de llama.cpp, sin usar Transformers, aplicando el metodo cvector-generator de llama.cpp.

Este modelo trabaja con la tarea de image-text-to-text, por lo que es capaz de recibir imagenes y texto y generar texto. La ficha del Hub indica que soporta contexto de hasta 262.144 tokens (segun el ejemplo de uso con llama-cli con -c 262144). La publicacion se realizo el 24 de diciembre de 2026 y en un dia acumulaba 46.182 descargas y 26 likes, lo que indica una adopcion rapida en la comunidad.

Su relevancia ahora radica en ofrecer una variante de Muse-Glimmer-1.5-30B sin los filtros de seguridad tipicos del modelo base, en formato GGUF cuantizado, compatible con llama.cpp y con licencia Apache 2.0. Es una opcion pensada para investigacion, pruebas controladas y casos donde el modelo original rechaza solicitudes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text (detalle exacto no disponible) |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 262.144 tokens (segun el ejemplo de llama.cpp) |
| Tipos de cuantizacion | GGUF: UD-IQ2_M a BF16 (segun model card), incluye UD-Q4_K_XL |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
No se ha publicado en la informacion disponible la arquitectura detallada del modelo base Muse-Glimmer-1.5-30B (no se especifica si es transformer denso, MoE o hibrido), ni datos de entrenamiento, numero de tokens o procesos de RLHF/DPO. Lo que si se conoce es que el modelo es multimodal (pipeline image-text-to-text) y que los pesos completos ascienden a unos 27,85 miles de millones de parametros.

La innovacion tecnica concreta de esta variante es el proceso de abliteracion. Se ha aplicado el metodo cvector-generator de llama.cpp sobre el GGUF, sin pasar por Transformers. La model card indica que la abliteracion se realizo "entirely using llama.cpp's GGUF model". Ademas, se incluye un parche llamado patch-unsloth para aplicar en variantes cuantizadas de unsloth/Muse-Glimmer-1.5-30B-GGUF desde UD-IQ2_M hasta BF16, ademas de las variantes de ISTA-DASLab y ggml-org.

## Capacidades
- Generacion de texto multiturno y conversacional.
- Recepcion de imagenes (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y tareas relacionadas.
- Conversacional, segun el tag "conversational" del Hub.
- Contexto largo: hasta 262.144 tokens segun el ejemplo de llama.cpp.
- Ejecucion local en formatos GGUF cuantizados, desde baja precision (UD-IQ2_M) hasta BF16.
- Modo sin censura (abliterated/uncensored): rechaza menos solicitudes que el modelo base.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion.
- Multilingue: no disponible en la informacion.

## Casos de uso
- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo multimodal 30B antes y despues de la abliteracion, comparando respuestas del modelo base y de la variante sin censura. Es adecuado porque la abliteracion se aplico sobre el GGUF, y existen cuantizaciones y un parche para aplicar sobre otras variantes del base.
- Pruebas de jails y evaluacion de filtros: como el modelo tiene los filtros reducidos, sirve para probar hasta donde llegan los mecanismos de seguridad de aplicaciones intermedias (guardrails externos, moderadores). El contexto de 262.144 tokens permite pruebas de inyeccion largas.
- Descripcion y analisis de imagenes en entornos controlados: por su pipeline image-text-to-text, puede usarse para anotar datasets de imagenes o generar alt text en pipelines internos. Es adecuado el formato GGUF porque permite ejecucion local sin depender de API.
- Despliegue local en estaciones de trabajo: con cuantizaciones como UD-Q4_K_XL, el modelo puede ejecutarse con llama.cpp en equipos con GPU de consumo de gama alta (ver requisitos). Util para prototipos offline con datos sensibles que no deben salir de la organizacion.
- Generacion creativa sin restricciones excesivas: en proyectos creativos de ficcion, guiones o narrativa donde el base rechaza contenido sensible. La variante abliterated permite explorar ese contenido, con revision humana obligatoria.
- Evaluacion comparativa de cuantizaciones: el repo ofrece GGUF desde UD-IQ2_M hasta BF16 y el parche patch-unsloth; sirve para medir el impacto en calidad de cada cuantizacion sobre una tarea multimodal fija.
- Entornos de test de guardrails multimodales: combinar entradas de imagen y texto en un contexto de 262.144 tokens permite hacer pruebas de ataques de prompt injection mediante imagenes, validando defensas en ordenadores de la misma empresa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Como referencia por tamano, un modelo de 27,85 mil millones de parametros ocupa aproximadamente 55,7 GB en BF16; en cuantizaciones GGUF de 4 bits ronda los 16-18 GB; en UD-IQ2_M puede bajar a unos 10-12 GB. Son estimaciones basadas en el numero de parametros, no datos publicados.
- GPU recomendadas: no disponible. Por tamano, corresponde a GPUs de gama alta tipo A100 80GB, H100, L40S o configuraciones multi-GPU; el repo tambien ofrece cuantizaciones bajas para reducir requisitos.
- GPU de consumo: no disponible en la model card. Con cuantizaciones de 4 bits podria caber en RTX 4090 (24 GB) de forma justa; en cuantizaciones UD-IQ2_M podria entrar en GPUs de 12-16 GB. No hay datos de VRAM verificados.
- Opciones de despliegue: llama.cpp (el propio autor lo usa: llama-cli -m ... -c 262144). Transformers esta en los tags, pero la abliteracion se hizo con llama.cpp. vLLM, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.
- Tamano del repositorio: 348,3 GB, lo que indica que contiene varias cuantizaciones y ficheros del parche.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF | 27.854.794.240 | Hasta 262.144 tokens | Image-text-to-text | Apache 2.0 | GGUF en Hugging Face |
| unsloth/Muse-Glimmer-1.5-30B-GGUF (base) | no disponible | no disponible | Image-text-to-text | no disponible | GGUF en Hugging Face |
| ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF | no disponible | no disponible | Image-text-to-text | no disponible | GGUF en Hugging Face |
| ggml-org/Muse-Glimmer-1.5-30B-GGUF | no disponible | no disponible | Image-text-to-text | no disponible | GGUF en Hugging Face |

Todos los modelos comparables pertenecen a la misma familia Muse-Glimmer-1.5-30B; no se dispone de datos de benchmarks ni de contexto de cada uno salvo los citados en la model card.

## Limitaciones y advertencias
- Filtros de seguridad reducidos: la model card advierte de riesgo de salidas sensibles, controvertidas o inapropiadas. No es apto para todos los publicos ni para entornos publicos.
- No hay garantias de seguridad por defecto: el autor indica que el modelo no ha recibido optimizacion de seguridad rigurosa.
- Uso recomendado solo en investigacion, pruebas o entornos controlados; se desaconseja el uso directo en produccion o aplicaciones comerciales de cara al publico.
- Se aconseja monitorizar las salidas en tiempo real y revision manual cuando sea necesario.
- Responsabilidad legal y etica: el usuario debe cumplir las leyes locales y asumir los consecuencias; huihui.ai no se responsabiliza.
- Riesgo de alucinacion: no disponible en la informacion, pero es esperable en modelos generativos de este tamano.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; la calidad en castellano no esta verificada.
- La licencia Apache 2.0 permite uso comercial, pero la model card recomienda no usar la variante en produccion por la falta de filtros.
- El repositorio pesa 348,3 GB; conviene descargar solo la cuantizacion necesaria.
- El parche patch-unsloth debe ejecutarse manualmente; no se aplica de forma automatica.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/huihui-ai/Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF
- Modelo base unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Documentacion de unsloth sobre Muse-Glimmer: https://unsloth.ai/docs/models/muse-glimmer
- Directorio patch-unsloth: https://huggingface.co/huihui-ai/Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF/tree/main/patch-unsloth
- README-patch-unsloth.md: https://huggingface.co/huihui-ai/Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF/tree/main/patch-unsloth/README-patch-unsloth.md
- Variante ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Variante ggml-org: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- cvector-generator de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/tools/cvector-generator/README.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil huihui-ai en Hugging Face: https://huggingface.co/huihui-ai
- huihui_ai en Ollama: https://ollama.com/huihui_ai
- Ko-fi del autor: https://ko-fi.com/huihuiai
