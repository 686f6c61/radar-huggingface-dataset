# loom-draft/PhillyLabs-KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-loom

## Resumen

`loom-draft/PhillyLabs-KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-loom` es un paquete de despliegue en formato Loom (ficheros `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `Q4_K_M` del modelo base `PhillyLabs/KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS`. No es un modelo nuevo ni un fine-tuning: es un empaquetado de inferencia orientado a GPU AMD (en concreto Strix Halo) que permite servir el GGUF mediante `loom-serve` o Lemonade con una API compatible con OpenAI.

El modelo subyacente es un MoE de 35B parametros totales y 3B activos (segun el sufijo `35B-A3B` del nombre), afinado para generacion de codigo y con las capas de censura eliminadas ("abliterated", "uncensored"). El paquete ocupa 0,1 GB, lo que indica que no contiene los pesos completos sino los programas y metadatos de runtime; los pesos se descargan aparte con `loom-fetch`.

Su relevancia es acotada pero concreta: es una de las pocas formas documentadas de ejecutar este GGUF en GPUs AMD con un runtime propio (hrx-loom) y con mediciones publicadas frente a llama.cpp ROCm. El aviso de "draft runtime" y la ausencia de evidencia en las puertas de correccion lo convierten en material experimental, no de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del modelo base KAT-Coder-V2.5-Dev; detalles de capas no disponibles |
| Parametros totales | 35B (segun nomenclatura `35B-A3B`) |
| Parametros activos | 3B (segun nomenclatura `35B-A3B`) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF se sirve con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa Loom `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `KAT-Coder-V2.5-Dev-35B-A3B`, un transformer con mezcla de expertos de 35B parametros totales y 3B activos. El paquete Loom no modifica los pesos: el README indica explicitamente que se genera a partir del GGUF "unmodified". No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF, DPO u otra fase de alineamiento.

El elemento diferencial de este repositorio no es el modelo sino el runtime: `loom-port` (commit `c78994a957`) genera los programas `.loom` contra `ROCm/hrx-system` (`4804a0259e`) con backports propios. El README advierte que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade aun no pueden servir estos programas, y que hay que compilar `loom-serve` desde ese commit con Bazel. Tampoco hay cabeza MTP en el GGUF ni drafter publicado, por lo que la decodificacion especulativa queda marcada como no aplicable.

## Capacidades

- Generacion de texto y codigo: el modelo base esta afinado para tareas de programacion (sufijo `Coder`).
- Razonamiento y modo thinking: estado "not determined" en la tabla de features del paquete.
- Tool calling / function calling: estado "not determined".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene segun el README.
- Entrada y salida de audio: no aplicable.
- API compatible con OpenAI: endpoint `/v1/chat/completions` en `http://127.0.0.1:8080`.
- Concurrencia: 1 peticion concurrente.
- Salida maxima: 4.096 tokens (preset `max_tokens`).
- Multilingue: no disponible.

## Casos de uso

- Asistente de codigo en estacion de trabajo AMD: servir el GGUF con `loom-serve` sobre una GPU Strix Halo y consultar el endpoint `/v1/chat/completions` desde un IDE o un cliente compatible con OpenAI. Es adecuado porque el paquete incluye el preset y las mediciones de throughput para ese hardware concreto.
- Evaluacion comparativa de runtimes AMD: usar las filas de decode y prefill publicadas (71,7 tok/s en prompt corto, 1.604,2 tok/s de prefill a 2k) como referencia para medir otro backend sobre el mismo GGUF y el mismo runner.
- Generacion de codigo sin filtros de contenido: el modelo base esta marcado como "abliterated" y "uncensored", por lo que encaja en tareas donde las politicas de rechazo del modelo original resultan un obstaculo, siempre que el uso cumpla la licencia MIT y la legislacion aplicable.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion y un prefill medido de 1.144,1 tok/s a 32k, es viable resumir o analizar ficheros de codigo extensos en una sola pasada.
- Banco de pruebas de kernels generados: el paquete expone puertas de correccion (`kernel_tests`, `golden`) pensadas para validar los kernels generados por `loom-port` frente a implementaciones de referencia y frente a llama.cpp.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/...` permite desplegar el paquete desde el gestor de modelos de Lemonade, aunque el README advierte de la limitacion de version del runtime.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, sobre AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 71,7 | +0 % |
| Decode tok/s, contexto 2k | 69,2 | +1 % |
| Decode tok/s, contexto 32k | 50,5 | -11 % |
| Prefill tok/s, documento 1k | 1.335,9 | +7 % |
| Prefill tok/s, documento 2k | 1.604,2 | +20 % |
| Prefill tok/s, documento 8k | 1.633,3 | +18 % |
| Prefill tok/s, documento 16k | 1.413,4 | +10 % |
| Prefill tok/s, documento 32k | 1.144,1 | +2 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones (4 muestras para `decode_2k`, una muestra para el resto), sin barrido de ajuste en ninguno de los dos motores, con argumentos de llama.cpp `-ngl 99 -cram 0 -c 65536 -np 1`. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Medicion del 2026-12-18 en el runner X2-LA03-S01-D07. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 35B parametros en Q4_K_M, el peso de los pesos ronda los 20 GB, pero la cifra no aparece en la informacion proporcionada.
- GPU recomendadas: AMD Strix Halo (unico hardware con mediciones publicadas, a 85 W de limite de potencia). No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay confirmacion de que el paquete funcione en GPUs consumer NVIDIA; el runtime es especifico de ROCm/AMD.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con Bazel), Lemonade (`lemonade pull`), y descarga con `loom-fetch`. Para comparar, llama.cpp ROCm con el mismo GGUF.
- Ajustes de runtime documentados: `completion_spin_ns=4294967295` para espera activa de completions en GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado.
- Latencia y throughput: los valores de la tabla de benchmarks anteriores (decode 50,5-71,7 tok/s; prefill 1.144,1-1.633,3 tok/s) en Strix Halo a 85 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (KAT-Coder-V2.5-Dev-35B-A3B, Loom) | 35B totales / 3B activos | 40.960 tokens por peticion | Decode 71,7 tok/s y prefill 1.633,3 tok/s en Strix Halo | MIT | Hugging Face, 113 descargas |
| Mismo GGUF en llama.cpp ROCm b1411 | 35B / 3B | 65.536 tokens (`-c 65536`) | Referencia de la comparativa; Loom le supera en prefill (+2 % a +20 %) y pierde en decode a 32k (-11 %) | MIT | Disponible via llama.cpp |
| Modelo base sin empaquetar (`PhillyLabs/KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS`) | 35B / 3B | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de otros modelos MoE de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision de `hrx-system` que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servir; hay que compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: la puerta `kernel_tests` figura como "no evidence" y la puerta `golden` (comparacion de tokens greedy y top-5 log contra llama.cpp) aparece truncada en la model card, sin resultado legible.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo figuran como "not determined".
- Sin vision ni audio: Loom no soporta entrada de imagen aunque el modelo upstream si la tenga; audio no aplica.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens por preset.
- Modelo "abliterated" y "uncensored": se han eliminado capas de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o danino sin filtros. La licencia MIT no exime de responsabilidad legal por el uso.
- Riesgo de alucinacion: no hay evaluaciones de calidad publicadas que permitan acotarlo.
- Idiomas soportados no disponibles; no se puede asumir un buen rendimiento en castellano.
- Hardware: solo hay mediciones en AMD Strix Halo; el soporte en otras GPUs no esta documentado.
- Repositorio con 0 likes y 113 descargas: no hay senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/PhillyLabs-KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-loom
- Modelo base: https://huggingface.co/PhillyLabs/KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50224237827

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, sin relacion con este runtime; no se han incluido como enlaces relevantes.
