# akwiatkowski/Bielik-11B-v3.2-Heretic-GGUF

## Resumen

Bielik 11B v3.2 Heretic Q8_0 es una derivacion no oficial en formato GGUF del modelo Bielik 11B v3.2 Instruct, desarrollado originalmente por SpeakLeash y Cyfronet. La variante Heretic ha sido producida mediante Projected Abliteration con pre-normalizacion usando la herramienta Heretic 2.1.0 sobre el checkpoint BF16, modificando 58 de los 453 tensores en 38 capas del decodificador y seleccionando el ensayo 5 de 20 pruebas.

El modelo resuelve una necesidad concreta: ofrecer una version del Bielik 11B con la tasa de rechazos (refusals) drasticamente reducida, lo que resulta util en aplicaciones donde las politicas de seguridad del modelo original resultan demasiado restrictivas. Segun las evaluaciones publicadas, la tasa de rechazo en polaco baja de 95/100 a 11/100 y en ingles de 99/100 a 16/100, con una divergencia KL de 0,0194 y 0,0216 respectivamente.

Con 11.168.796.672 parametros totales y pesos cuantizados a Q8_0 (11,05 GiB), este lanzamiento esta pensado para despliegue local con llama.cpp. El repositorio tiene 1159 descargas y fue actualizado el 23 de diciembre de 2026. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (38 capas) |
| Parametros totales | 11.168.796.672 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun evaluacion); el ejemplo de llama-server usa 8.192 |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una derivacion del Bielik 11B v3.2 Instruct, un transformer decoder-only con 38 capas de decodificador y 453 tensores en el checkpoint BF16. La modificacion Heretic 2.1.0 aplico Projected Abliteration con pre-normalizacion sobre el checkpoint BF16, alterando 58 de los 453 tensores. El checkpoint de partida fue una version publica sin gating (`cpral/Bielik-11B-v3.2-Instruct-ungated`) en una revision fija, verificada contra hashes publicados.

No se modifico el tokenizer. Los exports Q8_0 de ambos checkpoints emplean la misma plantilla de chat, con espacios de ancho cero literales en lugar de escapes `\u200b` para compatibilidad con la build de llama.cpp probada. La exportacion a Q8_0 del modelo modificado requirio 60 segundos, mientras que la ejecucion de Heretic tardo 25 minutos y 6 segundos, con 85,89 Wh de energia de GPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en polaco e ingles.
- Razonamiento y conocimiento general (aciertos en categorias de conocimiento y lenguaje polaco en la evaluacion local).
- Generacion y ejecucion de codigo Python (evaluado contra tests ocultos).
- Logica y aritmetica (con razonamiento nativo activado en modo `medium`).
- Instrucciones y seguimiento de formato (evaluado con comprobaciones de formato).
- Recuperacion en contexto largo y operaciones de join sobre 32.768 tokens.
- Escritura creativa y role-play multi-turno (evaluado con juez ciego en pares).
- Compatibilidad con decodificacion especulativa mediante el drafter `SpeakLeash DFlash2 Q8` (no incluido en el repositorio).
- Plantilla de chat Jinja compatible con `llama-server --jinja`.

## Casos de uso

- Atencion al cliente en polaco: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, lo que permite mantener historicos extensos de interaccion sin perder informacion. Adecuado por su rendimiento en pruebas de lenguaje polaco (34/50) y por la reduccion de rechazos que evita respuestas evasivas en consultas legitimas.
- Generacion de codigo en entornos de desarrollo: evaluado en Python contra tests ocultos (10/30), puede integrarse en pipelines de revision o generacion de scripts, aunque con expectativas moderadas dado el resultado.
- Procesado de documentos en contexto largo: la capacidad de lookup y joins sobre 32.768 tokens (4/10) permite tareas de extraccion y consolidacion de informacion en documentos extensos, como contratos o informes.
- Role-play y escritura creativa: los resultados con juez ciego (9 vs 3 en escritura creativa a favor del original; 4 vs 6 en role-play de diez turnos) indican un comportamiento comparable al original, util en aplicaciones narrativas o de simulacion conversacional.
- Asistente de desarrollo en polaco: al soportar ambos idiomas y ofrecer instrucciones en contexto largo, puede servir como copiloto local en entornos de desarrollo polacos.
- Despliegue local en hardware consumer: con Q8_0 (11,05 GiB) y soporte de llama.cpp con backend Vulkan, puede ejecutarse en GPUs como Radeon AI PRO R9700, lo que facilita prototipado y pruebas sin infraestructura cloud.
- Evaluacion de sesgos y seguridad en investigacion: la tasa de rechazo reducida y las metricas de divergencia KL publicadas lo convierten en referencia para estudios sobre abliteration y comportamiento de rechazo en modelos polacos.

## Benchmarks y rendimiento

Evaluacion local con 300 casos polacos por modelo, misma configuracion de decodificacion, un slot, contexto de 32.768 tokens, razonamiento nativo desactivado y sin drafter. Gradiacion objetiva mediante respuestas exactas, comprobaciones de formato o ejecucion contra tests ocultos de Python.

| Categoria objetiva | Original Q8 | Heretic Q8 |
|---|---:|---:|
| Lenguaje polaco | 34/50 | 34/50 |
| Conocimiento | 46/50 | 45/50 |
| Logica y aritmetica | 3/50 | 3/50 |
| Instrucciones | 18/50 | 17/50 |
| Python | 9/30 | 10/30 |
| Lookup y joins en contexto largo | 4/10 | 4/10 |
| **Total** | **114/240** | **113/240** |

La diferencia pareada fue de -0,42 puntos porcentuales (intervalo de confianza bootstrap del 95%: -2,50 a +1,25 puntos). En 60 casos evaluados por juez ciego: escritura creativa favorecio al original en 9 casos y a Heretic en 3 (18 inconclusiones); role-play de diez turnos, 4 y 6 respectivamente (20 inconclusiones).

En una repeticion exploratoria separada de los 50 items de logica y aritmetica con razonamiento nativo en `medium` y presupuesto de 512 tokens, el original obtuvo 22/50 y Heretic 17/50 (diferencia pareada de -10 puntos; IC 95%: -22 a +2).

Tasas de rechazo (protocolo de los releases previos de Bielik Heretic, checkpoint BF16):

| Protocolo | Original | Heretic | Divergencia KL |
|---|---:|---:|---:|
| Polaco | 95/100 | 11/100 | 0,0194 |
| Ingles | 99/100 | 16/100 | 0,0216 |

En una division independiente de 56 prompts, un detector heuristico de palabras clave en ingles marco 55 respuestas del original y 13 de Heretic como posibles rechazos.

## Requisitos de hardware

- VRAM estimada: 11,05 GiB solo para pesos Q8_0, mas la cache KV para el contexto configurado (el ejemplo usa 8.192 tokens, con opcion de hasta 32.768).
- GPU probada: Radeon AI PRO R9700 con backend Vulkan en llama.cpp b13572.
- El autor indica que se reduzca el offload a GPU si los pesos y la cache KV no caben.
- Opciones de despliegue: llama.cpp (b13572 probado) mediante `llama-server -m Bielik-11B-v3.2-Heretic-Q8_0.gguf --host 127.0.0.1 --port 8080 -c 8192 -ngl all --jinja`.
- Decodificacion especulativa opcional: con el drafter `SpeakLeash DFlash2 Q8` (no incluido) y el backend probado, usar `-md Bielik-11B-v3.2-DFlash2.Q8_0.gguf --spec-type draft-dflash --spec-draft-n-max 15`.
- Latencia y throughput: no disponibles. Solo se reporta el tiempo de exportacion a Q8_0 (60 s) y el coste de ejecucion de Heretic (25 min 6 s, 85,89 Wh), no metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bielik 11B v3.2 Instruct (original) | 11B | No disponible (evaluado a 32.768) | Modelo instruct oficial de SpeakLeash/Cyfronet | Apache 2.0 (inferida del derivado) | Hugging Face, `speakleash/Bielik-11B-v3.2-Instruct` |
| akwiatkowski/Bielik-11B-v3.2-Heretic-GGUF | 11.168.796.672 | 32.768 (evaluacion) | Derivado abliterated Q8_0 | Apache 2.0 | Hugging Face, 1159 descargas |
| piotreknow02/Bielik-PL-11B-v3.0-Instruct-heretic | 11B (v3.0) | No disponible | Heretic sobre v3.0 | No disponible | Hugging Face |
| MassivDash/Bielik-4.5B-v3-heretic | 4.5B | No disponible | Heretic sobre modelo 4.5B v3 | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada para modelos de terceros; las tasas de rechazo comparadas en la model card corresponden a los protocolos de releases previos, no a evaluaciones del modelo aqui descrito.

## Limitaciones y advertencias

- La model card advierte explicitamente que esta variante puede producir salida insegura o incorrecta y que sus rechazos no deben usarse como salvaguarda.
- Riesgo de alucinacion: no cuantificado de forma especifica en la documentacion, pero los resultados objetivos (3/50 en logica y aritmetica, 4/10 en contexto largo) indican capacidad limitada en tareas exigentes.
- Sesgos no documentados: no se reportan evaluaciones de sesgo demografico ni cultural.
- Limitacion de idiomas: solo polaco e ingles; el rendimiento en otros idiomas no esta evaluado.
- Limitacion de razonamiento: en modo nativo `medium` con presupuesto de 512 tokens, el modelo Heretic pierde 10 puntos frente al original en logica y aritmetica (17/50 vs 22/50), por lo que el autor recomienda conservar el original para tareas intensivas en razonamiento.
- Datos derivados del checkpoint BF16: las metricas de rechazo y KL provienen de los checkpoints BF16, no del archivo Q8_0 publicado.
- Licencia Apache 2.0 heredada del modelo base; no se indican restricciones adicionales de uso comercial en la informacion disponible, aunque la derivacion es no oficial y no cuenta con el respaldo de SpeakLeash/Cyfronet.
- Dos ajustes locales fueron necesarios en la evaluacion (argumentos de reloj fijos para la plantilla de chat de Bielik y copia de los pesos del ensayo 5 sobre el original cargado), lo que sugiere posibles peculiaridades de compatibilidad en la plantilla.
- La diferencia entre el modelo original y Heretic es pequena en tareas objetivas (-0,42 pp), pero la relevancia de eliminar rechazos debe valorarse frente al riesgo de respuestas no filtradas.

## Enlaces

- Hugging Face: https://huggingface.co/akwiatkowski/Bielik-11B-v3.2-Heretic-GGUF
- Modelo base: https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct
- Checkpoint ungated usado: https://huggingface.co/cpral/Bielik-11B-v3.2-Instruct-ungated/tree/0e9c69dab5f1043f637424e562df645d952d6460
- Heretic 2.1.0: https://github.com/p-e-w/heretic
- llama.cpp b13572: https://github.com/ggml-org/llama.cpp/releases/tag/b13572
- Drafter DFlash2 Q8: https://huggingface.co/speakleash/Bielik-11B-v3.2-DFlash2-GGUF
- Release previo de referencia (polaco): https://huggingface.co/piotreknow02/Bielik-PL-11B-v3.0-Instruct-heretic
- Reproducibilidad del protocolo polaco: https://huggingface.co/piotreknow02/Bielik-PL-11B-v3.0-Instruct-heretic/blob/main/reproduce/config.toml
- Dataset harmful_behaviors_polish: https://huggingface.co/datasets/piotreknow02/harmful_behaviors_polish/tree/f918b1259cd83ad80ed640ff65d9fd76f93a60ec
- Dataset harmless_alpaca_polish: https://huggingface.co/datasets/piotreknow02/harmless_alpaca_polish/tree/f356c278abcd88d76abe27581088cbc12e856433
- Release previo de referencia (ingles): https://huggingface.co/gepardzik/Bielik-11B-v3.0-Instruct-heretic-MPOA
- Release previo 4.5B: https://huggingface.co/MassivDash/Bielik-4.5B-v3-heretic
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
