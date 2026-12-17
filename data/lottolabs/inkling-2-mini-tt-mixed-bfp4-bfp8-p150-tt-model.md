# Lottolabs/Inkling-2-Mini-TT-Mixed-BFP4-BFP8-P150-tt-model

## Resumen

Inkling-2-Mini-TT-Mixed-BFP4-BFP8-P150-tt-model es un paquete de despliegue comunitario publicado por Lottolabs que adapta el modelo Inkling-2-Mini de Thinking Machines Lab para ejecutarse en hardware Tenstorrent Blackhole, concretamente en la tarjeta p150. El modelo base es un MoE con bucles de 26.400 millones de parametros totales y 3.400 millones activos, con 24 capas de las cuales las capas 6 a 17 se ejecutan tres veces por token (48 aplicaciones de capa por token), 128 expertos con top-8 en cada capa y atencion de ventana deslizante mas atencion completa sin RoPE. Su contexto nativo alcanza 1.048.576 tokens.

La aportacion de este paquete no es el modelo en si, sino la re-cuantizacion de expertos y de las proyecciones q/gate de atencion a GPTQ BFP4 para el acelerador Blackhole, manteniendo el resto de pesos tal como se publicaron, junto con un runtime tt-metal personalizado que sirve el modelo mediante la API OpenAI de vLLM con decodificacion trazada, decodificacion por lotes de hasta 16 secuencias, decodificacion especulativa con el drafter del propio checkpoint y cache exacta de prefijos.

Es relevante ahora porque demuestra que un MoE de 26,4B con contexto de un millon de tokens puede servirse en una unica tarjeta Tenstorrent p150 con perfiles de servicio que equilibran contexto, concurrencia y calidad, lo que amplia las opciones de inferencia fuera del ecosistema GPU NVIDIA y ofrece una alternativa de hardware para cargas de chat, razonamiento, tool calling y contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (looped MoE), atencion de ventana deslizante + atencion completa sin RoPE |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones (3,4B) |
| Longitud de contexto | 1.048.576 tokens nativos; perfiles de servicio de 65.536, 131.072 y 262.144 tokens |
| Tipos de cuantizacion | GPTQ BFP4 en expertos y proyecciones q/gate de atencion; BFP8 en el resto; KV cache en BF16 o BFP8/BFP4 segun perfil |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Pesos del checkpoint base (safetensors) mas artefactos nativos GPTQ en `native/gptq/`; paquete de contenedor tt-model con manifiesto schema 5.1 |

## Arquitectura y entrenamiento

El modelo base es un MoE con 24 capas, de las cuales las capas 6 a 17 se ejecutan tres veces por token, lo que da 48 aplicaciones de capa por token. Cada capa contiene 128 expertos con enrutamiento top-8. La atencion combina ventana deslizante y atencion completa sin RoPE, lo que permite el contexto nativo de 1.048.576 tokens. El paquete de Lottolabs re-cuantiza a GPTQ BFP4 los expertos y las proyecciones q/gate de atencion para el acelerador Tenstorrent Blackhole, y deja el resto de pesos como se publicaron en la release original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. Como innovaciones tecnicas destacables del despliegue, el runtime tt-metal incluye decodificacion trazada, decodificacion por lotes de hasta 16 secuencias, decodificacion especulativa con el drafter del propio checkpoint y cache exacta de prefijos. El paquete se sirve a traves de un plugin de vLLM con la API OpenAI, con parser de tool calling `inkling2` y parser de razonamiento `inkling2` que separa el texto de pensamiento del contenido final.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante la API OpenAI (chat completions, completions y `/v1/models`).
- Razonamiento con esfuerzo configurable por peticion: `reasoning_effort` en `low` o `chat_template_kwargs` con valor numerico (por defecto 0,9), con el texto de pensamiento separado en el campo `reasoning` (`reasoning_content` en vLLM anterior a 0.11.1).
- Tool calling y function calling con parser `inkling2`: las peticiones con `tools` devuelven `tool_calls` y `finish_reason: tool_calls`.
- Contexto largo nativo de 1.048.576 tokens, con perfiles de servicio de 65.536, 131.072 y 262.144 tokens para concurrencia.
- Decodificacion especulativa con el drafter del checkpoint y cache exacta de prefijos para acelerar cargas repetitivas.
- Servicio concurrente de hasta 16 usuarios en los perfiles `fast`, `long` y `release-256k`.
- Capacidades multimodales: no disponibles; las imagenes, audio y video se rechazan con HTTP 400.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 65.536 tokens en el perfil `fast` y hasta 262.144 tokens en `release-256k`, con hasta 16 usuarios concurrentes en una sola p150 y separacion del razonamiento respecto a la respuesta final.
- Generacion de codigo en produccion: soporta tool calling con el parser `inkling2`, de modo que puede integrarse en pipelines de CI/CD o asistentes de IDE que invocan herramientas externas y devuelven `tool_calls` estructurados.
- Analisis de documentos extensos: el perfil `native` ofrece el contexto nativo de 1.048.576 tokens para un unico usuario, adecuado para resumir o consultar repositorios, contratos o informes completos sin troceado.
- Agentes multi-paso: la combinacion de tool calling, razonamiento separado y decodificacion especulativa permite construir agentes que planifican, invocan herramientas y verifican resultados en varios pasos dentro de una misma sesion.
- Evaluacion de modelos en hardware alternativo: investigadores que necesitan comparar el comportamiento de un MoE de 26,4B en Tenstorrent frente a referencias BF16 en CPU pueden usar los datos de KL y acuerdo top-1 publicados (0,0108 y 96,5% en el perfil por defecto; 0,0030 y 98,1% en `quality`).
- Servicio de chat con contexto medio y alta concurrencia: el perfil `release-256k` con 16 secuencias y 262.144 tokens de contexto sirve cargas de chat empresarial en una unica tarjeta, con cache de prefijos para system prompts compartidos.
- Razonamiento con control de coste: el parametro `reasoning_effort` permite reducir el esfuerzo de pensamiento en consultas simples y aumentarlo en tareas complejas, ajustando latencia y calidad por peticion.

## Benchmarks y rendimiento

Calidad forzada por profesor en la P150 frente a una referencia BF16 en CPU del modelo original (18 registros, 10.656 posiciones puntuadas; KL = KL medio de referencia frente a ejecucion):

| Evaluacion | Paquete (perfil fast / release-256k) | Perfil `quality` | Suelo de ruido BF16 | Prompts |
|---|---|---|---|---|
| KL, todos los dominios | 0,0108 | 0,0030 | 0,00162 | 18 |
| Acuerdo top-1 de token | 96,5% | 98,1% | 98,7% | 18 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card menciona tablas de velocidad del perfil `release-256k`, pero los datos de latencia y throughput no aparecen completos en la informacion proporcionada.

## Requisitos de hardware

- Hardware obligatorio: tarjeta Tenstorrent Blackhole p150; no es ejecutable en GPU NVIDIA ni en CPU con este paquete.
- Almacenamiento: aproximadamente 36 GB en la cache de Hugging Face para `checkpoint/` y `native/gptq/`, mas unos 10 GB para las caches de kernel y tensores de dispositivo generadas en el primer arranque.
- Primer arranque: unos 10 minutos para compilar kernels; los arranques posteriores reutilizan las caches.
- Perfiles de servicio: `fast` (16 secuencias, 65.536 tokens, KV BF16, pool compartido de 196.608 tokens), `long` (16 secuencias, 131.072 tokens, KV BFP8, pool de 262.144 tokens), `release-256k` (16 secuencias, 262.144 tokens, K y V BFP8), `native` (1 secuencia, 1.048.576 tokens, K BFP8 / V BFP4, decodificacion simple) y `quality` (1 secuencia, 65.536 tokens, expertos y atencion BFP8, aproximadamente un 25% mas lento en decodificacion).
- Despliegue: `tt serve Lottolabs/Inkling-2-Mini-TT-Mixed-BFP4-BFP8-P150-tt-model` mediante Tenstorrent CLI (`uv tool install tenstorrent`) y Docker, o `tt-model serve` sin la CLI; el servidor expone la API OpenAI en el puerto 20000 o el siguiente libre.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-TT-Mixed-BFP4-BFP8-P150 (este paquete) | 26,4B totales / 3,4B activos | 1.048.576 tokens nativos | apache-2.0 | Tenstorrent p150 | Hugging Face (Lottolabs) |
| thinkingmachines/Inkling-2-Mini (modelo base) | 26,4B totales / 3,4B activos | 1.048.576 tokens | apache-2.0 | GPU/CPU segun runtime | Hugging Face (Thinking Machines Lab) |
| Lottolabs/Inkling-2-Mini-TT-Mixed-BFP4-BFP8-P150 (pesos) | 26,4B totales / 3,4B activos | 1.048.576 tokens | apache-2.0 | Tenstorrent p150 | Hugging Face (Lottolabs) |

No se dispone de datos de rendimiento de modelos comparables de otros fabricantes en la informacion proporcionada, por lo que no se incluye una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Paquete comunitario de Lottolabs, no una release oficial de Thinking Machines Lab ni de Tenstorrent; el soporte y la actualizacion dependen del autor comunitario.
- Solo texto: imagenes, audio y video se rechazan con HTTP 400.
- Dependencia total del hardware Tenstorrent p150 y del runtime tt-metal personalizado; no hay ruta de ejecucion en GPU o CPU con este paquete.
- La cuantizacion BFP4 en expertos y atencion introduce una degradacion medible frente a BF16: KL de 0,0108 y acuerdo top-1 del 96,5% en el perfil por defecto, frente a 0,0030 y 98,1% en `quality` y un suelo de ruido de 0,00162 y 98,7%.
- El perfil `native` con 1.048.576 tokens solo admite un usuario y decodificacion simple, sin decodificacion especulativa.
- No se deben sobrescribir `--max-model-len` manualmente: cada perfil lleva su propio plan de memoria.
- El primer arranque requiere compilar kernels (unos 10 minutos) y reservar unos 10 GB adicionales de cache de dispositivo.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Licencia apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/Lottolabs/Inkling-2-Mini-TT-Mixed-BFP4-BFP8-P150-tt-model
- Pesos de la release: https://huggingface.co/Lottolabs/Inkling-2-Mini-TT-Mixed-BFP4-BFP8-P150
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de bundles y manifiestos: https://github.com/LottoLottoLotto/tt-model-bundles
- Fork de tt-metal: https://github.com/LottoLottoLotto/tt-metal/tree/lottolabs/inkling2-mini-p150
- Fork de vLLM: https://github.com/LottoLottoLotto/vllm/tree/lottolabs/inkling2-mini-p150
- Fork de tt-model-plugins: https://github.com/LottoLottoLotto/tt-model-plugins/tree/lottolabs/inkling2-mini-p150
- Tenstorrent CLI y prerrequisitos: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
