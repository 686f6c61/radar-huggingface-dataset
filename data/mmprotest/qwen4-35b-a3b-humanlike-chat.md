# mmprotest/Qwen4-35B-A3B-Humanlike-Chat

## Resumen

Qwen4-35B-A3B-Humanlike-Chat es un ajuste fino (finetune) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de la arquitectura Qwen4-35B-A3B de Qwen. Lo publica el usuario mmprotest y esta orientado a conversacion cotidiana: segun la model card, tiende a dar respuestas mas cortas e informales de forma nativa. El repositorio contiene los pesos completos en BF16 safetensors, distribuidos en 33 shards que suman 105,8 GiB en disco.

El modelo emplea una arquitectura MoE (mezcla de expertos) con 56.823.261.843 parametros totales segun los safetensors, aunque la nomenclatura "35B-A3B" del nombre sugiere 35B de parametros con unos 3B activos por token; la discrepancia entre ambas cifras no se aclara en la informacion disponible. Esta pensado para despliegue en vLLM y SGLang, con soporte de plantilla de chat y un parametro reasoning_effort para desactivar el razonamiento en conversacion casual.

Su relevancia es acotada: se trata de un modelo derivado de una cadena de finetunes "uncensored" y "humanlike", con licencia no comercial y sin descargas ni likes en el momento de la consulta. Resulta interesante para experimentacion en roleplay y personajes, pero no como modelo de proposito general en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (familia Qwen4, tag qwen4_moe) |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre indica 35B |
| Parametros activos | aproximadamente 3B (deducido del sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible de forma oficial; el ejemplo de vLLM usa --max-model-len 4096 |
| Tipos de cuantizacion | BF16 en este repo; existen GGUFs en el repo hermano -GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | other (see-license-and-notice); uso no comercial segun la model card |
| Formato de pesos | safetensors (BF16, 33 shards, 105,8 GiB) |

## Arquitectura y entrenamiento

La arquitectura procede de Qwen4-35B-A3B, un transformer con mezcla de expertos. El modelo parte de OpenUncensored/Qwen4-35B-A3B-Uncensored, un finetune sin censura, y se ha destilado a partir de LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0 para transferir el estilo conversacional humano. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; solo indica que es una destilacion.

Como innovaciones practicas, la model card documenta el soporte de un parser de razonamiento (--reasoning-parser qwen4) y un parametro chat_template_kwargs con reasoning_effort que permite desactivar el modo de razonamiento ("off") para chat casual. Tambien se menciona compatibilidad con vLLM y SGLang, y se recomiendan temperature 1.0, top-p 0.95 y top-k 20 como punto de partida.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas cortas e informales por defecto.
- Roleplay y encarnacion de personajes (tags roleplay, character, humanlike).
- Modo de razonamiento configurable mediante reasoning_effort, incluido el apagado para chat.
- Destilacion de estilo: imita el registro de Humanlike Chat 2.0.
- Comportamiento "uncensored" heredado del modelo base, con menor rechazo a peticiones.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (image-text-to-text): el tag aparece en Hugging Face, pero la model card no documenta el uso de vision.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingue: limitado a ingles segun el campo language.

## Casos de uso

- Prototipado de chatbots de compania conversacional: el modelo responde de forma breve e informal, adecuado para asistentes de chat casual donde no se requiere precision factual alta.
- Roleplay y personajes en aplicaciones de entretenimiento: los tags character y roleplay y el estilo destilado lo orientan a mantener personalidad y registro en conversaciones multi-turno.
- Experimentacion con destilacion de estilo: util como caso de estudio de como transferir un registro conversacional de un modelo a otro mediante destilacion.
- Investigacion sobre modelos "uncensored": sirve para estudiar el comportamiento de modelos con filtros relajados y sus riesgos asociados en entornos controlados.
- Evaluacion de infraestructura MoE: con 56,8B parametros y unos 3B activos, es un banco de pruebas para medir throughput y latencia en vLLM o SGLang frente a modelos densos del mismo tamano.
- Generacion de dialogos sinteticos para datasets: puede producir conversaciones informales en ingles para aumentar corpus de entrenamiento, con revision humana posterior.
- Despliegue local de chat: la existencia de GGUFs en el repo hermano permite probarlo en estaciones de trabajo, aunque el BF16 completo exige hardware de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para BF16: los pesos ocupan 105,8 GiB, por lo que la inferencia completa requiere al menos 2 GPUs de 80 GB (A100/H100) o una configuracion equivalente con paralelismo tensorial.
- Cuantizaciones: los GGUFs del repo hermano permiten bajar el requisito; no se detallan los niveles disponibles en la informacion proporcionada.
- GPU recomendadas: A100 80 GB, H100 80 GB, o multiples RTX 4090 de 24 GB con tensor parallelism para BF16.
- Consumer GPU: el BF16 no cabe en una sola GPU de consumo; las versiones GGUF cuantizadas podrian caber en RTX 4090 o inferiores, sin datos confirmados.
- Despliegue: vLLM (con soporte Qwen4 y --reasoning-parser qwen4) y SGLang; llama.cpp u Ollama solo a traves de los GGUFs del repo hermano.
- Latencia y throughput: no disponibles. El ejemplo de la model card limita el contexto a 4096 tokens, lo que sugiere que la ventana efectiva recomendada es reducida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Humanlike-Chat | 56,8B totales, ~3B activos | no disponible (ejemplo a 4096) | no comercial | Finetune de chat/roleplay, solo ingles |
| Qwen4-35B-A3B (base) | 35B segun nombre | no disponible | Apache 2.0 (upstream) | Modelo original de Qwen, proposito general |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B segun nombre | no disponible | no disponible | Base directa del finetune, sin censura |
| LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0 | 27B | no disponible | no disponible | Fuente de la destilacion de estilo |

## Limitaciones y advertencias

- Licencia no comercial: la model card indica explicitamente que esta release es para investigacion no comercial, aunque los componentes upstream sean Apache 2.0.
- Solo ingles: el campo language se limita a en; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion elevado para tareas factuales: es un modelo de chat y roleplay, no un modelo orientado a precision.
- Comportamiento "uncensored": puede generar contenido que otros modelos rechazan; requiere moderacion en cualquier despliegue con usuarios.
- Contexto limitado en la practica: el ejemplo oficial usa 4096 tokens, muy por debajo de ventanas de modelos actuales.
- Sin benchmarks publicados ni adopcion (0 descargas, 0 likes en la consulta), lo que impide validar su calidad de forma objetiva.
- Discrepancia de parametros: 56,8B reales frente a 35B del nombre, sin aclaracion en la model card.
- Capacidad multimodal dudosa: el tag image-text-to-text no se documenta en la model card.
- El repo pesa 113,7 GB y requiere descargar 33 shards junto con el indice y el tokenizer; conviene verificar SHA-256 y el manifiesto antes de usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmprotest/Qwen4-35B-A3B-Humanlike-Chat
- Repo GGUF y ejemplos de chat: https://huggingface.co/mmprotest/Qwen4-35B-A3B-Humanlike-Chat-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Fuente de la destilacion: https://huggingface.co/LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-2.0
- Arquitectura original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/mmprotest/Qwen4-35B-A3B-Humanlike-Chat/blob/main/LICENSE
- Aviso legal: https://huggingface.co/mmprotest/Qwen4-35B-A3B-Humanlike-Chat/blob/main/NOTICE
- Manifiesto de ficheros: https://huggingface.co/mmprotest/Qwen4-35B-A3B-Humanlike-Chat/blob/main/artifact-manifest.json
- Checksums: https://huggingface.co/mmprotest/Qwen4-35B-A3B-Humanlike-Chat/blob/main/SHA256SUMS
