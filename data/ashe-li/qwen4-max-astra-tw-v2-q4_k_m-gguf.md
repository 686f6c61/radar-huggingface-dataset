# ashe-li/Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF

## Resumen

Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF es una cuantizacion comunitaria en formato GGUF del modelo Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. El checkpoint ha sido derivado por el usuario ashe-li a partir de OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, al que se han fusionado cinco adaptadores LoRA (correccion de fuga de idioma, correccion multilingue, destilacion de codigo Fable-5, agente Pi y citacion de memoria) mediante la receta del proyecto Qwen4-Max-Astra v2.0.0.

El resultado es un unico archivo GGUF de 36,08 GB (Q4_K_M, 5,118 bits por peso de media) pensado para inferencia hibrida CPU/GPU con llama.cpp en equipos de consumo. El autor ha publicado mediciones en una RTX 4070 SUPER de 12 GB con 64 GB de RAM: unos 33 tokens/s en generacion de texto corto en chino tradicional, con 29 capas de expertos MoE y la tabla PLE descargadas a memoria principal.

Su relevancia practica radica en que permite ejecutar un MoE de 35B en una GPU de gama media-alta mediante offload selectivo, algo imposible con un modelo denso equivalente. No obstante, es un port no oficial, solo texto, con evaluacion de calidad muy limitada y sin benchmarks estandarizados publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos enrutados por capa, top-8 por token, dimension oculta 2048) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | 16.384 tokens en la configuracion de prueba del autor; contexto nativo no disponible |
| Tipos de cuantizacion | Q4_K_M (5,118 bits/peso de media); tensor mix: Q4_K (468), F32 (335), Q6_K (85), BF16 (22), Q5_0 (1), F16 (1) |
| Idiomas soportados | zh (chino, con enfasis en chino tradicional), en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico archivo de 36.078.207.520 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con 40 capas, 256 expertos enrutados por capa y seleccion top-8 por token, con dimension oculta de 2048. Incluye una tabla PLE (per-layer embedding) que en la cuantizacion se almacena en Q5_0 por restricciones de dimension, y una convolucion PLE en F16. El checkpoint GGUF tiene 912 tensores.

El entrenamiento original no esta documentado en la informacion disponible. Lo que si se detalla es el proceso de fusion posterior: sobre el BF16 fijado en la revision 957ef262 del modelo OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic se aplicaron cinco LoRA con distintos multiplicadores y modos de fusion. Los dos primeros (langleak-fix a 1.0 y multilingual-fix a 0.8) se aplicaron de forma lineal; los tres restantes (Fable-5-Coding-Distilled a 1.0, Pi-Agent a 0.5 y MemoryCitation a 0.45) se fusionaron con el metodo TSV-M. Se aplicaron factores de amortiguacion Heretic 0.20, QSA 0.65 y GDN gate 0.25. En total se modificaron 311 tensores de 7 shards, 250 de ellos con TSV-M, con verificacion de lectura tras escritura. La cuantizacion se hizo sin importance matrix, partiendo de un GGUF BF16 de 112,8 GB.

## Capacidades

- Generacion de texto conversacional en chino tradicional y en ingles.
- Razonamiento en modo "thinking", desactivable mediante la opcion `--reasoning off` de llama.cpp (el autor recomienda desactivarlo en produccion por posibles conflictos de plantilla).
- Generacion de codigo, reforzada por la fusion del LoRA Fable-5-Coding-Distilled.
- Capacidades de agente y multi-paso, incorporadas mediante el LoRA Pi-Agent.
- Citacion de memoria, aportada por el LoRA MemoryCitation.
- Correccion de fuga de idioma y mejora multilingue mediante los LoRA langleak-fix y multilingual-fix.
- Soporte de plantilla Jinja (`--jinja`), necesario para el formato de chat.
- Sin vision, sin audio y sin herramientas de red: el autor indica explicitamente que no se incluyen los archivos de proyeccion visual, Basalt, STQ-2.85-Apex, Cognition 3.5 ni herramientas de conexion.
- Tool calling: no verificado por el autor ("未验证所有聊天前端或工具呼叫").

## Casos de uso

- Asistente conversacional en chino tradicional para equipos con GPU de 12 GB: el modelo puede atender conversaciones multi-turno de hasta 16.384 tokens combinados de entrada y salida, con unos 33 tokens/s en generacion, lo que permite uso interactivo en local sin depender de la nube.
- Generacion de codigo asistida en local: el LoRA Fable-5-Coding-Distilled refuerza la generacion de codigo, y el modelo puede integrarse en editores o scripts mediante el servidor HTTP de llama.cpp (`llama-server`) expuesto en localhost.
- Prototipado de agentes multi-paso: el LoRA Pi-Agent y la ventana de 16K permiten cadenas de razonamiento y llamadas a herramientas, aunque el autor no ha verificado el soporte completo de tool calling, por lo que requiere pruebas propias antes de produccion.
- Investigacion sobre cuantizacion MoE y offload hibrido: el checkpoint documenta de forma reproducible la fusion de LoRA y la cuantizacion Q4_K_M de un MoE de 35B, con comandos, hashes y tabla de tensores, lo que lo convierte en referencia para estudiar tecnicas de compresion.
- Despliegue en entornos con RAM abundante y GPU modesta: con 64 GB de RAM y una GPU de 12 GB, el reparto de 29 capas de expertos a CPU permite servir el modelo en estaciones de trabajo sin aceleradores de datacenter.
- Traduccion y redaccion en chino tradicional: los LoRA de correccion de idioma y multilingue apuntan a reducir la mezcla de idiomas y mejorar la naturalidad, aunque el autor advierte de problemas de estilo en textos cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta una prueba funcional de velocidad en su equipo:

| Prueba | Entorno | Generacion | Velocidad |
|---|---|---|---|
| 1 | RTX 4070 SUPER 12 GB + Ryzen 7 5700X3D + 64 GB RAM, llama.cpp b13385 CUDA 12.4 | 166 tokens | 32,97 tokens/s |
| 2 | Mismo entorno | 166 tokens | 32,80 tokens/s |

El prompt de la segunda prueba (41 tokens) tardo 0,49 s en procesarse. El autor indica que se trata de una prueba de texto corto sin evaluacion de calidad normalizada.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 36,08 GB; en el reparto del autor, el buffer CUDA ocupo unos 6.778 MiB sin contar KV cache, buffers de computo ni driver. No cabe completo en una GPU de 12 GB.
- GPU recomendadas: el autor solo ha probado una RTX 4070 SUPER de 12 GB con inferencia hibrida CPU/GPU. Para carga completa en GPU se necesitaria VRAM superior al tamano del archivo mas KV cache, es decir, GPUs de 48 GB o mas (A6000, A100 80 GB, H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, en GPUs de 12 GB como la RTX 4070 SUPER, siempre que se combine con RAM del sistema (64 GB en la prueba) y se descarguen capas de expertos a CPU.
- Opciones de despliegue: llama.cpp b13385 o posterior (requiere soporte de `qwen4exp`, `--n-cpu-moe` y `--load-mode`), con `llama-server` para API local. No se mencionan vLLM, Ollama ni TGI.
- Parametros de ejecucion recomendados por el autor: `-c 16384 -np 1 -ngl 99 --n-cpu-moe 29 -ot per_layer_token_embd=CPU --jinja -t 8 --reasoning off --load-mode none`. Si falta VRAM, bajar el contexto a 8192 o subir las capas de expertos en CPU hasta 40.
- Latencia y throughput: aproximadamente 33 tokens/s en generacion, medido en el entorno descrito; el procesamiento de un prompt de 41 tokens tardo 0,49 s.
- Espacio en disco: al menos 45 GB recomendados, mas cache adicional si la herramienta de descarga lo usa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF | 56,4B totales (metadatos), ~3B activos | 16.384 en prueba | ~33 tokens/s en RTX 4070 SUPER 12 GB + 64 GB RAM | Apache-2.0 | GGUF en Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base oficial) | 35B-A3B | No disponible | No disponible | No disponible | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B-A3B | No disponible | No disponible | No disponible | BF16 en Hugging Face |
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35B-A3B | No disponible | No disponible | No disponible | GGUF en Hugging Face |

Los datos de los modelos comparables no figuran en la informacion proporcionada; la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Es un port no oficial de la comunidad, no un modelo publicado por el equipo de Qwen; el autor lo declara explicitamente.
- Solo texto: no incluye vision, audio, herramientas de red ni los componentes Basalt, STQ-2.85-Apex o Cognition 3.5.
- La evaluacion de calidad es minima: una prueba funcional de generacion corta. El autor reporta textos con longitud insuficiente, vocabulario poco natural e incoherencias narrativas en pruebas de escritura breve.
- Riesgo de alucinacion y de contenido incorrecto, inapropiado o sesgado; el autor recomienda verificar hechos y revisar el codigo generado antes de ejecutarlo.
- Contexto maximo probado de 16.384 tokens; no se han probado contextos muy largos.
- El modo thinking puede entrar en conflicto con plantillas de clientes externos que soliciten alta intensidad de razonamiento; los benchmarks se hicieron con thinking desactivado.
- Tool calling y frontends de chat no verificados.
- La fusion de LoRA con amortiguaciones (Heretic 0.20, QSA 0.65, GDN gate 0.25) modifica 311 tensores; no hay garantia de que el comportamiento resultante sea equivalente al de los adaptadores individuales.
- La cuantizacion Q4_K_M sin importance matrix puede degradar la calidad respecto al BF16 original; no se ha medido esa perdida.
- Requiere una version de llama.cpp que soporte la arquitectura `qwen4exp`; versiones anteriores fallaran con "arquitectura desconocida".
- Licencia Apache-2.0 en el repo, pero el modelo base y los LoRA de terceros pueden tener condiciones propias no detalladas en la informacion disponible.
- El repo tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria del checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ashe-li/Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF
- Archivo GGUF: https://huggingface.co/ashe-li/Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF/resolve/main/Astra-TW-v2-Q4_K_M.gguf
- Receta Qwen4-Max-Astra v2.0.0: https://github.com/chang416/Qwen4-Max-Astra/blob/v2.0.0/docs/GGUF.md
- Repositorio Qwen4-Max-Astra: https://github.com/chang416/Qwen4-Max-Astra
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Revision fijada del modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic/tree/957ef262b83d3512d6b193741c1046c667105d21
- Qwen4-35B-A3B oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA multilingual-fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA Fable-5-Coding-Distilled: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- LoRA Pi-Agent: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- LoRA MemoryCitation: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-MemoryCitation-LoRA
- Adaptadores y hashes: https://huggingface.co/ashe-li/Qwen4-Max-Astra-TW-v2-Q4_K_M-GGUF/blob/main/adapters.json
- llama.cpp b13385: https://github.com/ggml-org/llama.cpp/releases/tag/b13385
- Documentacion de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/en/guides/cli
