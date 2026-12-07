# ciselor59/Ciselor-Adapter-for-LM-Studio-Ollama

## Resumen

Ciselor Adapter for LM Studio es una herramienta de integración, no un modelo de lenguaje en sí. Desarrollada por el usuario independiente ciselor59, su función es permitir que LM Studio y Ollama puedan ejecutar los modelos Olala de OVHcloud, que de forma nativa no son compatibles con estas aplicaciones (a fecha de diciembre de 2026). El adaptador actúa como intermediario: LM Studio u Ollama sirven como interfaz, mientras que Ciselor realiza el cómputo en el PC del usuario.

El repositorio de Hugging Face tiene un tamaño de 0.0 GB, lo que confirma que no contiene pesos de modelo, sino el paquete de software del adaptador (`Ciselor_Adapter.zip`) y su documentación. Los modelos Olala que soporta son de tipo MoE (mezcla de expertos) con nomenclatura 7A1B, es decir, aproximadamente 7 mil millones de parámetros totales con 1 mil millones activos por token, y se distribuyen en formato GGUF en varias cuantizaciones.

La relevancia de esta ficha es limitada en términos de evaluación de un modelo de IA open source: se trata de software propietario bajo la Ciselor Commercial Licence v1.1, con soporte únicamente para Windows y Linux, y con capacidades restringidas a texto. No se dispone de información sobre arquitectura interna, datos de entrenamiento ni benchmarks del modelo Olala subyacente en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el adaptador es un wrapper de software; el modelo subyacente Olala es MoE según nomenclatura 7A1B) |
| Parámetros totales | No disponible para el adaptador; Olala v1.0 mini 7A1B: aproximadamente 7B totales (inferido de la nomenclatura) |
| Parámetros activos | Aproximadamente 1B (inferido de la nomenclatura 7A1B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 3.7G, Q5_K_M, q5_k_m, q6_k, q8_0, bf16 |
| Idiomas soportados | No disponibles |
| Licencia | Ciselor Commercial Licence v1.1 (propietaria); modelos Olala bajo licencia de OVHcloud no especificada |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura del adaptador más allá de su función como puente entre LM Studio/Ollama y los archivos GGUF de Olala. El adaptador incluye un motor propio que puede usar la GPU mediante Vulkan o la CPU, y gestiona la descarga y verificación de los modelos. No se proporciona información sobre la arquitectura interna del modelo Olala v1.0 mini 7A1B (transformer, MoE, atención, etc.), ni sobre el número de tokens de entrenamiento, composición del dataset o técnicas de alineación como RLHF o DPO.

La única innovación técnica documentada es la capacidad del adaptador de separar el "thinking" del modelo de la respuesta final en la interfaz de LM Studio y Ollama. No se detalla el mecanismo.

## Capacidades

- Generación de texto conversacional en LM Studio y Ollama mediante el adaptador.
- Modo de razonamiento ("thinking") con separación visual del bloque de pensamiento respecto a la respuesta final.
- Conversaciones multi-turno y regeneración de respuestas.
- Cómputo en GPU mediante Vulkan o en CPU (el archivo bf16 se ejecutó en procesador según la model card).
- No soporta tool calling ni function calling (texto únicamente).
- No soporta archivos adjuntos.
- No dispone de capacidades de visión, audio ni multimodalidad.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Ejecución local de modelos Olala en LM Studio: el adaptador permite cargar los GGUF de Olala en LM Studio, algo que la aplicación no puede hacer por sí sola, para chatear en local sin enviar datos a la nube.
- Ejecución local de Olala en Ollama: tras ejecutar `CONNECT_OLLAMA.bat`, el modelo aparece como `ciselor/olala` y puede usarse con `ollama run ciselor/olala` o desde aplicaciones que consuman la API de Ollama.
- Pruebas de modelos MoE pequeños en hardware de consumo: las cuantizaciones de 3.7 GB a 6.9 GB permiten evaluar Olala 7A1B en equipos con GPU de gama media o incluso en CPU (bf16).
- Desarrollo y depuración de integraciones: útil para desarrolladores que quieran probar la compatibilidad de Olala con el ecosistema LM Studio/Ollama antes de comprometerse con un despliegue.
- Entornos con requisitos de privacidad: los chats no salen del ordenador; solo se usa internet para descargar el modelo una vez, comprobar actualizaciones y un contador de uso anónimo (desactivable con `OFFLINE.txt`).
- Evaluación comparativa de cuantizaciones: permite probar las variantes 3.7G, Q5_K_M, q6_k, q8_0 y bf16 del mismo modelo para medir calidad frente a tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la velocidad en LM Studio y Ollama no se ha medido todavía.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por tamaño de archivo, la cuantización 3.7G requiere aproximadamente 4 GB, Q5_K_M unos 6 GB, q6_k unos 6.5 GB, q8_0 unos 7 GB y bf16 unos 14 GB (estimaciones por tamaño de fichero, no confirmadas).
- GPU recomendadas: no especificadas; el adaptador usa Vulkan para cómputo en GPU, por lo que es compatible con GPUs que soporten Vulkan (Intel, AMD, NVIDIA) sin lista oficial.
- Cabe en GPU de consumo: probablemente sí para las cuantizaciones de 3.7G a q8_0 en GPUs con 8 GB o más; bf16 requiere alrededor de 16 GB.
- Opciones de despliegue: LM Studio (versión estándar, no Bionic) y Ollama, siempre a través del adaptador Ciselor. No se mencionan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: no medidos según la model card.
- Sistema operativo: Windows 10/11 de 64 bits o Linux de 64 bits reciente (Intel o AMD). Sin versión para Mac.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento del modelo Olala subyacente ni de alternativas comparables, y el adaptador en sí no es comparable con modelos de lenguaje.

## Limitaciones y advertencias

- El adaptador es software propietario bajo Ciselor Commercial Licence v1.1; es necesario revisar los términos para uso comercial.
- Solo Windows y Linux; no hay versión para Mac.
- Solo texto: sin herramientas, sin archivos adjuntos, sin multimodalidad.
- Requiere tener LM Studio instalado incluso para usar Ollama.
- Las extensiones de LM Studio son una función beta, lo que puede implicar inestabilidad.
- El modelo Olala puede afirmar hechos incorrectos; la propia model card recomienda verificar las respuestas.
- El "thinking" consume parte de la longitud máxima de respuesta (3000 por defecto), lo que puede truncar respuestas si no se ajusta.
- La integración con LM Studio y Ollama en Linux no se ha probado conjuntamente con un modelo real según la model card.
- No se dispone de información sobre sesgos, idiomas soportados ni contexto máximo del modelo Olala.
- El contador de uso lee `config.json` una vez por equipo; puede desactivarse con un archivo `OFFLINE.txt`.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio-Ollama
- Repositorio del adaptador (referenciado en la licencia): https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio
- Licencia: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio/blob/main/LICENCE.txt
- Olala 3.7G v4: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-3.7GB-LM-Studio-Ollama.GGUF
- Olala Q5_K_M v4: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-LM-Studio-Ollama.GGUF
- Olala GGUF oficial (OVHcloud): https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B-GGUF
