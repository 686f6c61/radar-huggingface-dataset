# loom-draft/agentionai-Qwen3.8-27B-AP-loom

## Resumen

`loom-draft/agentionai-Qwen3.8-27B-AP-loom` es un paquete de despliegue para el runtime Loom de AMD, no un modelo nuevo. Empaqueta el checkpoint GGUF sin modificar `Qwen3.8-27B-AP-GGUF` (cuantizacion Q4_K_XL) en forma de programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port` sin intervencion de ningun LLM en el proceso. El objetivo es servir ese GGUF sobre GPU AMD (en concreto Strix Halo, un APU con memoria unificada) mediante `loom-serve` o Lemonade, exponiendo una API compatible con OpenAI.

El interes practico del paquete es el rendimiento medido frente a llama.cpp ROCm en el mismo hardware y con el mismo GGUF: mejoras de entre el 14 % y el 19 % en prefill de documentos de 1k a 8k tokens y empate tecnico en decodificacion de contexto corto (12,8 tok/s frente a 12,6-12,8 tok/s). La contrapartida es que se trata de un runtime en estado de borrador: los programas se generaron contra una revision concreta de ROCm/hrx-system y no los sirve todavia la version publicada de hrx-loom 0.3.0 ni Lemonade sin recompilar `loom-serve`.

El modelo subyacente es un Qwen de 27B en formato GGUF Q4_K_XL, con ventana de contexto configurada en 40.960 tokens por peticion y un maximo de 4.096 tokens de salida en el preset. El paquete esta bajo licencia MIT y el repo ocupa 0,0 GB, lo que indica que no contiene los pesos, solo los artefactos de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B-AP; familia Qwen, detalles no publicados en la informacion disponible) |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_XL (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`; no incluye los pesos en el repo) |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura del modelo base, el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El paquete se limita a describir el proceso de portado: `loom-port` (commit `85a695125d`) genera los programas `.loom` a partir del GGUF `Qwen3.8-27B-AP-Q4_K_XL.gguf` del repositorio `agentionai/Qwen3.8-27B-AP-GGUF`, compilando contra ROCm/hrx-system `cffb8e5e85` con backports de runtime propios.

El detalle tecnico relevante del paquete es el runtime: `loom-serve` con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de asignacion elastica). El preset admite 1 peticion concurrente y no implementa decodificacion especulativa, porque el GGUF no incluye cabecera MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, suficiente para documentos largos en una sola pasada.
- Salida maxima de 4.096 tokens por respuesta (valor `max_tokens` del preset).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado; la model card no confirma soporte de etiquetas think en este runtime.
- Reasoning effort: no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada y salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Parametros de muestreo: no determinados.

## Casos de uso

- Servir un Qwen de 27B en un APU AMD Strix Halo: el paquete esta optimizado para memoria unificada y permite ejecutar el modelo Q4_K_XL en un equipo sin GPU dedicada, con 12,8 tok/s de decodificacion en contexto corto.
- Procesamiento de documentos largos en local: el prefill de 399-418 tok/s en documentos de 1k-2k tokens y 352 tok/s en 16k permite resumir o extraer informacion de contratos, informes o expedientes de decenas de miles de tokens sin salir del equipo.
- Asistente de chat de un solo usuario: la API OpenAI permite conectar clientes existentes (interfaces de chat, scripts, SDK oficiales) cambiando solo la URL base a `http://127.0.0.1:8080/v1`.
- Evaluacion de runtimes alternativos a llama.cpp: el paquete incluye metodologia de benchmark reproducible (mismo GGUF, mismo runner DevLab, mismas prompts), util para equipos que comparan backends ROCm y Vulkan en hardware AMD.
- Prototipado de aplicaciones con requisitos de privacidad: al ejecutarse en local con Lemonade o `loom-serve`, los datos no salen de la maquina, lo que encaja en entornos con restricciones de confidencialidad.
- Integracion en pipelines de generacion de texto por lotes: con 1 peticion concurrente y 4.096 tokens de salida maxima, es adecuado para tareas secuenciales de redaccion, clasificacion o extraccion donde el throughput no es critico.
- Base para portar otros GGUF a Loom: el flujo `loom-port` + `loom-fetch` documentado sirve como referencia para empaquetar checkpoints propios.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y las mismas prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 12,8 | +1 % |
| Decode tok/s, contexto 2k | 12,6 | +1 % |
| Decode tok/s, contexto 32k | 10,6 | -5 % |
| Prefill tok/s, documento 1k | 399,2 | +17 % |
| Prefill tok/s, documento 2k | 418,5 | +19 % |
| Prefill tok/s, documento 8k | 403,4 | +14 % |
| Prefill tok/s, documento 16k | 352,4 | +3 % |
| Prefill tok/s, documento 32k | 261,1 | -17 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones, con 4 muestras para `decode_2k` y una muestra para el resto; Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; argumentos de llama.cpp `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 2026-12-19 en el runner X2-LA03-S01-D01. Un margen dentro de +-3 % se considera empate. No se calcularon techos de roofline.

No hay resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las compuertas de correccion del paquete (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un modelo de 27B en Q4_K_XL ocupa del orden de 15-17 GB de pesos; en Strix Halo la memoria es unificada y se comparte con la CPU.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), probado en runners DevLab Dispatch a 85 W.
- GPU dedicadas: no hay datos de ejecucion en A100, H100 ni RTX 4090 en la informacion disponible.
- Cabida en GPU de consumo: no confirmado; el paquete esta orientado a Strix Halo y a la pila ROCm.
- Despliegue: `loom-serve` (hrx-loom) o Lemonade (`lemonade pull loom-draft/agentionai-Qwen3.8-27B-AP-loom`). Es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque la version publicada de hrx-loom 0.3.0 no sirve estos programas.
- Latencia y throughput: 12,8 tok/s de decodificacion en contexto corto, 10,6 tok/s a 32k de contexto y 261-418 tok/s de prefill segun la longitud del documento, medidos en Strix Halo a 85 W con espera activa de GPU.

## Comparativa con modelos similares

| Aspecto | Qwen3.8-27B-AP (Loom) | Qwen3.8-27B-AP (llama.cpp ROCm) | Qwen3.8-27B-AP (llama.cpp Vulkan) |
|---|---|---|---|
| Parametros | 27B | 27B | 27B |
| Contexto | 40.960 tokens (preset Loom) | 65.536 tokens (`-c 65536`) | no disponible |
| Decode corto | 12,8 tok/s | referencia (+1 % para Loom) | referencia |
| Prefill 2k | 418,5 tok/s | referencia (+19 % para Loom) | referencia |
| Prefill 32k | 261,1 tok/s | referencia (-17 % para Loom) | referencia |
| Licencia | MIT | MIT | MIT |
| Disponibilidad | paquete Loom en HF; requiere `loom-serve` recompilado | binario `llamacpp-rocm/b1412` | build Vulkan de llama.cpp |

La comparativa se limita al mismo checkpoint en distintos motores: no hay datos en la informacion disponible sobre modelos alternativos de 27B de otros autores ni sobre calidad comparada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra ROCm/hrx-system `cffb8e5e85` con backports de loom-port; hrx-loom 0.3.0 y Lemonade no pueden servirlos sin recompilar `loom-serve`.
- Sin evidencia de correccion: las compuertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia", por lo que no hay validacion publicada de que las salidas coincidan con la referencia de llama.cpp.
- Concurrencia de 1 peticion: el preset no escala a cargas multi-usuario.
- Contexto efectivo de 40.960 tokens frente a los 65.536 configurados en llama.cpp en el benchmark; ademas, el rendimiento cae un 17 % en prefill a 32k frente a llama.cpp.
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo, lo que limita el throughput de decodificacion.
- Entrada de imagen no soportada por Loom aunque el modelo upstream la tenga.
- Tool calling, modo thinking y parametros de muestreo sin determinar: no se debe asumir su funcionamiento en produccion.
- Sesgos y riesgo de alucinacion del modelo base: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en equipos compartidos puede afectar a otras cargas.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del checkpoint base `agentionai/Qwen3.8-27B-AP-GGUF` antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/agentionai-Qwen3.8-27B-AP-loom
- Modelo base: https://huggingface.co/agentionai/Qwen3.8-27B-AP-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50516759409
