# MattBright/Dory2.0-4B-CPU-optimised

## Resumen
Dory2.0-4B-CPU-optimised es una redistribucion cuantizada y parcheada de NVIDIA Nemotron Labs Dory 2.0 4B, publicada por el usuario MattBright, orientada a inferencia en CPU sobre portatiles sin GPU dedicada. El modelo original es un transformer con capas recurrentes GATED_DELTA_NET (esquema que el autor describe como de 4 bucles internos) que, en su formato stock en GGUF Q4_K_M (2,51 GiB), rinde a 6,1 tokens/s de lectura de prompt y 2,7 tokens/s de generacion en un Intel Core i5-10210U de 4 nucleos.

La contribucion de esta ficha no es el entrenamiento, sino un conjunto de optimizaciones de empaquetado y de motor: reduce los bucles internos de 4 a 1 (k=1), repaqueta los pesos en Q2_K con salida de atencion en Q4_K, mantiene `output.weight` en Q6_K con shortlist Q4_0 y aplica un parche en C++ a llama.cpp que corrige trabajo duplicado en GATED_DELTA_NET y fusiona proyecciones. El resultado es un archivo de 1,46 GiB que alcanza 42,2 tokens/s de prompt y 17,9-20,1 tokens/s de generacion con contexto de 128K, mas una cache KV comprimida a 1,22 GiB.

Es relevante porque demuestra que un modelo de 4.116.202.816 parametros con ventana de 128K puede ejecutarse de forma interactiva en CPU AVX2 de gama baja, con un servidor compatible con OpenAI, sin depender de GPU ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas recurrentes GATED_DELTA_NET; en el modelo base, 4 bucles internos, reducidos a 1 (k=1) en esta version |
| Parametros totales | 4.116.202.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K (131.072 tokens, `-c 131072`) |
| Tipos de cuantizacion | Cuerpo Q2_K, salida de atencion Q4_K, capa de salida Q6_K con shortlist Q4_0; KV cache q8_0 (claves) / q4_0 (valores); archivo GGUF Q2_K-ULTRAREPACK-k1 |
| Idiomas soportados | no disponible |
| Licencia | other (sujeta a los terminos del modelo original de NVIDIA) |
| Formato de pesos | GGUF (tambien se distribuye un parche C++ `.patch` y `RECIPE.md`) |

## Arquitectura y entrenamiento
La arquitectura del modelo base combina atencion con capas recurrentes del tipo GATED_DELTA_NET. En la version stock, cada capa intermedia se ejecuta 4 veces en bucle; esta redistribucion lo sustituye por una pasada unica (k=1), lo que reduce tanto el coste por token como el tamano del fichero. El cuerpo completo se repaqueta en formatos compatibles con AVX2 (Q2_K y Q4_K para la salida de atencion, sin capas Q3_K), mientras que la proyeccion final de vocabulario se conserva en Q6_K para preservar la coherencia y se acelera con una shortlist Q4_0 que prioriza palabras frecuentes y recurre al vocabulario completo cuando la confianza es baja.

El parche de motor en C++ (`dory2-cpu-optimisations.patch`) corrige una reejecucion duplicada de hasta 6 veces por capa en GATED_DELTA_NET sobre 4 nucleos, fusiona seis proyecciones de capa en una y las proyecciones Q/K/V en una sola, elimina alrededor de 380 pausas de sincronizacion entre nucleos por token, reduce la cache de memoria recurrente de FP32 a FP16 (de 92 MB a 23 MB por token), activa HugePages de 2 MB en Linux y reescribe los kernels AVX2 para evitar volcados a RAM. Para el contexto largo se agrupan las cabezas de atencion, se omite la lectura de tokens antiguos con relevancia practicamente nula y se comprime la cache KV (`-ctk q8_0 -ctv q4_0`). No se dispone de datos sobre volumen de tokens, composicion del dataset, RLHF o DPO; el autor no ha realizado entrenamiento, solo optimizacion de inferencia y cuantizacion.

## Capacidades
- Generacion de texto conversacional en un unico turno y en multi-turno con contexto de hasta 128.000 tokens.
- Modo razonamiento explicito con etiquetas think, desactivado por defecto (`--reasoning off`) y activable con `--reasoning on --reasoning-format deepseek`.
- Generacion de codigo: el ejemplo propio de la model card es una funcion Python para calcular el n-esimo numero de Fibonacci.
- Ejecucion en CPU mediante llama.cpp con kernels AVX2 y gestion de afinidad de hilos (`-t 4 -tb 4 --poll 100`).
- Servidor local con API compatible con OpenAI (`llama-server --alias dory2.0-4b --host 127.0.0.1 --port 8092`), apta para clientes existentes.
- Inferencia sin GPU (`-ngl 0`) con cache KV comprimida, pensada para equipos de 15 W.
- Soporte de tool calling y function calling: no disponible (no se menciona en la informacion proporcionada).
- Capacidades de vision y audio: no disponible.
- Soporte multilingue: no disponible.

## Casos de uso
- Asistente de terminal para programacion: el modelo se lanza con `llama-cli` y responde peticiones de codigo en un portatil de 4 nucleos; con 17,9-20,1 tokens/s de generacion es viable para consultas cortas de sintaxis y funciones de utilidad.
- Servidor local compatible con OpenAI para integraciones existentes: `llama-server` expone `dory2.0-4b` en 127.0.0.1:8092 sin GPU, por lo que un IDE o un script que ya use la API de OpenAI solo necesita cambiar `base_url`.
- Analisis de documentos largos en equipos ofimaticos: la ventana de 128K con cache KV q8_0/q4_0 de 1,22 GiB permite cargar un manual o un codigo completo en RAM y preguntar sobre el sin desbordar los 4 GB tipicos de un portatil.
- Prototipado de agentes conversacionales en entorno seguro: al ejecutarse integramente en local con `-ngl 0`, no envia prompts a terceros, lo que resulta adecuado para pruebas con datos internos.
- Evaluacion y docencia de cuantizacion: el repositorio incluye `RECIPE.md` y el parche C++, de modo que se puede reproducir el proceso completo (repacketado Q2_K, fusion de proyecciones, ajuste de cache KV) y medir el efecto de cada cambio.
- Despliegue en puntos de venta o equipos industriales sin GPU: el consumo de RAM de 1,46 GiB de pesos mas 1,22 GiB de cache KV encaja en maquinas con 4-8 GB de memoria y CPU x86-64 con AVX2.
- Benchmarking de motores de inferencia: sirve como caso de prueba reproducible para medir el impacto de correcciones en GATED_DELTA_NET y de la fusion de proyecciones sobre el rendimiento de llama.cpp.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos medidos son las cifras de inferencia del autor en un Intel Core i5-10210U (4 nucleos, 15 W, DDR4, sin GPU):

| Prueba | Stock Q4_K_M (2,51 GB) | Optimizado Q2_K-ULTRAREPACK-k1 (1,46 GB) | Mejora |
|---|---:|---:|---:|
| Lectura de prompt (`llama-cli`, 128K) | 6,1 tokens/s | 42,2 tokens/s | 6,9x |
| Generacion (`llama-cli`, 128K) | 2,7 tokens/s | 17,9-20,1 tokens/s | 6,6-7,4x |
| Prompt processing (`pp128`) | 10,00 tokens/s | 41,78 tokens/s | 4,2x |
| Generacion (`tg32`) | 3,57 tokens/s | 15,23 tokens/s | 4,3x |
| Tamano de fichero | 2,51 GiB | 1,46 GiB | -42 % |
| RAM de cache KV a 128K | 3,00 GiB (FP16) | 1,22 GiB (q8_0/q4_0) | -59 % |

## Requisitos de hardware
- VRAM: no se requiere GPU; la ejecucion de referencia usa `-ngl 0`.
- Memoria RAM: 1,46 GiB para los pesos mas 1,22 GiB de cache KV a 128K con `q8_0/q4_0`; alrededor de 3 GiB en total para una sesion de contexto completo. La cache recurrente baja de 92 MB a 23 MB por token al pasar de FP32 a FP16.
- CPU de referencia: Intel Core i5-10210U, 4 nucleos, 15 W, DDR4. Cualquier CPU x86-64 con AVX2 deberia poder ejecutarlo.
- GPU recomendadas: no aplica; con `-ngl 0` toda la inferencia se hace en CPU.
- Opciones de despliegue: `llama-cli` y `llama-server` (llama.cpp). Ollama, vLLM y TGI no estan documentados en la informacion disponible.
- Ajustes recomendados: `-c 131072 -ctk q8_0 -ctv q4_0 -fa on -t 4 -tb 4 --poll 100 --reasoning off`; opcionalmente HugePages de 2 MB en Linux.
- Latencia y throughput: 42,2 tokens/s de prompt y 17,9-20,1 tokens/s de generacion en el hardware de referencia con contexto de 128K; 41,78 tokens/s en `pp128` y 15,23 tokens/s en `tg32`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento de referencia | Notas |
|---|---|---|---|---|---|
| Dory2.0-4B-CPU-optimised (esta version) | 4.116.202.816 | 128K | other (herencia de NVIDIA) | 42,2 tokens/s prompt, 17,9-20,1 tokens/s generacion en i5-10210U | 1,46 GiB, parche C++ incluido, sin GPU |
| NVIDIA-Nemotron-Labs-Dory2.0-4B (stock Q4_K_M) | 4.116.202.816 | 128K | other | 6,1 tokens/s prompt, 2,7 tokens/s generacion en el mismo equipo | 2,51 GiB, 4 bucles internos |
| Otros modelos de 4B en GGUF Q4 | no disponible | no disponible | no disponible | no disponible | No hay datos de comparacion en la informacion proporcionada |

## Limitaciones y advertencias
- El fichero se cuantiza a Q2_K en el cuerpo del modelo; aunque la model card afirma que las respuestas se mantienen "claras y precisas", no se aportan评测 objetivas de calidad (perplejidad, benchmarks) que respalden esa afirmacion frente al stock Q4_K_M.
- El modelo base tiene 4 bucles internos y esta version impone k=1; se trata de un cambio estructural que puede alterar la calidad de razonamiento respecto al modelo original.
- La licencia es "other" y hereda los terminos de `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B`; no se detallan en la informacion disponible las condiciones de uso comercial, por lo que deben consultarse en el repositorio base antes de produccion.
- Los idiomas soportados no estan documentados; no hay garantia de calidad en castellano ni en otros idiomas distintos del que se uso en las pruebas.
- No se menciona soporte de tool calling ni de agentes, por lo que no debe asumirse para pipelines que dependan de function calling.
- El modo razonamiento con etiquetas think viene desactivado por defecto; activarlo incrementa la longitud de salida y reduce el throughput efectivo.
- Las cifras de rendimiento provienen de un unico equipo (i5-10210U, 4 nucleos, DDR4) y de un unico autor; no hay mediciones independientes ni en otros procesadores.
- El parche de motor es en C++ sobre llama.cpp: requiere compilar con ese parche aplicado y usar HugePages en Linux para reproducir el rendimiento declarado.
- Las optimizaciones de kernel y de fusion de proyecciones dependen de AVX2; en CPUs sin AVX2 o en ARM (Apple Silicon, por ejemplo) el rendimiento y la compatibilidad no estan documentados.
- Riesgo de alucinacion: no se aportan medidas de exactitud ni de tasa de alucinacion, por lo que el modelo no es adecuado para tareas factuales sin verificacion humana.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/MattBright/Dory2.0-4B-CPU-optimised
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B
