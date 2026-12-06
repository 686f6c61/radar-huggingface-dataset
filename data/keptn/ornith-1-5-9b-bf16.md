# keptn/ornith-1.5-9b-bf16

## Resumen

Ornith 1.5 9B es un modelo denso de 9.000 millones de parametros orientado a razonamiento, codigo y tareas de agente, desarrollado por el equipo Ornith y construido sobre Qwen3.5 (licencia Apache 2.0). Esta ficha concreta, `keptn/ornith-1.5-9b-bf16`, no es el modelo original en formato Hugging Face, sino una conversion empaquetada en un unico fichero de 16,60 GiB en formato propietario `.rad` para el motor de inferencia radiance 2.0, optimizado para GPUs AMD RDNA4.

La relevancia de esta publicacion es de infraestructura: permite servir un modelo multimodal (texto e imagen) de 9B con 262.144 tokens de contexto en una sola tarjeta de 32 GB (probado en Radeon AI PRO R9700), con pesos en bf16, `lm_head` cuantizado a int8 y cache KV en i8. El autor reporta 33,6-33,7 tokens por segundo en una tarjeta con decodificacion greedy y sin especulacion.

Al tratarse de una conversion y no del modelo base, las capacidades, el entrenamiento y los benchmarks de calidad del modelo original no se detallan en esta model card; los datos disponibles se centran en fidelidad numerica frente al original bf16, consumo de memoria y rendimiento del motor radiance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Qwen3.5, segun creditos del autor); multimodal texto-imagen |
| Parametros totales | 9B (segun denominacion del modelo) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Pesos bf16; `lm_head` int8 con una escala bf16 por cada 128 pesos; activaciones bf16; cache KV i8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (formato propietario de radiance 2.0.0 o superior); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo subyacente, `ornith-ai/Ornith-1.5-9B`, es un transformer denso de 9B construido sobre Qwen3.5, con soporte de entrada de texto e imagen y modo de razonamiento (thinking) activado por defecto. La model card no aporta informacion sobre el volumen de datos de entrenamiento, la composicion del corpus ni el uso de RLHF o DPO.

La contribucion tecnica de esta publicacion es el empaquetado para radiance: pesos bf16 sin alterar respecto al original, `lm_head` en int8 con escalas por bloque de 128 pesos y cache KV en i8. La version 2.0 (15 de noviembre de 2026) sustituye el `lm_head` en FP8 por bloques de 128x128 de la version 1.0, porque radiance 2.0 no sirve esos bloques FP8. El fichero no incluye cabecera de borrador (draft head), por lo que no hay decodificacion especulativa; para ello el autor remite a `keptn/ornith-1.5-9b-iq8r`.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, activado por defecto y desactivable por peticion mediante `chat_template_kwargs` con `enable_thinking: false`.
- Generacion de codigo, con ajustes de muestreo especificos recomendados por el autor (temperatura 0,6 y penalizacion de presencia 0).
- Entrada de imagen ademas de texto (pipeline `image-text-to-text`).
- Flujos de agente y razonamiento multi-paso, segun la descripcion del autor ("tuned for coding and agent work").
- Contexto largo de hasta 262.144 tokens, con soporte de hasta 8 secuencias concurrentes en la configuracion de referencia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en produccion: con temperatura 0,6 y penalizacion de presencia 0, el modelo puede integrarse en pipelines de revision o generacion de codigo; el autor lo describe como ajustado para coding y trabajo de agente.
- Agentes con contexto largo: la ventana de 262.144 tokens y el soporte de 8 secuencias permiten mantener sesiones extensas con historial de herramientas y documentos, con hasta 3,9 sesiones de longitud completa en una sola tarjeta.
- Analisis de documentos e imagenes: al aceptar entradas de imagen y texto, sirve para extraer informacion de capturas, diagramas o documentos escaneados combinados con instrucciones textuales.
- Razonamiento multi-paso con thinking: tareas que requieren cadenas de razonamiento largas pueden usar el modo thinking por defecto; el autor advierte que las tareas dificiles pueden superar los 32k tokens de salida.
- Despliegue on-premise en hardware AMD: pensado para equipos con una o dos Radeon AI PRO R9700 que quieran servir un 9B multimodal sin depender de CUDA, usando radiance 2.0.0 sobre ROCm.
- Evaluacion de fidelidad de cuantizacion: el fichero sirve como referencia bf16 para comparar variantes cuantizadas (por ejemplo, `keptn/ornith-1.5-9b-iq8r`) mediante la metrica `--kld-ref` de radiance sobre MT-Bench.
- Procesamiento por lotes moderado: con `max-num-seqs: 8` y `max-num-batched-tokens: 2048`, es adecuado para cargas de varias peticiones concurrentes en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo reporta fidelidad frente al original bf16 y velocidad del motor:

| Metrica | Este fichero | keptn/ornith-1.5-9b-iq8r |
|---|---|---|
| KL media (MT-Bench, 42.305 tokens de respuesta) | 0,00017 | 0,00067 |
| KL percentil 99 | 0,0017 | 0,0068 |
| Token top identico | 99,6% | 99,2% |
| Ratio de perplejidad | x1,000 | x1,000 |

| Medicion | Valor |
|---|---|
| Velocidad (1 tarjeta, i8 KV, greedy, sin especulacion) | 33,6 y 33,7 tokens/s en dos prompts cortos |
| Cache KV a 262.144 tokens y 8 secuencias, 1 tarjeta | 16,22 GiB; 1.030.096 tokens de contexto en total; 3,9 sesiones completas |
| Cache KV a 262.144 tokens y 8 secuencias, 2 tarjetas | 16,32 GiB por tarjeta; 2.097.200 tokens en total; 8,0 sesiones completas |

## Requisitos de hardware

- VRAM: el fichero ocupa 16,60 GiB; con cache KV i8 a contexto maximo y 8 secuencias se necesitan aproximadamente 16,22 GiB adicionales en una tarjeta, lo que exige 32 GB por GPU en la configuracion probada.
- GPU probadas: una y dos Radeon AI PRO R9700 (RDNA4). Cuatro tarjetas no estan probadas en radiance 2.0.
- GPUs consumer: no disponible; el autor no reporta pruebas en tarjetas consumer y el requisito de 32 GB por tarjeta descarta la mayoria de GPUs de consumo.
- Despliegue: exclusivamente mediante radiance 2.0.0 o superior (imagen Docker `stilldeadcode/radiance:2.0.0`), sobre ROCm. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este fichero.
- Paralelismo: `tp: 1` por defecto; `tp: 2` o `tp: 4` con `p2p: on` para varias tarjetas.
- Latencia y throughput: 33,6-33,7 tokens/s en una tarjeta, greedy, sin especulacion; medicion con solo dos prompts cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| keptn/ornith-1.5-9b-bf16 | 9B denso | 262.144 | `.rad`, radiance 2.0 | MIT | Sin especulacion; referencia bf16 |
| keptn/ornith-1.5-9b-iq8r | 9B denso | no disponible | `.rad`, radiance | MIT | Cuantizado i8, incluye draft head para especulacion; peor fidelidad KL |
| ornith-ai/Ornith-1.5-9B | 9B denso | no disponible | Hugging Face (transformers) | MIT | Modelo base original; usado como referencia bf16 con fp32 |

No se dispone de datos de benchmarks para comparar con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- Este fichero no incluye especulacion; para decodificacion especulativa hay que usar la variante iq8r.
- La velocidad solo se ha comprobado con dos prompts cortos y BetterBench no se ha ejecutado en radiance 2.0.
- La configuracion de cuatro tarjetas no esta probada en radiance 2.0.
- Las imagenes no se han comparado con HF transformers en esta version, por lo que la fidelidad multimodal no esta verificada.
- Con thinking activado, las tareas dificiles pueden requerir mas de 32k tokens de salida.
- El formato `.rad` es propietario y solo lo sirve radiance; no es portable a otros motores sin conversion.
- No hay informacion publicada sobre sesgos, tasa de alucinacion ni cobertura idiomatica en la model card.
- Licencia MIT, que permite uso comercial; conviene revisar el fichero `LICENSE` heredado del repositorio de Ornith.
- El modelo base se apoya en Qwen3.5 (Apache 2.0); verificar el cumplimiento de ambas licencias en despliegues derivados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/ornith-1.5-9b-bf16
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante cuantizada con especulacion: https://huggingface.co/keptn/ornith-1.5-9b-iq8r
- Repositorio del modelo Ornith: https://github.com/ornith-ai/Ornith-1
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guia Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
- Dataset MT-Bench: https://huggingface.co/datasets/lmsys/mt_bench_human_judgments
