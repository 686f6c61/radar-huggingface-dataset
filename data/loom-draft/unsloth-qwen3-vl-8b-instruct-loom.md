# loom-draft/unsloth-Qwen3-VL-8B-Instruct-loom

## Resumen

`loom-draft/unsloth-Qwen3-VL-8B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3-VL-8B-Instruct-GGUF`, en concreto la cuantizacion `Qwen3-VL-8B-Instruct-UD-Q4_K_XL.gguf`. El modelo subyacente es Qwen3-VL-8B-Instruct, un modelo multimodal de 8.000 millones de parametros de la familia Qwen3-VL de Alibaba, orientado a tareas de imagen-texto-a-texto. El autor del paquete es `loom-draft`, y el pipeline declarado en Hugging Face es `image-text-to-text`.

La relevancia de este repositorio no esta en el modelo en si, sino en el runtime: Loom es un stack de inferencia para GPUs AMD (ROCm/hrx-system) que apunta a hardware consumer y de estacion de trabajo, en concreto AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070). El paquete se genero con `loom-port` sin intervencion de un LLM en el bucle, y su tarjeta publica mediciones comparativas frente a llama.cpp ROCm en Strix Halo.

La licencia declarada es MIT y el modelo base es de la familia Qwen3-VL. El repositorio tiene 103 descargas y 0 likes en el momento de la consulta, y se encuentra en estado de borrador ("draft runtime"): requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen3-VL-8B-Instruct, multimodal imagen-texto) |
| Parametros totales | 8.000 millones (segun el nombre del modelo base, Qwen3-VL-8B-Instruct) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; en Radeon gfx1201 16 GB con `--memory_bytes=15000000000` sirve hasta 59.392 tokens por peticion |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unsloth Dynamic 4-bit K-quant extra large) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` (generado por loom-port) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Qwen3-VL-8B-Instruct ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO). Lo unico verificable es que se trata de un modelo de la familia Qwen3-VL con capacidad de entrada imagen-texto y salida de texto, con 262.144 tokens de contexto nativo y un tamano de 8.000 millones de parametros.

El elemento tecnico diferenciador de este repositorio es el runtime Loom: un compilador/generador (`loom-port`) que traduce el GGUF a programas `.loom` ejecutables sobre ROCm/hrx-system, con soporte de espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`), gestion de memoria con pool fijo (`--pool_backing=fixed`) y slabs separados para estado (`--state_slab_bytes`) y pesos (`--weight_slab_bytes`). La tarjeta indica explicitamente que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible (`n/a`).

## Capacidades

- Generacion de texto multimodal: el pipeline declarado es `image-text-to-text`, lo que implica entrada de imagen y texto con salida de texto.
- Contexto largo: 262.144 tokens nativos, con hasta 59.392 tokens por peticion en la configuracion de 16 GB para gfx1201.
- Servidor compatible con la API OpenAI: `loom-serve` expone `/v1/chat/completions` con el identificador de modelo `Qwen/Qwen3-VL-8B-Instruct`.
- Integracion con Lemonade (`lemonade pull loom-draft/unsloth-Qwen3-VL-8B-Instruct-loom`).
- Soporte de multiples streams concurrentes: la metodologia de benchmark menciona 4 peticiones en paralelo, aunque el valor agregado de decode no se registro.
- Tool calling, function calling, modo thinking, agentes multi-paso, audio y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal local en hardware AMD consumer: ejecutar un modelo vision-lenguaje de 8B en una RX 9070 XT o RX 9070 de 16 GB mediante `loom-serve`, evitando depender de GPUs NVIDIA o de servicios en la nube.
- Despliegue en equipos Strix Halo (Ryzen AI Max+ 395): usar el preset `chat` con `--pool_backing=fixed` para servir el modelo en un mini-PC o portatil con memoria unificada, con un rendimiento de decode de 42,0 tok/s en prompt corto segun la tarjeta.
- Analisis de documentos largos con imagenes: aprovechar los 262.144 tokens de contexto nativo (limitado a 59.392 en gfx1201 16 GB) para procesar informes, capturas o PDFs renderizados junto con texto extenso.
- Prototipado de asistentes visuales: servir la API OpenAI-compatible en `127.0.0.1:8080` y conectar clientes existentes sin reescribir codigo, cambiando solo la URL base y el nombre del modelo.
- Evaluacion comparativa de runtimes AMD: usar el paquete como banco de pruebas reproducible frente a llama.cpp ROCm (`llamacpp-rocm/b1411`), con la misma cuantizacion y los mismos prompts.
- Integracion en pipelines de Lemonade: desplegar el modelo como endpoint local gestionado por Lemonade para aplicaciones de escritorio que necesiten vision-lenguaje sin salida a internet.
- Experimentacion con cuantizacion dinamica de unsloth: validar el comportamiento de UD-Q4_K_XL en tareas de imagen-texto antes de escalar a modelos mayores de la familia Qwen3-VL.

## Benchmarks y rendimiento

La tarjeta publica mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm en AMD Strix Halo (gfx1151), a 85 W de limite de potencia, con el mismo GGUF y los mismos prompts. Los valores son la mediana de 3 sesiones. No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 42,0 | +1 % |
| Decode tok/s, contexto 2k | 39,5 | +1 % |
| Decode tok/s, contexto 32k | 21,2 | -5 % |
| Prefill tok/s, documento 1k | 571,5 | -52 % |
| Prefill tok/s, documento 2k | 368,8 | -69 % |
| Prefill tok/s, documento 8k | 117,3 | -89 % |
| Prefill tok/s, documento 16k | 57,6 | -94 % |
| Prefill tok/s, documento 32k | 28,3 | -96 % |
| 4 streams, decode agregado | no registrado | no registrado |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Metodologia: comparacion contra llama.cpp ROCm `llamacpp-rocm/b1411` con los argumentos `-ngl 99 -cram 0 -c 65536 -np 1`, sin barrido de ajuste en ninguno de los dos motores. Loom servido con espera activa. Medicion realizada el 2026-12-18 en runners AMD DevLab Dispatch Strix Halo (X2-LA03-S04-D02), Linux, con `loom-serve` del commit `c78994a957` de loom-port sobre hrx-system `4804a02`. Un margen dentro de +-3 % se considera empate.

## Requisitos de hardware

- VRAM/presupuesto de memoria: en Radeon gfx1201 de 16 GB el paquete se sirve con `--memory_bytes=15000000000` (15 GB), `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`, lo que permite hasta 59.392 tokens por peticion.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- GPUs NVIDIA (A100, H100, RTX 4090) y otras: no soportadas por este paquete, que depende de ROCm/hrx-system.
- Despliegue: `loom-serve` (compilado desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia.
- Throughput medido en Strix Halo: 42,0 tok/s de decode en prompt corto, 39,5 tok/s a 2k de contexto, 21,2 tok/s a 32k; prefill de 571,5 tok/s con documento de 1k y 28,3 tok/s con documento de 32k.
- Throughput en gfx1201 16 GB: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-VL-8B-Instruct-loom` | 8B | 262.144 nativo; 59.392 en gfx1201 16 GB | MIT | `.loom` + GGUF UD-Q4_K_XL, runtime Loom (AMD ROCm) | Paquete draft; requiere `loom-serve` de un commit concreto |
| `unsloth/Qwen3-VL-8B-Instruct-GGUF` | 8B | 262.144 | MIT (heredada) | GGUF, runtime llama.cpp / otros | Modelo base sin empaquetar; portable a multiples motores |
| llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF | 8B | 262.144 | MIT (heredada) | GGUF, runtime llama.cpp | Referencia de la comparativa; mejor prefill, decode similar |

No se dispone de datos en la informacion proporcionada sobre otros modelos comparables de la misma categoria (por ejemplo, otros vision-lenguaje de 7-9B) ni de sus resultados en benchmarks de calidad.

## Limitaciones y advertencias

- Estado de borrador: el paquete depende de `loom-serve` compilado desde el commit `c78994a957` de loom-port; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlo. En produccion esto implica mantener una build propia y fijada a un commit.
- Rendimiento de prefill muy inferior a llama.cpp en documentos largos: entre -52 % (1k) y -96 % (32k). Para cargas con prompts extensos, Loom no es la opcion recomendada segun los propios datos de la tarjeta.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que no se puede acelerar el decode con drafting.
- Contexto efectivo reducido en gfx1201 16 GB: el limite de memoria de 15 GB restringe el contexto por peticion a 59.392 tokens frente a los 262.144 nativos.
- Compatibilidad de hardware restringida: solo AMD Strix Halo (gfx1151) y Radeon gfx1201 16 GB; no hay soporte documentado para NVIDIA ni para otras arquitecturas AMD.
- Rendimiento en gfx1201 no publicado: las mediciones de la tarjeta corresponden exclusivamente a Strix Halo.
- Sesgos, riesgo de alucinacion y limitaciones de idioma: no disponible en la informacion proporcionada; deben evaluarse sobre el modelo base Qwen3-VL-8B-Instruct.
- Licencia MIT declarada en el repositorio: permite uso comercial, pero conviene verificar las condiciones del modelo base `unsloth/Qwen3-VL-8B-Instruct-GGUF` antes de desplegar en produccion.
- Repositorio con 103 descargas y 0 likes: ecosistema muy incipiente, sin evidencia de adopcion en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-VL-8B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-VL-8B-Instruct-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50335037865): https://github.com/loom-fun/loom-port/actions/runs/50335037865
- Fichero de metricas brutas: https://huggingface.co/loom-draft/unsloth-Qwen3-VL-8B-Instruct-loom/blob/main/info.json
