# loom-draft/ibm-granite-granite-4.2-30b-loom

## Resumen

`loom-draft/ibm-granite-granite-4.2-30b-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `granite-4.2-30b-Q4_K_M.gguf` de IBM Granite, generado con la herramienta `loom-port` (sin LLM en el bucle). No es un modelo nuevo ni un fine-tune: es una reempaquetado del modelo base de IBM para el runtime Loom sobre GPU AMD (ROCm/hrx-system), orientado específicamente a Strix Halo.

El interés del paquete es de infraestructura más que de modelado: permite servir Granite 4.2 30B en cuantización Q4_K_M mediante `loom-serve` o Lemonade con una API compatible con OpenAI (`/v1/chat/completions`), y publica mediciones comparativas frente a llama.cpp ROCm en el mismo hardware. El repositorio tiene 49 descargas, 0 likes y un tamaño declarado de 0.0 GB.

Advertencia importante: el propio autor lo etiqueta como "draft runtime". Los programas se generaron con un commit concreto de `loom-port` y requieren compilar `loom-serve` desde ese mismo commit; las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base IBM Granite 4.2 30B) |
| Parametros totales | 30B (según el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite configurado en el preset) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Modelo base | ibm-granite/granite-4.2-30b-GGUF |
| Concurrencia | 1 petición concurrente |
| Tokens de salida máximos | 4.096 (preset `max_tokens`) |
| Runtime | hrx-loom `loom-serve` (build desde loom-port `85a695125d`) o Lemonade |
| Dispositivo objetivo | AMD Strix Halo (amdgpu vía ROCm) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineación (RLHF/DPO) en la documentación proporcionada. El paquete no introduce cambios en los pesos: el autor indica explícitamente que se trata de un "unmodified GGUF checkpoint" convertido a formato Loom mediante `loom-port` (generador automático de kernels y programas `.loom`), sin intervención de un LLM en el proceso.

La única innovación técnica documentada es de tipo runtime: los programas `.loom` se compilan contra ROCm/hrx-system (`cffb8e5e85`) con backports de `loom-port`, y el preset expone dos parámetros de ajuste relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elástico). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificación especulativa queda marcada como no aplicable.

## Capacidades

- Generación de texto y chat mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición en el preset suministrado.
- Salida limitada a 4.096 tokens por defecto (`max_tokens` del preset).
- Tool calling: no determinado en la documentación del paquete.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento (reasoning effort): no determinado.
- Decodificación especulativa: no aplicable (sin cabecera MTP ni drafter).
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles en la información del paquete.
- Muestreo (sampling): no determinado.

## Casos de uso

- Despliegue local de Granite 4.2 30B en equipos con AMD Strix Halo: el paquete permite servir el modelo en Q4_K_M con `loom-serve` o Lemonade sin convertir pesos manualmente, usando `lemonade pull loom-draft/ibm-granite-granite-4.2-30b-loom`.
- Evaluación comparativa de runtimes en ROCm: el paquete incluye mediciones frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) con el mismo GGUF, las mismas prompts y el mismo runner, lo que lo hace útil como banco de pruebas de kernels generados frente a llama.cpp.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 95,2 tok/s en documentos de 16k tokens (y 47,8 tok/s a 32k), es viable resumir o extraer información de documentos extensos en una máquina de escritorio con GPU AMD.
- Asistente de chat de un solo usuario: la API compatible con OpenAI y la concurrencia de 1 petición encajan con escenarios de asistente personal o estación de trabajo individual, donde no se necesita escalado horizontal.
- Integración en pipelines internos que ya hablan la API de OpenAI: basta apuntar el cliente a `http://127.0.0.1:8080/v1/chat/completions` con el identificador `ibm-granite/granite-4.2-30b`.
- Prototipado de agentes y flujos multi-paso: aunque el soporte de tool calling no está determinado en la documentación, el modelo base Granite 4.2 está orientado a tareas de empresa; conviene validar el comportamiento de function calling antes de usarlo en producción.
- Base para experimentación con el ecosistema Loom: al estar generado con `loom-port`, sirve como referencia para estudiar la conversión de checkpoints GGUF a programas `.loom` y comparar el rendimiento de kernels generados.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en runners AMD DevLab Dispatch Strix Halo a 85 W de límite de potencia, comparando Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) con el mismo GGUF y las mismas prompts. Mediana de 3 sesiones; margen dentro de ±3 % se considera empate.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 11,9 | -1 % |
| Decode tok/s, contexto 2k | 11,5 | -1 % |
| Decode tok/s, contexto 32k | 7,7 | -5 % |
| Prefill tok/s, documento 1k | 331,4 | +6 % |
| Prefill tok/s, documento 2k | 301,9 | -3 % |
| Prefill tok/s, documento 8k | 171,1 | -42 % |
| Prefill tok/s, documento 16k | 95,2 | -65 % |
| Prefill tok/s, documento 32k | 47,8 | -80 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Notas de metodología: Loom se sirve con espera activa (`completion_spin_ns=4294967295`) y el preset del paquete; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1` y sus valores por defecto de compilación. Sin barrido de ajuste en ninguno de los dos motores. Medido el 2026-12-20 en el runner X2-LA03-S04-D04 (Linux, hrx-loom desde loom-port `85a695125d`, hrx-system `cffb8e5`). Los techos de roofline no se calcularon.

Lectura de los datos: el decode es prácticamente equivalente a llama.cpp (-1 % a -5 %), mientras que el prefill se degrada fuertemente a partir de 8k tokens, con una caída de rendimiento relativa que llega al -80 % en documentos de 32k. No hay resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es Q4_K_M de un modelo de 30B, lo que en la práctica implica del orden de 18-20 GB de pesos, más overhead de contexto y pool de memoria.
- GPU objetivo declarada: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch a 85 W.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete está construido contra ROCm/hrx-system y el comando de ejemplo usa `--device=amdgpu://`.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde loom-port `85a695125d`) y Lemonade (`lemonade pull loom-draft/ibm-granite-granite-4.2-30b-loom`). No se documenta soporte para vLLM, Ollama ni TGI.
- Rendimiento medido: decode de 11,9 tok/s en prompt corto y 7,7 tok/s a 32k de contexto; prefill de 331,4 tok/s en documentos de 1k y 47,8 tok/s en documentos de 32k (Strix Halo, 85 W).
- Concurrencia: 1 petición simultánea en el preset; el autor midió 4 streams pero el valor no quedó registrado.
- Ajuste de memoria: `--pool_backing=fixed` reserva el pool por adelantado; `completion_spin_ns=4294967295` activa espera activa y consume CPU mientras hay trabajo en GPU.

## Comparativa con modelos similares

| Aspecto | granite-4.2-30b-loom (este paquete) | ibm-granite/granite-4.2-30b-GGUF | llama.cpp ROCm sobre el mismo GGUF |
|---|---|---|---|
| Naturaleza | Paquete `.loom` + `model.json` | Checkpoint GGUF original | Runtime de referencia |
| Parametros | 30B | 30B | 30B |
| Cuantizacion | Q4_K_M | Q4_K_M (y otras) | Q4_K_M |
| Contexto | 40.960 tokens (preset) | no disponible | 65.536 configurado en el benchmark (`-c 65536`) |
| Licencia | MIT | MIT (según el paquete) | no aplica |
| Hardware | AMD Strix Halo (ROCm/hrx-system) | Multiplataforma según runtime | ROCm y Vulkan |
| Decode (prompt corto) | 11,9 tok/s | no disponible | ~12,0 tok/s (margen -1 %) |
| Prefill 32k | 47,8 tok/s | no disponible | ~239 tok/s (margen -80 %) |
| Madurez | Draft runtime, requiere build específico | Publicado por IBM | Estable |

No se dispone de datos para comparar con otros modelos de 30B de la misma categoría (por ejemplo, alternativas de otros fabricantes) en la información proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit concreto de `loom-port` (`85a695125d`) y requieren compilar `loom-serve` desde ese mismo commit; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavía.
- Rendimiento de prefill degradado en contextos largos: entre -42 % (8k) y -80 % (32k) frente a llama.cpp ROCm en el mismo hardware. Para cargas con documentos largos, llama.cpp es claramente superior en el estado actual.
- Concurrencia limitada a 1 petición simultánea en el preset, lo que descarta escenarios de servidor multiusuario.
- Límite de salida de 4.096 tokens por defecto (`max_tokens` del preset), insuficiente para generaciones largas sin ajustar la configuración.
- Tool calling, razonamiento/thinking, reasoning effort y muestreo figuran como "no determinado": no hay garantía documentada de estas capacidades en el paquete.
- Sin decodificación especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto.
- Correctitud sin evidencia: las puertas de validación `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card; no hay confirmación de que los kernels generados reproduzcan la salida de referencia de llama.cpp.
- Dependencia de hardware: orientado a AMD Strix Halo con ROCm; no se documenta funcionamiento en GPU NVIDIA ni en CPU.
- Licencia MIT declarada en el paquete, pero conviene verificar las condiciones del modelo base de IBM antes de uso comercial.
- Sesgos, riesgo de alucinación y cobertura idiomática: no disponibles en la información proporcionada.
- Repositorio con 49 descargas y 0 likes: proyecto de nicho, sin comunidad que haya validado el paquete.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-draft/ibm-granite-granite-4.2-30b-loom
- Modelo base GGUF: https://huggingface.co/ibm-granite/granite-4.2-30b-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch 50566061447): https://github.com/loom-fun/loom-port/actions/runs/50566061447
- Datos de throughput y roofline: `info.json` dentro del repositorio del paquete
