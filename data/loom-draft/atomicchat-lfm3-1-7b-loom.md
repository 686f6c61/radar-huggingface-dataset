# loom-draft/AtomicChat-LFM3-1.7B-loom

## Resumen

AtomicChat-LFM3-1.7B-loom es un paquete de despliegue en formato Loom (`.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar AtomicChat/LFM3-1.7B-GGUF, concretamente el fichero `LFM3-1.7B-AD-Q4_K_M.gguf`. Lo publica el usuario loom-draft y lo produce la herramienta loom-port, un generador que traduce el GGUF a programas Loom sin intervención de un LLM en el bucle. El objetivo es ejecutar LFM3-1.7B cuantizado en Q4_K_M sobre GPUs AMD Strix Halo mediante el runtime hrx-loom, ofreciendo una alternativa a llama.cpp ROCm con una API compatible con OpenAI.

El modelo subyacente es LFM3-1.7B, un modelo de 1.700 millones de parámetros de la familia LFM3 de LiquidAI (la petición de ejemplo usa el identificador `LiquidAI/LFM3-1.7B`). El paquete expone un contexto de 40.960 tokens por petición, una concurrencia de 1 petición simultánea y un máximo de 4.096 tokens de salida según el preset. Su relevancia actual es de nicho: demuestra la viabilidad de servir GGUF cuantizados en hardware AMD Strix Halo con un runtime propio, con rendimiento de decodificación comparable a llama.cpp ROCm en contextos cortos y medios.

La ficha debe leerse con cautela: el propio autor la marca como runtime en borrador, las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas, y las puertas de corrección (kernel_tests, golden, compare, kl) figuran como sin evidencia en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de LiquidAI; arquitectura concreta no detallada en la informacion proporcionada) |
| Parametros totales | 1,7 mil millones (1.7B, segun el identificador del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (fichero `LFM3-1.7B-AD-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y tarjeta `model.json` |

Otros datos del paquete: concurrencia de 1 peticion simultanea, maximo de 4.096 tokens de salida (preset `max_tokens`), API OpenAI-style `/v1/chat/completions`, tamano del repositorio 0.0 GB, 161 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base LFM3-1.7B en la informacion proporcionada: no se detalla si es un transformer denso, un modelo hibrido con capas recurrentes o de estado espacial, ni el numero de capas, dimensiones o cabezas de atencion. Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si se describe es la capa de despliegue. loom-port genera programas Loom a partir del GGUF sin modificar, compilados contra ROCm/hrx-system (revision `cffb8e5e85`) y con backports del runtime. El paquete se sirve con `loom-serve`, que expone una API compatible con OpenAI. El preset usa `--pool_backing=fixed`, que reserva por adelantado el pool de memoria en lugar de crecer de forma elastica, y `completion_spin_ns=4294967295`, que activa la espera activa de finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo. No hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante API `/v1/chat/completions` con formato OpenAI.
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos.
- Salida de hasta 4.096 tokens por respuesta segun el preset.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling / function calling: no determinado en la informacion proporcionada.
- Razonamiento o modo think: no determinado en la informacion proporcionada.
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabezal MTP ni drafter).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo: no determinado en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en un equipo con GPU AMD Strix Halo: el modelo puede atender peticiones de chat mediante la API compatible con OpenAI, con 40.960 tokens de contexto y un preset de 4.096 tokens de salida, adecuado para un asistente personal sin dependencia de la nube.
- Procesamiento de documentos de hasta 32k tokens en local: la tabla de rendimiento mide prefill sobre documentos de 1k, 2k, 8k, 16k y 32k tokens; el modelo puede resumir o responder preguntas sobre documentos largos, aunque el prefill cae a 1.048,2 tok/s en 32k frente a llama.cpp.
- Evaluacion de runtimes alternativos en hardware AMD: el paquete sirve como banco de pruebas reproducible para comparar Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y las mismas peticiones.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/AtomicChat-LFM3-1.7B-loom` permite desplegar el modelo desde el gestor de Lemonade, aunque la documentacion advierte de que la version publicada de Lemonade todavia no puede servir estos programas.
- Prototipado de pipelines de generacion de texto con cuantizacion Q4_K_M: el modelo de 1,7B en Q4_K_M reduce el espacio de memoria y permite iterar rapido en tareas de clasificacion, extraccion o generacion corta.
- Servicio de decodificacion de baja latencia en un solo flujo: con 149,0 tok/s en prompt corto y 114,2 tok/s a 32k de contexto en Strix Halo a 85 W, es viable para aplicaciones interactivas de un unico usuario.
- Pruebas de correctitud de kernels generados: los gates `kernel_tests`, `golden`, `compare` y `kl` del paquete sirven para validar la fidelidad numerica de los kernels Loom frente a las implementaciones de referencia.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` sobre AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF, el mismo runner y las mismas peticiones. Valores medianos de 6 sesiones; margen frente al mejor llama.cpp (ROCm o Vulkan):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 149,0 | +1 % |
| Decode tok/s, contexto 2k | 144,2 | +2 % |
| Decode tok/s, contexto 32k | 114,2 | +2 % |
| Prefill tok/s, documento 1k | 5630,1 | +2 % |
| Prefill tok/s, documento 2k | 5131,1 | -3 % |
| Prefill tok/s, documento 8k | 3059,8 | -40 % |
| Prefill tok/s, documento 16k | 1882,1 | -59 % |
| Prefill tok/s, documento 32k | 1048,2 | -74 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: sin drafting en ninguno de los dos motores (no hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto); llama.cpp ejecutado con `-ngl 99 -cram 0 -c 65536 -np 1`; margen dentro de +-3 % se considera empate; medido el 2026-12-19 en el runner X2-LA03-S02-D04 con hrx-loom `loom-serve` de loom-port `85a695125d` (hrx-system `cffb8e5`); roofline no calculado. El margen de prefill cae de forma acusada en contextos de 8k a 32k, lo que sugiere una penalizacion en el procesamiento de prompts largos frente a llama.cpp.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correctitud del paquete (`kernel_tests`, `golden`, `compare`, `kl`) figuran como sin evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 1,7B parametros en Q4_K_M (aproximadamente 4,5 bits por peso) el peso ronda 1 GB, mas la cache KV para 40.960 tokens de contexto, cuyo tamano no se detalla.
- GPU de referencia: AMD Strix Halo (DevLab Dispatch runner X2-LA03-S02-D04), con limite de potencia de 85 W.
- Compatibilidad con GPU de consumo: no se documenta soporte para NVIDIA ni para GPU AMD discretas; el paquete esta orientado a `amdgpu://` con el runtime hrx-loom.
- Opciones de despliegue: `loom-serve` de hrx-loom 0.3.0 o mayor (el paquete requiere una compilacion desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el modelo, y Lemonade como gestor (aunque la version publicada todavia no puede servir estos programas).
- Latencia y throughput estimados: 149,0 tok/s de decode en prompt corto, 144,2 tok/s a 2k de contexto, 114,2 tok/s a 32k; prefill de 5.630,1 tok/s en 1k y 1.048,2 tok/s en 32k.
- Concurrencia: 1 peticion simultanea; el rendimiento con 4 streams no se midio.

## Comparativa con modelos similares

No se dispone de datos de calidad ni de especificaciones de modelos comparables en la informacion proporcionada. La unica comparacion disponible es de runtime, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm `b1412` |
|---|---|---|
| Modelo | LFM3-1.7B Q4_K_M (mismo GGUF) | LFM3-1.7B Q4_K_M (mismo GGUF) |
| Hardware | AMD Strix Halo, 85 W | AMD Strix Halo, 85 W |
| Decode prompt corto | 149,0 tok/s | referencia (+1 % para Loom) |
| Decode 32k | 114,2 tok/s | referencia (+2 % para Loom) |
| Prefill 1k | 5.630,1 tok/s | referencia (+2 % para Loom) |
| Prefill 32k | 1.048,2 tok/s | referencia (-74 % para Loom) |
| Estado | Borrador, requiere compilacion desde commit | Version estable `b1412` |

Como alternativas de modelo de tamano similar (1-2B parametros) no hay datos en la informacion proporcionada: no disponible.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `85a695125d` con backports del runtime; las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos. Es necesario compilar `loom-serve` desde ese commit concreto.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como sin evidencia, por lo que no hay garantia documentada de que las salidas coincidan token a token con la referencia de llama.cpp.
- Rendimiento de prefill degradado en contextos largos: entre -40 % y -74 % frente a llama.cpp en documentos de 8k a 32k tokens, lo que penaliza casos de uso con prompts largos.
- Concurrencia limitada a una peticion simultanea, lo que descarta escenarios de servidor multiusuario.
- Funcionalidades sin determinar: tool calling, razonamiento o modo think y muestreo no estan determinados en la informacion proporcionada.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingue.
- Licencia MIT: permite uso comercial, pero la responsabilidad sobre el modelo base LFM3 y sus propios terminos no se detalla en la informacion proporcionada.
- Modelo de 1,7B parametros: la capacidad de razonamiento, codigo y matematicas de un modelo de este tamano es acotada frente a modelos mayores; no hay benchmarks de calidad que lo cuantifiquen.
- Riesgo de alucinacion: no se documenta ningun mecanismo de mitigacion ni evaluacion especifica.
- Hardware restringido: orientado a AMD Strix Halo con `amdgpu://`; no se documenta soporte para otras GPUs.
- Mediciones realizadas en runners de DevLab que varian entre sesiones; los margenes dentro de +-3 % se consideran empate.
- Repositorio con 0.0 GB declarados y 161 descargas: el paquete puede no incluir los pesos completos y requerir `loom-fetch` para descargarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-draft/AtomicChat-LFM3-1.7B-loom
- Modelo base GGUF: https://huggingface.co/AtomicChat/LFM3-1.7B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50521880138
