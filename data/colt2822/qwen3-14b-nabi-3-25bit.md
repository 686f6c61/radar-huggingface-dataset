# colt2822/Qwen3-14B-NABI-3.25bit

## Resumen

Qwen3-14B-NABI-3.25bit es una cuantizacion de 3,25 bits de los pesos de proyeccion del modelo Qwen/Qwen3-14B, desarrollada por colt2822 para el motor de inferencia NABI (version 3). El archivo resultante ocupa 6,63 GB y comprime 13.210 millones de pesos de proyeccion a 3,25 bits por peso, con un promedio global de 3,59 bits por peso incluyendo embeddings y cabezal. La cuantizacion se realizo mediante GPTQ basado en Hessiano y posterior ajuste por destilacion KL contra el modelo original en FP16.

El modelo es relevante porque demuestra que un transformer de 14.000 millones de parametros puede ejecutarse integramente en una GPU de consumo de 8 GB (RTX 3060 Ti) manteniendo un 6,0 % de incremento en perplejidad respecto a FP16, y con soporte de contexto extenso (hasta 256K posiciones mediante YaRN) gracias a un esquema de atencion paginada que mantiene la cache KV en RAM del host. No obstante, el formato NABI es propietario: no es compatible con GGUF, safetensors, Transformers, llama.cpp ni vLLM, por lo que su uso requiere compilar el motor NABI desde el repositorio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-14B), pesos de proyeccion cuantizados en NABI v3 |
| Parametros totales | 14.000 millones (13.210 millones de pesos de proyeccion cuantizados) |
| Parametros activos | No disponible (arquitectura densa, no MoE) |
| Longitud de contexto | 40.960 posiciones declaradas; hasta 262.144 con YaRN (factor `max_seq / 32768`) |
| Tipos de cuantizacion | Proyecciones a 3,25 bits; embeddings Q4_0; cabezal Q8_0; normas F32; activaciones INT8 con una escala por cada 128 entradas; cache KV FP16, Q8_0 o Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NABI v3 (little-endian, mmap in-place); archivo `qwen3-14b-3.25bit-kl.nabi` de 6.633.262.720 bytes, SHA-256 `d214e3bee9b9bb15b45fc5aee91988c404d55ce413e49abd0aa5f0d1ea37bff4` |

Forma de red declarada: 40 capas, 5.120 ocultos, 17.408 intermedios, 40 cabezas de atencion y 8 cabezas KV.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-14B: un transformer decoder-only denso con 40 capas, atencion multi-cabeza con 40 cabezas de consulta y 8 cabezas KV, dimension oculta de 5.120 y dimension intermedia de 17.408. Sobre esos pesos, el autor aplico una cuantizacion de 3,25 bits por peso en las matrices de proyeccion mediante GPTQ basado en aproximaciones de Hessiano, seguida de un ajuste fino por destilacion KL contra las salidas del modelo original en FP16. Los embeddings usan Q4_0, el cabezal de salida Q8_0 y las normas se mantienen en F32.

El motor NABI introduce dos innovaciones operativas. Primero, una atencion aproximada por paginacion: en cada paso de decodificacion se leen como maximo 4.096 posiciones seleccionadas por pagina, mientras el resto de la cache KV permanece en RAM del host; la opcion `--hot-tokens` fija ese presupuesto. Segundo, decodificacion especulativa sin modelo borrador: los drafts se copian de n-gramas coincidentes en el prompt y la salida. No se dispone de informacion sobre el dataset de entrenamiento original de Qwen3-14B ni sobre si el ajuste KL empleo un corpus especifico; la model card no lo detalla.

## Capacidades

- Generacion de texto autoregresiva en modo chat, con plantilla e hiperparametros de Qwen3.
- Razonamiento con etiquetas think, con ajustes recomendados de muestreo (`temperature=0.6`, `top_p=0.95`, `top_k=20`).
- Generacion de codigo ejecutable: en las pruebas objetivas del autor, 7 de 8 respuestas de codigo se ejecutaron correctamente.
- Respuestas de conocimiento exacto: 17 de 18 sondas objetivas de respuesta exacta.
- Contexto extenso: recuperacion de codigos de cinco digitos a profundidades del 10 %, 50 % y 90 % con 4K, 32K, 128K y 256K posiciones (3/3 en todos los casos).
- Decodificacion especulativa integrada con aceleracion de 1,12x a 2,69x segun el prompt.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.

## Casos de uso

- Inferencia local en GPU de consumo: el archivo de 6,63 GB cabe en una RTX 3060 Ti (6.711 MiB de uso con cache KV FP16 a 128 tokens) y rinde 61,5 tok/s en decodificacion greedy, lo que permite ejecutar un modelo de 14B en equipos domesticos sin GPU de datacenter.
- Analisis de documentos largos: con 128K o 256K posiciones mediante YaRN y atencion paginada se pueden procesar libros, informes o repositorios extensos manteniendo toda la cache KV en RAM del host (5,5 GiB a 128K y 11,1 GiB a 256K), a coste de latencia de prefill (25 minutos para leer 256K tokens).
- Edicion de codigo asistida: el prompt de edicion fue el que mas se beneficio de la decodificacion especulativa (2,69x, 165,6 tok/s con un 89 % de drafts aceptados), lo que lo hace adecuado para bucles de edicion iterativa de codigo.
- Generacion y ejecucion de pruebas: el prompt de tests alcanzo 1,95x de aceleracion y el modelo produce codigo que ejecuta en 7 de 8 casos, adecuado para generar suites de pruebas en pipelines locales.
- Sustitucion de modelos GGUF en entornos sin acceso a vLLM o llama.cpp: el motor NABI compila con `make cuda-engine` y ofrece un servidor (`nabi_serve.py`) con cuantizacion de cache KV configurable (Q8, Q4) y contexto hasta 262.144.
- Despliegue en GPUs de bajo consumo: en una NVIDIA L4 de 72 W el modelo rinde 35,7 tok/s greedy y 374 tok/s de prefill, factible para entornos de servidor con presupuesto energetico reducido.
- Escenarios de inferencia aislada o air-gapped: el autor ofrece cuantizaciones personalizadas y despliegue local sin conexion, util en entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

Calidad (comparativa frente a FP16, segun la model card):

| Metrica | NABI 3.25bit | FP16 |
|---|---:|---:|
| Perplejidad, 128 pasajes, 20.245 tokens | 7,8063 | 7,3662 |
| Sondas objetivas | 24/26 | 25/26 |
| De estas, codigo que ejecuta | 7/8 | 7/8 |
| De estas, respuestas exactas | 17/18 | 18/18 |
| Sondas de rubrica (palabras clave) | 1/3 | 2/3 |
| WikiText-2 PPL (test, ctx=2048, KV Q8) | 9,75 (296.815 tokens) | No disponible |

La perplejidad es un 6,0 % superior a FP16. Los pasajes empleados son un conjunto privado del proyecto, por lo que solo son comparables con resultados del mismo proyecto.

Rendimiento en RTX 3060 Ti (8 GB), greedy, sin especulacion:

| Tokens en contexto | Cache KV | Decode tok/s | Prefill tok/s | VRAM (MiB) |
|---:|---|---:|---:|---:|
| 128 | FP16 | 61,5 | 271 | 6.711 |
| 1K | FP16 | 59,5 | 251 | 6.711 |

Contexto extenso en RTX 3060 Ti (KV Q4, `--hot-tokens` 4.096):

| Contexto | Escalado de posicion | Decode tok/s | Prefill tok/s | Pico (MiB) | KV en RAM (GiB) | Codigos hallados |
|---:|---|---:|---:|---:|---:|---:|
| 4K | ninguno | 53,3 | 212 | 6.237 | 0,0 | 3/3 |
| 32K | ninguno | 52,2 | 180 | 6.239 | 1,3 | 3/3 |
| 128K | YaRN | 52,0 | 178 | 6.249 | 5,5 | 3/3 |
| 256K | YaRN | 51,9 | 177 | 6.261 | 11,1 | 3/3 |

Decodificacion especulativa en RTX 3060 Ti:

| Prompt | Greedy tok/s | Especulativo tok/s | Aceleracion | Drafts aceptados |
|---|---:|---:|---:|---:|
| codigo | 61,8 | 73,9 | 1,20x | 18/52 (35 %) |
| razonamiento | 61,7 | 69,2 | 1,12x | 13/52 (25 %) |
| edicion | 61,6 | 165,6 | 2,69x | 63/71 (89 %) |
| tests | 61,6 | 120,1 | 1,95x | 50/82 (61 %) |
| algebra | 61,7 | 72,8 | 1,18x | 18/66 (27 %) |
| Todos | 61,7 | 89,2 | 1,45x | No disponible |

Otras GPUs verificadas (NABI v3, KV Q8):

| GPU | Greedy tok/s | `--spec` tok/s | Prefill tok/s |
|---|---:|---:|---:|
| RTX 4090 (24 GB) | 125,0 | 126,9–138,2 | 1.077 |
| NVIDIA L4 (24 GB, 72 W) | 35,7 | 38,0–41,5 | 374 |
| RTX 3060 Ti (8 GB) | 61,7 | No disponible | No disponible (51,9 tok/s a 256K con KV Q4) |

## Requisitos de hardware

- VRAM estimada: 6,63 GB de pesos maquetados; 6.711 MiB medidos en RTX 3060 Ti con cache KV FP16 a 128-1K tokens, 6.237-6.261 MiB con KV Q4 y atencion paginada de 4.096 tokens en caliente.
- GPU recomendadas con datos medidos: RTX 3060 Ti (8 GB), NVIDIA L4 (24 GB, 72 W) y RTX 4090 (24 GB). El autor solo midio esas tres tarjetas con este archivo; otras no se han evaluado.
- Cabe en GPU de consumo: si, en RTX 3060 Ti de 8 GB. Para contextos superiores a 32K con KV Q4 se requiere RAM del host adicional (1,3 GiB a 32K, 5,5 GiB a 128K y 11,1 GiB a 256K).
- Despliegue: exclusivamente mediante el motor NABI del autor (`make -j2 cuda-engine` con nvcc y GPU NVIDIA; cliente `tools/nabi_run.py` y servidor `tools/nabi_serve.py`). No compatible con vLLM, llama.cpp, Ollama, TGI, Transformers ni safetensors o GGUF. Requiere el `tokenizer.json` del modelo base Qwen3-14B junto al archivo NABI.
- Latencia y throughput: 61,5 tok/s de decodificacion y 271 tok/s de prefill en RTX 3060 Ti a 128 tokens; 125 tok/s y 1.077 tok/s en RTX 4090; 35,7 tok/s y 374 tok/s en L4. A 256K el decode cae solo un 2 % respecto a 4K (51,9 frente a 53,3 tok/s), pero la lectura del prompt de 256K tarda 25 minutos.
- Requiere compilacion nativa con CUDA y coincide con la restriccion de que el formato se lee in-place con mmap.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad comparada | Licencia | Compatibilidad de despliegue |
|---|---|---|---|---|---|
| Qwen3-14B-NABI-3.25bit | 14B (proyecciones a 3,25 bits) | 40.960 (262.144 con YaRN) | 7,8063 (mismo conjunto privado) | Apache 2.0 | Solo motor NABI |
| Qwen/Qwen3-14B (FP16) | 14B | 131.072 validados por Qwen | 7,3662 (mismo conjunto) | Apache 2.0 | Transformers, vLLM, llama.cpp |
| Cuantizaciones GGUF de Qwen3-14B en 3-4 bits (Q4_K_M, Q3_K) | 14B | Segun backend | No disponible | Apache 2.0 / segun autor | llama.cpp, Ollama |
| Cuantizaciones AWQ/GPTQ de Qwen3-14B | 14B | Segun backend | No disponible | Apache 2.0 / segun autor | vLLM, TGI, Transformers |

No se han publicado resultados de benchmarks comparativos con cuantizaciones GGUF, AWQ o GPTQ de Qwen3-14B en la informacion disponible; la unica comparacion es frente al modelo base FP16, con el que comparte conjunto de evaluacion.

## Limitaciones y advertencias

- El formato es propietario: no es GGUF ni safetensors y no puede cargarse con Transformers, llama.cpp, vLLM, Ollama ni TGI. Solo funciona con el motor NABI compilado desde el codigo fuente.
- Perdida de calidad medible: la perplejidad es un 6,0 % superior a FP16, las sondas objetivas bajan de 25/26 a 24/26 y las respuestas exactas de 18/18 a 17/18.
- La atencion es aproximada: cada paso lee como maximo 4.096 posiciones seleccionadas por pagina; el resto de la cache KV espera en RAM del host. El test de recuperacion en contexto largo es pequeno (un prompt por longitud, un codigo de cinco digitos a tres profundidades) y no mide razonamiento sobre el contexto completo.
- Las cache KV Q4_0 y Q8_0 no son bit-exactas; ademas, Q4_0 pierde mas calidad. Las pruebas de calidad se hicieron con cache FP16 y las de contexto largo con Q4_0.
- El muestreo greedy solo se uso para benchmarks reproducibles; en modo interactivo y servidor se recomiendan `temperature=0.6`, `top_p=0.95` y `top_k=20` para evitar bucles de repeticion.
- La perplejidad se midio sobre un conjunto privado de pasajes, por lo que el valor 7,8063 solo es comparable con resultados del mismo proyecto.
- Las velocidades provienen de tres tarjetas (RTX 3060 Ti, RTX 4090 y L4); no hay mediciones en otras GPUs.
- Para 256K de contexto la lectura del prompt tarda 25 minutos, lo que limita el uso interactivo a esa longitud.
- Idiomas soportados no disponibles: la model card no documenta la cobertura multilingue heredada de Qwen3-14B.
- La licencia Apache 2.0 se hereda de Qwen/Qwen3-14B; no hay restricciones adicionales declaradas por el autor para uso comercial, aunque la model card no lista terminos especificos sobre el motor NABI (codigo fuente en GitHub) mas alla de remitir a la licencia del modelo base.
- No hay datos sobre sesgos, tasa de alucinacion o comportamiento fuera de dominio especificos de esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/colt2822/Qwen3-14B-NABI-3.25bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio del motor NABI: https://github.com/colt2822/nabi
- Contacto del autor para cuantizaciones personalizadas o inferencia aislada: Colt@elyraon.com.co
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
