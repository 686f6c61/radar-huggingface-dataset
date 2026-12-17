# loetmacht/Qwen4-35B-A3B-Unbound-Calib-Basalt-NVFP4-Q8PLE

## Resumen

Qwen4-35B-A3B-Unbound-Calib-Basalt-NVFP4-Q8PLE es un empaquetado (pack) en formato Basalt de un modelo Qwen4 de 35.000 millones de parametros totales con 3.000 millones activos (arquitectura MoE, por el sufijo A3B), derivado de la variante "Unbound" sin censura de la familia Qwen4. Lo publica el usuario loetmacht como una mezcla (splice) de dos packs previos: los expertos calibrados con GPTQ-NVFP4 y cuantizacion MXFP8L6-Q8D de sandpies, y la tabla completa de n-gramas (PLE, `per_layer_token_embd.weight`) en Q8_0 proveniente de nokeepai.

El objetivo del pack es combinar lo mejor de ambos orígenes sin recuantizar ningun experto: mantiene byte a byte los 17 bloques restantes del pack objetivo (expertos calibrados, `dense`, `hc8`, `head`, drafter DFlash2, torre de vision, MTP y tokenizador) y solo sustituye la tabla n-gram por su version Q8_0, de mayor fidelidad que la IQ4_NL original. El resultado es un fichero de 49.043.252.228 bytes con 19 secciones, pensado para inferencia en GPUs Blackwell con decodificacion especulativa y contexto de hasta 262.144 tokens.

Es relevante porque muestra una practica emergente: packs de cuantizacion hibrida (NVFP4 para expertos, Q8_0 para tablas de embeddings PLE) que permiten ejecutar modelos MoE grandes en tarjetas de consumo mediante streaming de expertos desde RAM, manteniendo verificacion criptografica de procedencia entre packs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, variante Qwen4_moe) con tabla PLE (per-layer embeddings) de n-gramas, torre de vision y drafter DFlash2 |
| Parametros totales | 35B (segun nomenclatura Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | Hasta 262.144 tokens (segun comando de ejemplo `--max-context 262144`) |
| Tipos de cuantizacion | Expertos GPTQ-NVFP4 con calibracion; bloque `dense` en Q8_0; tabla PLE en Q8_0; `hc8` y `head` en formatos propios del pack; MXFP8L6-Q8D en el origen calibrado |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (pack propietario de 19 secciones; no GGUF ni safetensors directos) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un modelo Qwen4 MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, equipado con una tabla de n-gramas PLE (`per_layer_token_embd.weight`) de forma `[128, 160003584]`, es decir, 128 filas por 160 millones de entradas de vocabulario/contexto. El pack incluye ademas una torre de vision (pipeline `image-text-to-text`), un modulo MTP (multi-token prediction) y un drafter DFlash2 para decodificacion especulativa. El origen es la variante "Unbound", una version sin censura de Qwen4-35B-A3B.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF/DPO en la informacion proporcionada. El proceso de construccion del pack si esta documentado: se parte del pack objetivo `Qwen4-35B-A3B-Unbound-v1.4-GPTQ-NVFP4-MXFP8L6-Q8D-DFlash2-v073.basalt` (38.811.406.159 B, sha256 `8660b5cb...4100bf`) y se sustituye unicamente el ultimo tensor de la seccion `gguf` por la tabla Q8_0 del pack fuente `Qwen4-35B-A3B-Unbound-NVFP4-PLE-Q8_0.basalt` (44.624.659.119 B, sha256 `c0021c45...47f5b75`). La seccion `gguf` pasa de 14.903.988.224 B a 25.144.217.600 B, y la tabla de IQ4_NL (11.520.258.048 B) a Q8_0 (21.760.487.424 B). Ambos packs comparten la misma revision de checkpoint (`meta.checkpoint.config_sha256` identico y 33 shards con huellas identicas), lo que garantiza que la tabla es funcion del mismo checkpoint. La regla de conversion registrada es "bloques Q8_0 de 32 (redondeo de referencia ggml) a partir de los valores almacenados".

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B totales / 3B activos.
- Procesamiento de imagen y texto (`image-text-to-text`): la torre de vision esta incluida en el pack.
- Decodificacion especulativa mediante el drafter DFlash2 incluido, con opcion `--drafter dflash2`.
- Prediccion multi-token (MTP) integrada.
- Contexto largo de hasta 262.144 tokens con KV cache en int8 (`--kv int8`).
- Modo "Unbound" sin censura, orientado a respuestas sin filtros de contenido.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Thinking mode explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 35B en GPU de consumo: con `--ple-io ram` la tabla PLE se fija en unos 20,3 GiB de RAM y los expertos se transmiten desde RAM, permitiendo ejecutar el modelo en tarjetas de 16 GB (segun la propia model card). Util para desarrolladores que quieren un modelo grande sin servidor dedicado.
- Analisis de documentos e imagenes de gran extension: el contexto de 262.144 tokens y la torre de vision permiten pasar manuales, capturas o PDFs largos y hacer preguntas sobre ellos en una sola pasada.
- Generacion de codigo asistida con contexto de repositorio completo: el contexto largo y la decodificacion especulativa reducen la latencia en tareas de autocompletado sobre ficheros grandes.
- Investigacion sobre cuantizacion hibrida: el pack sirve como caso de estudio reproducible de mezcla de cuantizaciones (NVFP4 calibrado + Q8_0 PLE) con verificacion sha256 de procedencia entre packs.
- Despliegue en entornos con GPU Blackwell: el formato NVFP4 esta orientado a las unidades de cuantizacion de Blackwell, por lo que es adecuado para servidores con esa generacion de GPU.
- Evaluacion de modelos sin censura: la variante Unbound permite estudiar el comportamiento de modelos sin alineacion restrictiva en tareas de red teaming o analisis de sesgos, siempre bajo la licencia Apache-2.0.
- Prototipado de pipelines multimodal con decodificacion especulativa: el drafter DFlash2 y MTP permiten medir el impacto de la especulacion en throughput sobre un MoE real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del pack en disco: 49.043.252.228 B (aproximadamente 45,7 GiB).
- RAM para la tabla PLE con `--ple-io ram`: aproximadamente 20,3 GiB (frente a 10,73 GiB con la tabla IQ4_NL original).
- VRAM: no se indica un minimo explicito; la model card menciona que "en una tarjeta de 16 GB los expertos siguen transmitiendose desde RAM", lo que implica que 16 GB de VRAM son suficientes con streaming de expertos.
- GPU recomendadas: GPUs Blackwell para aprovechar NVFP4; el drafter DFlash2 y la cuantizacion int8 de KV son opciones del runtime Basalt.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con streaming de expertos desde RAM (segun la model card).
- Opciones de despliegue: runtime Basalt (`basalt serve ... --drafter dflash2 --kv int8 --ple-io ram --max-context 262144 --vision dynamic`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| loetmacht/Qwen4-35B-A3B-Unbound-Calib-Basalt-NVFP4-Q8PLE (este) | 35B totales / 3B activos | 262.144 | Basalt (19 secciones) | Apache-2.0 | Expertos GPTQ-NVFP4 calibrados + tabla PLE Q8_0; 49,0 GB |
| sandpies/Qwen4-35B-A3B-Unbound-Calib-NVFP4-Basalt | 35B / 3B | no disponible | Basalt | Apache-2.0 | Pack objetivo: expertos calibrados, tabla IQ4_NL; 38,8 GB |
| nokeepai/Qwen4-35B-A3B-Unbound-Basalt | 35B / 3B | no disponible | Basalt | Apache-2.0 | Pack fuente de la tabla PLE Q8_0; 44,6 GB |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible | Apache-2.0 | Modelo base oficial de la familia Qwen4 |

## Limitaciones y advertencias

- El pack es una mezcla no oficial: ninguno de los autores de los packs de origen (sandpies, nokeepai) respalda esta combinacion, segun la propia model card.
- La tabla PLE Q8_0 consume aproximadamente 20,3 GiB de RAM con `--ple-io ram`, lo que eleva el requisito de memoria del sistema frente al pack original (10,73 GiB).
- El formato Basalt es propietario del runtime homonimo; no hay conversion documentada a GGUF, safetensors ni otros formatos, lo que limita la portabilidad a vLLM, llama.cpp u Ollama.
- La variante "Unbound" esta sin censura: puede generar contenido sensible o inapropiado y no se ha documentado ninguna evaluacion de seguridad.
- No hay informacion sobre idiomas soportados ni sobre sesgos conocidos.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa del impacto de la sustitucion de la tabla PLE en la calidad.
- Aunque la licencia es Apache-2.0, el uso comercial debe verificar el cumplimiento de las condiciones de atribucion de los packs derivados.
- El modelo base Qwen4 y los packs de origen no tienen fecha de publicacion en la informacion disponible; el pack se creo el 2026-12-14 y tiene 102 descargas y 0 likes, por lo que su validacion comunitaria es minima.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/loetmacht/Qwen4-35B-A3B-Unbound-Calib-Basalt-NVFP4-Q8PLE
- Pack objetivo (expertos calibrados): https://huggingface.co/sandpies/Qwen4-35B-A3B-Unbound-Calib-NVFP4-Basalt
- Pack fuente (tabla PLE Q8_0): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Unbound de nokeepai: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
