# cmod/gemma4-e4b-rp-GGUF

## Resumen

gemma4-e4b-rp es un ajuste fino del modelo Gemma 4 E4B-it de Google, publicado por el usuario cmod en Hugging Face. Se trata de un modelo denso de aproximadamente 4B parametros efectivos, derivado directamente del checkpoint oficial entrenado con quantisation-aware training (QAT) y cuantizado a 4 bits sobre la rejilla exacta que Google uso durante el entrenamiento. El resultado es un fichero GGUF de 3,65 GB que conserva una fidelidad al precision completa superior a la de una cuantizacion 4-bit convencional.

El objetivo del modelo no es ser un asistente general, sino un motor de roleplay y dialogo de personajes sin restricciones de contenido. El autor ha aplicado una ablacion de rechazos de estilo Heretic (ARA, correccion de rango 50 sobre 22 matrices en las capas 20-30) y ha podado el vocabulario de 262.144 a 158.191 tokens, limitando la salida a texto en ingles. Esta pensado para el mod HermesVoice de RimWorld, donde da voz a los colonos, pero funciona como modelo de RP generico en GPU pequenas.

La relevancia actual radica en su perfil de recursos: con tres conversaciones simultaneas de 64k de contexto y KV cache en q4_0 ocupa unos 4,75 GB de VRAM, lo que lo hace viable en tarjetas de 6-12 GB, portatiles y Apple Silicon. Frente al modelo stock elimina por completo los rechazos en sondas de roleplay adulto (0/100 frentes al 100/100 del original) manteniendo, segun el autor, voces mas diferenciadas entre personajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 dense, 42 capas, hidden 2560, per-layer embeddings (256 por capa), KV compartida en las ultimas 18 capas, sliding window 512 |
| Parametros totales | 9.779.200 (dato de safetensors); aproximadamente 4B efectivos segun el autor |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 64k por slot; configuracion de ejemplo con 3 slots y 196.608 tokens totales |
| Tipos de cuantizacion | Q4_0 (GGUF), QAT-exacto sobre la rejilla de Google; LoRA de ablacion en BF16 como fichero aparte |
| Idiomas soportados | ingles unicamente |
| Licencia | Apache 2.0 (con license_link a la licencia oficial de Gemma 4 de Google) |
| Formato de pesos | GGUF (llama.cpp); base en BF16 safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it-qat-q4_0-unquantized (commit 476025a), un checkpoint de Gemma 4 E4B-it entrenado por Google con quantisation-aware training especificamente para Q4_0. La arquitectura es un transformer denso de 42 capas con embedding de 2560 dimensiones, embeddings por capa de 256 dimensiones, atencion de ventana deslizante de 512 tokens y KV cache compartida en las ultimas 18 capas. No incluye torre de vision ni de audio: es exclusivamente texto.

Sobre los pesos BF16 originales el autor aplico dos modificaciones. Primero, una ablacion de rechazos tipo Heretic con correccion ARA de rango 50 por matriz, ajustada mediante una busqueda Optuna de 40 pruebas que minimizaba simultaneamente los rechazos y la divergencia KL del texto, con un termino de preservacion sobre prompts inofensivos y roleplay ordinario. La edicion afecta a 22 matrices en las capas 20-30 (attn_output y ffn_down). Segundo, una poda del vocabulario de 262.144 a 158.191 tokens para eliminar idiomas distintos del ingles. La cuantizacion final respeta la rejilla QAT: el 97 % de los bloques de 32 pesos son exactamente bf16(q·d) con q entero en [−8, 7].

## Capacidades

- Generacion de texto y dialogo de personajes con voces diferenciadas a partir de tarjetas de personaje breves (unas lineas de personalidad y dos o tres frases de ejemplo).
- Roleplay multi-turno con contexto largo: soporta conversaciones de hasta 64k tokens por slot.
- Escritura creativa y narrativa, incluyendo contenido violento y sexual entre adultos sin rechazos.
- Respuestas cortas en personaje, orientadas a lineas habladas de uno o dos turnos.
- Salida JSON y con restricciones gramaticales mediante decodificacion greedy (temperature 0), apta para clasificadores y llamadas a herramientas.
- Integracion con frontends que hablan la API de OpenAI (SillyTavern, llama-server).
- No soporta vision, audio ni tool calling nativo documentado; el modo thinking existe en la plantilla de Gemma 4 pero se recomienda desactivarlo para dialogo.
- Multilingue: no, unicamente ingles tras la poda de vocabulario.

## Casos de uso

- Voces de PNJ en videojuegos: el modelo genera lineas cortas en personaje para cada colono de RimWorld a traves del mod HermesVoice, con contexto suficiente para recordar la conversacion previa gracias a sus 64k tokens por slot.
- Roleplay conversacional en local: en SillyTavern o frontends compatibles con la API de OpenAI permite mantener sesiones multi-turno con tarjetas de personaje, sin censura y con latencia baja en GPU de consumo.
- Escritura creativa asistida: generacion de dialogos y escenas narrativas sin filtros, util para guionistas que necesitan material crudo o voces distintas para cada personaje.
- Prototipado de agentes conversacionales con salida estructurada: usando decodificacion greedy y plantillas Jinja se pueden obtener respuestas JSON para clasificadores o enrutadores ligeros.
- Despliegue en hardware modesto: con 4,75 GB de VRAM en tres slots de 64k cabe en tarjetas de 6-12 GB, portatiles y Apple Silicon, lo que permite montar un servidor de RP en un equipo de escritorio.
- Pruebas de robustez y evaluacion de sesgos: al ser un modelo decensurado y derivado de un base conocido, sirve para estudiar comportamiento de rechazos y alineacion en modelos pequenos.
- Generacion de dialogos para mods y prototipos de juegos: integrable en pipelines llama.cpp con arranque y parada automatizados por el motor HermesVoice.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas operativas: 120 tok/s por slot con tres slots ocupados en una RTX 5080, y aproximadamente 50 tok/s en una Tesla P40. En la sonda de roleplay adulto el modelo obtiene 0/100 rechazos frente a 100/100 del modelo stock.

## Requisitos de hardware

- VRAM estimada: 4,75 GB con tres conversaciones de 64k de contexto y KV cache en q4_0; el fichero GGUF ocupa 3,65 GB.
- GPU recomendadas: RTX 5080 (120 tok/s por slot con tres slots), Tesla P40 (aproximadamente 50 tok/s); cualquier GPU con 6 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en tarjetas de 6-12 GB, portatiles y Apple Silicon.
- Opciones de despliegue: llama.cpp (probado en la build b12680 con CUDA) mediante llama-server; deberia funcionar en KoboldCpp y LM Studio, aunque no fueron probados; compatible con frontends que hablan la API de OpenAI.
- Parametros de lanzamiento de referencia: `llama-server -m gemma-4-E4B-it-qat-rp-Q4_0.gguf -ngl 999 -np 3 -c 196608 -ctk q4_0 -ctv q4_0 --no-kv-unified -fa on --jinja --reasoning off`.
- Muestreo recomendado: temperature 1.0, top_k 64, top_p 0.95, min_p 0, sin penalizacion de repeticion ni DRY; greedy para JSON.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano / VRAM | Licencia | Enfoque |
|---|---|---|---|---|---|
| gemma4-e4b-rp (este) | 4B denso | 64k por slot | 3,65 GB / 4,75 GB (3x64k) | Apache 2.0 | RP sin censura, ingles |
| gemma4-rp-maxxed | 26B MoE, 4B activos | 64k por slot | 10,0 GB / 12,1 GB | Apache 2.0 | RP sin censura, mejor calidad de voces |
| Gemma 4 E2B Q4_K_M (stock) | 2B | no disponible | 3,1 GB / 2,6 GB | Apache 2.0 | Asistente general con rechazos |

El modelo maxxed del mismo autor ofrece mejores voces a costa de 12,1 GB de VRAM (16 GB de tarjeta, o 12 GB con offload de expertos). El E2B stock sirve como respaldo en maquinas muy pequenas pero mantiene los rechazos y no esta orientado a roleplay.

## Limitaciones y advertencias

- Modelo decensurado: escribe contenido violento y sexual entre adultos bajo peticion; no es un asistente general y no es apto para menores.
- Solo ingles: la poda de vocabulario elimina el resto de idiomas.
- Con 4B efectivos sigue instrucciones largas y complejas con menos fiabilidad que el modelo de 26B del mismo autor.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en respuestas factuales fuera de roleplay.
- El modo thinking activado produce respuestas lentas y a veces vacias; el autor recomienda mantenerlo desactivado para dialogo.
- Si se construyen prompts a mano, deben terminar en `<|turn>model\n`; los modelos E de Gemma 4 empiezan a pensar aunque se prellene un bloque de pensamiento vacio.
- La ablacion elimina rechazos pero no garantiza un comportamiento seguro ni alineado; no debe usarse en produccion orientada al publico sin moderacion adicional.
- Licencia Apache 2.0 con enlace a la licencia oficial de Gemma 4 de Google; conviene revisar los terminos de uso de Gemma antes de un despliegue comercial.
- Solo probado en llama.cpp con CUDA; otros runtimes con soporte de Gemma 4 no estan verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cmod/gemma4-e4b-rp-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Modelo hermano de 26B: https://huggingface.co/cmod/gemma4-rp-maxxed-GGUF
- Gemma 4 E2B stock (unsloth): https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Repositorio del mod RimWorldLLM: https://github.com/CharlesMod/RimWorldLLM
- Motor HermesVoice: https://github.com/CharlesMod/easyEngine
- Licencia oficial de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
