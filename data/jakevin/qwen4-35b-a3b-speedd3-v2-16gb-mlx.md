# Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX

## Resumen

Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX es una distribucion cuantizada y optimizada del modelo Qwen4-35B-A3B (variante Instruct original) publicada por el usuario Jakevin. Se trata de una compilacion para Apple Silicon que combina tres tecnicas de compresion y aceleracion (streaming de la tabla PLE desde SSD, decodificacion especulativa MTP nativa a 3 bits y cuantizacion mixta 4/3/2 bits de los expertos MoE con rotacion Walsh-Hadamard) para reducir el peso del modelo de 20,65 GB a 15,85 GB manteniendo la precision BF16 de la tabla PLE original.

El modelo base es un Mixture-of-Experts de 35.037.607.040 parametros totales, del que este repositorio empaqueta una version comprimida en formato MLX (safetensors) de 15,8 GB. La propuesta del autor es ejecutar un modelo de 35B en equipos Apple con 16 GB de RAM unificada, algo que en su forma BF16 original no cabria en esa memoria.

Es relevante porque demuestra tecnicas agresivas de cuantizacion (2 bits en la mayoria de capas MoE, con rotacion Hadamard para mitigar el error) y decodificacion especulativa con verificacion sin perdida, con benchmarks medidos en un Apple M4 Pro de 64 GB. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y requiere un script de ejecucion propio en lugar de `mlx_lm.load()`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con tabla PLE y cabeza MTP de decodificacion especulativa |
| Parametros totales | 35.037.607.040 |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 4/3/2 bits en expertos MoE; PLE en BF16 via streaming SSD; MTP a 3 bits; LoRA densa de recuperacion |
| Idiomas soportados | no disponible (la model card menciona soporte de chino tradicional con `--tw-lock` y evaluaciones en ingles y chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), mas fichero `mtp_3bit.safetensors` de 384,44 MB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos. Sobre el, el autor aplica tres capas de optimizacion. La primera (P0) evita mantener en memoria unificada la tabla PLE cuantizada a 3 bits (8,96 GB) y en su lugar transmite los pesos BF16 originales desde SSD mediante `os.pread` con `F_NOCACHE`, recuperando la precision exacta de la tabla PLE a coste de 0 GB de RAM y ~41 GB de disco. La segunda (P1) incorpora la cabeza nativa de prediccion multi-token (MTP) de una capa, cuantizada a 3 bits, para decodificacion especulativa con verificacion greedy sin perdida (10/10 prompts verificados). La tercera (P2) comprime los expertos enrutados con cuantizacion mixta (capas 0-3 y 36-39 a 4 bits; capas 4-9 y 30-35 a 3 bits; capas 10-29 a 2 bits con rotacion Walsh-Hadamard de bloque 128) y recupera calidad mediante destilacion proximal KL Top-64 sobre envoltorios LoRA densos congelados de rango 10 y solo 26,64 MB.

No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es la combinacion de streaming de pesos desde disco, rotacion Hadamard para cuantizacion de baja precision y decodificacion especulativa MTP con verificacion sin perdida, todo empaquetado en un script autonomo `run_speed_d3_v2.py`.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B (Instruct original).
- Razonamiento STEM y respuesta a preguntas de opcion multiple (evaluado en MMLU-STEM y ARC-Challenge).
- Decodificacion especulativa con la cabeza MTP nativa (aceleracion de 1,199x a 1,264x segun `n_max`).
- Bloqueo de chino simplificado mediante `--tw-lock`, enmascarando 27.835 tokens estrictamente simplificados en GPU para forzar salida en chino tradicional.
- Capacidades de vision: la model card de la familia indica variantes GGUF con vision (`mmproj`), pero esta variante MLX figura como "No (Text + MTP)" en la tabla de la familia.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles de forma explicita; la model card menciona evaluaciones en ingles y chino.

## Casos de uso

- Inferencia local en Apple Silicon con 16 GB de RAM unificada: el modelo permite ejecutar un MoE de 35B en un Mac de 16 GB gracias al streaming de la tabla PLE desde SSD y a la cuantizacion mixta, un escenario que en BF16 requeriria mas de 20 GB de memoria unificada.
- Generacion de texto interactiva en portatiles Apple: con decodificacion especulativa MTP a `n_max=2` se alcanzan 47,99 tok/s en un M4 Pro, adecuado para asistentes de escritura y chat en local.
- Razonamiento STEM y resolucion de preguntas tecnicas: los 76,5% en MMLU-STEM (200) y 93,5% en ARC-Challenge (200) lo hacen util para tutoria tecnica y respuesta a preguntas cientificas en entornos sin conexion.
- Procesamiento de texto en chino tradicional: el flag `--tw-lock` permite generar contenido exclusivamente en caracteres tradicionales, util para localizacion editorial en Taiwan o Hong Kong.
- Prototipado e investigacion de tecnicas de cuantizacion: el repositorio sirve como referencia reproducible de cuantizacion mixta con rotacion Hadamard, streaming de pesos y decodificacion especulativa MTP.
- Evaluacion de modelos en hardware de consumo: permite medir perplexity y benchmarks de un modelo 35B en un equipo de sobremesa Apple sin GPU dedicada, con metricas documentadas (WikiText-2 PPL 7,4894, MC-400 85,00%).
- Despliegue de bajo consumo energetico en estaciones de trabajo Mac: al no requerir GPU NVIDIA, encaja en flujos de trabajo de oficina o laboratorio con hardware Apple existente.

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple M4 Pro de 64 GB:

| Metrica | PTQ compacto (pre-destilacion) | Speed-D3 v2 P0 (20,65 GB) | Speed-D3 v2 Full Stack (este repo) |
|---|---:|---:|---:|
| Peso en disco | 15,85 GB | 20,65 GB | 15,85 GB |
| RAM activa MLX | 15,417 GB | 20,652 GB | 15,445 GB (15,830 GB con MTP) |
| RSS del proceso | 15,642 GB | no disponible | 16,071 GB |
| WikiText-2 (20c) PPL | 8,7787 | 7,4587 | 7,4894 |
| KL vs profesor P0 | 0,41430 | 0,00000 | 0,31217 |
| MMLU-STEM (200) | 70,5% | 70,0% | 76,5% (153/200) |
| ARC-Challenge (200) | 87,0% | 95,0% | 93,5% (187/200) |
| MC-400 combinado | 78,75% | 82,50% | 85,00% |

Velocidad de decodificacion especulativa (suite de 10 prompts, `max_tokens=256`):

| Configuracion | tok/s | Aceleracion | Aceptacion | tok/paso | Verificacion |
|---|---:|---:|---:|---:|---|
| `n_max=0` (sin MTP) | 37,97 | 1,000x | no aplica | no aplica | no aplica |
| `n_max=1` (MTP 3 bits) | 45,51 | 1,199x | 82,85% | 1,824 | sin perdida 10/10 |
| `n_max=2` (MTP 3 bits) | 47,99 | 1,264x | 72,04% | 2,431 | sin perdida 10/10 |

Con `--tw-lock` en `zh_tech_01` con MTP `n=2`: 31,61 tok/s, 46,38% de aceptacion, 1,913 tok/paso y 15,83 GB de RAM MLX activa.

## Requisitos de hardware

- RAM unificada: 15,445 GB en MLX activo (15,830 GB con MTP) y RSS de proceso de 16,071 GB; el autor lo presenta como release para menos de 16 GB de RAM en Apple Silicon.
- Almacenamiento: 15,85 GB del repositorio mas ~41 GB de los 11 shards BF16 de la tabla PLE que se transmiten desde SSD (0 GB de RAM durante inferencia).
- GPU recomendadas: Apple Silicon; benchmarks medidos en Apple M4 Pro de 64 GB. No hay datos para otras GPUs.
- GPU de consumo: no aplica; el formato MLX esta pensado para memoria unificada de Apple. No se documenta compatibilidad con RTX 4090 ni otras GPU NVIDIA.
- Opciones de despliegue: exclusivamente el script incluido `run_speed_d3_v2.py` (junto con `mtp_model.py`); el autor advierte explicitamente de no cargar el repositorio con `mlx_lm.load()` estandar. Para llama.cpp existen variantes GGUF separadas de la misma familia.
- Latencia y throughput: 37,97 tok/s sin MTP y hasta 47,99 tok/s con MTP `n_max=2` en M4 Pro de 64 GB.

## Comparativa con modelos similares

Comparacion dentro de la propia familia Speed-D3 del autor (datos de la model card):

| Variante | Formato | Tamano | Vision | Rendimiento medido | Notas |
|---|---|---:|---|---|---|
| Este repo (MLX v2 <16 GB) | MLX safetensors | 15,83 GB RAM + SSD PLE | No | PPL 7,4894; 47,99 tok/s | Requiere script propio |
| SpeedD3-GGUF original | GGUF | 19,52 GB (+0,90 GB mmproj) | Si | PPL 7,81; 55,8 tok/s | llama.cpp, con MTP |
| SpeedD3-v2-16GB-GGUF original | GGUF | 15,74 GB (+0,90 GB mmproj) | Si | PPL 8,45; 57,5 tok/s | 256E + Q1_0 PLE + MTP |
| 12GB-IQ2XXS-192E-GGUF | GGUF | 11,03 GB | No | PPL EN 9,89; 53,2 tok/s | Estricto <=12 GB VRAM |

No se dispone de datos comparativos con modelos de otros autores (por ejemplo, otros MoE de 30-40B) en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de uso comunitario ni validacion independiente de los benchmarks.
- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial queda sin determinar y requiere consultar el modelo base Qwen4-35B-A3B.
- Requiere un script de ejecucion propio (`run_speed_d3_v2.py`); no es compatible con `mlx_lm.load()` estandar, lo que complica la integracion en pipelines existentes.
- Depende de ~41 GB de shards BF16 de la tabla PLE en SSD, ademas del repositorio; el streaming desde disco puede degradar el rendimiento si el almacenamiento es lento.
- La cuantizacion a 2 bits en las capas 10-29 introduce perdida medible: KL de 0,31217 frente al profesor y PPL de 7,4894 frente a 7,4587 del profesor P0.
- Los benchmarks se limitan a 200 ejemplos por prueba (MMLU-STEM, ARC-Challenge) y 400 en MC-400, con un unico hardware (M4 Pro), lo que limita la generalizacion de los resultados.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- El flag `--tw-lock` solo cubre chino simplificado frente a tradicional; no se documentan otras limitaciones idiomaticas.
- La model card esta truncada en la informacion proporcionada, por lo que pueden faltar advertencias adicionales del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion de la familia Speed-D3: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF v2 <16 GB original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Variante GGUF v2 <16 GB sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Variante GGUF 12 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
