# AmosaYang/gemma-4-WTT-GGUF

## Resumen

Gemma 4 WTT (GGUF) es una adaptacion no oficial de los modelos Gemma 4 E2B y E4B de Google, publicada por el usuario AmosaYang en Hugging Face. El modelo parte de las versiones cuantizadas QAT q4_0 en formato GGUF y aplica una modificacion concreta: reducir el vocabulario de 262.144 a 114.813 tokens, conservando unicamente ingles y chino tradicional, y eliminar las filas correspondientes de las tablas de embeddings. No hay entrenamiento adicional ni cambios en el resto de pesos.

El objetivo es servir como motor de traduccion dentro de "WoW Translate This", un addon de traduccion de chat para World of Warcraft. Al recortar el vocabulario, el tamano del archivo baja de 3,35 GB a 2,07 GB en la variante E2B y de 5,15 GB a 3,54 GB en la E4B, lo que reduce el consumo de VRAM y facilita la ejecucion en GPUs de gama media. Es relevante para desarrolladores que necesiten un modelo de traduccion en local, con huella de memoria pequena y licencia Apache 2.0, aunque con un alcance linguistico muy restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variantes E2B y E4B) |
| Parametros totales | 3.082.183.459 (metadatos del Hub; corresponde a la variante E2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (la medicion de VRAM se hizo con contexto de 11.264 tokens) |
| Tipos de cuantizacion | QAT q4_0 (heredada del modelo base) |
| Idiomas soportados | Ingles y chino tradicional |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 de Google, en sus variantes E2B y E4B, distribuidas originalmente como GGUF cuantizados con QAT (quantization-aware training) en q4_0. La adaptacion WTT no introduce cambios arquitectonicos ni reentrena el modelo: unicamente recorta el vocabulario de 262.144 a 114.813 tokens, manteniendo ingles y chino tradicional, y elimina las filas correspondientes en las tablas de embeddings. El resto de pesos permanece identico al modelo base.

Los archivos resultantes son solo de texto: los GGUF base tampoco incluyen el codificador de vision ni el de audio. Al no haber entrenamiento adicional, el modelo conserva el comportamiento del base para los idiomas retenidos, pero degrada la tokenizacion de cualquier otro idioma.

## Capacidades

- Traduccion bidireccional ingles-chino tradicional en contexto de chat.
- Generacion de texto conversacional (pipeline declarado: translation).
- Compatibilidad con llama.cpp y endpoints compatibles.
- Capacidad multilingue limitada a ingles y chino tradicional; otros idiomas se fragmentan en muchos mas tokens.
- Sin vision ni audio (los GGUF base no incluyen esos codificadores).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion de chat en World of Warcraft: integrado en el addon WoW Translate This, traduce lineas de chat entre jugadores de habla inglesa y china en tiempo real, con un modelo que cabe en GPUs de gama media.
- Traduccion local en escritorio con GPU modesta: la variante E2B ocupa 1.571 MB de VRAM con llama.cpp (4 slots, contexto de 11.264 tokens) en una RTX 3050 de 8 GB, lo que permite ejecutarla junto a otras aplicaciones.
- Traduccion de mensajes en comunidades de juego o chat multijugador: al estar disenado para lineas cortas de chat, es adecuado para traducir mensajes de texto breve en entornos donde la latencia importa.
- Despliegue en servidores sin GPU dedicada: al ser GGUF q4_0 y de tamano reducido (2,07 GB en E2B), puede ejecutarse en CPU con llama.cpp para traduccion por lotes de mensajes.
- Prototipado de pipelines de traduccion EN-ZH: util como componente ligero en aplicaciones que solo necesitan ese par de idiomas y quieren evitar modelos mayores.
- Evaluacion de tecnicas de recorte de vocabulario: sirve como referencia practica de como reducir el tamano de un modelo sin reentrenar, manteniendo la calidad en los idiomas conservados.

## Benchmarks y rendimiento

Resultados de traduccion comparados con el modelo base a temperatura 0, sobre 48 lineas de chat en ingles y 16 en chino:

| Modelo | Ingles a chino, identicas | Chino a ingles, identicas | Memoria GPU |
|---|---|---|---|
| E2B | 46 de 48 | 16 de 16 | 1747 MB a 1571 MB |
| E4B | 48 de 48 | 16 de 16 | 3273 MB a 2977 MB |

La memoria GPU se midio con llama.cpp, 4 slots y contexto de 11.264 tokens en una RTX 3050 de 8 GB. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1.571 MB para E2B y 2.977 MB para E4B, medidos con llama.cpp, 4 slots y contexto de 11.264 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para E2B y 3 GB para E4B; la medicion de referencia se hizo en una RTX 3050 de 8 GB.
- Cabe en GPU de consumo: si, en tarjetas de gama media como la RTX 3050.
- Opciones de despliegue: llama.cpp (formato GGUF) y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en traduccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B WTT | 3.082.183.459 | no disponible | 46/48 EN-ZH, 16/16 ZH-EN identicas | Apache 2.0 | Hugging Face (GGUF) |
| Gemma 4 E2B base q4_0 | no disponible | no disponible | Referencia de comparacion | Apache 2.0 | Hugging Face (GGUF) |
| Gemma 4 E4B WTT | no disponible | no disponible | 48/48 EN-ZH, 16/16 ZH-EN identicas | Apache 2.0 | Hugging Face (GGUF) |
| Gemma 4 E4B base q4_0 | no disponible | no disponible | Referencia de comparacion | Apache 2.0 | Hugging Face (GGUF) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los archivos son modificados y no son versiones oficiales de Google.
- Idiomas distintos del ingles y el chino tradicional se fragmentan en muchos mas tokens, con resultados mas lentos y peores; para otros idiomas debe usarse el modelo base.
- Solo texto: no incluye codificadores de vision ni de audio.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada, pero heredados del modelo base Gemma 4.
- Licencia Apache 2.0, con enlace a la licencia de Gemma 4; conviene revisar los terminos de uso del modelo base.
- El modelo esta pensado para traduccion de lineas de chat; su uso en tareas generales no esta validado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/AmosaYang/gemma-4-WTT-GGUF
- Addon WoW Translate This: https://github.com/ksp-amosa/WoWTranslateThis
- Modelo base E2B q4_0: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf
- Modelo base E4B q4_0: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
