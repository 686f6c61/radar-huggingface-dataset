# aerless-ai/SmolSwarm-9B-heretic-GGUF

## Resumen

SmolSwarm-9B-heretic-GGUF es la version cuantizada en formato GGUF del modelo aerless-ai/SmolSwarm-9B-heretic, un fine-tune de Qwen3.5-9B derivado de HuggingFaceSwarms/SmolSwarm-9B al que se le ha eliminado el comportamiento de rechazo (refusal) mediante la herramienta Heretic 2.1.0. El modelo base pertenece a la familia Qwen3.5 y se distribuye bajo licencia Apache-2.0, que se mantiene en estas cuantizaciones.

El repositorio proporciona dos ficheros GGUF: Q4_K_M (5,7 GB) y Q5_K_M (6,5 GB), generados con llama.cpp commit 80d05b1 a partir de los pesos BF16 y del config.json original. El objetivo declarado es ofrecer un modelo local sin censura para ficcion para adultos, investigacion en seguridad de modelos y uso privado en local, con una API compatible con OpenAI disponible en aerless.ai.

La relevancia actual radica en que combina un tamano de 9B parametros (8.953.803.264 pesos en el Hub) con cuantizacion de 4 y 5 bits, lo que permite ejecutarlo en GPU de 8 GB o Mac de 16 GB, aunque el autor indica que no ha probado esos entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, etiqueta `qwen3_5` en llama.cpp) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q5_K_M (GGUF) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertido desde BF16) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3.5-9B, una arquitectura transformer densa de aproximadamente 9.000 millones de parametros. Sobre el modelo base HuggingFaceSwarms/SmolSwarm-9B se aplico un proceso de abliteration con Heretic 2.1.0 (AGPL-3.0) para eliminar el comportamiento de rechazo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica principal es precisamente el proceso de abliteration, que modifica los pesos para suprimir las respuestas de negativa. El autor reporta que, sobre los pesos BF16, el modelo original rechazaba 19 de 25 prompts y la version heretic 0 de 25. Estas cifras no se han medido sobre las cuantizaciones GGUF publicadas. Los ficheros se generaron con llama.cpp commit 80d05b1 (rama main, 2026-12-20); versiones anteriores de llama.cpp pueden no reconocer la arquitectura `qwen3_5`.

## Capacidades

- Generacion de texto conversacional en ingles.
- Modo de razonamiento desactivable mediante `enable_thinking` (etiquetas think), segun el ejemplo de ejecucion con llama-cli.
- Comportamiento sin rechazo (uncensored/abliterated) en prompts que el modelo original rechazaria.
- Soporte de conversacion multi-turno mediante `-cnv` en llama-cli.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Ficcion para adultos en local: el modelo responde sin rechazo a prompts de romance adulto, como valido el autor en su unica prueba con Q4_K_M y thinking desactivado.
- Investigacion en seguridad de modelos: permite comparar el comportamiento del modelo original frente a la version abliterated (19/25 rechazos frente a 0/25 en BF16) para estudiar mecanismos de refusal.
- Uso privado sin conexion: al ejecutarse con llama.cpp en CPU o GPU local, los prompts no salen del equipo, lo que encaja con el proposito declarado de uso privado.
- Despliegue via API compatible con OpenAI: el autor mantiene aerless.ai con modelos sin censura detras de una API OpenAI-compatible, y estos GGUF pueden servir como alternativa autoalojada.
- Prototipado de chatbots conversacionales en ingles: con `-cnv` y plantilla de chat, el modelo sostiene conversaciones multi-turno en un entorno de 8 GB de VRAM o 16 GB de RAM unificada (no probado por el autor).
- Evaluacion de cuantizaciones: los dos ficheros (Q4_K_M y Q5_K_M) permiten medir la degradacion entre 4 y 5 bits frente a los pesos BF16 de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la tasa de rechazo medida sobre BF16: 19 de 25 prompts rechazados por el modelo original y 0 de 25 por la version heretic. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 5,7 GB en disco y Q5_K_M 6,5 GB; el autor indica que Q4_K_M deberia caber en una GPU de 8 GB o en un Mac de 16 GB, aunque no lo ha probado en esos entornos.
- GPU recomendadas: no disponible; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: el autor sugiere que Q4_K_M cabe en 8 GB de VRAM, lo que apunta a tarjetas como RTX 3060 Ti/4060/3070, sin confirmacion empirica.
- Opciones de despliegue: llama.cpp (probado con llama-cli en CPU), compatible con endpoints OpenAI; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible. La unica prueba realizada fue en CPU con llama-cli, sin medicion de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SmolSwarm-9B-heretic-GGUF | ~9B | no disponible | Apache-2.0 | GGUF (Q4_K_M, Q5_K_M) | Abliterated, solo ingles |
| aerless-ai/SmolSwarm-9B-heretic | ~9B | no disponible | Apache-2.0 | BF16 (repo principal) | Version sin cuantizar del mismo modelo |
| HuggingFaceSwarms/SmolSwarm-9B | ~9B | no disponible | Apache-2.0 | no disponible | Modelo base con refusal intacto (19/25 rechazos) |
| Qwen3.5-9B | ~9B | no disponible | Apache-2.0 | no disponible | Modelo original de la familia Qwen3.5 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La eliminacion de rechazos puede producir contenido inapropiado; el autor prohibe explicitamente contenido sexual con menores, acoso, fraude contra personas reales y cualquier actividad ilegal en la jurisdiccion del usuario.
- Riesgo de alucinacion: no evaluado; no hay benchmarks que midan fidelidad factual.
- Las cifras de reduccion de rechazos (19/25 a 0/25) se midieron sobre BF16, no sobre las cuantizaciones GGUF; la unica prueba en GGUF fue un unico prompt con Q4_K_M en CPU.
- El fichero Q5_K_M no ha sido probado por el autor.
- Versiones de llama.cpp anteriores al commit 80d05b1 pueden no reconocer la arquitectura `qwen3_5`.
- Licencia Apache-2.0 permite uso comercial, pero el propio autor restringe el uso a ficcion para adultos, investigacion de seguridad y uso privado local; conviene revisar la compatibilidad de la herramienta Heretic (AGPL-3.0) con el despliegue previsto.
- Longitud de contexto no documentada; no se puede garantizar el rendimiento en conversaciones largas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/aerless-ai/SmolSwarm-9B-heretic-GGUF
- Repositorio principal (BF16): https://huggingface.co/aerless-ai/SmolSwarm-9B-heretic
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Herramienta Heretic: https://github.com/p-e-w/heretic
- API del autor: https://aerless.ai
