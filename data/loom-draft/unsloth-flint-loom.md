# loom-draft/unsloth-flint-loom

## Resumen

`loom-draft/unsloth-flint-loom` es un paquete de despliegue para el runtime Loom (ROCm/hrx-system) generado a partir del checkpoint GGUF sin modificar `unsloth/flint-GGUF`, en su variante cuantizada `flint-UD-Q4_K_XL.gguf`. No es un modelo entrenado desde cero ni un fine-tune: es una conversión de formato que traduce los pesos GGUF a programas `.loom` y una tarjeta `model.json`, producida con la herramienta `loom-port` (commit `85a695125d`) sin intervención de un LLM en el proceso. Su propósito es servir el modelo `flint` sobre GPUs AMD Strix Halo mediante `loom-serve` o Lemonade, exponiendo una API compatible con OpenAI.

El interés del paquete es fundamentalmente de infraestructura: incluye mediciones comparativas frente a llama.cpp ROCm (`llamacpp-rocm/b1413`) sobre runners AMD DevLab Dispatch Strix Halo a 85 W, con 66,4 tok/s de decodificación en prompt corto (+7 % frente al mejor llama.cpp) y 647,1 tok/s de prefill con documento de 1k tokens (-59 %). El contexto declarado es de 40.960 tokens por petición, con 1 petición concurrente y un máximo de 4.096 tokens de salida.

Es relevante ahora porque documenta una alternativa de runtime para inferencia GGUF en hardware AMD de gama integrada, aunque se publica como borrador: requiere compilar `loom-serve` desde el commit de `loom-port` indicado, ya que hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas. El repositorio tiene 43 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF de origen, arquitectura del modelo base no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | programas `.loom` + `model.json` (generados desde GGUF `flint-UD-Q4_K_XL.gguf`) |
| Modelo base | unsloth/flint-GGUF |
| Concurrencia | 1 petición concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | `/v1/chat/completions` estilo OpenAI |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo subyacente: no se indica si es un transformer denso, un MoE o un modelo híbrido, ni el número de parámetros, capas o cabezas de atención. Lo único determinable es que el checkpoint de origen es un GGUF cuantizado en formato `UD-Q4_K_XL` (cuantización dinámica de Unsloth), lo que implica que los pesos servidos están comprimidos a 4 bits con mezclas de precisión por tensor.

Tampoco hay datos sobre el entrenamiento: no se especifican tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. La tarjeta tampoco menciona innovaciones como decodificación especulativa: de hecho, la tabla de características marca la decodificación especulativa como "no aplicable" y la metodología de benchmark aclara que el GGUF no tiene cabeza MTP ni hay drafter publicado para este modelo exacto. Lo que sí describe la tarjeta es el proceso de conversión: `loom-port` genera kernels y programas `.loom` a partir del GGUF, compilados contra ROCm/hrx-system `cffb8e5e85` con backports del runtime.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, con máximo de 4.096 tokens de salida.
- Concurrencia limitada a 1 petición simultánea.
- Tool calling: no determinado ("not determined" en la tabla de características).
- Razonamiento / modo thinking: no determinado.
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificación especulativa: no aplicable (sin cabeza MTP en el GGUF y sin drafter publicado).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingües: no disponible (el campo de idiomas del repositorio está vacío).

## Casos de uso

- Servir un chatbot local en un equipo con GPU AMD Strix Halo: el paquete se instala con `lemonade pull loom-draft/unsloth-flint-loom` o con `loom-fetch` + `loom-serve`, y expone un endpoint `/v1/chat/completions` al que se puede apuntar cualquier cliente compatible con OpenAI. Es adecuado porque el preset ya viene configurado para ese hardware (dispositivo `amdgpu://`, pool de memoria fijo).
- Evaluación de runtimes de inferencia en AMD: la tarjeta incluye un benchmark reproducible frente a llama.cpp ROCm con la misma GGUF, el mismo runner y los mismos prompts, lo que permite usar el paquete como referencia para comparar motores en Strix Halo a 85 W.
- Procesamiento de documentos largos de hasta ~32k tokens: el benchmark mide prefill con documentos de 1k, 2k, 8k, 16k y 32k tokens (582,1 tok/s a 32k) y decodificación tras 32k de contexto (43,8 tok/s), por lo que es viable para resúmenes o preguntas sobre documentos extensos dentro de la ventana de 40.960 tokens.
- Desarrollo de kernels y portabilidad de GGUF a Loom: el paquete sirve como ejemplo funcional de la salida de `loom-port`, útil para quien quiera portar otros checkpoints GGUF al runtime Loom o validar los backports del runtime.
- Integración en pipelines con clientes OpenAI: al exponer una API estándar, puede conectarse a frameworks de orquestación que esperen ese contrato, siempre que la carga sea de una única petición a la vez.
- Pruebas de corrección frente a llama.cpp: la tarjeta define compuertas (`kernel_tests`, `golden`, `compare`, `kl`) para comparar la salida greedy y las probabilidades del siguiente token contra una ejecución f32 del mismo GGUF; el paquete puede usarse como banco de pruebas de esas compuertas.

## Benchmarks y rendimiento

Mediciones sobre AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413` con la misma GGUF, el mismo runner y los mismos prompts. Mediana de 3 sesiones; margen dentro de ±3 % se considera empate.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 66,4 | +7 % |
| Decode tok/s, contexto 2k | 62,5 | +5 % |
| Decode tok/s, contexto 32k | 43,8 | -9 % |
| Prefill tok/s, documento 1k | 647,1 | -59 % |
| Prefill tok/s, documento 2k | 664,0 | -58 % |
| Prefill tok/s, documento 8k | 651,3 | -60 % |
| Prefill tok/s, documento 16k | 620,5 | -58 % |
| Prefill tok/s, documento 32k | 582,1 | -54 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodología: llama.cpp se ejecutó con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con espera activa de finalizaciones GPU (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`. Sin barrido de ajuste en ninguno de los dos motores. El techo roofline no se calculó. Medición del 2026-12-20 en el runner X2-LA05-S01-D06.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamaño del modelo no se indica; el repo ocupa 0,0 GB y el checkpoint de origen es una cuantización Q4).
- GPU objetivo declarada: AMD Strix Halo (APU con memoria unificada), mediante dispositivo `amdgpu://` en `loom-serve`.
- Entorno de medición: runners AMD DevLab Dispatch Strix Halo con límite de potencia de 85 W.
- Cabe en GPU de consumo: no disponible; el único hardware documentado es Strix Halo.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/unsloth-flint-loom`).
- Throughput medido: 66,4 tok/s de decodificación en prompt corto, 62,5 tok/s tras 2k de contexto, 43,8 tok/s tras 32k; prefill entre 582,1 y 664,0 tok/s según longitud del documento.
- Latencia: no disponible de forma explícita; puede derivarse de los valores de prefill y decode anteriores.
- Concurrencia: 1 petición simultánea.

## Comparativa con modelos similares

No hay información suficiente para comparar con modelos de la misma categoría, ya que no se especifican parámetros, arquitectura ni resultados de calidad del modelo base. La única comparación documentada es de motor de inferencia, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1413 |
|---|---|---|
| Checkpoint | flint-UD-Q4_K_XL.gguf (mismo) | flint-UD-Q4_K_XL.gguf (mismo) |
| Hardware | Strix Halo, 85 W | Strix Halo, 85 W |
| Decode prompt corto | 66,4 tok/s | referencia (-7 % aprox.) |
| Decode 32k | 43,8 tok/s | referencia (+9 % aprox.) |
| Prefill 1k | 647,1 tok/s | referencia (+59 % aprox.) |
| Estado | Borrador, requiere build específico | Versión publicada |

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `85a695125d` contra ROCm/hrx-system `cffb8e5e85`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavía. Es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: las cuatro compuertas de la tarjeta (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence", por lo que no hay validación publicada de que la salida coincida con la referencia de llama.cpp.
- Rendimiento de prefill muy inferior a llama.cpp (entre -54 % y -60 % en todos los tamaños de documento medidos), lo que penaliza cargas con prompts largos.
- Concurrencia de 1 petición: no apto para servir varios usuarios simultáneos sin escalado horizontal.
- Tool calling, modo de razonamiento y parámetros de muestreo no determinados: no se puede asumir su funcionamiento en producción.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe.
- Sesgos y riesgo de alucinación: no documentados en la información disponible; al ser un modelo de propósito general sin ficha de evaluación, deben asumirse los riesgos habituales.
- Licencia MIT, permisiva para uso comercial, pero heredada del paquete; conviene verificar la licencia del checkpoint de origen `unsloth/flint-GGUF`.
- El paquete está atado a hardware AMD Strix Halo y a la pila ROCm/hrx-system; no hay ruta documentada para NVIDIA u otras GPU.
- Repositorio con 43 descargas y 0 likes: ecosistema muy incipiente, con riesgo de falta de soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-flint-loom
- Modelo base: https://huggingface.co/unsloth/flint-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch run 50659463667): https://github.com/loom-fun/loom-port/actions/runs/50659463667
- Datos brutos de rendimiento: `info.json` dentro del repositorio
