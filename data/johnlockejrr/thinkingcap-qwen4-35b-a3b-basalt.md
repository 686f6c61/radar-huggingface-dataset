# johnlockejrr/ThinkingCap-Qwen4-35B-A3B-Basalt

## Resumen

ThinkingCap-Qwen4-35B-A3B-Basalt es un empaquetado cuantizado en un unico archivo del modelo ThinkingCap-Qwen4-35B-A3B, un fine-tune de BottleCap AI sobre Qwen4-35B-A3B de Qwen orientado a razonamiento eficiente en tokens. El paquete lo distribuye johnlockejrr en formato Basalt, el motor de inferencia local para GPUs NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. El modelo combina arquitectura MoE de 35B parametros totales y 3B activos, torre de vision y soporte de contexto de hasta 1.048.576 tokens.

Su relevancia radica en dos ejes: reduce el numero de tokens de salida en aproximadamente un 29% de media respecto al Qwen4 base manteniendo una precision macro de 76,7 frente a 77,9, y empaqueta todos los pesos en un solo fichero de 34,4 GB con expertos en NVFP4 calibrados, proyecciones densas en int8 y dos drafters de decodificacion especulativa (MTP propio y DFlash 2 de RadixArk). Esto permite ejecutar el modelo en una sola tarjeta Blackwell de 32 GB, o de 16 GB con los expertos restantes en RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con atencion, GDN, QSA, expertos enrutados y expertos compartidos), vision-language, con MTP y drafter DFlash 2 |
| Parametros totales | 35B |
| Parametros activos | 3B (8 expertos enrutados de 256 por capa, top-8) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | Expertos NVFP4 calibrados, tabla n-gram IQ4_NL, proyecciones densas int8, cabeza de salida int8, filas hyper-connection FP8, drafter cuantizado |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (unico archivo de 34,4 GB / 32,0 GiB) |

## Arquitectura y entrenamiento

El modelo es un MoE derivado de Qwen4-35B-A3B con 35B parametros totales y 3B activos, 256 expertos enrutados por capa con top-8, y capas de atencion junto con GDN, QSA y expertos compartidos. Incluye una torre de vision que admite imagenes de hasta 16.384 tokens fusionados y video de 12.288 tokens por defecto (configurable hasta 262.144). ThinkingCap es un fine-tune de BottleCap AI sobre el Qwen4-35B-A3B base que reduce el numero de tokens de razonamiento emitidos manteniendo la precision en tareas agenticas y desafiantes.

El empaquetado Basalt aplica una receta de conversion en cuatro pasos: recogida de estadisticas de entrada de expertos con vLLM sobre smoltalk, aya y sc2; cuantizacion NVFP4 de expertos con GPTQ error feedback y escalas UE4M3; proyecciones densas y cabeza de salida en int8; filas hyper-connection en FP8. Incorpora dos drafters de decodificacion especulativa: el MTP propio del modelo y DFlash 2 de RadixArk (bloques de 8, 7 tokens nuevos por pasada, desde las capas 19, 23, 27, 31 y 35), con verificacion de tokens borrador que garantiza salida identica bit a bit en modo greedy.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (`reasoning_effort`, por defecto `high` en la plantilla de chat, `xhigh` en las tablas publicadas).
- Razonamiento eficiente en tokens: reduce la salida un 29% de media respecto al Qwen4 base.
- Codigo y tareas de ingenieria de software (SWE-bench Pro, Terminal-Bench 2.1, DeepSWE en las tablas del autor).
- Vision-language: entrada de imagen y video con hasta 16.384 y 12.288 tokens respectivamente.
- Tool calling y uso agentico (τ²-bench reportado).
- Capacidades multilingues en ingles y chino.
- Decodificacion especulativa con MTP y DFlash 2 sin perdida de fidelidad en greedy.
- Contexto extenso de hasta 1.048.576 tokens con cache KV cuantizable en int8 (`--kv int8`).
- Servidor local con API compatible con OpenAI y Anthropic, hasta 64 peticiones concurrentes.

## Casos de uso

- Agentes de codigo en local: el modelo puede ejecutar tareas de SWE-bench Pro y Terminal-Bench 2.1 con un 24-38% menos de tokens de salida, lo que abarata y acelera bucles agenticos de varios pasos en una sola GPU Blackwell.
- Atencion al cliente automatizada: con 1.048.576 tokens de contexto y tool calling, puede mantener conversaciones multi-turno largas y consultar sistemas externos sin perder el hilo.
- Analisis de documentos con imagenes: la torre de vision con hasta 16.384 tokens fusionados permite procesar capturas, diagramas y paginas escaneadas junto con texto.
- Procesamiento de video local: el soporte de video (12.288 tokens por defecto, hasta 262.144) habilita resumenes y preguntas sobre clips sin salir del equipo.
- Razonamiento cientifico y matematico: GPQA-Diamond al 84,22% con un 47,4% menos de tokens que el base lo hace adecuado para evaluaciones y asistencia tecnica con presupuesto de salida ajustado.
- Despliegue en estaciones de trabajo con 16 GB: los expertos que no caben permanecen en RAM del sistema, permitiendo ejecutar un MoE de 35B en tarjetas consumer Blackwell.
- Servicio multi-cliente: hasta 64 peticiones concurrentes con API compatible con OpenAI y Anthropic facilitan integrarlo como backend de aplicaciones existentes.

## Benchmarks y rendimiento

Los datos proceden de la model card de BottleCap AI en BF16 con vLLM (`reasoning_effort=xhigh`, contexto limitado a 262.144, MTP con 3 borradores, hardware H200/B300) y no son mediciones del paquete Basalt.

| Benchmark | Precisión base | Precisión ThinkingCap | Tokens base (media) | Tokens ThinkingCap | Reducción |
|---|---:|---:|---:|---:|---:|
| GPQA-Diamond | 86,99% | 84,22% | 7.617 | 4.009 | 47,4% |
| RealWorldQA | 82,88% | 82,14% | 826 | 625 | 24,3% |
| ERQA | 67,19% | 67,05% | 3.798 | 2.780 | 26,8% |
| τ²-bench | 82,30% | 82,40% | 3.663 | 2.977 | 18,7% |
| Terminal-Bench 2.1 | 84,83% | 84,55% | 125.855 | 77.966 | 38,1% |
| SWE-bench Pro | 82,35% | 84,31% | 66.499 | 50.393 | 24,2% |
| DeepSWE | 59,07% | 52,21% | 138.568 | 107.377 | 22,5% |
| Media macro | 77,9 | 76,7 | 49.547 | 35.161 | 28,9% |

## Requisitos de hardware

- GPU: una tarjeta NVIDIA Blackwell (sm_120). Con 32 GB todos los expertos caben en VRAM; con 16 GB los expertos que no caben permanecen en RAM del sistema.
- VRAM estimada: el fichero ocupa 34,4 GB (32,0 GiB); en tarjetas de 16 GB se requiere RAM del sistema adicional para los expertos desplazados.
- Motor: Basalt 0.7.0 o superior; no se mencionan otros motores (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Concurrencia: hasta 64 peticiones simultaneas.
- Cache KV: opcion `--kv int8` para reducir su tamano.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión macro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | 262.144 en las evaluaciones publicadas | 76,7 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 77,9 | no disponible | Hugging Face |
| ThinkingCap-Qwen4-35B-A3B-Basalt (este) | 35B totales / 3B activos | hasta 1.048.576 | no disponible (no medido en el paquete) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo funciona con Basalt 0.7.0 o superior y GPUs NVIDIA Blackwell (sm_120); no es portable a otros motores o arquitecturas sin conversion.
- Los benchmarks publicados corresponden al modelo BF16 en vLLM, no al paquete Basalt; el rendimiento real del empaquetado no esta medido en la informacion disponible.
- En DeepSWE la precision cae de 59,07% a 52,21% (-6,86 pp), una perdida notable frente a la media.
- Idiomas limitados a ingles y chino; no se declara soporte para castellano.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion disponible.
- En tarjetas de 16 GB, los expertos en RAM del sistema degradan la latencia de forma no cuantificada.
- El contexto por defecto es de 8.192 tokens; usar ventanas mayores requiere `--max-context` y aumenta el consumo de cache KV.
- La decodificacion especulativa solo mantiene fidelidad bit a bit en modo greedy; con muestreo los borradores verificados siguen siendo del modelo, pero no hay garantia de igualdad bit a bit.
- Aunque la licencia es Apache-2.0, el modelo base y los drafters tienen sus propias condiciones que conviene revisar antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen4-35B-A3B-Basalt
- Modelo base ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Blog de BottleCap AI: https://bottlecapai.com/post/thinkingcap-qwen4-35b-a3b/
- Web de BottleCap AI: https://www.bottlecapai.com/
- Ko-fi del autor del paquete: https://ko-fi.com/johnlockejrr
