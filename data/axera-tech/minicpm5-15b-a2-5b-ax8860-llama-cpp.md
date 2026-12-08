# AXERA-TECH/MiniCPM5-15B-A2.5B-AX8860-llama.cpp

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por OpenBMB, del que AXERA-TECH publica en este repositorio una compilación específica para su NPU AX8860 ejecutada mediante un fork de llama.cpp. El checkpoint base cuenta con 15.002.569.600 parámetros totales, de los cuales solo 2.500 millones se activan por token, distribuidos en 160 expertos con 16 activos por token. Esta ficha se centra en la variante empaquetada por AXERA-TECH, que incluye pesos cuantizados, kernels de NPU y scripts de ejecución listos para el hardware AX8860.

El problema que resuelve esta publicación es la brecha entre un modelo MoE de gran tamaño y el despliegue en aceleradores de borde: el repositorio proporciona un GGUF con expertos en NVFP4 y el resto en FP8 (9,1 GB), junto con un binario de llama.cpp y kernels compilados para la NPU, de modo que el modelo se ejecuta íntegramente en el acelerador con un servidor compatible con la API de OpenAI. La ventana de contexto es configurable hasta 262.144 tokens, con un valor por defecto de 32.768.

Su relevancia ahora reside en que demuestra inferencia de un MoE de 15B en hardware de borde con velocidades de decodificación de 62 tokens/s en contextos cortos y 52 tokens/s a 4k, además de una recuperación correcta de información en prompts de casi 200.000 tokens. No obstante, la compilación está atada a un fork concreto de llama.cpp y al hardware AX8860, lo que limita su portabilidad.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 160 expertos, 16 activos por token |
| Parametros totales | 15.002.569.600 |
| Parametros activos | 2.500 millones (A2.5B) |
| Longitud de contexto | Hasta 262.144 tokens (por defecto 32.768) |
| Tipos de cuantizacion | Expertos en NVFP4 con tensores `.scale`; resto de pesos en FP8 |
| Idiomas soportados | No disponible (la model card no los enumera; el modelo base es multilingüe, pero no se confirma en esta ficha) |
| Licencia | No disponible |
| Formato de pesos | GGUF (`minicpm5-15b-nvfp4-fp8.gguf`, 9,1 GB) más pesos del lado NPU (`minicpm5-banks.bin`, 8,3 GB) |

## Arquitectura y entrenamiento

El checkpoint es un transformer con capas de mezcla de expertos: 160 expertos por capa y 16 activos por token, lo que da 2.500 millones de parámetros activos sobre 15.000 millones totales. La model card describe que la decodificación del modelo completo se ejecuta en un único kernel en la NPU, y que los expertos residen en NVFP4 mientras el resto de pesos se mantiene en FP8, leídos desde `kernels/minicpm5-banks.bin`. El contexto se asigna según el valor de `-c` solicitado, con un consumo de KV de 28 KiB por token (aproximadamente 0,9 GiB a 32.768 tokens y 7 GiB a 262.144).

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card sí indica que el modelo base es de tipo conversacional y que el servidor desactiva el modo de razonamiento por defecto, activable con `REASONING=on|auto` o por petición mediante `chat_template_kwargs.enable_thinking`. La compilación requiere un fork específico de llama.cpp (`ZHEQIUSHUI/llama.cpp`, rama `wip/mcpm15`), porque el GGUF con expertos NVFP4 y tensores `.scale` no se carga correctamente en el llama.cpp upstream.

## Capacidades

- Generación de texto conversacional en formato multi-turno, con memoria de conversación gestionada por el servidor.
- Modo de razonamiento opcional (etiquetas think) activable por petición o a nivel de servidor; desactivado por defecto.
- Servidor compatible con la API de OpenAI, lo que permite integrarlo con clientes y SDK existentes.
- Recuperación de información en contextos largos: la model card reporta acierto en pruebas de needle con prompts de 14.000, 60.000 y 199.768 tokens.
- Capacidad multilingüe: no confirmada explícitamente en la información disponible.
- Modelo exclusivamente de texto: no dispone de visión ni audio en este checkpoint.
- No se documenta soporte de tool calling ni de function calling en la model card.

## Casos de uso

- Asistente conversacional en el borde: el servidor compatible con OpenAI y la memoria multi-turno permiten desplegar un chatbot local en el dispositivo AX8860 sin depender de la nube, manteniendo la conversación en el propio hardware.
- Procesamiento de documentos largos: con hasta 262.144 tokens de contexto y recuperación verificada en prompts de casi 200.000 tokens, es adecuado para resumir o consultar manuales, informes y expedientes extensos en local.
- Análisis de registros y trazas: la ventana de contexto amplia permite introducir bloques grandes de logs o código y solicitar correlaciones o resúmenes, con la ventaja de que los datos no salen del dispositivo.
- Razonamiento asistido en entornos aislados: el modo de razonamiento activable por petición resulta útil para tareas de análisis paso a paso en despliegues sin conectividad.
- Generación de texto y redacción en aplicaciones embebidas: la velocidad de 62 tokens/s en contextos cortos hace viable la generación interactiva en un dispositivo de borde.
- Prototipado de pipelines con API OpenAI: al exponer un endpoint compatible, se puede sustituir un backend remoto por el AX8860 local para pruebas de integración con latencias conocidas (1,24 s para un prompt de 3.908 tokens).

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks académicos (MMLU, HumanEval, GSM8K), pero sí mediciones de rendimiento y perplejidad en el hardware objetivo.

| Metrica | Valor |
|---|---|
| Decodificación, contexto corto | 62 tokens/s |
| Decodificación a 2k de contexto | 57 tokens/s |
| Decodificación a 4k de contexto | 52 tokens/s |
| Decodificación a 14k de contexto (`-c 20480`) | 35,0 tokens/s |
| Decodificación a 60k de contexto (`-c 65536`) | 14,9 tokens/s |
| Decodificación a 199.768 tokens (`-c 262144`) | 5,4 tokens/s |
| Prompt de 3.908 tokens | 1,24 s (unos 3.150 tokens/s) |
| Prompt de 1.963 tokens | 0,59 s |
| Prompt de 14.000 tokens | 6,85 s |
| Prompt de 60.000 tokens | 81 s |
| Prompt de 199.768 tokens | 803 s |
| Perplejidad en chino (conjunto interno), placa | 11,45 a `-c 256`; 11,35 a `-c 2048`; 17,11 a `-c 4096`; 16,68 a `-c 16384` |
| Perplejidad en chino, misma CPU con los mismos pesos | 11,37; 11,39; 17,12; 16,65 en los mismos ajustes |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU AXERA AX8860 obligatoria; verificado sobre el SDK V0.9.0. El modelo no se ejecuta en este formato en GPU convencionales.
- Memoria: el GGUF de pesos ocupa 9,1 GB y los pesos del lado NPU (`minicpm5-banks.bin`) 8,3 GB; el KV cache añade 28 KiB por token (unos 0,9 GiB a 32.768 y 7 GiB a 262.144).
- El runtime ocupa los 4 núcleos de la NPU y el servidor se ejecuta con `-np 1`.
- Tiempo de primera carga: aproximadamente 45 segundos.
- Despliegue mediante los scripts incluidos: `sh run.sh` para texto o chat, `sh run.sh -s 8080` para servidor, y `CTX=262144 sh run.sh -s 8080` para contexto máximo.
- No se documenta compatibilidad con vLLM, Ollama o TGI; el único backend soportado es el fork de llama.cpp incluido.
- Latencia y throughput: ver la tabla de benchmarks (62 tokens/s en decodificación corta, 5,4 tokens/s a 199.768 tokens de contexto).

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (esta compilación) | 15B / 2,5B | 262.144 | No disponible | Solo hardware AX8860 con fork de llama.cpp |
| MiniCPM5-15B-A2.5B (checkpoint base) | 15B / 2,5B | No disponible en esta ficha | No disponible | Pesos originales del modelo base; no se detalla en la información disponible |
| Alternativas MoE de tamaño similar | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La licencia no está indicada en el repositorio; no se puede confirmar el uso comercial sin consultar la ficha del modelo base.
- El GGUF solo se carga correctamente con el fork `ZHEQIUSHUI/llama.cpp` (rama `wip/mcpm15`); el llama.cpp upstream no lo soporta.
- Dependencia total del hardware AX8860: no es portable a GPU convencionales en este formato.
- La salida en la placa no es determinista bit a bit entre ejecuciones; incluso con `temperature 0` una continuación larga puede divergir tras varias frases, lo que desaconseja su uso en aplicaciones que exijan reproducibilidad exacta.
- Modelo exclusivamente de texto; no cubre tareas de visión o audio.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines de automatización complejos.
- El rendimiento decae con el contexto: de 62 a 5,4 tokens/s entre contexto corto y 199.768 tokens, y el prompt de 199.768 tokens tarda 803 s en procesarse.
- Riesgo de alucinación no cuantificado en la información disponible; la model card solo reporta perplejidad y pruebas de recuperación, no evaluaciones de veracidad.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/MiniCPM5-15B-A2.5B-AX8860-llama.cpp
- Fork de llama.cpp utilizado: https://github.com/ZHEQIUSHUI/llama.cpp (rama `wip/mcpm15`, commit `44771f1fe`)
- Modelo base MiniCPM5-15B-A2.5B (OpenBMB): no disponible en la información proporcionada
- Paper, blog o demo oficiales: no disponible en la información proporcionada
