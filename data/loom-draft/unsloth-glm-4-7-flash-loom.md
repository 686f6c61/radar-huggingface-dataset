# loom-draft/unsloth-GLM-4.7-Flash-loom

## Resumen

`loom-draft/unsloth-GLM-4.7-Flash-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Contiene los programas `.loom` y la tarjeta `model.json` generados por `loom-port` a partir del checkpoint GGUF sin modificar `GLM-4.7-Flash-UD-Q4_K_XL.gguf` de `unsloth/GLM-4.7-Flash-GGUF`, que a su vez es una cuantizacion del modelo GLM-4.7-Flash de Z.ai (zai-org). El objetivo es ejecutar ese GGUF sobre GPUs AMD Strix Halo mediante el stack ROCm/hrx-system y el servidor `loom-serve`, con una API compatible con OpenAI.

El paquete esta pensado para desarrolladores que quieren servir GLM-4.7-Flash en hardware AMD integrado (Strix Halo) sin depender de llama.cpp, y publica mediciones comparativas frente a llama.cpp ROCm. Es relevante ahora porque el ecosistema Loom esta en fase temprana: los programas se generaron con un commit concreto de `loom-port` (`85a695125d`) contra `hrx-system` `cffb8e5e85` y no son servibles con la version publicada de hrx-loom 0.3.0 ni con Lemonade sin compilar `loom-serve` desde ese mismo commit.

El repositorio ocupa 0,1 GB, tiene 70 descargas y 0 likes, y se publico el 17 de diciembre de 2026 (actualizado el 20 de diciembre de 2026). La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del GLM-4.7-Flash base; el paquete solo contiene artefactos de despliegue Loom) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, cuantizacion dinamica de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) + programas `.loom` y `model.json` (formato Loom) |
| Modelo base | unsloth/GLM-4.7-Flash-GGUF |
| Runtime | hrx-loom / loom-serve (ROCm/hrx-system) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna del modelo GLM-4.7-Flash en la documentacion proporcionada: el paquete no incluye detalles de capas, atencion, mezcla de expertos ni datos de entrenamiento. Lo unico verificable es que se trata de una conversión de despliegue del GGUF `GLM-4.7-Flash-UD-Q4_K_XL.gguf` de Unsloth, generada por `loom-port` (commit `85a695125d`) contra `hrx-system` (`cffb8e5e85`) con backports de runtime, y que el generador se ejecuto sin LLM en el bucle.

El elemento tecnico destacable es el propio runtime Loom sobre AMD Strix Halo: compila kernels especificos para el GGUF y expone un servidor HTTP compatible con OpenAI. El paquete usa el preset incluido, con `--pool_backing=fixed` (memoria del pool comprometida por adelantado) y `completion_spin_ns=4294967295` (espera activa de las finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo). No se ha publicado cabecera MTP ni drafter para este modelo, por lo que la decodificacion especulativa queda marcada como no aplicable.

## Capacidades

- Generacion de texto mediante API OpenAI-style (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con hasta 4.096 tokens de salida segun el preset.
- Concurrencia limitada a una peticion simultanea en el preset publicado.
- Tool calling / function calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Entrada de imagen: no aplicable segun la model card.
- Entrada o salida de audio: no aplicable segun la model card.
- Decodificacion especulativa: no aplicable (sin cabecera MTP en el GGUF ni drafter publicado).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: arrancar `loom-serve` con el preset del paquete y exponer un endpoint compatible con OpenAI para integrarlo en clientes existentes sin reescribir el codigo de llamada.
- Procesamiento de documentos largos de hasta 32k tokens: el benchmark muestra prefill de 45,5 tok/s con 32k tokens y 87,2 tok/s con 16k, suficiente para resumir o extraer informacion de documentos extensos en un equipo de escritorio con GPU integrada AMD.
- Prototipado de agentes conversacionales de un solo hilo: la API OpenAI-style permite conectar frameworks de chat, aunque la concurrencia de 1 peticion limita escenarios multiusuario.
- Evaluacion comparativa de runtimes en AMD: el paquete incluye metodologia reproducible (medianas de 3 sesiones, mismo GGUF, mismos prompts, llama.cpp ROCm b1413 con `-ngl 99 -cram 0 -c 65536 -np 1`) para medir Loom frente a llama.cpp en el mismo runner DevLab.
- Integracion con Lemonade: el flujo `lemonade pull loom-draft/unsloth-GLM-4.7-Flash-loom` esta documentado, aunque la model card advierte de que la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas.
- Despliegue experimental en entornos de investigacion: util para quienes trabajan sobre el stack hrx-system y necesitan un checkpoint GLM-4.7-Flash cuantizado en Q4_K_XL ejecutandose en ROCm sin pasar por llama.cpp.
- Benchmarking de kernels generados: el paquete define puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) que sirven como plantilla para validar kernels generados frente a implementaciones de referencia.

## Benchmarks y rendimiento

Mediciones publicadas en la model card frente a llama.cpp ROCm `llamacpp-rocm/b1413`, en runners AMD DevLab Dispatch Strix Halo con limite de potencia de 85 W, mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 44,5 | -25 % |
| Decode tok/s, contexto 2k | 42,4 | -24 % |
| Decode tok/s, contexto 32k | 14,7 | -53 % |
| Prefill tok/s, documento 1k | 388,6 | -65 % |
| Prefill tok/s, documento 2k | 321,1 | -66 % |
| Prefill tok/s, documento 8k | 152,6 | -74 % |
| Prefill tok/s, documento 16k | 87,2 | -76 % |
| Prefill tok/s, documento 32k | 45,5 | -78 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: valores medianos de 3 sesiones (cada sesion, mediana de sus muestras: 4 muestras para decode_2k, una muestra para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin ajuste fino de parametros en ninguno de los dos motores; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; medido el 20 de diciembre de 2026 en el runner X2-LA05-S01-D05. El roofline no se calculo. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (GPU integrada de la serie Ryzen AI Max), con ROCm y el stack hrx-system.
- VRAM estimada: no disponible de forma explicita; el paquete ocupa 0,1 GB en disco y el checkpoint GGUF Q4_K_XL debe residir en el pool de memoria comprometido con `--pool_backing=fixed`.
- GPU recomendadas: AMD Strix Halo; no se documentan otras GPU compatibles.
- Cabe en GPU consumer: si, en equipos con AMD Strix Halo; no hay datos para NVIDIA ni para GPU AMD discretas.
- Opciones de despliegue: `loom-serve` con `hrx-loom[hf]==0.3.0` (requiere compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade mediante `lemonade pull` (advertencia: la version publicada aun no sirve estos programas).
- Latencia y throughput: decode de 44,5 tok/s con prompt corto y 14,7 tok/s a 32k de contexto; prefill de 388,6 tok/s con 1k y 45,5 tok/s con 32k, medidos a 85 W.
- Concurrencia: 1 peticion simultanea en el preset; no hay medicion valida de 4 streams.

## Comparativa con modelos similares

| Aspecto | Loom GLM-4.7-Flash (este paquete) | llama.cpp ROCm b1413 sobre el mismo GGUF | hrx-loom 0.3.0 / Lemonade publicados |
|---|---|---|---|
| Tipo | Paquete de despliegue `.loom` + `model.json` | Motor de inferencia GGUF | Runtime Loom publicado |
| Modelo | GLM-4.7-Flash UD-Q4_K_XL | GLM-4.7-Flash UD-Q4_K_XL | No puede servir este paquete |
| Contexto | 40.960 tokens por peticion | 65.536 tokens (`-c 65536`) | no disponible |
| Decode corto (tok/s) | 44,5 | ~59 (25 % superior) | no disponible |
| Decode 32k (tok/s) | 14,7 | ~31 (53 % superior) | no disponible |
| Prefill 1k (tok/s) | 388,6 | ~1.110 (65 % superior) | no disponible |
| Prefill 32k (tok/s) | 45,5 | ~207 (78 % superior) | no disponible |
| Licencia | MIT | MIT (llama.cpp) | MIT (hrx-loom) |
| Disponibilidad | Hugging Face, 70 descargas | Ampliamente disponible | Publicado, pero incompatible con este paquete |

No se dispone de comparativas con otros modelos de la misma categoria (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `85a695125d` con backports de runtime; hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia y es necesario compilar `loom-serve` desde ese commit.
- Rendimiento inferior a llama.cpp en todas las metricas medidas: entre un 24 % y un 25 % menos en decode de contexto corto y 2k, hasta un 53 % menos en decode a 32k y entre un 65 % y un 78 % menos en prefill.
- Concurrencia de una sola peticion en el preset, lo que impide cargas multiusuario sin cambios en la configuracion.
- Sin evidencias de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card.
- Tool calling, razonamiento/thinking y muestreo aparecen como "not determined"; no deben asumirse en produccion.
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo.
- Licencia MIT declarada en el paquete, pero las condiciones del modelo GLM-4.7-Flash subyacente no se detallan en la informacion disponible; conviene verificar la licencia del modelo base antes de uso comercial.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card.
- Hardware restringido a AMD Strix Halo con ROCm; no hay soporte documentado para otras GPU.
- Las mediciones se hicieron en runners DevLab que cambian entre sesiones y con una unica muestra en la mayoria de filas, lo que limita la precision estadistica.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-GLM-4.7-Flash-loom
- Modelo base GGUF: https://huggingface.co/unsloth/GLM-4.7-Flash-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50664486807
