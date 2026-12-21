# loom-draft/huihui-ai-Huihui-Qwen3.8-27B-abliterated-loom

## Resumen

Huihui-Qwen3.8-27B-abliterated-loom es un paquete de despliegue para el runtime AMD Loom (ecosistema hrx-loom) del checkpoint GGUF huihui-ai/Huihui-Qwen3.8-27B-abliterated, una variante "abliterated" del modelo Qwen3.8-27B de 27.000 millones de parámetros. El paquete lo publica el usuario loom-draft y contiene programas `.loom` junto con una tarjeta `model.json`, generados automáticamente con la herramienta loom-port a partir del GGUF sin modificarlo.

El interés de esta publicación no reside en un modelo nuevo, sino en el formato de ejecución: traduce un GGUF cuantizado (UD-Q4_K_XL) a un artefacto nativo para el runtime Loom orientado a aceleradores ROCm, en concreto a los equipos AMD Strix Halo. Es un ejemplo temprano de portabilidad de pesos GGUF a un stack de inferencia alternativo a llama.cpp, con mediciones de rendimiento comparativas publicadas por el autor.

La ficha debe leerse con cautela: el paquete es un borrador de runtime (requiere compilar `loom-serve` desde un commit concreto de loom-port), no tiene evidencias de corrección publicadas y las capacidades de tool calling y razonamiento figuran como no determinadas. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 27B (segun el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de origen); el paquete Loom es un artefacto compilado, no una cuantizacion adicional |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programas `.loom` + `model.json` (paquete Loom) |
| Tamano del repo | 0,0 GB reportado en Hugging Face (inconsistente con un modelo de 27B; ver Limitaciones) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, de la familia Qwen3, en una version "abliterated" publicada por huihui-ai, que consiste en una modificacion de los pesos orientada a eliminar los mecanismos de rechazo del modelo alineado. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF, DPO u otras tecnicas de alineamiento en el modelo original o en la variante abliterated.

El paquete Loom en si no modifica los pesos: segun la model card, se genera con loom-port (commit `85a695125d`) a partir del GGUF `Huihui-Qwen3.8-27B-abliterated-UD-Q4_K_XL.gguf` sin bucle de LLM en el proceso de generacion. Lo relevante tecnicamente es la traduccion a kernels y programas nativos para ROCm/hrx-system (commit `cffb8e5e85`), con opciones de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no se ha publicado un drafter para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con hasta 4.096 tokens de salida.
- Tool calling / function calling: estado "no determinado" en la model card.
- Razonamiento y modo thinking: estado "no determinado" en la model card; el modelo base Qwen3 emplea etiquetas think, pero no se confirma su comportamiento en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada o salida de audio: no aplicable.
- Multilingue: no disponible (idiomas no declarados en el repositorio).
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.
- Muestreo (sampling): no determinado.

## Casos de uso

- Evaluacion de runtimes alternativos a llama.cpp en hardware AMD: el paquete permite reproducir la comparativa publicada (decode y prefill frente a llama.cpp ROCm b1412) en equipos Strix Halo a 85 W y medir el margen real en un entorno propio.
- Prototipado de inferencia local en APU AMD Strix Halo: con 27B en Q4_K_XL y un contexto de 40.960 tokens, el modelo cabe en la memoria unificada de estas APUs y permite experimentar con cargas de trabajo de un solo usuario y una sola peticion concurrente.
- Procesamiento de documentos largos en local: el prefill de 357,4 tok/s con documentos de 16k y 263,8 tok/s con 32k permite resumir o extraer informacion de documentos extensos sin salir del equipo, aunque el rendimiento cae un 16 % frente a llama.cpp en 32k.
- Servicio de chat interno de baja concurrencia: el endpoint OpenAI-compatible facilita integrar el modelo en herramientas existentes (clientes tipo SDK de OpenAI) para un unico usuario o flujo secuencial, respetando el limite de 1 peticion concurrente.
- Investigacion sobre modelos sin rechazo ("abliterated"): el checkpoint permite estudiar el efecto de la ablacion de direcciones de rechazo en tareas de generacion libre, con la advertencia de que las capacidades de razonamiento y tool calling no estan verificadas en este runtime.
- Integracion en pipelines de CI con Lemonade: el comando `lemonade pull` y `loom-fetch` permiten automatizar la descarga y el arranque del modelo en runners con GPU AMD, util para pruebas de regresion de inferencia.
- Banco de pruebas de kernels ROCm: los programas `.loom` generados sirven como caso de estudio para validar kernels de atencion y matmul en el stack hrx-system frente a implementaciones de referencia.

## Benchmarks y rendimiento

Mediciones publicadas por el autor el 2026-12-20 en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts. Medianas de 3 sesiones; margen dentro de +-3 % considerado empate.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,0 | +2 % |
| Decode tok/s, contexto 2k | 12,8 | +2 % |
| Decode tok/s, contexto 32k | 10,7 | -4 % |
| Prefill tok/s, documento 1k | 401,6 | +19 % |
| Prefill tok/s, documento 2k | 420,0 | +20 % |
| Prefill tok/s, documento 8k | 410,6 | +17 % |
| Prefill tok/s, documento 16k | 357,4 | +5 % |
| Prefill tok/s, documento 32k | 263,8 | -16 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion del paquete (kernel_tests, golden, compare, kl) figuran todas como "sin evidencia".

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; un modelo de 27B en Q4_K_XL ocupa aproximadamente 15-16 GB de pesos, mas la cache KV para hasta 40.960 tokens, lo que exige memoria unificada o VRAM del orden de 20-24 GB como minimo orientativo.
- GPU objetivo declarada: AMD Strix Halo (APU con memoria unificada), medida en runners DevLab Dispatch a 85 W.
- Compatibilidad con GPU consumer: el paquete esta generado para ROCm/hrx-system y dispositivos `amdgpu://`; no se declara soporte para GPU NVIDIA ni para GPU AMD discretas concretas.
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/huihui-ai-Huihui-Qwen3.8-27B-abliterated-loom`), o `loom-fetch` + `loom-serve` con `hrx-loom[hf]==0.3.0`. La version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia: hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con Bazel.
- Latencia y throughput: 13,0 tok/s de decode en prompt corto, 10,7 tok/s con 32k de contexto; prefill entre 263,8 y 420,0 tok/s segun longitud del documento.
- Ajustes de ejecucion relevantes: `completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Strix Halo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-loom (este) | 27B | 40.960 tokens | 13,0 tok/s decode; 401,6 tok/s prefill 1k | MIT | Paquete `.loom` en HF; requiere runtime en borrador |
| Huihui-Qwen3.8-27B-abliterated-GGUF (base) | 27B | no disponible en la informacion | Ejecutable con llama.cpp ROCm b1412; referencia de la comparativa | MIT (segun este repo) | GGUF en HF |
| llama.cpp ROCm b1412 con el mismo GGUF | 27B | 65.536 configurado en el benchmark (`-c 65536`) | Base de comparacion: hasta -20 % en prefill 1k-8k, +4 % en decode 32k, +16 % en prefill 32k | MIT (runtime) | Ampliamente disponible |

No se dispone de datos para comparar con otros modelos de 27B de la misma categoria en este hardware.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra una revision no publicada de hrx-system; hrx-loom 0.3.0 y Lemonade no los sirven todavia y hay que compilar `loom-serve` desde un commit concreto.
- Sin evidencias de correccion: las cuatro puertas (kernel_tests, golden, compare, kl) figuran como "sin evidencia"; no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento, esfuerzo de razonamiento y muestreo no estan confirmados en este paquete.
- Sin soporte de vision: el modelo upstream acepta imagenes, pero Loom no.
- Concurrencia de 1 peticion: no apto para servicios multiusuario sin cambios en el preset.
- Caida de rendimiento en contextos largos: -4 % en decode a 32k y -16 % en prefill de 32k frente a llama.cpp.
- Modelo "abliterated": la modificacion de pesos elimina los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino o inapropiado; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad ni de fidelidad; el modelo base Qwen3 puede alucinar y la ablacion puede afectar a la calibracion.
- Idiomas no declarados: no se puede garantizar el soporte multilingue del checkpoint.
- Tamano del repo reportado como 0,0 GB: incoherente con un modelo de 27B y con la existencia de programas `.loom`; conviene verificar los archivos antes de desplegar.
- Licencia MIT declarada en el repo, pero la procedencia del modelo base y los terminos de Qwen3.8-27B no se detallan en la informacion proporcionada; revisar antes de uso comercial.
- Hardware restringido: orientado a AMD Strix Halo con ROCm; no hay soporte declarado para NVIDIA ni para otras GPU AMD.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/huihui-ai-Huihui-Qwen3.8-27B-abliterated-loom
- Modelo base GGUF: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50566058359
