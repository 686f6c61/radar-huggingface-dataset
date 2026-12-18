# loom-draft/bartowski-Meta-Llama-3.1-8B-Instruct-loom

## Resumen

`loom-draft/bartowski-Meta-Llama-3.1-8B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF cuantizado `Meta-Llama-3.1-8B-Instruct-Q4_K_M.gguf` de `bartowski/Meta-Llama-3.1-8B-Instruct-GGUF`. No es un modelo nuevo ni un fine-tune: el autor (loom-draft) empaqueta el GGUF sin modificar mediante la herramienta `loom-port`, que compila kernels y artefactos de ejecucion para el runtime `hrx-loom` sobre ROCm, orientado a GPUs AMD (en concreto, Strix Halo).

El modelo subyacente es Llama 3.1 8B Instruct de Meta, un transformer denso de 8.000 millones de parametros con 128.000 tokens de contexto nativo y licencia Llama 3.1 Community License. Este paquete concreto hereda la licencia MIT declarada por el autor del empaquetado, aunque el uso del modelo base sigue sujeto a los terminos de Meta. Su relevancia es acotada: sirve para ejecutar Llama 3.1 8B Instruct Q4_K_M en GPUs AMD mediante el stack Loom, con un rendimiento de decodificacion comparable a llama.cpp ROCm en contextos de 2k a 32k, pero con prefill notablemente inferior.

El repositorio tiene un tamano de 0,0 GB y 26 descargas, y se publico como borrador (draft runtime): requiere `loom-serve` compilado desde un commit concreto de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1 8B Instruct, modelo base de Meta) |
| Parametros totales | 8.000 millones (8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens por peticion en este paquete (contexto nativo del modelo base: 128.000 tokens) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom se genera a partir de esa unica cuantizacion |
| Idiomas soportados | no disponible en la informacion del paquete (el modelo base Llama 3.1 soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | MIT (declarada en el paquete); el modelo base se rige por Llama 3.1 Community License |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `model.json` para el runtime hrx-loom |

## Arquitectura y entrenamiento

El paquete no introduce cambios en el modelo: es una exportacion del GGUF `Meta-Llama-3.1-8B-Instruct-Q4_K_M.gguf` de bartowski a artefactos Loom generados por `loom-port` (commit `c78994a957`), compilados contra ROCm/hrx-system (`4804a0259e`). La arquitectura subyacente es la de Llama 3.1 8B Instruct: transformer denso con atencion por grupos (GQA), 32 capas, dimension de modelo 4.096 y ventana de contexto nativa de 128.000 tokens. No hay datos en la informacion disponible sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO); esa informacion corresponde a la model card original de Meta, no incluida aqui.

La innovacion tecnica del paquete es de runtime, no de modelo: `loom-port` genera kernels y programas `.loom` especificos para la GPU AMD objetivo, con opciones como espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con 1 peticion concurrente, 40.960 tokens de contexto por peticion y un maximo de 4.096 tokens de salida definido en el preset. No hay decodificacion especulativa (el GGUF no tiene cabeza MTP ni existe drafter publicado para este modelo exacto).

## Capacidades

- Generacion de texto conversacional en formato chat (plantilla Instruct de Llama 3.1).
- Razonamiento, codigo y matematicas heredados del modelo base Llama 3.1 8B Instruct (no se documentan evaluaciones en este paquete).
- Servidor HTTP con API estilo OpenAI: `POST /v1/chat/completions`.
- Contexto de 40.960 tokens por peticion en la configuracion del preset.
- Salida maxima de 4.096 tokens por peticion (`max_tokens` del preset).
- Concurrencia: 1 peticion simultanea.
- Tool calling / function calling: no determinado en la model card.
- Muestreo (sampling): no determinado en la model card.
- Modo de razonamiento o thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen o audio: no aplicable (modelo solo texto).
- Capacidades multilingues: no disponibles en la informacion del paquete.

## Casos de uso

- Asistente conversacional local en GPU AMD: el paquete sirve un endpoint compatible con OpenAI en `127.0.0.1:8080`, por lo que puede conectarse a clientes y frameworks que hablen con la API de OpenAI sin cambios de codigo, aprovechando los 40.960 tokens de contexto por peticion.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, el modelo puede resumir o responder preguntas sobre documentos de decenas de miles de tokens, aunque el prefill cae de forma pronunciada a partir de 8k tokens (390,8 tok/s a 8k frente a 931,2 tok/s a 1k), por lo que es mas adecuado para documentos de hasta ~4k-8k tokens si la latencia importa.
- Evaluacion del stack Loom sobre Strix Halo: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm (mismo GGUF, mismo runner DevLab a 85 W), util para comparar el rendimiento del runtime en tareas de decodificacion y prefill.
- Generacion de codigo y texto en entornos sin GPU NVIDIA: al ejecutarse sobre ROCm en AMD Strix Halo, permite disponer de un modelo Instruct de 8B en hardware AMD integrado, con decodificacion de 38-41 tok/s en contextos cortos y de 2k.
- Prototipado de aplicaciones de chat de un solo usuario: la limitacion a 1 peticion concurrente y 4.096 tokens de salida lo hace adecuado para asistentes personales o herramientas de escritorio, no para servicios multiusuario.
- Integracion con Lemonade: el paquete se puede descargar con `lemonade pull loom-draft/bartowski-Meta-Llama-3.1-8B-Instruct-loom`, si bien la model card advierte de que las versiones publicadas de Lemonade y hrx-loom 0.3.0 todavia no pueden servirlo y hace falta compilar `loom-serve` desde el commit indicado.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1410` usando el mismo GGUF y los mismos prompts (mediana de 3 sesiones; margen dentro de +-3 % se considera empate):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 38,0 | -13 % |
| Decode tok/s, contexto 2k | 41,3 | +0 % |
| Decode tok/s, contexto 32k | 24,0 | -2 % |
| Prefill tok/s, documento 1k | 931,2 | -25 % |
| Prefill tok/s, documento 2k | 851,0 | -31 % |
| Prefill tok/s, documento 8k | 390,8 | -65 % |
| Prefill tok/s, documento 16k | 216,0 | -78 % |
| Prefill tok/s, documento 32k | 113,6 | -86 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las puertas de correccion del paquete (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un GGUF Q4_K_M de 8B ocupa aproximadamente 4,9 GB de pesos, mas el pool de memoria del preset (con `--pool_backing=fixed` se reserva por adelantado).
- GPU objetivo: AMD Strix Halo (medido en runners DevLab Dispatch, p. ej. X2-LA03-S03-D08) a 85 W; el runtime usa `--device=amdgpu://`.
- GPU NVIDIA: no soportada por este paquete (el runtime es ROCm/hrx-loom).
- Cabe en GPU de consumo: si, en APUs AMD Strix Halo; no hay datos para GPUs AMD discretas de consumo.
- Opciones de despliegue: `loom-serve` (compilado desde `loom-port` commit `c78994a957` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descarga, y Lemonade (con la advertencia de que las versiones publicadas aun no lo sirven).
- Latencia y throughput: 38,0 tok/s de decode en prompt corto, 41,3 tok/s a 2k y 24,0 tok/s a 32k; prefill de 931,2 tok/s a 1k y 113,6 tok/s a 32k. Con espera activa (`completion_spin_ns=4294967295`) el proceso consume CPU mientras hay trabajo en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Llama 3.1 8B Instruct Q4_K_M en Loom) | 8B denso | 40.960 tokens por peticion | 38-41 tok/s decode en Strix Halo; prefill hasta 931 tok/s a 1k | MIT (paquete); Llama 3.1 Community License (base) | Hugging Face, 26 descargas, runtime borrador |
| Llama 3.1 8B Instruct Q4_K_M en llama.cpp ROCm | 8B denso | 65.536 tokens configurados en la comparativa (`-c 65536`) | Referencia de la comparativa: hasta +13 % en decode corto y hasta +86 % en prefill a 32k | Llama 3.1 Community License | Ampliamente disponible |
| Llama 3.1 8B Instruct Q4_K_M en llama.cpp Vulkan | 8B denso | no disponible | Usado como segundo backend en el margen vs mejor llama.cpp | Llama 3.1 Community License | Ampliamente disponible |

No se dispone de datos en la informacion proporcionada para comparar con otros modelos de 8B (p. ej. Qwen o Mistral) en este runtime.

## Limitaciones y advertencias

- Runtime en estado borrador: los programas se generaron con `loom-port` commit `c78994a957` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la model card; no hay verificacion publicada de que las salidas coincidan con la referencia de llama.cpp.
- Prefill muy inferior a llama.cpp en contextos largos: -65 % a 8k, -78 % a 16k y -86 % a 32k, lo que penaliza tareas de lectura de documentos largos.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens, insuficiente para servicios multiusuario o generaciones muy largas.
- Tool calling y muestreo no determinados: no se documenta si el endpoint soporta function calling ni que parametros de sampling acepta.
- Sin decodificacion especulativa ni cabeza MTP en el GGUF.
- Solo texto: sin vision ni audio; sin modo de razonamiento.
- Licencia: el paquete declara MIT, pero el modelo base Llama 3.1 esta sujeto a la Llama 3.1 Community License de Meta, con sus condiciones de uso comercial y atribucion; conviene revisar ambas antes de produccion.
- Hardware restringido: solo AMD con ROCm (probado en Strix Halo); no hay soporte documentado para NVIDIA ni para GPUs AMD discretas.
- Sesgos y alucinaciones: no hay informacion especifica en el paquete; son los conocidos del modelo base Llama 3.1 8B Instruct.
- Idiomas: no disponibles en la informacion del paquete; el modelo base soporta ocho idiomas oficiales, con calidad variable fuera del ingles.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-Meta-Llama-3.1-8B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Meta-Llama-3.1-8B-Instruct-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion DevLab Dispatch de referencia: https://github.com/loom-fun/loom-port/actions/runs/50033272528
