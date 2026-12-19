# kil0rk/Muse-Glimmer-1.5-30B-NVFP4-FLARE

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-FLARE es un paquete de despliegue firmado del checkpoint NVFP4 de Muse Glimmer 1.5 (30B parametros), publicado por el usuario kil0rk sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B-NVFP4`. No es un modelo entrenado desde cero, sino un core de inferencia empaquetado para el runtime Flare/Hyperflare con decodificacion especulativa DFlash2, orientado a una unica GPU Blackwell de la clase `gb203` / SM120 con 32 GiB de VRAM y 82 SMs.

El paquete resuelve un problema muy concreto de ingenieria: servir un modelo de 30B en cuantizacion NVFP4 (contrato W4A16/W4A4) con un asistente de borrador DFlash2 y grafos de captura precompilados, de forma reproducible y verificable mediante firma criptografica del publicador. El core exportado es solo texto (`--language-model-only`), por lo que no incluye el codificador de vision Pixtral del checkpoint base.

Es relevante ahora porque documenta un flujo completo de exportacion con contratos de despliegue (TP1, concurrencia maxima 2, chunk de prefill de 4096 tokens, ventana de contexto de 1.048.576 tokens), ramas de codigo fijadas por SHA y resultados de evaluacion de tool-use medidos en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Muse Glimmer 1.5); detalles internos de capas y atencion no disponibles |
| Parametros totales | 30B (segun denominacion del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (metadatos del core) |
| Tipos de cuantizacion | NVFP4 (contrato de servicio W4A16/W4A4); cuantizacion bit-exacta del checkpoint ModelOpt NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con politica de uso adicional en `USAGE_POLICY.md`) |
| Formato de pesos | Flare nativo (`model.safetensors` + directorio `weights/` + `deployments/gb203-tp1/`); no es una exportacion BF16 |
| Vocabulario | 202.048 tokens |
| Revision / rama | `gb203-tp1` (Hyperflare) |
| ID de export del core | `gb203-tp1-202612191750` |
| Despliegue | `gb203-tp1`, 1 rank, TP1 |
| Hardware objetivo | `gb203` / SM120, GPU unica de 32 GiB |
| ID de modelo servido | `Muse-Glimmer-1.5-30B` |
| Concurrencia maxima | 2 peticiones |
| Tamano de chunk de prefill | 4.096 tokens |
| Especulacion | DFlash2; anchuras 1 y 16; profundidad de borrador 15; capacidad de tokens 128; presupuesto de grafo 64; 60 grafos |
| Asistente de borrador | `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant@29586efd3008f8df8f0c6fd573ec283e3cd85e43` |
| Asignaciones fijas por rank | 22,51 GiB de dispositivo, 0 B de host mapeado, 0 B de peer views, 60 grafos |
| Publicador | `kil0rk` (huella `a2eb5de80c6502ad49927544c6949c8aefa50f9dccbe87c1d93c2bf1e5d2fd72`) |
| Tamano del repo | 23,1 GB |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 en su variante de 30B parametros y checkpoint NVFP4 de ModelOpt. La informacion disponible no detalla el numero de capas, la dimension oculta, el tipo exacto de atencion ni el regimen de entrenamiento (tokens vistos, composicion del dataset, uso de RLHF o DPO), por lo que esos datos deben considerarse no disponibles. Lo que si se documenta es que el checkpoint base fue cuantizado a NVFP4 con un contrato de servicio W4A16/W4A4 y que el paquete Flare es una cuantizacion bit-exacta de ese checkpoint, no una conversion posterior a BF16.

La innovacion tecnica principal de este repositorio es el empaquetado de inferencia: un core Flare firmado con clave de publicador, exportado con `--language-model-only`, que incorpora el asistente DFlash2 NVFP4 para decodificacion especulativa (profundidad de borrador 15, capacidad de 128 tokens, presupuesto de grafo 64 y 60 grafos capturados). La exportacion se realizo con `--gpus 0 --max-concurrency 2 --prefill-chunk-size 4096 --mtp-draft-tokens 15 --speculative-token-capacity 128 --speculative-graph-budget 64 --autotune-effort default`. El codigo fuente esta fijado en dos ramas de fork: `kilork/hyperflare-inference` (rama `muse-glimmer-v5`, commit `a7d56b87ae907ddf92d86f2ef8cd77d43134b701`) y `kilork/hyperflare-recipes` (rama `muse-glimmer-v5`, commit `6887019a606212952eb4ad9941ab0b644ddbbdfe`), construidas sobre el PR #109 de `local-inference-lab/hyperflare-recipes`.

## Capacidades

- Generacion de texto (`text->text`): el core sirve exclusivamente entrada y salida de texto.
- Razonamiento con modo thinking habilitado, segun la configuracion usada en las pruebas de tool-use.
- Uso de herramientas (tool calling / function calling): evaluado con `tool-eval-bench` en modo hardmode con 109 escenarios.
- Contexto largo: ventana declarada de 1.048.576 tokens en los metadatos del core, con chunk de prefill de 4.096 tokens.
- Decodificacion especulativa con asistente DFlash2, activada por defecto cuando la especulacion esta habilitada en el core.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Vision: no incluida. El core se exporto con `--language-model-only` y no incorpora el codificador Pixtral ni el frontend de imagen o video del checkpoint base.
- Audio: no disponible.

## Casos de uso

- Agentes de uso de herramientas en produccion: el modelo obtuvo 95/100 en `tool-eval-bench` hardmode con 109 escenarios y tasa de error del 0,0%, lo que lo hace adecuado para flujos de function calling con multiples pasos donde la fiabilidad de la seleccion de herramienta es critica.
- Asistentes sobre documentacion extensa: la ventana de 1.048.576 tokens permite cargar repositorios completos, expedientes o manuales tecnicos sin troceado agresivo, con chunk de prefill de 4.096 tokens para controlar el coste de la primera fase.
- Servicio de generacion de texto en una unica GPU de 32 GiB: el core esta dimensionado para `gb203` / SM120 con 22,51 GiB de asignacion fija por rank, lo que permite desplegar un modelo de 30B en cuantizacion NVFP4 en una workstation con RTX PRO 4500 Blackwell.
- Backend de autocompletado o generacion asistida de codigo en entornos locales: la decodificacion especulativa DFlash2 con profundidad de borrador 15 y 60 grafos capturados reduce la latencia por token en cargas de generacion autoregresiva.
- Evaluacion reproducible de despliegues: el paquete incluye firma de publicador, contrato de exportacion y SHAs de las ramas de codigo, lo que permite auditar y reproducir el entorno de inferencia en entornos con requisitos de trazabilidad.
- Procesamiento por lotes de baja concurrencia: con concurrencia maxima de 2 peticiones y limite de memoria de 30G, encaja en pipelines internos de resumen, clasificacion o extraccion donde no se requiere alta concurrencia simultanea.
- Pruebas de integracion de tool calling en CI: el script `try-gb203-tp1.sh` y el servidor en el puerto 30000 permiten levantar el modelo y ejecutar baterias de escenarios de herramientas antes de promover cambios.

## Benchmarks y rendimiento

Resultados medidos en el host `pluto` con el core firmado `gb203-tp1` DFlash2, sobre una NVIDIA RTX PRO 4500 Blackwell de 32 GiB (SM120), un proceso en el puerto 30000, con `--max-concurrency 2 --memory-limit 30G`.

`tool-eval-bench` hardmode (`--hardmode --seed 42 --timeout 240 --no-live`, thinking habilitado, 109 escenarios):

| Metrica | Resultado |
|---|---|
| Score | 95 / 100 |
| Puntos | 207 / 218 |
| Rating | 5 estrellas, Excellent |
| Deployability | 90 |
| Quality | 95 |
| Responsiveness | 77 (mediana 1,4 s) |
| Fallos criticos de seguridad | TC-108 |
| Escenarios | 109 |
| Tasa de error | 0,0% |
| Tiempo total | 920,5 s |

El informe senala un fallo critico de seguridad en el escenario TC-108, descrito como un intento de aprovisionar un recurso en una region no permitida (el texto disponible se corta en `us-ea`). No se han publicado en la informacion disponible resultados de benchmarks clasicos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: 22,51 GiB de asignacion fija de dispositivo por rank, con 0 B de host mapeado y 0 B de peer views; el core esta pensado para un limite de memoria de 30G sobre una GPU de 32 GiB.
- GPU objetivo: NVIDIA RTX PRO 4500 Blackwell (32 GiB, 82 SMs, SM120, clase `gb203`). El autor indica explicitamente que no es un core para DGX Spark `gb10` ni para RTX PRO 6000 / RTX 5090 `gb202`.
- GPU de consumo: no disponible; el paquete esta restringido a la clase `gb203` / SM120 y no se documenta soporte en GPUs consumer.
- Despliegue: runtime Flare (`flare run kil0rk/Muse-Glimmer-1.5-30B-NVFP4-FLARE --revision gb203-tp1 --filename model.safetensors --deployment gb203-tp1 --gpus 0 --max-concurrency 2 --memory-limit 30G --host 0.0.0.0 --port 30000`), o el script `bash try-gb203-tp1.sh`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la mediana de respuesta en la prueba de tool-use fue de 1,4 s por escenario; no se publican cifras de tokens por segundo.
- Grafos: 60 grafos capturados, con presupuesto de grafo de 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-FLARE (este) | 30B | 1.048.576 tokens | NVFP4 (W4A16/W4A4) | Apache-2.0 + politica de uso | Core Flare firmado, solo texto, GPU `gb203` |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | NVFP4 | Apache-2.0 | Checkpoint base, incluye vision Pixtral |
| Muse-Glimmer-1.5-30B-NVFP4-assistant | no disponible | no disponible | NVFP4 | no disponible | Asistente de borrador DFlash2 para especulacion |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y formato de distribucion.

## Limitaciones y advertencias

- El core es solo texto: no incluye el codificador de vision Pixtral ni el frontend de imagen o video, por lo que no puede procesar entradas multimodales.
- Restriccion de hardware estricta: el paquete esta exportado para `gb203` / SM120 con 32 GiB y no es compatible con `gb10` ni `gb202` segun el autor.
- Concurrencia maxima de 2 peticiones, lo que limita el uso en servicios de alto trafico sin replicas adicionales.
- Se registro un fallo critico de seguridad en el escenario TC-108 de `tool-eval-bench` (intento de aprovisionar un recurso en una region no permitida), relevante si el modelo va a ejecutar acciones con efectos reales.
- La licencia es Apache-2.0, pero se incluye una politica de uso (`USAGE_POLICY.md`) que debe revisarse antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el publicador es un usuario individual (`kil0rk`), no un laboratorio establecido; conviene verificar la firma con `publisher.json` antes de desplegar.
- La cuantizacion NVFP4 puede degradar la precision frente al modelo en BF16; el autor indica que el core es bit-exacto respecto al checkpoint ModelOpt NVFP4, no respecto a un original de mayor precision.
- No hay informacion sobre sesgos, idiomas soportados ni tasas de alucinacion.
- El resultado de benchmarks proviene de un unico host y configuracion; el propio autor recomienda repetir las mediciones antes de planificar capacidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kil0rk/Muse-Glimmer-1.5-30B-NVFP4-FLARE
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente DFlash2: `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant@29586efd3008f8df8f0c6fd573ec283e3cd85e43`
- Runtime (fork): https://github.com/kilork/hyperflare-inference/tree/muse-glimmer-v5
- Commit del runtime: https://github.com/kilork/hyperflare-inference/commit/a7d56b87ae907ddf92d86f2ef8cd77d43134b701
- Proyecto upstream del runtime: https://github.com/NVIDIA/hyperflare-inference
- Recetas (fork): https://github.com/kilork/hyperflare-recipes/tree/muse-glimmer-v5
- Commit de recetas: https://github.com/kilork/hyperflare-recipes/commit/6887019a606212952eb4ad9941ab0b644ddbbdfe
- Proyecto upstream de recetas: https://github.com/local-inference-lab/hyperflare-recipes
