# loom-draft/unsloth-Qwen3-30B-A3B-Instruct-2507-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `unsloth/Qwen3-30B-A3B-Instruct-2507-GGUF`, en su cuantizacion `UD-Q4_K_XL`. El modelo subyacente es Qwen3-30B-A3B-Instruct-2507, un transformer MoE de la familia Qwen3 con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, optimizado para inferencia en hardware AMD mediante el runtime `hrx-loom` sobre ROCm.

Su relevancia es de infraestructura mas que de investigacion: demuestra la ejecucion de un MoE de 30B en cuantizacion Q4 sobre APUs AMD Strix Halo con un backend propio, con cifras de decodificacion de 85,8 tok/s en prompt corto y 75,2 tok/s con 2k de contexto, comparadas frente a llama.cpp ROCm. El paquete se publica como borrador y requiere compilar `loom-serve` desde un commit concreto de `loom-port`, por lo que no es un artefacto listo para produccion con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3-30B-A3B-Instruct-2507); este repo empaqueta el GGUF para el runtime Loom |
| Parametros totales | 30B (segun el identificador del modelo base; no detallado en la model card) |
| Parametros activos | A3B, aproximadamente 3B activos por token (segun el identificador del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el modelo base admite mas, no disponible en esta ficha |
| Tipos de cuantizacion | UD-Q4_K_XL (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`) |
| Tamano del repo | 0,0 GB reportado por Hugging Face (no refleja el peso real del GGUF) |
| Salida maxima | 4.096 tokens (`max_tokens` del preset) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI en `127.0.0.1:8080` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-30B-A3B-Instruct-2507, un transformer con mezcla de expertos (MoE) de 30B totales y unos 3B activos por token, lo que reduce el coste computacional por token frente a un denso de tamano equivalente. La model card de este repositorio no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO: esa informacion pertenece al modelo base de Qwen y no se incluye aqui.

La innovacion de este paquete es el runtime: `loom-port` genera programas `.loom` y kernels especificos para el checkpoint GGUF sin modificar, orientados a AMD Strix Halo sobre ROCm (`hrx-system`). El preset fija 40.960 tokens de contexto, 4.096 de salida y 1 slot concurrente, y la card recomienda `completion_spin_ns=4294967295` (espera activa en completions de GPU) y `--pool_backing=fixed` (pool de memoria preasignado). No hay decodificacion especulativa: la fila correspondiente figura como no aplicable.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion en el preset servido.
- Tool calling: la card lo marca como "not determined"; no hay evidencia de soporte verificado.
- Razonamiento / modo thinking: "not determined"; no se confirma el manejo de etiquetas think en este runtime.
- Entrada de imagen: no aplicable. Entrada o salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable en esta configuracion.
- Capacidades multilingues: no disponibles en la informacion del repo.
- Concurrencia: limitada a 1 peticion simultanea por el preset.

## Casos de uso

- Evaluacion de rendimiento en APUs AMD Strix Halo: ejecutar el preset y comparar tok/s de decodificacion y prefill frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts, tal como hace la propia card.
- Prototipado de asistentes conversacionales locales: servir un MoE de 30B en Q4 con contexto de 40.960 tokens permite mantener conversaciones largas en un equipo Strix Halo sin GPU discreta.
- Procesamiento de documentos de hasta 32k tokens: la card mide prefill de 963,2 tok/s a 16k y 635,3 tok/s a 32k, suficiente para resumen o extraccion sobre documentos extensos en local.
- Desarrollo de kernels y portabilidad a ROCm: usar los programas `.loom` generados como referencia para validar kernels propios contra el checkpoint original.
- Integracion en pipelines internos con API OpenAI: el endpoint `/v1/chat/completions` permite sustituir clientes existentes por un servidor local sin cambiar el codigo cliente.
- Experimentacion con cuantizacion UD-Q4_K_XL: medir el impacto de la cuantizacion en calidad y velocidad dentro de un runtime alternativo a llama.cpp.
- Banco de pruebas para futuras versiones de `hrx-loom`: el paquete sirve para validar releases del runtime cuando incorporen el commit `c78994a957` de `loom-port`.

## Benchmarks y rendimiento

Datos medidos en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D01, limite de 85 W), Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411`, mismo GGUF y mismos prompts:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 85,8 | +11 % |
| Decode, contexto 2k | 75,2 | +3 % |
| Decode, contexto 32k | 26,3 | -29 % |
| Prefill, documento 1k | 1547,1 | -16 % |
| Prefill, documento 2k | 1555,2 | -10 % |
| Prefill, documento 8k | 1382,5 | -8 % |
| Prefill, documento 16k | 963,2 | -17 % |
| Prefill, documento 32k | 635,3 | -23 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones (cada sesion, mediana de sus muestras; 4 muestras para decode_2k y 1 para el resto), sin barrido de ajuste en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`, margen calculado como (Loom / max(ROCm, Vulkan) - 1) x 100 %. El roofline no se calculo. No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un MoE de 30B en Q4_K_XL, que en la practica ronda los 17-19 GB de pesos, pero la card no publica la cifra exacta.
- Hardware objetivo: APU AMD Strix Halo con ROCm; las mediciones se hicieron en runners DevLab Dispatch a 85 W.
- GPU discretas (A100, H100, RTX 4090): no soportadas por este paquete, que apunta a `amdgpu://` via `hrx-loom`.
- Despliegue: `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`) o Lemonade (`lemonade pull loom-draft/unsloth-Qwen3-30B-A3B-Instruct-2507-loom`), con la salvedad de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no sirven estos programas.
- Compilacion manual requerida: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit `c78994a957` de `loom-port`.
- Throughput: 85,8 tok/s en decode corto y 1547,1 tok/s en prefill de 1k segun la tabla anterior; latencia no publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3-30B-A3B-Instruct-2507 en Loom) | 30B totales / ~3B activos | 40.960 tokens (preset) | 85,8 tok/s decode corto en Strix Halo | MIT | Borrador, requiere build manual de `loom-serve` |
| Qwen3-30B-A3B-Instruct-2507 en llama.cpp ROCm | 30B totales / ~3B activos | 65.536 tokens configurados en el benchmark | Referencia: Loom +11 % en decode corto, -29 % en 32k | MIT (modelo base) | Estable, `llamacpp-rocm/b1411` |
| unsloth/Qwen3-30B-A3B-Instruct-2507-GGUF | 30B totales / ~3B activos | Segun runtime | Mismo checkpoint sin empaquetar | MIT | Publico en Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` `c78994a957` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` manualmente.
- Correctividad sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la card, por lo que no hay garantia publicada de equivalencia numerica con llama.cpp.
- Rendimiento inferior en contexto largo: -29 % en decode a 32k y entre -8 % y -23 % en prefill frente a llama.cpp.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens en el preset.
- Tool calling, razonamiento y muestreo marcados como "not determined": no deben asumirse en produccion.
- Sin datos de idiomas soportados ni de sesgos conocidos en la informacion disponible.
- Licencia MIT declarada en el repo, pero el uso comercial del modelo base Qwen3 debe verificarse contra los terminos de Qwen, no incluidos aqui.
- Riesgo de alucinacion no evaluado en esta ficha: no hay benchmarks de calidad publicados.
- El tamano de repo reportado (0,0 GB) no refleja el peso real del GGUF; conviene comprobar el espacio en disco antes de descargar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-30B-A3B-Instruct-2507-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-30B-A3B-Instruct-2507-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50319936301
