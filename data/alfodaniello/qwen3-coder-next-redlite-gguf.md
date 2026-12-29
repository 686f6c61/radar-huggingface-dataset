# alfodaniello/Qwen3-Coder-Next-RedLite-GGUF

## Resumen

Qwen3-Coder-Next-RedLite-GGUF es una cuantizacion GGUF del modelo Qwen/Qwen3-Coder-Next, publicada por el usuario alfodaniello y optimizada para ejecucion en Apple Silicon mediante el runtime Red Lite. El modelo base es un transformer de tipo Mixture of Experts (MoE) orientado a generacion de codigo y tareas de agente de programacion, con 79.674.391.296 parametros totales segun los metadatos del Hub. La cuantizacion se distribuye en dos variantes: CF2 (19,32 GB, pensada para Macs de 24 GB) y CG2 (33,54 GB, pensada para Macs de 48 GB).

La relevancia de esta ficha radica en que demuestra que un modelo MoE de ~80B parametros puede ejecutarse en hardware de consumo Apple Silicon con cuantizaciones agresivas (2 y 3 bits) manteniendo calidad util en tareas de codigo. El autor reporta mejoras medibles frente a la cuantizacion IQ2_XXS de Bartowski: 3,3 % menos perplejidad en codigo para CF2 y 59,8 % en el benchmark polyglot de Aider para CG2, frente al 49,6 % de IQ3_XXS. Ambas variantes son GGUFs estandar compatibles con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen3-Next, con DeltaNet y atencion) |
| Parametros totales | 79.674.391.296 (~79,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 262K posiciones (verificado con passphrases a 62K, 127K y 256K); 64K recomendado para agentes |
| Tipos de cuantizacion | GGUF: CF2 (~2-3 bits con proyecciones densas a Q4_K), CG2 (IQ3_XXS con expertos IQ3_S) |
| Idiomas soportados | no disponible (etiqueta de idiomas no publicada) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-Coder-Next es un transformer de tipo Mixture of Experts de la familia Qwen3-Next, con proyecciones DeltaNet y de atencion, y un total de ~79,7B parametros. La model card de la cuantizacion no detalla el numero de parametros activos ni la composicion del dataset de entrenamiento del modelo base; estos datos no estan disponibles en la informacion proporcionada. La cuantizacion se realizo desde el archivo Q8_0 de Bartowski usando su importance matrix (`imatrix.gguf`) y la misma version de llama.cpp.

La innovacion tecnica de esta cuantizacion es la receta "Red Lite": para CF2, las proyecciones densas (DeltaNet, atencion y parte de los expertos compartidos) se mantienen en Q4_K en lugar de IQ2_XXS, los expertos de las capas 40-47 usan IQ2_XS y el resto IQ1_M. Para CG2, se parte de IQ3_XXS de Bartowski anadiendo expertos IQ3_S en `ffn_down` de todas las capas y en `ffn_gate` y `ffn_up` de las capas 24-47. El runtime Red Lite implementa decodificacion con prompt lookup y un cache de expertos que permite mantener todos los expertos en GPU hasta ~96K posiciones en un Mac de 48 GiB, con fallback a un cache de 4 GiB a 128K.

## Capacidades

- Generacion de texto y codigo en Python, JavaScript, Rust y C++ (evaluado en el benchmark polyglot de Aider).
- Razonamiento multi-paso y tareas de agente de programacion (extender CLIs, explicar codigo, corregir bugs, sesiones multi-prompt).
- Soporte de tool calling y function calling (el modelo base Qwen3-Coder-Next lo incluye; la model card menciona repeticion de tool calls a temperaturas altas).
- Capacidades de agente con ventana de contexto larga (hasta 262K posiciones verificadas).
- Modo de razonamiento con etiquetas think (heredado del modelo base Qwen3-Next).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- No se mencionan capacidades de vision ni audio.

## Casos de uso

- Agente de programacion en local en Apple Silicon: ejecutar el agente pi contra un repositorio real con ventana de 64K en un Mac M4 Max de 48 GiB; CG2 paso 12 de 12 tareas y CF2 9 de 12 en la suite de seis tareas dificiles.
- Autocompletado y generacion de codigo en IDE: usar CG2 con decodificacion greedy y prompt lookup para generar soluciones completas de hasta 6.144 tokens, con 79-98 tok/s en M4 Max.
- Correccion de bugs en repositorios existentes: el modelo puede leer hasta 262K tokens de codigo real y localizar passphrases o fragmentos relevantes; util para tareas de "fix a planted bug without touching tests".
- Explicacion de codigo legado: la tarea de "explain part of a 1,900-line C server" fue superada por CF2 en 12 de 12 intentos en M4 Pro de 24 GiB.
- Evaluacion de modelos en hardware de consumo: usar las dos variantes como referencia reproducible para medir perplejidad en codigo (2,537 para CF2, 1,870 para CG2) y comparar cuantizaciones.
- Despliegue en Macs de 24 GB: CF2 (19,32 GB) cabe en un M4 Pro de 24 GiB con todos los expertos residentes en GPU hasta 32K de contexto, con la tarea de agente mas lenta en 270 s.
- Pipeline de CI/CD con llama.cpp: ambas variantes son GGUFs estandar y cargan en llama.cpp, lo que permite integrarlas en servidores de inferencia sin el runtime Red Lite.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (benchmark polyglot de Aider, 127 ejercicios Exercism en Python, JavaScript, Rust y C++; decodificacion greedy, maximo 6.144 tokens por respuesta, dos intentos):

| Metrica | CF2 | Bartowski IQ3_XXS | CG2 |
|---|---:|---:|---:|
| Tamano | 19,32 GB | 31,73 GB | 33,54 GB |
| Polyglot, dos intentos | 25,2 % | 49,6 % | 59,8 % |
| Polyglot, primer intento | 9,4 % | 33,9 % | 37,0 % |
| Python / JS / Rust / C++ (dos intentos) | 35,3 / 22,4 / 22,7 / 18,2 % | 52,9 / 55,1 / 40,9 / 40,9 % | 55,9 / 69,4 / 50,0 / 54,5 % |
| Respuestas al limite de 6.144 tokens | 21 | 6 | 6 |
| Perplejidad en codigo | 2,537 | 1,917 | 1,870 |

Comparativa CF2 frente a Bartowski IQ2_XXS (perplejidad a contexto 512, corpus congelados de 111 chunks de texto y 90 de codigo):

| Metrica | Bartowski IQ2_XXS | CE3 | CF2 |
|---|---:|---:|---:|
| Tamano | 19,30 GB | 19,30 GB | 19,32 GB |
| Perplejidad, codigo | 2,623 | 2,584 | 2,537 (-3,3 %, t = -4,0) |
| Perplejidad, texto | 18,53 | 18,24 | 18,72 |
| Tareas de agente, M4 Pro 24 GiB | 7 / 12 | 11 / 12 | 12 / 12 |
| Tareas de agente, M4 Max 48 GiB | 10 / 12 | 12 / 12 | 12 / 12 |
| Tarea de agente mas lenta, M4 Pro | 600 s (limite) | 506 s | 270 s |

Otros datos: CG2 decodifica a 79-98 tok/s en M4 Max con prompt lookup; a 62K, 127K y 256K tokens de contexto decodifica a 48, 33 y 22 tok/s respectivamente. CF2 con ventana de 64K paso 16 de 18 tareas en una suite de seis tareas, igualando a Bartowski 3-bit (16/18) que pesa 12 GB mas.

## Requisitos de hardware

- VRAM/RAM unificada estimada: CF2 requiere ~19,3 GB (Mac de 24 GB); CG2 requiere ~33,5 GB (Mac de 48 GB).
- GPU recomendadas: Apple M4 Pro 24 GiB (CF2), Apple M4 Max 48 GiB (CF2 y CG2). No se proporcionan datos para GPU NVIDIA.
- Cabe en GPU de consumo Apple Silicon: si, en M4 Pro de 24 GiB con CF2 y en M4 Max de 48 GiB con CG2. No se mencionan requisitos para RTX 4090 u otras GPU consumer.
- Opciones de despliegue: Red Lite (runtime nativo Metal, `redlite serve`), llama.cpp (compatibilidad verificada con la suite de regresion), y por ser GGUF estandar, teoricamente Ollama y otros clientes GGUF, aunque no se confirma en la informacion.
- Latencia y throughput: CG2 a 79-98 tok/s en M4 Max con prompt lookup; a contexto largo, 48 tok/s (62K), 33 tok/s (127K) y 22 tok/s (256K). CF2 en M4 Pro: tarea de agente mas lenta en 270 s.
- Contexto: en Mac de 48 GiB con Red Lite, todos los expertos permanecen en GPU hasta ~96K posiciones con KV cache a media precision; a 128K se usa un cache de expertos de 4 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Coder-Next-RedLite CF2 | ~79,7B (MoE) | hasta 262K | 25,2 % polyglot (dos intentos); 12/12 agente en M4 Pro | Apache 2.0 | GGUF en HF |
| Qwen3-Coder-Next-RedLite CG2 | ~79,7B (MoE) | hasta 262K | 59,8 % polyglot (dos intentos); 12/12 agente en M4 Max | Apache 2.0 | GGUF en HF |
| Bartowski IQ2_XXS (Qwen3-Coder-Next) | ~79,7B (MoE) | no disponible | 7/12 agente en M4 Pro; perplejidad codigo 2,623 | Apache 2.0 | GGUF en HF |
| Bartowski IQ3_XXS (Qwen3-Coder-Next) | ~79,7B (MoE) | no disponible | 49,6 % polyglot; 16/18 en suite dura a 64K | Apache 2.0 | GGUF en HF |
| Qwen3-Coder-Next (base, Q8_0) | ~79,7B (MoE) | no disponible | referencia de cuantizacion | Apache 2.0 | safetensors en HF |

## Limitaciones y advertencias

- En prosa, CF2 no mejora a Bartowski IQ2_XXS (perplejidad en texto 18,72 frente a 18,53); es un archivo orientado a codigo y agentes.
- A temperaturas de 0,7 o superiores, la cuantizacion de 2 bits (CF2) puede repetir una tool call hasta agotar el tiempo limite; el autor recomienda 0,3.
- La cuantizacion de 2 bits puede degradar tareas de razonamiento general y generacion de texto largo; el autor lo reconoce explicitamente.
- El modelo base puede alucinar codigo o APIs inexistentes; no se han publicado tasas de alucinacion especificas.
- Riesgo de sesgo: no se dispone de informacion sobre sesgos del modelo base ni de la cuantizacion.
- Idiomas soportados no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero las cuantizaciones heredan las obligaciones del modelo base (atribucion, aviso de cambios).
- El rendimiento medido se limita a Apple Silicon con Red Lite; no hay datos de rendimiento en GPU NVIDIA ni en otros runtimes.
- La validacion en llama.cpp paso la suite de regresion, pero dos comprobaciones de contexto largo muestran empates cercanos en logits dentro de los limites permitidos; puede haber diferencias menores frente a Red Lite.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alfodaniello/Qwen3-Coder-Next-RedLite-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Runtime Red Lite: https://github.com/alfofire2/red-lite
- Documentacion de metodo CF2 (dev63): https://github.com/alfofire2/red-lite/blob/main/docs/REDLITE_DEV63_CODER_QUANT_SAMPLING.md
- Documentacion de metodo CG2 (dev85): https://github.com/alfofire2/red-lite/blob/main/docs/REDLITE_DEV85_CODING_M4MAX.md
- Benchmark polyglot de Aider: https://github.com/Aider-AI/polyglot-benchmark
- Agente pi: https://github.com/earendil-works/pi
