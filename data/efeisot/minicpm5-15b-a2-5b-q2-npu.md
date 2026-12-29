# efeisot/MiniCPM5-15B-A2.5B-Q2-NPU

## Resumen

MiniCPM5-15B-A2.5B-Q2-NPU es una cuantizacion mixta de 2 bits (`Q2_NPU`) y 4 bits (`Q4_K`) del modelo MoE `openbmb/MiniCPM5-15B-A2.5B`, preparada por el usuario efeisot para ejecutarse en las NPU XDNA2 de los procesadores AMD Ryzen AI con 16 GB de RAM unificada (Krackan Point, Strix Point y Strix Halo). El objetivo es hacer caber en unos 11 GiB de RAM utilizable por Linux un modelo de 15.000 millones de parametros que en BF16 ocupa 27,94 GiB y que en `Q4_K` uniforme necesitaria unos 9,5 GiB solo para los expertos enrutados.

La propuesta tecnica se apoya en tres piezas: un formato `Q2_NPU` de 2.368 B por bloque `32x256` (exactamente la mitad de un bloque `Q4_K`, de modo que dos bloques Q2 encajan en la misma ranura DMA sin cambios en MemTile), cuantizacion GPTQ con Hessian y GSQ (Gumbel-Softmax Quantization) por bloques, y asignacion global de precision mediante RCO (Riemannian Constrained Optimization). El resultado es un `model.q4nx` de 5,247 GiB (5,32x de compresion frente a BF16) que se ejecuta integramente en la NPU a traves de FastFlowLM.

Es relevante porque demuestra una via practica de despliegue local de un MoE de 15B con 2,5 bits efectivos en hardware de consumo sin GPU dedicada, con 22,5-23,2 tok/s de decodificacion y 463,7 tok/s de prefill para L=1024 en un Ryzen AI 7 350.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas, 27 capas MoE) |
| Parametros totales | 15B (modelo base MiniCPM5-15B-A2.5B) |
| Parametros activos | 2,5B (A2.5B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: `Q2_NPU` (2,3125 bpw, g=64 simetrico de 4 niveles) para expertos enrutados y `Q4_K` para atencion, MLP denso de capa 0 y expertos compartidos; formato de empaquetado `q4nx` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.q4nx` (5,247 GiB) mas xclbins de NPU en `npu_runtime/xclbins` y `libminicpm5_moe_npu.so` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 15B parametros totales y 2,5B activos, con 28 capas. El 91% de los parametros (13,59B de 15B) reside en los expertos enrutados de las 27 capas MoE: 160 expertos por capa, 4.320 en total. En esta cuantizacion, las 28 capas de atencion, el MLP denso de la capa 0 y los expertos compartidos de las 27 capas permanecen en `Q4_K` (unos 0,49 GiB en total).

Los 4.320 expertos enrutados se cuantizan con GPTQ basado en Hessian y GSQ por bloques (Gumbel-Softmax Quantization) y se distribuyen globalmente con RCO (Riemannian Constrained Optimization): 403 expertos (9,33%), concentrados en las capas tardias 20-27 por su mayor sensibilidad, se mantienen en `Q4_K`; los 3.917 restantes (90,67%) pasan a `Q2_NPU` a 2,3125 bpw con grupo g=64 simetrico de 4 niveles. La tasa media resultante es de 2,528 bpw por experto enrutado, con una reduccion de error del 33,27% frente a una cuantizacion uniforme de 2 bits.

El repositorio incluye kernels AIE2P de NPU compilados a medida: `moe_layer.xclbin` para decodificacion y prefill de L=27, `prefill_overlay.xclbin` para prefill por lotes, `lm_head.xclbin` y la libreria `libminicpm5_moe_npu.so` (build HRX para Linux x86_64), junto con `npu_runtime/install_to_flm.sh` para integrarlo en FastFlowLM. No se documenta en la informacion disponible el proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto autoregresiva en un MoE de 15B con 2,5B parametros activos por token.
- Ejecucion 100% en NPU XDNA2 para prefilling y decodificacion, sin descarga a CPU durante la inferencia.
- Prefill por lotes con `prefill_overlay.xclbin` para secuencias largas de entrada.
- Compatibilidad con el motor FastFlowLM (`flm`) y su flujo de carga de pesos `q4nx`.
- Capacidades especificas del modelo base MiniCPM5-15B-A2.5B (tool calling, agentes, multilingue, vision): no disponibles en la informacion proporcionada.
- El usuario puede cambiar el modo de energia de la NPU (`sudo fastflow powermode turbo`) para aumentar los relojes AIE2P.

## Casos de uso

- Asistente local en portatiles Ryzen AI de 16 GB: el modelo se carga en 6,4 s en la NPU y genera a 22,5-23,2 tok/s, por lo que es viable como asistente de escritorio offline sin depender de la nube ni de GPU dedicada.
- Generacion de texto en entornos con RAM limitada: con 5,247 GiB de pesos y unos 11 GiB de RAM utilizable por Linux, queda margen para el sistema operativo, el runtime y el contexto, lo que permite ejecutar un MoE de 15B donde un `Q4_K` uniforme (9,5 GiB solo en expertos) no cabe.
- Procesado de documentos con entradas largas: el prefill por lotes alcanza 463,7 tok/s con L=1024 (2,21 s) y 367,0 tok/s con L=512, adecuado para resumen, extraccion y preguntas sobre documentos de varios miles de tokens en una unica peticion.
- Inferencia por lotes en el borde: 176,2 tok/s de prefill con L=200 (1,13 s) permite atender peticiones concurrentes o reenviar historial en servidores de borde basados en Ryzen AI.
- Experimentacion y evaluacion de tecnicas de cuantizacion mixta: el repositorio documenta en `Q2_NPU_SPEC.md` la especificacion binaria de bloques y el diseno de kernels AIE2P, sirviendo de base para reproducir o adaptar el esquema RCO + GPTQ/GSQ a otros MoE.
- Desarrollo de aplicaciones de IA confidenciales: al ser un modelo Apache 2.0 ejecutado integramente en la NPU local con un runtime propio, permite despliegues en equipos sin conexion a Internet donde los datos no pueden salir del dispositivo.
- Integracion en pipelines de IA local con FastFlowLM: el script `install_to_flm.sh` automatiza la instalacion de pesos, xclbins y motor, lo que facilita distribuir el modelo a flotas de portatiles Ryzen AI.

## Benchmarks y rendimiento

Calidad frente al BF16 original (passages reservados, 189 tokens), medido en Ryzen AI 7 350 con NPU XDNA2:

| Metrica | Original BF16 | Mixed Q2_NPU / Q4_K (RCO + GSQ) |
|---|---|---|
| Tamano del modelo | 27,94 GiB | 5,247 GiB (5,32x menor) |
| Perplejidad (PPL) | 5,312 | 8,106 (1,526x) |
| Similitud coseno de logits | 1,0000 | 0,7763 |
| Coincidencia Top-1 de tokens | 100% | 71,96% |
| Coincidencia Top-5 de tokens | 100% | 88,89% |
| NPU frente a referencia CPU (28 capas) | — | cos = 0,9826 (coincidencia exacta de argmax) |

Rendimiento en NPU XDNA2 (Krackan Point, modo de energia `default`):

| Carga de trabajo | Throughput | Notas |
|---|---|---|
| Carga del modelo | 6,4 s | Asignacion comprimida de BO por capa (~5,3 GiB) |
| Prefill L=27 | 24,6 tok/s (1,10 s) | 100% NPU via `moe_layer.xclbin` |
| Prefill L=200 | 176,2 tok/s (1,13 s) | 100% NPU por lotes via `prefill_overlay.xclbin` |
| Prefill L=512 | 367,0 tok/s (1,40 s) | 100% NPU por lotes via `prefill_overlay.xclbin` |
| Prefill L=1024 | 463,7 tok/s (2,21 s) | 100% NPU por lotes via `prefill_overlay.xclbin` |
| Decode | 22,5-23,2 tok/s | 100% NPU via `moe_layer.xclbin` + `lm_head.xclbin` |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- NPU AMD XDNA2 (AIE2P): Ryzen AI 7 350 / Krackan Point, Strix Point, Strix Halo.
- Memoria: 16 GB de RAM unificada (aproximadamente 11 GiB utilizables por Linux) para cargar los 5,247 GiB de `model.q4nx` mas el runtime y el contexto.
- GPU dedicada: no necesaria; el modelo esta disenado para ejecutarse en la NPU.
- Opciones de despliegue: FastFlowLM (`flm`) mediante `npu_runtime/install_to_flm.sh`, con `moe_layer.xclbin`, `prefill_overlay.xclbin` y `lm_head.xclbin`; el runtime es una build HRX de Linux x86_64 (`libminicpm5_moe_npu.so`).
- Carga del modelo: 6,4 s en `default`; el modo `turbo` (`sudo fastflow powermode turbo`) aumenta los relojes AIE2P y, por tanto, el throughput.
- Latencia y throughput medidos: 22,5-23,2 tok/s en decode y entre 24,6 tok/s (L=27) y 463,7 tok/s (L=1024) en prefill, todo en NPU.
- No se proporcionan requisitos de VRAM por cuantizacion alternativas ni soporte para llama.cpp, vLLM, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Q2-NPU (esta variante) | 15B totales, 2,5B activos, 5,247 GiB en q4nx | no disponible | PPL 8,106; 22,5-23,2 tok/s decode a 100% NPU | Apache 2.0 | Hugging Face (efeisot), runtime FastFlowLM para XDNA2 |
| openbmb/MiniCPM5-15B-A2.5B (BF16) | 15B totales, 2,5B activos, 27,94 GiB | no disponible | PPL 5,312; coseno de logits 1,0000 | Apache 2.0 | Hugging Face (openbmb) |
| MiniCPM5-15B-A2.5B en Q4_K uniforme (referencia citada) | 15B totales, 2,5B activos, ~9,5 GiB solo en expertos | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de contexto ni de benchmarks de tareas para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Perdida de calidad notable frente a BF16: la perplejidad sube de 5,312 a 8,106 (1,526x), la coincidencia Top-1 cae al 71,96% y la similitud coseno de logits es 0,7763. Aunque la concordancia Top-5 es del 88,89%, el modelo no debe equipararse al original en tareas sensibles a precision.
- Cuantizacion agresiva de 2,3125 bpw en el 90,67% de los expertos enrutados: el error residual puede afectar a razonamiento complejo, matematicas y generacion de codigo, aunque no hay benchmarks de tareas que lo cuantifiquen.
- Riesgo de alucinacion: no disponible; el autor no publica evaluaciones de fidelidad factual.
- Idiomas soportados: no disponibles; no se especifica el comportamiento multilingue del modelo base ni el impacto de la cuantizacion sobre idiomas distintos del ingles.
- Longitud de contexto: no disponible; el prefill se ha medido hasta L=1024, pero no se documenta la ventana maxima del modelo base ni su comportamiento con cuantizacion mixta en contextos largos.
- Atadura de hardware: el despliegue requiere NPU XDNA2, kernels AIE2P compilados a medida (xclbins) y la libreria HRX para Linux x86_64; no hay versiones para Windows, ARM, GPU ni CPU.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion atribuyendo al autor; el modelo base es tambien Apache 2.0.
- Repositorio recien publicado (0 descargas, 0 likes en la fecha de la ficha) y sin revision independiente de los kernels ni de las mediciones declaradas por el autor.
- Entorno de referencia muy concreto (Ryzen AI 7 350, modo `default`, 16 GB de RAM): los numeros de throughput no son extrapolables a otros chips XDNA2 sin medir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/efeisot/MiniCPM5-15B-A2.5B-Q2-NPU
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Especificacion binaria del formato Q2_NPU: https://huggingface.co/efeisot/MiniCPM5-15B-A2.5B-Q2-NPU/blob/main/Q2_NPU_SPEC.md
- Script de instalacion en FastFlowLM: https://huggingface.co/efeisot/MiniCPM5-15B-A2.5B-Q2-NPU/blob/main/npu_runtime/install_to_flm.sh
