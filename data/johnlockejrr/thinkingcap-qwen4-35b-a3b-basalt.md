# johnlockejrr/ThinkingCap-Qwen4-35B-A3B-Basalt

## Resumen

ThinkingCap-Qwen4-35B-A3B-Basalt es un fichero de modelo cuantizado para Basalt, un motor de inferencia local para GPUs NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. Lo publica el usuario johnlockejrr y deriva de `bottlecapai/ThinkingCap-Qwen4-35B-A3B`, el finetune de BottleCap AI sobre `Qwen/Qwen4-35B-A3B` orientado a reducir el numero de tokens de salida en tareas de razonamiento y agenticas. El modelo base es un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, con capacidad de vision e imagen-texto-a-texto.

La propuesta central es la eficiencia de tokens: ThinkingCap mantiene la precision macro cerca del Qwen4 original (76,7 % frente a 77,9 %) recortando la salida en torno a un 29 % de media (del 19 % al 47 % segun el benchmark). Este pack empaqueta en un unico fichero de 34,4 GB los pesos, el tokenizador y protocolo de chat, la torre de vision, el drafter MTP propio del modelo y el drafter DFlash 2 de RadixArk, todo en formatos mixtos NVFP4, int8, FP8, Q8_0 e IQ4_NL.

Es relevante para quienes despliegan modelos grandes en una sola tarjeta Blackwell: el pack cabe en 32 GB con todos los expertos en GPU y, en tarjetas de 16 GB, mantiene en RAM del sistema los expertos que no entran. Requiere Basalt 0.7.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion GDN/QSA, hyper-connections (4 streams, rango 256) y torre de vision |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo); 256 expertos enrutados por capa, top 8 |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192); `--kv int8` reduce la cache |
| Tipos de cuantizacion | NVFP4 calibrado (expertos), int8 (proyecciones densas, cabecera de salida), FP8 E4M3 (hyper-connections), Q8_0 (embeddings, drafter), IQ4_NL (tabla n-gram por capa), Q2_0 (expertos del drafter MTP), BF16 (router, vision tower) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero unico autocontenido para el motor Basalt) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 35.000 millones de parametros totales, 3.000 millones activos por token, con 256 expertos enrutados por capa y top 8 activos. Incorpora atencion GDN y QSA, hyper-connections de 4 streams con rango 256, una torre de vision para entrada de imagen y video, y una cabeza MTP (multi-token prediction) propia de Qwen incluida en la release de ThinkingCap. El finetune de BottleCap AI se centra en "efficient thinking": reducir la longitud de las cadenas de razonamiento sin degradar la precision en tareas dificiles.

El pack Basalt no reentrena el modelo, sino que lo convierte a formatos cuantizados. Los expertos enrutados se almacenan en NVFP4 calibrado con estadisticas de entrada recogidas con vLLM sobre smoltalk, aya y sc2 (`--expert-stats`), redondeando columnas con feedback de error GPTQ y escala UE4M3 por bloque de 16 valores. Las proyecciones densas, GDN, QSA, expertos compartidos e indexer q/k van en int8 con una escala FP32 por fila; las hyper-connections en FP8 E4M3 con escala BF16. La tabla n-gram por capa se guarda en IQ4_NL y la cabecera de salida en int8. Se incluyen dos drafters para decodificacion especulativa: el MTP propio del modelo y DFlash 2 de RadixArk (bloque de 8, 7 tokens nuevos por pasada, desde capas 19, 23, 27, 31 y 35), con verificacion de tokens que garantiza salida identica en modo greedy con o sin drafting.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento configurable (`reasoning_effort`, por defecto `high` en la plantilla, `xhigh` en las tablas publicadas).
- Vision e imagen-texto-a-texto: procesa imagenes de hasta 16.384 tokens fusionados y video de 12.288 tokens por defecto (hasta 262.144 con `--video-max-tokens`).
- Codigo y tareas de ingenieria de software: SWE-bench Pro, Terminal-Bench y DeepSWE estan entre los benchmarks evaluados.
- Razonamiento cientifico y de dominio: GPQA-Diamond evaluado.
- Capacidades agenticas: τ²-bench y Terminal-Bench 2.1, con soporte de tool calling implicito en el protocolo de chat `qwen4`.
- Multilinguee limitado a ingles y chino.
- Decodificacion especulativa con dos drafters (MTP y DFlash 2) y salida bit a bit identica en greedy.
- Hasta 64 peticiones concurrentes en el motor Basalt.

## Casos de uso

- Razonamiento cientifico asistido: el modelo puede responder preguntas de nivel GPQA-Diamond con cadenas de pensamiento mas cortas (4.009 tokens frente a 7.617 del base), lo que reduce coste por consulta en entornos de investigacion con muchas iteraciones.
- Agentes de terminal y automatizacion de sistemas: Terminal-Bench 2.1 con 77.966 tokens de salida frente a 125.855 del base (38 % menos) lo hace adecuado para bucles agenticos largos donde el coste de tokens domina.
- Ingenieria de software en produccion: SWE-bench Pro con 84,31 % de precision y 50.393 tokens de salida permite integrarlo en pipelines de CI/CD para revision de parches y resolucion de issues con menor factura de inferencia.
- Atencion al cliente multimodal: la torre de vision y el contexto de hasta 1.048.576 tokens permiten conversaciones multi-turno con capturas de pantalla o documentos adjuntos.
- Analisis de video y documentos visuales: con hasta 262.144 tokens de video, sirve para resumir grabaciones o extraer informacion de material audiovisual en un solo pase.
- Despliegue local en una sola GPU Blackwell: cabe en 32 GB con todos los expertos en tarjeta, o en 16 GB con expertos en RAM, util para prototipado y entornos con requisitos de privacidad.
- Servicio de inferencia compatible con OpenAI/Anthropic: la API del motor Basalt permite sustituir endpoints en aplicaciones existentes sin reescribir clientes.

## Benchmarks y rendimiento

Los datos proceden de la model card de BottleCap AI (BF16, vLLM, `reasoning_effort=xhigh`, contexto limitado a 262.144, hardware H200/B300), no de mediciones de este pack Basalt.

| Benchmark | Precision base | Precision ThinkingCap | Tokens base (media) | Tokens ThinkingCap | Reduccion |
|---|---:|---:|---:|---:|---:|
| GPQA-Diamond | 86,99 % | 84,22 % | 7.617 | 4.009 | 47,4 % |
| RealWorldQA | 82,88 % | 82,14 % | 826 | 625 | 24,3 % |
| ERQA | 67,19 % | 67,05 % | 3.798 | 2.780 | 26,8 % |
| τ²-bench | 82,30 % | 82,40 % | 3.663 | 2.977 | 18,7 % |
| Terminal-Bench 2.1 | 84,83 % | 84,55 % | 125.855 | 77.966 | 38,1 % |
| SWE-bench Pro | 82,35 % | 84,31 % | 66.499 | 50.393 | 24,2 % |
| DeepSWE | 59,07 % | 52,21 % | 138.568 | 107.377 | 22,5 % |
| Media macro | 77,9 | 76,7 | 49.547 | 35.161 | 28,9 % |

No se han publicado resultados de benchmarks del pack Basalt cuantizado en la informacion disponible.

## Requisitos de hardware

- VRAM: el fichero ocupa 34,4 GB (32,0 GiB). En una tarjeta de 32 GB caben todos los expertos en GPU; en una de 16 GB los expertos que no entran se mantienen en RAM del sistema.
- GPU: exclusivamente NVIDIA Blackwell (sm_120), como la B200 o la RTX 50. No hay soporte indicado para arquitecturas anteriores.
- Consumer GPU: si, las Blackwell de consumo con 16 GB o mas, aceptando penalizacion por expertos en RAM en las de 16 GB.
- Despliegue: motor Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este pack.
- Concurrencia: hasta 64 peticiones simultaneas.
- Latencia y throughput: no disponibles. La decodificacion especulativa (DFlash 2 por defecto en una tarjeta, MTP en multi-tarjeta) reduce pasadas por token generado, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | 1.048.576 | 76,7 (BF16 origen) | Apache-2.0 | Pack Basalt en HF |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 77,9 (BF16) | no disponible | HF |
| ThinkingCap-Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | 76,7 | Apache-2.0 | HF |

La comparativa se limita a la familia Qwen4 porque la informacion proporcionada no incluye otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Solo funciona en GPUs NVIDIA Blackwell (sm_120) y con Basalt 0.7.0 o superior; no es portable a otros motores sin conversion.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La precision cae respecto al base: media macro de 76,7 frente a 77,9 (−1,25 pp), con caidas notables en DeepSWE (59,07 % a 52,21 %) y GPQA-Diamond (86,99 % a 84,22 %).
- Los benchmarks publicados corresponden al BF16 de origen, no al pack cuantizado; el impacto de NVFP4 e int8 en la calidad final no se ha medido aqui.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los drafters incluidos (DFlash 2 es Apache-2.0).
- El contexto por defecto es de 8.192 tokens; usar la ventana completa de 1.048.576 requiere configuracion explicita y probablemente `--kv int8` para gestionar la cache.
- En tarjetas de 16 GB, la dependencia de RAM del sistema para expertos puede degradar latencia y throughput de forma no medida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen4-35B-A3B-Basalt
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Blog de BottleCap AI: https://bottlecapai.com/post/thinkingcap-qwen4-35b-a3b/
- Web de BottleCap AI: https://www.bottlecapai.com/
