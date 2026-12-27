# Aigeus/apertus-1.5-8b-loom

## Resumen

Aigeus/apertus-1.5-8b-loom es un paquete de despliegue (no un modelo nuevo) que publica en Hugging Face un mirror del programa Loom para el modelo Apertus 1.5 8B Text en formato GGUF cuantizado Q4_K_M. Lo mantiene el usuario Aigeus y reproduce el trabajo upstream de `EgolOS/apertus-1-5-8b` (Textiles PR #41). El repositorio no duplica los pesos: describe cómo descargar el GGUF original desde `Colby/apertus-v1.5-8b-text-Q4_K_M-GGUF` y ejecutarlo con `loom-serve` o con `halogen-flash-server` 0.25.0.

El objetivo es servir el modelo de chat Apertus 1.5 8B Text (sin modo Deliberation) en una única máquina de 128 GB con GPU integrada AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) usando ROCm. Aunque el modelo se entrenó para hasta 262.144 tokens de contexto, el preset reduce la ventana a 8.192 tokens para caber en unos 11 GiB de memoria de GPU, con 4 sesiones simultáneas.

Su interés radica en que documenta con precisión las peculiaridades de ejecutar un modelo Apertus en hardware AMD consumer con kernels propios: formato nativo de tool calling, límites del motor (no admite forzado de herramienta), cuantización Q4_K_M, y una comparación token a token con llama.cpp como referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ficha base Apertus 1.5 8B Text; detalles de capas no disponibles) |
| Parametros totales | 8B (según denominación del modelo); no disponible el desglose exacto |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens entrenados; 8.192 tokens configurados en este paquete (1.5 GiB de KV pool para 12.288 posiciones) |
| Tipos de cuantizacion | GGUF Q4_K_M (5.059.027.136 bytes, 4,71 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`apertus-v1.5-8b-text-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del checkpoint base (número de capas, cabezas de atención o tipo de atención). El paquete es una portabilidad del GGUF público `Colby/apertus-v1.5-8b-text-Q4_K_M-GGUF` (commit `248ec68a63e219e3f061e4c946fc8a20d63b9975`) al runtime Loom 0.3.0 en modo nativo, sin reentrenamiento ni modificación de pesos: la conversión mantiene el hash SHA-256 esperado `a037df8d87ff6caacee794ee85f55342f2152e0d359b7389033300c3bee5f299`.

La innovación relevante está en el runtime, no en el modelo: halogen-flash-server implementa kernels ROCm para la iGPU gfx1151 (Strix Halo), una superposición de muestreo (temperature, top_p, top_k, seed, min_p, presence_penalty, frequency_penalty, repeat_penalty), caché de prefijo, y parsers específicos para el formato de tool calling nativo de Apertus (`{"name": arguments}` dentro de las etiquetas de herramientas `tools_prefix`/`tools_suffix`), validado token a token frente a la plantilla Jinja oficial con el tokenizador de llama.cpp. El paquete desactiva Deliberation (modo de razonamiento explícito) y no está entrenado ni habilitado para visión o audio. No se han publicado datos sobre volumen de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y respuestas de chat en un modelo Apertus 1.5 8B en cuantización Q4_K_M.
- Tool calling en formato nativo Apertus con `tool_choice` `auto` o `none`; el motor rechaza `required` y el forzado por nombre con HTTP 400.
- Salida estructurada mediante `response_format` con `json_schema` (verificado con JSON válido).
- Streaming de respuestas, incluidas llamadas a herramientas como `delta.tool_calls`.
- Capacidad de preámbulo más llamada (contenido y `tool_calls` en la misma respuesta).
- Contexto efectivo de 8.192 tokens por sesión y 4 sesiones concurrentes (`rows: 4`, `HALOGEN_KV_SLOTS` máximo 4); las peticiones por encima del límite quedan en cola.
- Conversaciones multi-turno con historial de resultados de herramienta.
- Multiestilo de muestreo paramétrico (temperatura 0 determinista).
- No soportado: modo de razonamiento/Deliberation, visión, audio, `logprobs`/`top_logprobs`, drafting y mensajes de rol `developer`.

## Casos de uso

- Despliegue local de un asistente de chat general sobre una máquina con GPU Strix Halo de 128 GB: el paquete ocupa unos 11 GiB con 4 sesiones y 8.192 tokens, encajando en el presupuesto de memoria de una única workstation.
- Servidor de herramientas (agents) con tool calling nativo: el formato Apertus con declaraciones TypeScript permite integrar el modelo en orquestadores que envíen esquemas de funciones y reciban `tool_calls` compatibles con la API de chat.
- Generación de salida JSON validada: con `response_format` y `json_schema` el modelo sirve para extracción de entidades o clasificación estructurada en pipelines automatizados.
- Atención al cliente de corta/media duración: con 8.192 tokens por sesión y 4 sesiones simultáneas puede atender flujos multi-turno modestos en un solo nodo.
- Entorno de investigación con ROCm en hardware AMD gfx1151: sirve como banco de pruebas para medir prefill (~1.650 tok/s) y decode (~41 tok/s) de este checkpoint frente a llama.cpp en las seis prompts doradas con salida idéntica.
- Integración en contenedores Podman/Fedora: la documentación aporta los flags necesarios (`--security-opt label=disable`, `--security-opt seccomp=unconfined`, `--device /dev/kfd --device /dev/dri --group-add keep-groups`) para ejecutar el servidor en producción local.
- Evaluación de latencia con caché de prefijo: un hit de prefijo reduce el tiempo a primer token a ~0,03 s, útil para prototipar asistentes con prompt largo repetido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos medidos son de throughput y latencia sobre un GMKtec EVO-X2 (Ryzen AI Max+ 395, 128 GB):

| Clientes | Prompt tokens | Prefill tok/s | Decode tok/s |
|---:|---:|---:|---:|
| 1 | 1641 | 1643-1698 | 41,2-41,5 |

Otras mediciones del autor: arranque en 2,1 s (`rows 4, context 8192, prefix cache on, sessions 4`), hit de prefijo en ~0,03 s, y paridad greedy con llama.cpp en las seis prompts doradas (75, 69, 80, 35, 88 y 719 tokens de prompt).

## Requisitos de hardware

- Memoria GPU estimada: ~11 GiB en total (~4,7 GiB de pesos Q4_K_M, 1,5 GiB de KV pool para 12.288 posiciones y ~3,5 GiB de workspace).
- GPU recomendada: iGPU AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) sobre ROCm; requisito explícito de los kernels del paquete.
- Compatibilidad en GPU consumer: no se indica soporte para RTX 4090, A100, H100 ni otras GPUs; el paquete está orientado al target ROCm gfx1151.
- Opciones de despliegue: `loom-serve` (Loom 0.3.0, modo `native`) o `halogen-flash-server` 0.25.0 con `HALOGEN_CHECKPOINT=<carpeta>`; contenedor `ghcr.io/peonist-ai/halogen-flash-server:0.25.0`; en Fedora con Podman usar `--device /dev/kfd --device /dev/dri --group-add keep-groups`.
- Capacidad concurrente: 4 filas máximo (`HALOGEN_KV_SLOTS` no debe superar 4; con valor 2 arranca `rows 2, sessions 2`).
- Latencia y throughput: prefill 1.643-1.698 tok/s y decode 41,2-41,5 tok/s con un cliente; ~0,03 s a primer token con caché de prefijo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Aigeus/apertus-1.5-8b-loom | 8B | 8.192 (preset); 262.144 entrenados | GGUF Q4_K_M | Apache-2.0 | Paquete Loom/ROCm para Strix Halo, tool calling nativo Apertus |
| Colby/apertus-v1.5-8b-text-Q4_K_M-GGUF | 8B | no disponible | GGUF Q4_K_M | Apache-2.0 | Repositorio de pesos de origen; mismo checkpoint |
| EgolOS/apertus-1-5-8b (Textiles PR #41) | 8B | no disponible | paquete Loom | no disponible | Paquete upstream; este repo es su mirror |

No se dispone de datos de renderizado de benchmarks que permitan comparar el modelo con alternativas de 8B genéricas (Llama, Qwen, Mistral); no disponible.

## Limitaciones y advertencias

- El repositorio no contiene los pesos: hay que descargar el GGUF desde `Colby/apertus-v1.5-8b-text-Q4_K_M-GGUF` (commit `248ec68a…`) y verificar el hash SHA-256; sin esa descarga el paquete no funciona.
- El motor rechaza `tool_choice` en modo `required` o nombrado (HTTP 400); el formato Apertus no tiene forma forzada implementada.
- Deliberation (modo de razonamiento) está desactivado; no hay visión, audio, `logprobs` ni rol `developer`.
- `HALOGEN_KV_SLOTS` limitado a 4 filas; las peticiones que excedan la cola esperan. El contexto efectivo de este preset es 8.192 tokens, muy por debajo de los 262.144 del entrenamiento.
- Dependencia de kernels específicos para gfx1151: no hay garantía de funcionamiento en GPUs NVIDIA ni en otras arquitecturas AMD.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; el soporte y el mantenimiento de Aigeus no están garantizados.
- Idiomas soportados no documentados: no hay declaración explícita de cobertura multilingüe.
- Riesgo de alucinación no cuantificado: no hay evaluación de fiabilidad publicada.
- Licencia Apache-2.0 del checkpoint permite uso comercial, pero revise las condiciones de los runtimes Loom y halogen citados.
- No se han documentado sesgos conocidos del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Aigeus/apertus-1.5-8b-loom
- Repositorio de pesos GGUF: https://huggingface.co/Colby/apertus-v1.5-8b-text-Q4_K_M-GGUF
- Pull request upstream Textiles #41: https://github.com/peonist-ai/textiles/pull/41
- Imagen de contenedor: `ghcr.io/peonist-ai/halogen-flash-server:0.25.0`
