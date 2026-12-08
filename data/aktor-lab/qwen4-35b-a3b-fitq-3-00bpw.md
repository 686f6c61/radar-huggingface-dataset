# aktor-lab/Qwen4-35B-A3B-FITQ-3.00bpw

## Resumen

Qwen4-35B-A3B-FITQ-3.00bpw es una cuantizacion de 3,00 bits por peso (bpw) del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por Alibaba Qwen. La cuantizacion la firma el laboratorio independiente aktor-lab (Lasse / Maxrio9 y Niklas Lenz / Nipale-ai) mediante su formato propietario FITQ (trellis), basado en transformadas de Hadamard y pensado para servir el modelo en GPUs consumer de 16 GB con arquitectura NVIDIA Blackwell (sm_120), como la RTX 5060 Ti y la RTX 5070 Ti.

El objetivo del pack es claro: meter un MoE de 35B parametros totales en una tarjeta de 16 GB sin renunciar a una calidad razonable en texto. El resultado son 13,15 GiB de pesos del tronco de texto residentes en tarjeta mas 20,8 GB de tabla PLE (embeddings) alojada en host con cuantizacion int8row. La evaluacion reportada frente a BF16 da una KL forward de 0,092133 nats/token, un 90,04 % de top-1 y una perplejidad de 3,801 frente a 3,810 del modelo de referencia.

Es relevante ahora porque demuestra que es viable servir un MoE grande en hardware de gama media con perdida de calidad acotada, aunque con limitaciones importantes: el dominio multilingue se degrada notablemente (KL 0,248597, top-1 78,04 %) y la vision esta bloqueada en el motor. Se sirve exclusivamente con el motor TensorFold en un commit fijado, no con vLLM, llama.cpp ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), modelo base Qwen4-35B-A3B; cuantizacion FITQ (trellis) con bloques Hadamard r4096 |
| Parametros totales | 35B (modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | 8K verificado; techo de 16K con `TF_FLASHNEXT_CHUNK=128`; 32K no cabe con la reserva por defecto de 1,0 GiB |
| Tipos de cuantizacion | FITQ 3,00 bpw (trellis); tabla PLE en int8row host-backed; pesos de vision en int8 (embebidos pero no servibles) |
| Idiomas soportados | No disponible (el dominio multilingue es el mas debil de la evaluacion) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.fitq` (formato propietario TensorFold), 35.815.336.640 B (35,82 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura mixture-of-experts de 35B parametros totales y aproximadamente 3B activos (denominacion A3B), desarrollado por Qwen. Sobre el se aplica una cuantizacion FITQ de 3,00 bpw que usa descomposicion trellis y transformadas de Hadamard con bloques de entrada de como maximo 4.096 elementos (pack r4096, con 83 tensores de lectura de hiperconexion recortados de 8.192 a 4.096). El pack incluye 33.166 tensores verificados con hash de payload y 194.287.600 escalas FP16 finitas, con cero errores en la verificacion.

La innovacion tecnica clave es la separacion del tronco de texto (13,15 GiB residentes en GPU) de la tabla PLE de embeddings (20,8 GB en host con formato int8row), lo que permite encajar el modelo en 16 GB de VRAM. El motor TensorFold usa un mecanismo FlashNext con chunk configurable (`TF_FLASHNEXT_CHUNK`) para gestionar el contexto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card se centra en el proceso de cuantizacion.

## Capacidades

- Generacion de texto conversacional en un unico flujo de texto (`--parallel 1`).
- Razonamiento y generacion de codigo: el dominio code obtiene top-1 del 94,64 % frente a BF16, el segundo mejor tras tools.
- Matematicas: top-1 del 93,51 % en el dominio math.
- Tool calling y function calling: dominio tools con top-1 del 95,33 %, el mejor de la evaluacion.
- Salidas estructuradas (JSON, formatos tabulares): dominio structured con top-1 del 89,32 %.
- Capacidades multilingues presentes pero degradadas: top-1 del 78,04 % en el dominio multilingue.
- Vision: los pesos int8 estan embebidos en el pack, pero el motor bloquea `--vision` (error `BadVisionWidth` por ancho hardcodeado de 2560 frente a 2048 del modelo) y rechaza partes de imagen, video y audio con HTTP 400.
- Sin decodificacion especulativa: los drafts MTP estan desactivados (`--no-drafts`).

## Casos de uso

- Asistente de codigo en local para una sola persona: con 8K de contexto y 92,51 tok/s en una RTX 5060 Ti 16 GB, el modelo puede autocompletar, explicar y refactorizar codigo con una fidelidad alta en el dominio code (top-1 94,64 %), sin depender de la nube.
- Automatizacion de tool calling en pipelines internos: el dominio tools es el mas robusto (top-1 95,33 %), por lo que es adecuado para agentes que invocan APIs y devuelven JSON estructurado en un unico hilo de ejecucion.
- Generacion de salidas estructuradas y extraccion de datos: el dominio structured (top-1 89,32 %) permite tareas de parsing, rellenado de formularios y conversion de texto a JSON en entornos con GPU de 16 GB.
- Prototipado e investigacion de cuantizacion: el pack incluye receipts reproducibles (SHA-256, digests, verificacion de 33.166 tensores) que lo hacen util para estudiar el impacto de 3,00 bpw frente a 3,50 y 4,00 bpw en distintos dominios.
- Razonamiento matematico asistido en local: con top-1 93,51 % en math y 90,56 tok/s con contexto de 6,5K, sirve para resolver problemas paso a paso en un portatil con RTX 5070 Ti.
- Chat de un solo usuario con contexto medio: conversaciones multi-turno de hasta 8K-16K tokens en una estacion de trabajo con GPU Blackwell de 16 GB, aceptando que el multilingue es debil y que conviene operar en ingles.
- Despliegue en entornos con requisitos de privacidad: al ser Apache-2.0 y ejecutarse en local, encaja en escenarios donde los datos no pueden salir del equipo, siempre que se acepte el rendimiento de un solo flujo.

## Benchmarks y rendimiento

Evaluacion `fitq eval` frente al checkpoint BF16 local, 65.504 predicciones (32 filas x 2.048 tokens), ruta de activacion A8. Excluye el error de cuantizacion de la tabla PLE int8row y del encoder de vision int8.

| Dominio | Tokens | KL forward (media) | Top-1 | Flips HC (p >= 0,90) | dPPL |
|---|---:|---:|---:|---:|---:|
| chat | 12.282 | 0,090512 | 88,75 % | 0,331 % (16) | +0,63 % |
| code | 12.282 | 0,052636 | 94,64 % | 0,200 % (16) | -0,09 % |
| math | 10.235 | 0,054154 | 93,51 % | 0,176 % (11) | +0,18 % |
| multilingual (mas debil) | 10.235 | 0,248597 | 78,04 % | 0,986 % (27) | -3,39 % |
| structured | 10.235 | 0,079606 | 89,32 % | 0,141 % (6) | +0,69 % |
| tools | 10.235 | 0,035516 | 95,33 % | 0,140 % (10) | +0,43 % |
| **Global** | **65.504** | **0,092133** | **90,04 %** | **0,2589 % (86)** | **-0,23 % (3,801 vs 3,810)** |

Rendimiento de servicio medido en RTX 5060 Ti 16 GB (sm_120, relojes de fabrica):

| Escenario | Contexto | VRAM | Tok/s (greedy) |
|---|---|---:|---:|
| Texto corto | 8K | 14.578 / 16.311 MiB | 92,51 |
| Texto 6,5K | 8K | 14.578 / 16.311 MiB | 90,56 |
| Techo de contexto | 16K | 14.484 / 16.311 MiB | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,15 GiB de pesos del tronco de texto residentes en GPU, mas 20,8 GB de tabla PLE en memoria host (RAM del sistema).
- GPU verificada: RTX 5060 Ti 16 GB (sm_120, relojes de fabrica), con 14.578 / 16.311 MiB de VRAM en uso a 8K y 14.484 / 16.311 MiB a 16K.
- GPU objetivo: NVIDIA Blackwell de 16 GB (RTX 5060 Ti, RTX 5070 Ti). En tarjetas de 24 GB o mas se recomienda usar las variantes de 3,50 bpw o 4,00 bpw.
- Cabe en GPU consumer: si, en RTX 5060 Ti y RTX 5070 Ti de 16 GB, con RAM de sistema suficiente para los 20,8 GB de PLE.
- Opciones de despliegue: exclusivamente el motor TensorFold en el commit fijado `0eb16f75` (receipt medido en `376c1fd8d`). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Flags verificados: `--context 8192 --parallel 1 --no-drafts` con `TF_FLASHNEXT_CHUNK=256`; para 16K, `TF_FLASHNEXT_CHUNK=128 --context 16384 --parallel 1 --no-drafts`.
- Throughput: 92,51 tok/s en greedy corto y 90,56 tok/s con 6,5K de contexto. `parallel=4/8` y 32K de contexto no caben con la reserva por defecto de 1,0 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-3.00bpw | 35B (A3B) | 8K-16K | KL 0,092133; top-1 90,04 % | Apache-2.0 | TensorFold (commit fijado) |
| Qwen4-35B-A3B-FITQ-3.50bpw | 35B (A3B) | no disponible | mejor que 3,00 bpw (recomendado en 24 GB) | Apache-2.0 | TensorFold |
| Qwen4-35B-A3B-FITQ-4.00bpw | 35B (A3B) | no disponible | mejor que 3,50 bpw | Apache-2.0 | TensorFold |
| Qwen4-35B-A3B (BF16) | 35B (A3B) | no disponible | referencia (PPL 3,810) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El multilingue es el dominio claramente degradado: KL 0,248597, top-1 78,04 % y caida de perplejidad del 3,39 %; el autor recomienda las variantes de 3,50 y 4,00 bpw si se necesita multilinguismo.
- La evaluacion `fitq eval` excluye el error de cuantizacion de la tabla PLE int8row y del encoder de vision int8, por lo que la calidad real en produccion puede ser inferior a la reportada.
- Vision bloqueada en el motor: `--vision` falla con `BadVisionWidth` (ancho hardcodeado 2560 frente a 2048) y falta el cargador de pesos FITQ de vision; las partes de imagen, video y audio se rechazan con HTTP 400.
- Sin decodificacion especulativa: los drafts MTP estan desactivados, lo que limita el throughput maximo.
- Solo un flujo de texto: `--parallel 1`; no soporta `parallel=4/8` ni contexto de 32K con la reserva por defecto.
- Dependencia de un motor no estandar: requiere TensorFold en un commit concreto, lo que complica el mantenimiento y la portabilidad frente a vLLM o llama.cpp.
- Riesgo de alucinacion inherente al modelo base; no se documentan sesgos conocidos en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del motor TensorFold por separado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-3.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Recipes y receipts: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold (rama qwen4-fitq): https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Commit del motor: https://github.com/aktor-lab/TensorFold/commit/0eb16f752215f218d00e99f0331338bca3db3573
- Receipt de servicio en 16 GB: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/fitq-3p00-df298e22-16gb-serve-20261208/README.md
- Variante 3,50 bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-3.50bpw
- Variante 4,00 bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-4.00bpw
- Perfil del autor: https://huggingface.co/aktor-lab
