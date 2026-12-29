# 1bit-MONSTER/Qwen3-Coder-30B-A3B-Q4_0-H32-GGUF

## Resumen

Qwen3-Coder-30B-A3B-Q4_0-H32-GGUF es una cuantizacion experimental distribuida por 1bit-MONSTER sobre el modelo base Qwen/Qwen3-Coder-30B-A3B-Instruct del equipo Qwen. Se trata de un GGUF Q4_0 cuyos pesos de multiplicacion matricial, incluidos los expertos del bloque MoE, estan rotados mediante una transformada de Walsh-Hadamard de 32 puntos. El objetivo era habilitar la ruta de procesamiento de prompts del motor 1bit sobre AMD Strix Halo (Ryzen AI Max+ 395, GPU Radeon 8060S), ejecutando pesos de 4 bits por activaciones de 4 bits (W4A4) en las unidades matriciales de la GPU.

La relevancia actual del repositorio es documental mas que practica. El formato de rotacion H32 (`onebit.hadamard_q4_0 = 32`) fue eliminado del motor 1bit en el PR engine#306 (2026-10-05), de modo que `1bit serve` rechaza el archivo por nombre y el propio autor lo declara "declined". Ademas, el autor advierte explicitamente de que el archivo queda por debajo de su umbral de calidad (91,5 % de mismo top-1 y KLD medio de 0,048 en la ruta int8 exacta, frente a un umbral del 95 % respecto a BF16), por lo que no es una opcion recomendada para calidad.

El modelo base tiene 30.532.122.624 parametros totales segun los metadatos del Hub, arquitectura MoE con parametros activos del orden de 3B (segun la nomenclatura A3B del nombre), y la cuantizacion ocupa 16.503 MiB, equivalentes a 4,53 bits por peso. El repositorio completo pesa 17,3 GB y acumula 584 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3-Coder-30B-A3B-Instruct); cuantizacion GGUF Q4_0 con rotacion Walsh-Hadamard de 32 puntos en proyecciones de atencion y expertos enrutados |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible (nomenclatura A3B del modelo base, valor exacto no publicado) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_0 rotado (Hadamard H32) para atencion y expertos; embedding de tokens Q4_0 sin rotar; output head Q6_K; normas y router en F32; 4,53 bits por peso (16.503 MiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico formato, optimizado para el motor 1bit; incompatible en la practica con el resto de runtimes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Coder-30B-A3B-Instruct, un transformer con mezcla de expertos (MoE) y 30.532.122.624 parametros totales. La cuantizacion se genero a partir de la revision `b17cb02d` del GGUF Q8_0 de Unsloth mediante la herramienta `tools/hadamard_q4_0.py`, hoy eliminada del motor. Se rotaron con Hadamard de 32 puntos 336 tensores: las proyecciones de atencion y los expertos enrutados. El embedding de tokens se mantuvo en Q4_0 sin rotar (es una busqueda de fila, no una multiplicacion matricial), la cabeza de salida quedo en Q6_K y las normas y el router en F32.

No se aplico imatrix en este archivo: las claves `quantize.imatrix.*` que incluye son heredadas del Q8_0 de Unsloth y, segun la documentacion del motor, no tienen efecto sobre un Q4_0 rotado. No hay informacion sobre el entrenamiento del modelo base (datos, regimen de RLHF o DPO) en la informacion proporcionada; la innovacion tecnica de esta publicacion es exclusivamente la rotacion Hadamard aplicada a la cuantizacion para mantener las activaciones de 4 bits proximas al modelo completo en la ruta W4A4.

## Capacidades

- Generacion de texto conversacional (`conversational` en los tags) y generacion de codigo, heredadas del modelo base Qwen3-Coder-30B-A3B-Instruct.
- Ejecucion de la ruta W4A4 (pesos de 4 bits por activaciones de 4 bits) en las unidades matriciales de la GPU en AMD Strix Halo mediante ROCm.
- Ruta alternativa int8 exacta para comparativas de calidad (`GGML_W4A4_TENSORS=`).
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags).
- No hay informacion disponible sobre tool calling, capacidades de agente, multilingueismo, modo thinking ni otras capacidades especificas en la informacion proporcionada; estas dependerian del modelo base, no verificadas aqui.
- Advertencia: las capacidades reales quedan degradadas por la cuantizacion (88,7 % de mismo token top-1 en la ruta W4A4 por defecto) y, en la practica, por la retirada del soporte del formato en el motor 1bit.

## Casos de uso

- Reproduccion de experimentos de cuantizacion W4A4: el archivo sirve como registro reproducible de las mediciones publicadas (prefill 2.156 tok/s en pp512, KLD 0,081) para quien investigue rotaciones Hadamard aplicadas a MoE de 30B con activaciones de 4 bits.
- Referencia academica de metodologia: permite estudiar por que la rotacion reduce la KLD frente a un Q4_0 sin rotar (0,081 frente a 0,137) y como afecta a la precision de los expertos enrutados.
- Auditoria de rendimiento en Strix Halo: los datos de tiempo al primer token y tok/s efectivos publicados (13,4 tok/s con 16.384 tokens de prompt frente a 8,6 tok/s en Vulkan Q4_K_M) sirven para planificar la capacidad de la ruta de prompt processing en Ryzen AI Max+ 395.
- Documentacion de compatibilidad de formatos: el repo explica por que un GGUF con pesos rotados carga en llama.cpp pero produce resultados basura, caso de interes para desarrolladores de runtimes de inferencia.
- Estudio de transicion entre herramientas: ilustra el impacto de retirar un formato (engine#306) y como un artefacto publicado puede quedar inutilizable en semanas, relevante para disenos de versionado de cuantizaciones.
- No es adecuado como modelo de produccion para generacion de codigo ni para atencion al cliente: el propio autor indica que, para calidad, se use un GGUF de 5 bits o superior del mismo modelo base (por ejemplo un UD-Q4_K_XL).

## Benchmarks y rendimiento

Rendimiento efectivo en AMD Strix Halo (Radeon 8060S), medido con `tools/e2e_bench.py`, 256 tokens de salida, mediana de 3 ejecuciones, tok/s efectivos (primer token mas respuesta):

| Tokens de prompt | 512 | 2.048 | 8.192 | 16.384 |
|---|---|---|---|---|
| Vulkan, Q4_K_M | 70,7 | 52,1 | 20,3 | 8,6 |
| ROCm W4A4, este archivo | 66,6 | 55,0 | 27,0 | 13,4 |
| `1bit serve --long-model` (ambos) | 71,3 | 53,1 | 25,5 | 13,1 |

Con 16.384 tokens de prompt, el primer token llega a los 13,8 s, frente a 24,9 s en la ruta comparativa.

Calidad y uso de llama-bench (3 repeticiones) sobre build ROCm reducido, KLD frente al Q8_0 de Unsloth en wikitext-2 (40 x 512; PPL del Q8_0 de referencia: 8,489):

| Configuracion | pp512 | pp2048 | tg128 | KLD medio | Mismo top token |
|---|---|---|---|---|---|
| Ruta int8 exacta (`GGML_W4A4_TENSORS=`) | 1.218 | 1.186 | 79,0 | 0,048 | 91,5 % |
| W4A4 en atencion y expertos (por defecto) | 2.156 | 2.048 | 79,2 | 0,081 | 88,7 % |
| W4A4 sobre Q4_0 sin rotar (comparativa) | 2.155 | 2.058 | 79,0 | 0,137 | 85,3 % |

No se han publicado resultados sobre benchmarks estandar del modelo base (MMLU, HumanEval, GSM8K u otros) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: 16.503 MiB de pesos (4,53 bits por peso) mas KV cache; el repo completo ocupa 17,3 GB.
- Hardware de referencia: AMD Strix Halo (Ryzen AI Max+ 395 con Radeon 8060S), ruta ROCm; con Vulkan y Q4_K_M se obtienen 70,7 tok/s efectivos a 512 tokens de prompt, valores comparables en la misma maquina.
- GPU de NVIDIA u otras: no disponible; no se han publicado mediciones fuera de Strix Halo.
- Cabida en GPU de consumo: los 16,5 GiB excluyen GPUs de 16 GB en la practica para contexto util; una RTX 4090 (24 GB) podria almacenar los pesos, pero no hay mediciones publidas y el formato rotado no se ejecuta correctamente fuera de la ruta especializada.
- Opciones de despliegue: el motor 1bit en su version anterior a engine#306 (hoy rechaza el archivo); `llama-bench` y llama.cpp cargan el GGUF pero calculan valores incorrectos al estar los pesos rotados; vLLM, TGI, Ollama y servidores GGUF estandar no estan soportados para este formato.
- Latencia y throughput: 13,8 s hasta el primer token con 16.384 tokens de prompt; 79 tok/s en tg128; 2.156 tok/s en pp512 en la ruta W4A4.
- Repositorio completo: 17,3 GB; 584 descargas y 1 like.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento comparado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (Q4_0-H32) | 30.532.122.624 | no disponible | 88,7 % mismo top-1, KLD 0,081 frente a Q8_0 | Apache-2.0 | Publicado, pero no cargable por el motor 1bit actual |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (base) | 30.532.122.624 | no disponible | Referencia; el propio autor recomienda 5 bits o mas para calidad | Apache-2.0 | Disponible |
| unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF (Q8_0) | 30.532.122.624 | no disponible | PPL 8,489 en wikitext-2, referencia de calidad del experimento | Apache-2.0 | Disponible |
| GGUF Q4_K_M del mismo modelo (Vulkan) | 30.532.122.624 | no disponible | 70,7 tok/s a 512 tokens; 8,6 tok/s a 16.384 tokens; calidad superior al archivo rotado segun el autor | Apache-2.0 | Disponible |

## Limitaciones y advertencias

- Por debajo del umbral de calidad del autor: maximo 91,5 % de mismo top-1 y KLD medio 0,048 en la ruta int8 exacta, frente a un umbral del 95 % respecto a BF16; en la ruta W4A4 por defecto baja a 88,7 % y KLD 0,081. No es una opcion para produccion ni para tareas sensibles a la precision.
- Formato obsoleto: el motor 1bit dejo de soportar `onebit.hadamard_q4_0 = 32` en engine#306 (2026-10-05); `1bit serve` rechaza el archivo por nombre y el repositorio consta como "declined" (#3723).
- Riesgo de resultados silenciosamente incorrectos: llama.cpp carga el GGUF pero produce basura al estar los pesos rotados; cualquier uso fuera de la ruta especializada debe considerarse invalido.
- Sin imatrix efectivo: las claves `quantize.imatrix.*` son heredadas del Q8_0 de Unsloth y no aplican a un Q4_0 rotado.
- Licencia Apache-2.0: permisiva para uso comercial, pero heredada del modelo base Qwen3-Coder, cuyas condiciones adicionales no se detallan en la informacion proporcionada.
- Idiomas y sesgos: no disponible; el repositorio no aporta informacion sobre composicion del dataset ni sesgos conocidos.
- Longitud de contexto: no disponible; las mediciones cubren hasta 16.384 tokens de prompt.
- Requiere hardware y software muy especificos (Strix Halo con ROCm y una build antigua del motor 1bit), lo que limita su portabilidad y reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3-Coder-30B-A3B-Q4_0-H32-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Fuente de cuantizacion (Unsloth Q8_0): https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF
- Motor 1bit en GitHub: https://github.com/1bit-MONSTER/engine
- PR que retiro el formato H32 (engine#306): https://github.com/1bit-MONSTER/engine/pull/306
- Guia de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales de laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Familias de modelos del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de inicio del autor: https://huggingface.co/1bit-MONSTER#start-here
- Licencia: https://huggingface.co/1bit-MONSTER/Qwen3-Coder-30B-A3B-Q4_0-H32-GGUF/blob/main/LICENSE
