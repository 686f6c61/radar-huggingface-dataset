# loom-draft/ggml-org-Qwen3-0.6B-loom

## Resumen

`loom-draft/ggml-org-Qwen3-0.6B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `ggml-org/Qwen3-0.6B-GGUF` en cuantizacion Q8_0. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin intervencion de un LLM en el proceso), apuntando al ecosistema Loom de ROCm/hrx-system para GPUs AMD.

El modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros de la familia Qwen3. Este paquete concreto no cambia los pesos: empaqueta el GGUF Q8_0 para que pueda servirse con `loom-serve` o con Lemonade sobre hardware AMD Strix Halo, ofreciendo una API compatible con OpenAI (`/v1/chat/completions`).

Su relevancia es de infraestructura mas que de modelado: demuestra la portabilidad de un GGUF a un runtime alternativo a llama.cpp en GPUs AMD, con mediciones de rendimiento publicadas frente a llama.cpp ROCm b1411. Es un artefacto en estado de borrador (draft runtime), con 54 descargas y sin likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B, modelo base) |
| Parametros totales | 0,6 mil millones (segun nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card) |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: reutiliza el checkpoint `Qwen3-0.6B-Q8_0.gguf` de `ggml-org/Qwen3-0.6B-GGUF` sin modificarlo. La arquitectura corresponde, por tanto, a la del modelo base Qwen3-0.6B (transformer denso de 0,6B parametros), sobre el que no se aportan en la informacion disponible detalles de dataset, numero de tokens, composicion ni si hubo RLHF o DPO.

La innovacion tecnica del artefacto es el propio formato Loom: `loom-port` genera programas `.loom` y una tarjeta `model.json` a partir del GGUF, pensados para ejecutarse en `loom-serve` (ROCm/hrx-system) sobre AMD Strix Halo. La model card advierte de que se trata de un runtime en borrador generado con el commit `c78994a957` de loom-port, construido contra hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas, por lo que hay que compilar `loom-serve` desde ese mismo commit. No hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y maximo de 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado" en la model card.
- Razonamiento con esfuerzo configurable: no aplica.
- Decodificacion especulativa: no aplica (sin MTP ni drafter).
- Entrada de imagen: no aplica.
- Entrada o salida de audio: no aplica.
- Muestreo: estado "no determinado".
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servir un chat compatible con OpenAI en GPUs AMD Strix Halo: el paquete se levanta con `loom-serve --model=Qwen3-0.6B --device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed` y expone `/v1/chat/completions`, de modo que clientes existentes de la API de OpenAI pueden apuntar a `http://127.0.0.1:8080` sin cambios.
- Evaluacion de rendimiento de runtimes alternativos: el paquete incluye mediciones frente a llama.cpp ROCm b1411 (decode de 226,3 tok/s en prompt corto, prefill de 10.530,9 tok/s en documento de 2k), util para comparar motores de inferencia en el mismo hardware y con el mismo GGUF.
- Prototipado de un asistente ligero en local: con 0,6B parametros en Q8_0 y 40.960 tokens de contexto, sirve para pruebas de integracion de un pipeline de chat antes de escalar a modelos mayores.
- Integracion con Lemonade: la model card documenta `lemonade pull loom-draft/ggml-org-Qwen3-0.6B-loom`, aunque advierte de que Lemonade publicado aun no puede servir estos programas en borrador; es util como caso de prueba para el soporte de Loom en Lemonade.
- Validacion de portabilidad GGUF a Loom: permite comprobar que un GGUF Q8_0 sin modificar se ejecuta en el runtime Loom y comparar su salida con la referencia de llama.cpp una vez que existan las puertas de correctitud.
- Pruebas de concurrencia y latencia en un solo stream: con 1 peticion concurrente y 4.096 tokens de salida maxima, es adecuado para medir latencia de extremo a extremo en tareas de generacion corta.
- Banco de pruebas para desarrolladores de `loom-port`: el paquete es un ejemplo reproducible de la salida del generador (commit `c78994a957`) sobre un modelo pequeno, util para depurar kernels generados y la tarjeta `model.json`.

## Benchmarks y rendimiento

Rendimiento medido en AMD Strix Halo (DevLab Dispatch, runner X2-LA03-S03-D02, limite de 85 W), Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF, los mismos prompts y los mismos argumentos de servidor (`-ngl 99 -cram 0 -c 65536 -np 1`). Valores medianos de 6 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 226,3 | +5 % | no calculado |
| Decode tok/s, contexto 2k | 189,8 | +10 % | no calculado |
| Decode tok/s, contexto 32k | 43,0 | -10 % | no calculado |
| Prefill tok/s, documento 1k | 10.152,3 | -17 % | no calculado |
| Prefill tok/s, documento 2k | 10.530,9 | -8 % | no calculado |
| Prefill tok/s, documento 8k | 6.687,2 | -13 % | no calculado |
| Prefill tok/s, documento 16k | 4.921,4 | +6 % | no calculado |
| Prefill tok/s, documento 32k | 3.345,4 | +18 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica | no aplica |

Notas de metodologia de la model card: margen = (Loom / max(ROCm, Vulkan) - 1) x 100 %; un margen dentro de +-3 % se considera empate; Loom se cronometra en el cliente y llama.cpp en su servidor; sin barrido de ajuste en ninguno de los dos motores; sin drafting en ninguna de las filas de un stream. Medicion del 2026-12-17, Linux, hrx-loom `loom-serve` del commit `c78994a957` de loom-port (hrx-system `4804a02`), fuente: DevLab Dispatch run 50087269330.

Correctitud: las cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card; la descripcion de la puerta `kl` aparece truncada en el texto disponible.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q8_0 de 0,6B parametros, por lo que el peso ronda el orden de 1 GB, aunque la model card no publica cifra de memoria.
- GPU objetivo: AMD Strix Halo (mediciones en DevLab Dispatch runners a 85 W). No se documentan pruebas en NVIDIA.
- GPU consumer: no disponible; no hay datos para RTX 4090 ni similares.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/ggml-org-Qwen3-0.6B-loom`), con la advertencia de que las versiones publicadas aun no sirven estos programas.
- Opciones de descarga: `loom-fetch huggingface:loom-draft/ggml-org-Qwen3-0.6B-loom:chat --output=Qwen3-0.6B`.
- Ajustes de ejecucion documentados: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: ver tabla de benchmarks; decode de 226,3 tok/s en prompt corto y prefill de 10.530,9 tok/s en documento de 2k en Strix Halo a 85 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom Qwen3-0.6B (este paquete) | 0,6B | 40.960 tokens por peticion | 226,3 tok/s decode corto; 10.530,9 tok/s prefill 2k (Strix Halo) | MIT | Hugging Face, runtime en borrador |
| Qwen3-0.6B GGUF (ggml-org) | 0,6B | no disponible en la informacion | no disponible | MIT (heredada) | Hugging Face, formato GGUF |
| llama.cpp ROCm b1411 sobre el mismo GGUF | 0,6B | 65.536 tokens configurados (`-c 65536`) | Referencia de comparacion: Loom queda entre -17 % y +18 % segun fila | MIT | Runtime ampliamente disponible |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `c78994a957` y hrx-system `4804a0259e`; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos todavia. Hay que compilar `loom-serve` desde ese commit concreto.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea y maximo de 4.096 tokens de salida por preset.
- Tool calling, modo thinking y muestreo figuran como "no determinado": no deben asumirse en produccion.
- Sin decodificacion especulativa: no hay cabezal MTP en el GGUF ni drafter publicado para este modelo.
- Hardware restringido: las mediciones son exclusivamente en AMD Strix Halo; no hay datos en NVIDIA ni en GPUs consumer.
- Rendimiento inferior a llama.cpp en varias filas (prefill 1k -17 %, 8k -13 %, decode 32k -10 %); el margen positivo se concentra en decode corto/2k y prefill 16k/32k.
- El modelo base es de 0,6B parametros: capacidad de razonamiento y conocimiento limitada, con riesgo de alucinacion propio de ese tamano; no hay datos de sesgos ni de idiomas soportados.
- Repositorio con 54 descargas y 0 likes, creado y actualizado en diciembre de 2026: ecosistema muy incipiente.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del modelo base Qwen3-0.6B antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3-0.6B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3-0.6B-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50087269330
