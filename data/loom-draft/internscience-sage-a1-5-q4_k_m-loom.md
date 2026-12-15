# loom-draft/InternScience-Sage-A1.5-Q4_K_M-loom

## Resumen

InternScience-Sage-A1.5-Q4_K_M-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el autor `loom-draft` a partir del checkpoint GGUF sin modificar `InternScience/Sage-A1.5-Q4_K_M-GGUF`. No es un modelo entrenado de nuevo: es una conversión de formato orientada a ejecutar el GGUF original sobre el runtime Loom de AMD (proyecto `ROCm/hrx-system`), con soporte para GPU Strix Halo mediante el backend `amdgpu`.

El pipeline declarado en Hugging Face es `image-text-to-text`, lo que indica que el modelo subyacente Sage-A1.5 es multimodal (entrada de imagen), aunque el runtime Loom de este paquete no soporta imagen de entrada. El paquete se publica bajo licencia MIT, con fecha de creación en diciembre de 2026 y un tamaño de repositorio de 0,0 GB (los pesos se obtienen por descarga aparte con `loom-fetch`).

Su relevancia es acotada pero técnica: sirve como referencia de rendimiento de Loom frente a llama.cpp ROCm en hardware AMD Strix Halo, y como ejemplo del formato de empaquetado `loom-port`. La model card advierte explícitamente que el runtime es un "draft runtime" y que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aún no pueden servir estos programas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base Sage-A1.5; no se especifica en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Sage-A1.5 (tipo de transformer, atencion, numero de capas o dimensiones) ni sobre su proceso de entrenamiento, datos utilizados o tecnicas de alineacion. La model card de este repositorio no describe el modelo, sino el empaquetado: los programas `.loom` se generaron con `loom-port` (commit `40c6eb6cf9`), compilado contra `ROCm/hrx-system` (commit `4804a0259e`), sin LLM en el bucle de generacion.

El elemento tecnico destacable es el propio runtime Loom: un motor de inferencia para AMD que compila kernels especificos a partir del GGUF y expone una API compatible con OpenAI. El paquete incluye un preset con `max_tokens` de 4.096, una unica peticion concurrente y opciones de espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y de memoria fija (`--pool_backing=fixed`). No hay cabezal MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa queda descartada.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API OpenAI-style (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con concurrencia de 1 peticion simultanea.
- Salida maxima de 4.096 tokens segun el preset.
- Soporte de tool calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la admite.
- Entrada o salida de audio: no aplicable.
- Muestreo (sampling): no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion comparativa de motores de inferencia en AMD: el paquete permite reproducir el benchmark Loom frente a llama.cpp ROCm sobre el mismo GGUF y las mismas prompts, util para decidir el motor de despliegue en Strix Halo.
- Prototipado de servidores compatibles con OpenAI en GPU AMD: gracias a `/v1/chat/completions`, se puede conectar un cliente existente (SDK de OpenAI, frameworks de agentes) cambiando solo la URL base y el nombre de modelo.
- Procesamiento de documentos largos de hasta 40.960 tokens: el prefill medido alcanza 1.666,3 tok/s con documentos de 8k y 1.159,5 tok/s con 32k, adecuado para resumen o extraccion sobre textos extensos en una unica pasada.
- Validacion de cuantizacion Q4_K_M en produccion: permite medir la degradacion de calidad de la cuantizacion de 4 bits frente a una ejecucion f32 de referencia mediante la puerta `kl` descrita en la model card.
- Pruebas de integracion en CI para el ecosistema Loom: el flujo `loom-fetch` + `loom-serve` + `curl` es reproducible y sirve como smoke test de nuevas revisiones de `hrx-loom`.
- Despliegue local en equipos con GPU Strix Halo: con 70,9 tok/s de decodificacion en prompt corto, es viable para asistentes interactivos de un solo usuario.
- Referencia para desarrolladores de `loom-port`: el paquete documenta el formato de salida del generador y las puertas de correccion esperadas (`kernel_tests`, `golden`, `compare`, `kl`).

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1408` sobre el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 70,9 | -1 % | no calculado |
| Decode tok/s, contexto 2k | 68,4 | -3 % | no calculado |
| Decode tok/s, contexto 32k | 51,2 | -12 % | no calculado |
| Prefill tok/s, documento 1k | 1.419,9 | +2 % | no calculado |
| Prefill tok/s, documento 2k | 1.623,2 | +16 % | no calculado |
| Prefill tok/s, documento 8k | 1.666,3 | +15 % | no calculado |
| Prefill tok/s, documento 16k | 1.423,6 | +8 % | no calculado |
| Prefill tok/s, documento 32k | 1.159,5 | +0 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no calculado |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable | no calculado |

Metodologia: medianas de 3 sesiones (4 muestras para `decode_2k`, 1 muestra para el resto), sin ajuste fino en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de +-3 % se considera empate. Medicion del 2026-12-15 en runner X2-LA03-S03-D03.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamano del GGUF no se indica en la informacion proporcionada).
- GPU objetivo del paquete: AMD Strix Halo (backend `amdgpu` de Loom); no se documenta soporte para NVIDIA ni otras GPU.
- Cabe en GPU consumer: si, en equipos con APU Strix Halo; no hay datos para RTX 4090 u otras consumer.
- Opciones de despliegue: `loom-serve` (paquete `hrx-loom[hf]==0.3.0`, o compilado desde el commit `40c6eb6cf9` de `loom-port`), Lemonade (`lemonade pull loom-draft/InternScience-Sage-A1.5-Q4_K_M-loom`, aunque la model card advierte que la version publicada aun no puede servir estos programas), y llama.cpp ROCm como alternativa sobre el GGUF base.
- Throughput estimado: 70,9 tok/s de decode en prompt corto, 68,4 tok/s a 2k de contexto y 51,2 tok/s a 32k; prefill entre 1.159,5 y 1.666,3 tok/s segun longitud del documento.
- Latencia: no disponible de forma explicita; se deriva del throughput anterior.
- Concurrencia: 1 peticion simultanea en el preset incluido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternScience-Sage-A1.5-Q4_K_M-loom | no disponible | 40.960 tokens | 70,9 tok/s decode (Strix Halo, 85 W) | MIT | Paquete Loom en HF |
| InternScience/Sage-A1.5-Q4_K_M-GGUF | no disponible | no disponible | Referencia de comparacion en el mismo hardware | no disponible | GGUF en HF |
| Mismo GGUF servido con llama.cpp ROCm b1408 | no disponible | 65.536 tokens (`-c 65536`) | Decode ~1-12 % superior a Loom segun contexto; prefill hasta 16 % inferior | no disponible | Runtime open source |

No se dispone de datos de modelos comparables de la misma familia o tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra una revision no publicada de `hrx-loom`; las versiones 0.3.0 y Lemonade no pueden servirlos sin compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay verificacion publicada frente a la referencia de llama.cpp.
- Entrada de imagen no soportada por Loom, pese a que el modelo upstream si la admite y el pipeline declarado es `image-text-to-text`.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens en el preset.
- Tool calling, modo thinking y muestreo sin determinar.
- Sin decodificacion especulativa: no hay cabezal MTP en el GGUF ni drafter publicado para este modelo.
- Rendimiento en decode a contexto largo (32k) hasta un 12 % por debajo de llama.cpp ROCm.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.
- Sesgos, riesgo de alucinacion y limitaciones idiomaticas: no disponibles.
- Licencia MIT del empaquetado; la licencia del modelo base Sage-A1.5 no se detalla en la informacion proporcionada, por lo que conviene verificarla antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/InternScience-Sage-A1.5-Q4_K_M-loom
- Modelo base GGUF: https://huggingface.co/InternScience/Sage-A1.5-Q4_K_M-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/49501833051
