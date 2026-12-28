# loom-draft/unsloth-Qwen2.5-VL-3B-Instruct-loom

## Resumen

`loom-draft/unsloth-Qwen2.5-VL-3B-Instruct-loom` es un paquete de inferencia en formato Loom (programas `.loom` y tarjeta `model.json`) generado a partir del checkpoint GGUF `unsloth/Qwen2.5-VL-3B-Instruct-GGUF`, en su variante de cuantizacion `Qwen2.5-VL-3B-Instruct-UD-Q4_K_XL.gguf`, sin modificar los pesos. Lo publica la organizacion `loom-draft` y se genera con la herramienta `loom-port` (commit `85a695125d`), sin ningun LLM en el bucle de generacion. El modelo subyacente es Qwen2.5-VL-3B-Instruct, un modelo multimodal de 3.000 millones de parametros desarrollado por Alibaba Qwen.

Su relevancia no reside en el modelo en si, sino en el objetivo de ejecucion: el ecosistema Loom (ROCm/hrx-system) para GPU AMD, en concreto los equipos Strix Halo. El paquete incluye mediciones comparativas frente a llama.cpp ROCm (`llamacpp-rocm/b1417`) sobre el mismo GGUF y el mismo hardware, con ventajas de entre el 2 % y el 32 % en decodificacion y prefill en la mayoria de escenarios.

Es un artefacto en estado de borrador (*draft runtime*): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia, y es necesario compilar `loom-serve` desde el mismo commit de `loom-port`. Ademas, la implementacion Loom no soporta entrada de imagen, aunque el modelo original Qwen2.5-VL si la tiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base: Qwen2.5-VL-3B-Instruct, vision-language) |
| Parametros totales | 3.000 millones (segun el nombre del modelo base, Qwen2.5-VL-3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite configurado en el preset de Loom); el paquete se evalua con documentos de hasta 32k tokens |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, cuantizacion dinamica de Unsloth en 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programa Loom (`.loom`) con tarjeta `model.json` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: solo se identifica como Qwen2.5-VL-3B-Instruct, un modelo de vision-lenguaje de 3.000 millones de parametros de la familia Qwen2.5-VL de Alibaba, distribuido en GGUF por Unsloth con cuantizacion dinamica `UD-Q4_K_XL`. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO.

Lo especifico de este paquete es el proceso de compilacion: `loom-port` (commit `85a695125d`) genera los programas `.loom` a partir del GGUF sin modificar los pesos, contra ROCm/hrx-system `cffb8e5e85` con backports de runtime propios. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con un maximo de 4.096 tokens de salida por peticion (preset `max_tokens`) y concurrencia de 1 peticion simultanea. No hay decodificacion especulativa (no existe cabeza MTP en el GGUF ni drafter publicado para este modelo exacto), ni modo de razonamiento, ni tool calling.

## Capacidades

- Generacion de texto en formato conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de prompts largos: el preset admite hasta 40.960 tokens por peticion, con mediciones de prefill realizadas con documentos de 1k, 2k, 8k, 16k y 32k tokens.
- Concurrencia limitada a 1 peticion simultanea (medicion de 4 flujos agregados presente en la tabla, pero el preset declara 1 concurrente).
- Limite de salida de 4.096 tokens por peticion.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream (Qwen2.5-VL) si la admite.
- Tool calling / function calling: no aplicable segun la tarjeta del modelo.
- Modo de razonamiento o *thinking*: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo: sin determinar.

## Casos de uso

- Evaluacion de rendimiento en GPU AMD Strix Halo: el paquete incluye datos de decode y prefill frente a llama.cpp ROCm en el mismo hardware y con el mismo GGUF, lo que permite comparar motores de inferencia en condiciones controladas sin recompilar ni reencuadrar pesos.
- Despliegue de un asistente conversacional ligero en un mini-PC o portatil con AMD Strix Halo: con 3.000 millones de parametros en Q4 y 40.960 tokens de contexto, el modelo cabe en memoria unificada y ofrece 91,9 tok/s de decodificacion en prompt corto segun las mediciones del autor.
- Procesamiento de documentos largos en local: el prefill medido sobre documentos de hasta 32k tokens (1.500 tok/s en 32k, 3.603 tok/s en 2k) permite resumir o consultar documentos extensos sin enviar datos a la nube.
- Prototipado de servidores compatibles con OpenAI en entornos ROCm: al exponer `/v1/chat/completions`, se puede integrar como backend en clientes y orquestadores existentes que hablen el protocolo OpenAI.
- I+D de motores de inferencia alternativos: el paquete sirve como banco de pruebas para el runtime `loom-serve`, con configuraciones de espera activa en GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`pool_backing=fixed`).
- Evaluacion exploratoria de servicios de chat con una sola sesion concurrente: el preset esta pensado para un flujo unico, por lo que es adecuado para demos, pruebas internas y prototipos, no para cargas de produccion concurrentes.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1417` con el mismo GGUF (`-ngl 99 -cram 0 -c 65536 -np 1`):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 91,9 | +3 % |
| Decode tok/s, contexto de 2k | 88,5 | +2 % |
| Decode tok/s, contexto de 32k | 47,7 | -19 % |
| Prefill tok/s, documento de 1k | 3.565,9 | +30 % |
| Prefill tok/s, documento de 2k | 3.603,6 | +32 % |
| Prefill tok/s, documento de 8k | 2.898,6 | +21 % |
| Prefill tok/s, documento de 16k | 2.223,8 | +10 % |
| Prefill tok/s, documento de 32k | 1.500,1 | -1 % |
| 4 flujos, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia en la model card. Roofline: no calculado.

## Requisitos de hardware

- Hardware objetivo: GPU AMD Strix Halo (memoria unificada). Todas las mediciones se realizaron en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D07), Linux, a 85 W.
- VRAM estimada para inferencia: no disponible como cifra explicita; el checkpoint es de 3.000 millones de parametros en cuantizacion Q4_K_XL y el repo ocupa 0,0 GB en Hugging Face, por lo que el peso real reside en los ficheros `.loom` del paquete.
- GPU recomendadas: AMD Strix Halo (unico hardware documentado). No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, al menos en Strix Halo (memoria unificada), con las cifras de rendimiento citadas.
- Opciones de despliegue: `loom-serve` compilado desde `loom-port` commit `85a695125d` (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete, y Lemonade como cliente de descarga (`lemonade pull`). Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia.
- Latencia y throughput estimados: 91,9 tok/s de decode en prompt corto, 47,7 tok/s con contexto de 32k, y prefill entre 3.603 tok/s (2k) y 1.500 tok/s (32k). Valores medianos de 6 sesiones; el margen dentro de +-3 % se considera empate.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Motor/Formato | Licencia | Rendimiento en Strix Halo |
|---|---|---|---|---|---|
| Este paquete (Loom, Qwen2.5-VL-3B-Instruct UD-Q4_K_XL) | 3.000 millones | 40.960 tokens (preset) | Loom (`.loom` + `model.json`) | MIT | 91,9 tok/s decode corto; 3.603 tok/s prefill 2k |
| Mismo GGUF en llama.cpp ROCm b1417 | 3.000 millones | 65.536 configurados (`-c 65536`) | GGUF + llama.cpp ROCm | MIT | Base de comparacion: Loom +2 % a +32 % en la mayoria de filas, -19 % en decode 32k |
| Qwen2.5-VL-3B-Instruct original (upstream) | 3.000 millones | no disponible en la informacion | Pesos originales Qwen / GGUF Unsloth | MIT | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de otros fabricantes en el mismo hardware.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- La entrada de imagen, que si existe en el modelo base Qwen2.5-VL, no esta soportada por Loom; el paquete es efectivamente solo de texto.
- Sin tool calling, sin modo de razonamiento y sin decodificacion especulativa.
- Concurrencia maxima de 1 peticion simultanea y salida limitada a 4.096 tokens por peticion.
- Correctitud no demostrada: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran sin evidencia en la model card.
- Licencia MIT segun la tarjeta, pero conviene verificar las condiciones de los pesos base (Qwen2.5-VL) antes de uso comercial en produccion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; el uso en produccion requiere evaluacion de calidad propia, dado que no hay benchmarks de exactitud publicados.
- Idiomas soportados: no documentados.
- Rendimiento inferior a llama.cpp ROCm en decode con contexto de 32k (-19 %).
- Los resultados se midieron en un runner concreto de DevLab Dispatch y los runners varian entre sesiones.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-draft/unsloth-Qwen2.5-VL-3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen2.5-VL-3B-Instruct-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de referencia de loom-port: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/51738177542
