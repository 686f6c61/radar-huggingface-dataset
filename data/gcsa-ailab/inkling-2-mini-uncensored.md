# GCSA-AiLab/Inkling-2-Mini-Uncensored

## Resumen

Inkling-2-Mini-Uncensored es una variante comunitaria del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines. Se trata de un modelo de vision-lenguaje de proposito general orientado a conversacion multilingue, asistencia en programacion, respuestas basadas en recuperacion y uso de herramientas. Procesa imagenes y texto de forma conjunta mediante una combinacion de atencion local y global.

La arquitectura es un MoE disperso de 26,4B parametros totales que enruta cada token a 8 de 128 expertos por capa, activando 3,4B parametros por token (5,4B equivalentes al contar las pasadas repetidas). El bloque central de 12 capas de un total de 24 se ejecuta tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa. La ventana de contexto anunciada alcanza hasta 1.048.576 tokens.

La relevancia de esta variante radica en que es un derivado comunitario publicado por GCSA-AiLab que elimina o reduce significativamente el filtrado de seguridad (tecnica de abliteration mediante abliterix), ofreciendo un checkpoint en safetensors fusionado y compatible con compilaciones de vLLM que soporten la arquitectura Inkling. Incluye pesos en 8 bits con modelopt. Su uso esta pensado para investigacion y entornos controlados, no para produccion sin salvaguardas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE con capas recurrentes compartidas (inkling2_loop); atencion local y global; multimodal imagen-texto |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token (5,4B equivalentes contando las pasadas repetidas) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M), segun especificacion del modelo original |
| Tipos de cuantizacion | Pesos en 8 bits (modelopt); el checkpoint se distribuye como safetensors fusionado |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (checkpoint fusionado) |
| Repo | GCSA-AiLab/Inkling-2-Mini-Uncensored |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Tamano del repositorio | 20,2 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Inkling-2-Mini de Thinking Machines: un Mixture-of-Experts disperso con 24 capas de decodificador, de las cuales las 12 centrales comparten pesos y se ejecutan tres veces, resultando en 48 aplicaciones de capa por token. Cada capa enruta a 8 de 128 expertos, con 3,4B parametros activos por token. El modelo procesa tanto imagenes como texto, integrando atencion local y global para manejar entradas visuales junto con texto.

Esta variante concreta es un derivado de la comunidad elaborado por GCSA-AiLab mediante tecnicas de abliteration (tag "abliterix"), que reduce el filtrado de seguridad del modelo original. El checkpoint se entrega como safetensors fusionado compatible con vLLM, con pesos en 8 bits generados con modelopt. No se dispone de informacion detallada sobre la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron fases de RLHF o DPO en el modelo original o en este derivado.

## Capacidades

- Generacion de texto y razonamiento multimodal (imagen + texto como entrada, texto como salida).
- Asistencia en programacion: generacion de codigo y soporte de llamadas a herramientas (tool/function calling).
- Conversacion multilingue: modelo originalmente orientado a chat multilingue.
- Respuestas basadas en recuperacion (retrieval-based answers).
- Soporte para agentes y razonamiento de multiples pasos mediante tool use.
- Procesamiento conjunto de imagenes y texto mediante atencion local y global.
- Capacidad de contexto extenso (hasta 1M tokens segun especificaciones del modelo original).
- Filtrado de seguridad reducido (abiliberation) que amplia el rango de respuestas en temas sensibles, a cambio de mayores riesgos.

## Casos de uso

- Atencion al cliente automatizada: gestion de conversaciones multi-turno con contexto largo gracias a la ventana de hasta 1M tokens, adecuada para historiales extensos de clientes y consultas en multiples idiomas.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD mediante tool calling para tareas de autocompletado, revision y generacion de tests asistida.
- Analisis de documentos con imagenes: extraccion y razonamiento sobre capturas, diagramas y documentos escaneados gracias a la entrada imagen-texto.
- Agentes autonomos con uso de herramientas: soporte de function calling y razonamiento multi-paso para automatizacion de tareas encadenadas.
- Asistencia en investigacion sin filtros de contenido: analisis de textos y temas sensibles en entornos academicos controlados donde el modelo base aplicaria restricciones.
- Sistemas de preguntas y respuestas sobre grandes corpus: uso de retrieval y contexto de 1M tokens para consultar bases documentales extensas.
- Evaluacion de seguridad y red teaming: modelo util para investigar el comportamiento de modelos sin censura y calibrar salvaguardas en entornos de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,2 GB en safetensors con pesos en 8 bits; el modelo completo en precision superior requiere aproximadamente 53 GB, aunque la cuantizacion en 8 bits reduce los requisitos de memoria. Conviene verificar la seleccion de ficheros y el runtime antes de planificar despliegues.
- GPU recomendadas: para el checkpoint en 8 bits, GPU con al menos 24-32 GB de VRAM (A100 40GB, H100 80GB, L40S 48GB) para operar con margen; en configuraciones cuantizadas adicionales puede caber en RTX 4090 (24 GB) segun runtime y longitud de contexto.
- Consumer GPUs: posible en RTX 4090 (24 GB) con cuantizacion adicional y contextos moderados; las GPU de 16 GB no son adecuadas para el conjunto completo.
- Opciones de despliegue: checkpoint compatible con vLLM (segun indicaciones del autor); transformers; cuantizaciones GGUF/llama.cpp no disponibles en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GCSA-AiLab/Inkling-2-Mini-Uncensored | 26,4B totales / 3,4B activos | 1M | Apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / 3,4B activos | 1M | Apache-2.0 (segun modelo base) | Hugging Face |
| Otras alternativas MoE multilingues (p. ej. Mistral Small, Qwen MoE) | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Seguridad reducida: el filtrado de contenido se ha disminuido significativamente (abliteration), lo que aumenta el riesgo de generar contenido sensible, controvertido o inapropiado.
- Alucinaciones: al igual que otros modelos de lenguaje, puede inventar informacion; se recomienda validacion humana en usos criticos.
- No apto para todos los publicos: los outputs pueden ser inapropiados en entornos publicos, para menores o en aplicaciones de alta seguridad.
- Recomendado para investigacion: el autor aconseja uso experimental y en entornos controlados, evitando produccion directa o aplicaciones comerciales orientadas al publico.
- Sin garantias de seguridad: el modelo no ha recibido optimizacion de seguridad rigorosa; GCSA-AiLab declina responsabilidad sobre consecuencias de uso.
- Vigilancia en tiempo real: se recomienda monitorizacion y revision manual de los outputs.
- Contexto e idiomas: aunque se anuncia hasta 1M tokens, el contexto util efectivo depende de los ficheros, el runtime y la memoria; los idiomas soportados no estan documentados en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero el modelo original incluye una Acceptable Use Policy de Thinking Machines que conviene revisar.
- Repositorio joven: 81 descargas y 0 likes; escasa validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuracion oficial del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/config.json
- Ficheros del repositorio: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/tree/main
- README en ingles: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/README.en.md
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/README.zh-CN.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/README.zh-Hant.md
- Guias por idioma: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/ja.md, /ko.md, /fr.md, /pt.md
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Acceptable Use Policy de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
