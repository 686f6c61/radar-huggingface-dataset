# colt2822/Qwen3-32B-NABI-3.25bit

## Resumen

Qwen3-32B-NABI-3.25bit es una cuantizacion de Qwen3-32B publicada por el usuario colt2822 en Hugging Face el 28 de diciembre de 2026. Reduce los pesos de proyeccion del modelo base a 3,25 bits por peso, con un total de 31,21 mil millones de pesos cuantizados, lo que da un archivo unico de 13,94 GB. El objetivo es ejecutar un modelo denso de 32 mil millones de parametros en GPUs con 14-24 GB de memoria, algo inviable en FP16, que exigiria aproximadamente 64 GB solo para los pesos.

La cuantizacion se genero con GPTQ basado en Hessiano y posteriormente se ajusto mediante destilacion KL contra el modelo original. El resultado es un formato propietario NABI version 3, de extremo little-endian, leido directamente con mmap por el motor NABI del autor. No es un GGUF ni un safetensors: Transformers, llama.cpp y vLLM no pueden cargarlo.

Su relevancia practica es acotada pero concreta: demuestra la viabilidad de inferencia de un modelo Qwen3 de 32B en una Tesla P40 de 24 GB a 14,9 tokens por segundo en decodificacion, con decodificacion especulativa basada en n-gramas que alcanza 1,44x de media. No obstante, es un artefacto experimental de un autor individual, sin benchmarks publicos comparables y con un soporte de ecosistema muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de Qwen3 (base: Qwen/Qwen3-32B), cuantizado con GPTQ + destilacion KL |
| Parametros totales | 31,21 mil millones de pesos en proyecciones (modelo base de 32B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 posiciones declaradas; el motor soporta YaRN hasta 8x, sin resultados medidos de velocidad ni recall |
| Tipos de cuantizacion | Proyecciones a 3,25 bits por peso; embedding Q4_0, head Q8_0, normas F32; activaciones INT8 con una escala por cada 128 entradas; archivo completo a 3,41 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NABI version 3, little-endian, mmap in-situ (no GGUF, no safetensors) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-32B original: 64 capas, 5.120 de dimension oculta, 25.600 de dimension intermedia, 64 cabezas de atencion y 8 cabezas KV. Sobre esa base, las proyecciones se cuantizaron a 3,25 bits por peso mediante GPTQ basado en Hessiano, y despues se ajustaron con destilacion KL contra el modelo sin cuantizar para mitigar la perdida de calidad. Embedding y head mantienen precisiones superiores (Q4_0 y Q8_0) y las normas se conservan en F32.

No hay informacion disponible sobre volcado de datos de entrenamiento cuantizado ni sobre el proceso de RLHF o DPO del modelo base en esta ficha. La innovacion tecnica destacable es el formato NABI, disenado por el autor para carga en memoria mapeada y para ejecucion INT8 de activaciones, junto con un motor CUDA propio que implementa decodificacion especulativa mediante borradores extraidos de n-gramas coincidentes del prompt y la salida, sin usar un segundo modelo.

## Capacidades

- Generacion de texto en el pipeline text-generation, sobre las capacidades heredadas de Qwen3-32B.
- Razonamiento, codigo y matematicas, verificadas parcialmente mediante sondas del autor: 26/26 en sondas objetivas, de las cuales 8/8 de codigo que se ejecuta y 18/18 de respuestas exactas.
- Sondas de rubrica por palabras clave: 2/3 superadas.
- Modo de razonamiento del modelo base, con etiquetas think, si el motor respeta el formato de conversacion del modelo original.
- Decodificacion especulativa sin modelo borrador, mediante coincidencia de n-gramas, con tasas de aceptacion de hasta el 83% en tareas de edicion.
- Capacidades multilingues: no disponible en la informacion del autor.
- Tool calling, function calling y comportamiento de agentes: no disponible en la informacion del autor; dependeran del motor NABI, no del archivo.
- Vision y audio: no disponibles; el modelo base Qwen3-32B es solo texto.

## Casos de uso

- Inferencia de un 32B en GPU de 24 GB: el archivo ocupa 13,94 GB y el motor empieza a trabajar con tarjeta de 14 GB o mas, lo que permite desplegar Qwen3-32B-NABI-3.25bit en Tesla P40 o RTX 4090 donde un FP16 no cabria.
- Edicion de codigo asistida con decodificacion especulativa: en prompts de edicion la aceptacion de borradores llega al 83% y la velocidad sube de 15,9 a 37,6 tokens/s, asi que es el escenario mas rentable para completar reescrituras o parches sobre un archivo ya presente en el contexto.
- Evaluacion experimental de cuantizacion agresiva: investigadores que estudian el punto de 3 bits pueden reproducir el pipeline GPTQ + KL y comparar perplejidad (5,9437 en 128 pasajes privados) frente a sus propias variantes.
- Generacion de tests y codigo con contexto medio: en prompts de tests la decodificacion especulativa alcanza 30,6 tokens/s (1,92x) y en codigo puro 17,7 tokens/s (1,11x), adecuado para tareas no interactivas en lotes.
- Sustituto de bajo coste en hardware heredado: con Q4 en KV cache el consumo baja a 14.219 MiB, lo que deja margen para contexto de 16K en tarjetas de 24 GB con otras cargas concurrentes.
- Reproduccion de resultados de razonamiento: el autor publica sondas de razonamiento con hashes verificables, por lo que es util para auditar el impacto del 3,25 bits en respuestas exactas (18/18) y algebra.
- Investigacion de motores CUDA propios: el repositorio NABI sirve como referencia para implementar cuantizacion INT8 con escalas cada 128 entradas y mmap de pesos.

## Benchmarks y rendimiento

Calidad, segun el autor:

| Metrica | Qwen3-32B-NABI-3.25bit |
|---|---|
| Perplejidad, 128 pasajes, 20.245 tokens | 5,9437 |
| Sondas objetivas | 26/26 |
| De estas, codigo que ejecuta | 8/8 |
| De estas, respuestas exactas | 18/18 |
| Sondas de rubrica (palabras clave) | 2/3 |
| Respuestas degeneradas | 0/29 |
| Respuestas cortadas en el limite de 512 tokens | 1/29 |

El autor no ejecuto el modelo FP16 en estas pruebas, por lo que la perdida atribuible a la cuantizacion es desconocida. Los pasajes de perplejidad son un conjunto privado y solo son comparables con otros del mismo proyecto.

Velocidad en Tesla P40 (24 GB), greedy, sin especulacion:

| Tokens en contexto | KV cache | Decode tok/s | Prefill tok/s | Memoria de la tarjeta (MiB) |
|---:|---|---:|---:|---:|
| 64 | FP16 | 14,9 | 57 | 17.175 |
| 4K | FP16 | 12,7 | 137 | 17.175 |
| 16K | FP16 | 9,6 | 77 | 17.175 |
| 64 | Q8 | 14,8 | 107 | 15.247 |
| 4K | Q8 | 12,9 | 146 | 15.247 |
| 16K | Q8 | 9,6 | 91 | 15.247 |
| 64 | Q4 | 14,8 | 107 | 14.219 |
| 4K | Q4 | 13,0 | 147 | 14.219 |
| 16K | Q4 | 9,6 | 92 | 14.219 |

Decodificacion especulativa en Tesla P40, con `--spec`, sobre la version previa al ajuste KL (mismo tamano y disposicion):

| Prompt | Greedy tok/s | Especulativo tok/s | Aceleracion | Borradores aceptados |
|---|---:|---:|---:|---:|
| code | 15,9 | 17,7 | 1,11x | 12/47 (26%) |
| reasoning | 15,9 | 18,8 | 1,18x | 17/53 (32%) |
| edit | 15,9 | 37,6 | 2,36x | 59/71 (83%) |
| tests | 15,9 | 30,6 | 1,92x | 50/82 (61%) |
| algebra | 15,9 | 20,1 | 1,26x | 23/70 (33%) |
| Todos los prompts | 15,9 | 22,8 | 1,44x | No disponible |

Los tokens generados coinciden con los de la decodificacion greedy en todos los prompts. No hay resultados de MMLU, HumanEval, GSM8K ni de contexto largo publicados en la informacion disponible.

## Requisitos de hardware

- VRAM en inferencia: el archivo pesa 13,94 GB y el autor indica que hace falta una tarjeta con mas de 14 GB libres. En la P40 medida, el consumo total es de 17.175 MiB con KV cache FP16, 15.247 MiB con Q8 y 14.219 MiB con Q4.
- GPU recomendadas: el autor solo reporta mediciones en una Tesla P40 (24 GB). Cualquier GPU NVIDIA con 16 GB o mas (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090, A4000, A5000, A100 40 GB, H100) cumple el minimo de memoria, pero no hay datos de velocidad en ellas.
- Caben en GPU de consumo: si con 16 GB o mas; con 14 GB justos no si se necesita contexto largo o KV FP16.
- Opciones de despliegue: solo el motor NABI del autor con backend CUDA (`make -j2 cuda-engine`), junto al `tokenizer.json` del modelo base. Transformers, llama.cpp, Ollama, vLLM y TGI no lo soportan.
- Latencia y throughput: en P40, 14,8-14,9 tokens/s de decodificacion a 64 tokens de contexto, 12,7-13,0 a 4K y 9,6 a 16K; prefill entre 57 y 147 tokens/s segun configuracion; con especulacion, 22,8 tokens/s de media y hasta 37,6 en edicion.
- Contexto extendido: el motor admite YaRN hasta 8 veces las 40.960 posiciones declaradas, pero sin mediciones de velocidad ni de recall.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y despliegue | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Qwen3-32B-NABI-3.25bit (este) | 32B denso, pesos a 3,25 bits | 40.960 declaradas | NABI v3, motor propio NABI | Apache 2.0 | Perplejidad 5,9437 privada; 26/26 sondas; 14,9 tok/s en P40 |
| Qwen/Qwen3-32B (FP16/BF16) | 32B denso | 40.960 | safetensors, Transformers, vLLM, llama.cpp (GGUF convertido) | Apache 2.0 | Benchmarks oficiales de Qwen (no incluidos en esta informacion) |
| Cuantizaciones GGUF de Qwen3-32B (p. ej. Q3_K_M) | 32B denso, ~3-4 bits | Segun runtime | GGUF, llama.cpp, Ollama | Apache 2.0 | No disponible en esta informacion |
| Cuantizaciones AWQ/GPTQ de Qwen3-32B | 32B denso, 4 bits | 40.960 | safetensors, vLLM, TGI | Apache 2.0 | No disponible en esta informacion |

No hay modelos comparables medidos con las mismas pruebas: los resultados de perplejidad y sondas del autor son sobre un conjunto privado y solo son comparables con los de su propio proyecto.

## Limitaciones y advertencias

- Cuantizacion con perdida: los pesos estan a 3,25 bits y el autor no midio el modelo FP16 en las mismas pruebas, asi que la degradacion real frente al original es desconocida.
- Evaluacion insuficiente: 26 sondas objetivas, 3 de rubrica y 29 respuestas forman un conjunto pequeno que el propio autor senala que no sustituye a un benchmark completo. Una de las 29 respuestas quedo cortada en el limite de 512 tokens.
- Formato cerrado: no funciona con Transformers, llama.cpp, Ollama ni vLLM; el despliegue queda atado al codigo del autor, con un solo backend (CUDA) y sin datos de velocidad en GPU modernas.
- Contexto largo sin medir: las 40.960 posiciones son declaradas; no hay resultados de velocidad ni de recall, ni con YaRN a 8x.
- Sin soporte multilingue verificado ni datos de idiomas publicados para esta cuantizacion.
- Riesgo de alucinacion propio de un modelo de lenguaje y no cuantificado en estas pruebas; solo se documenta 0/29 respuestas degeneradas.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin mantenimiento ni comunidad que reporte fallos.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero cualquier redesis de los pesos derivados debe conservar la atribucion y los avisos del modelo base Qwen/Qwen3-32B.
- No usar en produccion sin una evaluacion propia de calidad y sin fijar la version del motor NABI, porque el formato y el codigo proceden de un autor unico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/colt2822/Qwen3-32B-NABI-3.25bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Repositorio del motor NABI: https://github.com/colt2822/nabi
- Artefactos citados por el autor (sin URL publicada): `ppl_32b_nabi.json` (SHA-256 8717ac92909b), `reasoning_32b_fixed.json` (SHA-256 91b408607b6b), `eval.log` (SHA-256 00e5675b30cb), `spec_bench_p40_32b.log` (SHA-256 1551164cca11)
- Paper, blog o demo adicionales: no disponible
