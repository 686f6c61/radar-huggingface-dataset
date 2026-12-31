# Kawlyn/minicpm5-15b-a2.5b-dspark-q4_k_m-loom

## Resumen

Este repositorio no contiene un modelo de nueva creación, sino un paquete de inferencia especulativa en el formato nativo de HRX Loom (v0.3.0) que empareja el modelo base `openbmb/MiniCPM5-15B-A2.5B` cuantizado en `Q4_K_M` con un modelo borrador `DSpark` cuantizado en `Q8_0` de 440 MB. El paquete está publicado por el usuario Kawlyn y se distribuye bajo licencia Apache 2.0, heredada del modelo base.

MiniCPM5-15B-A2.5B es un transformer de mezcla de expertos (MoE) con 15.002.556.640 parámetros totales, según los metadatos del Hub, y una ventana de contexto que en la configuración documentada de 4.096 tokens asigna un pool de KV de 53.248 tokens (1,7 GiB). El paquete integra los kernels `@rdna4` y `@rdna3` en un único artefacto y está optimizado para GPUs AMD RDNA 4 de 16 GB, en concreto el chip `gfx1201`.

Es relevante porque muestra un flujo completo de decodificación especulativa sobre hardware AMD consumer: el autor reporta 185,7 tok/s en generación de código y 175,1 tok/s en prosa sobre una RX 9070 XT, con un tiempo de carga de 3,6 segundos y un consumo total de memoria de 8,9 GiB de pesos, 1,7 GiB de KV y 3,9 GiB de espacio de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), modelo base MiniCPM5-15B-A2.5B; empaquetado como bundle de decodificacion especulativa con borrador DSpark |
| Parametros totales | 15.002.556.640 (15,0B) |
| Parametros activos | 2,5B, segun el sufijo A2.5B del nombre del modelo base |
| Longitud de contexto | 4.096 tokens en la configuracion documentada (el pool de KV se dimensiona a 53.248 tokens) |
| Tipos de cuantizacion | `Q4_K_M` para el modelo principal; `Q8_0` para el modelo borrador DSpark |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF empaquetado en formato nativo HRX Loom (`model.json`, libreria `hrx-loom`) |

## Arquitectura y entrenamiento

El modelo base es MiniCPM5-15B-A2.5B, de OpenBMB, con arquitectura MoE de 15,0B parámetros totales y 2,5B activos por token. Sobre él, el autor ha construido un bundle de decodificación especulativa para HRX Loom: un modelo principal cuantizado en `Q4_K_M` y un borrador DSpark cuantizado en `Q8_0` que propone tokens que el modelo grande verifica en bloque, reduciendo el número de pasos de decodificación.

El paquete incluye kernels compilados para AMD RDNA 4 (`gfx1201`) y RDNA 3 en el mismo artefacto, de modo que el runtime selecciona la variante adecuada en función de la GPU detectada. La configuración documentada reserva 8,9 GiB de pesos, 1,7 GiB de pool de KV y 3,9 GiB de espacio de trabajo dentro de un presupuesto de memoria de 16.000.000.000 bytes. No se han proporcionado datos sobre el corpus de entrenamiento, el número de tokens procesados ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional: el tag `conversational` y el pipeline conversacional del Hub indican uso en diálogo multi-turno.
- Razonamiento y generación de código: el autor reporta pruebas de generación de código (búsqueda binaria) además de prosa técnica.
- Decodificación especulativa: el bundle integra el borrador DSpark, que acelera la inferencia del modelo principal en un único proceso de servicio.
- Ejecución en GPU AMD: kernels nativos para RDNA 4 (`gfx1201`) y RDNA 3, sin necesidad de traducirse a otros runtimes.
- Servicio compatible con endpoints: el tag `endpoints_compatible` apunta a compatibilidad con interfaces HTTP del tipo OpenAI vía `loom-serve`.
- Concurrencia: el runtime gestiona estado retenido por sesión vía slabs; el autor advierte que una concurrencia alta puede devolver errores HTTP 503.
- Capacidades multimodales, tool calling y agentes: no disponible en la información proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Inferencia de bajo coste en GPU AMD consumer: desplegar el bundle con `loom-serve --device=amdgpu://0` sobre una RX 9070 XT o similar, aprovechando los kernels RDNA 4 nativos y el presupuesto de 16 GB para servir un MoE de 15B en formato Q4_K_M.
- Generación de código asistida con baja latencia: con 185,7 tok/s medidos en prompts de código, el modelo es adecuado para completar funciones y explicar fragmentos en un IDE o en un servicio interno de autocompletado.
- Redacción técnica y resumen: los 175,1 tok/s medidos en prosa permiten servir resúmenes y borradores de documentación en un endpoint local compatible con la API de chat.
- Chat conversacional multi-turno local: el tag `conversational` y la ventana de 4.096 tokens permiten gestionar diálogos de varias vueltas con historial acotado en una máquina de escritorio.
- Prototipado de decodificación especulativa: el bundle sirve como referencia reproducible para comparar el rendimiento de DSpark frente a decodificación autoregresiva sobre el mismo modelo base y la misma cuantización.
- Servicio de pruebas con concurrencia limitada: útil para entornos de desarrollo donde se necesita un endpoint HTTP local (`--listen=127.0.0.1:8080`) con estados por sesión separados mediante slabs de 4 MiB y pesos en slabs de 64 MiB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí proporciona mediciones de velocidad de inferencia:

| Prueba | Velocidad de salida |
|---|---|
| Código (búsqueda binaria) | 185,7 tok/s |
| Prosa (decodificación especulativa) | 175,1 tok/s |

Estas cifras corresponden a una RX 9070 XT (`Gibson`) con `--memory_bytes=16000000000`, configuración de 4.096 tokens de contexto, 53.248 tokens de pool de KV (1,7 GiB), 8,9 GiB de pesos y 3,9 GiB de espacio de trabajo. Tiempo de carga medido: 3,6 segundos. No se han proporcionado datos comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB de presupuesto de memoria según el autor (8,9 GiB de pesos, 1,7 GiB de KV y 3,9 GiB de espacio de trabajo; el modelo borrador en Q8_0 ocupa 440 MB).
- GPU recomendadas: AMD Radeon RX 9070 XT (RDNA 4, `gfx1201`) como referencia medida; el bundle incluye kernels RDNA 3, por lo que otras RDNA 3 con VRAM suficiente son compatibles a nivel de kernel.
- GPU consumer: sí, cabe en GPUs consumer de 16 GB de AMD RDNA 4; no se documenta soporte para NVIDIA en la información disponible.
- Opciones de despliegue: `loom-serve` de HRX Loom v0.3.0 con `--device=amdgpu://0`, `--memory_bytes=16000000000`, `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`. Otros runtimes como vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: 3,6 s de carga; 175,1–185,7 tok/s de generación de salida. La concurrencia elevada puede provocar errores HTTP 503 si el estado retenido desplaza al espacio de trabajo.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables en la información disponible. Como referencia estructural, el único punto de comparación documentado es el propio modelo base `openbmb/MiniCPM5-15B-A2.5B` sin borrador especulativo, frente al cual este bundle añade DSpark Q8_0 y kernels optimizados para AMD, pero el autor no publica cifras de la variante sin decodificación especulativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kawlyn/minicpm5-15b-a2.5b-dspark-q4_k_m-loom | 15,0B totales / 2,5B activos | 4.096 (configuracion documentada) | Apache 2.0 | Hugging Face, formato HRX Loom |
| openbmb/MiniCPM5-15B-A2.5B | 15,0B totales / 2,5B activos | no disponible | no disponible en esta informacion | Hugging Face |
| Kawlyn/MiniCPM5-15B-A2.5B-DSpark-Q8_0-GGUF | no disponible | no disponible | no disponible en esta informacion | Hugging Face |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la información proporcionada; al ser una cuantización de un modelo base de terceros, los sesgos heredados no están analizados.
- Riesgo de alucinación: no cuantificado por el autor; el modelo no incluye mecanismos de verificación documentados.
- Limitaciones de contexto: la configuración medida usa 4.096 tokens, muy por debajo de los 53.248 tokens que reserva el pool de KV; ampliar la ventana reduce el espacio disponible y puede degradar la concurrencia.
- Idiomas: no se especifican; el sufijo del modelo base sugiere que las capacidades multilingües dependen de MiniCPM5-15B-A2.5B y no están verificadas en este paquete.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los dos modelos base y del borrador, y el runtime HRX Loom.
- Formato propietario: el bundle depende de HRX Loom v0.3.0 y de su formato `model.json`; no es directamente consumible por llama.cpp, vLLM ni Ollama.
- Hardware restringido: los kernels incluidos son específicos de AMD (RDNA 4 y RDNA 3); no hay soporte documentado para NVIDIA ni CPU.
- Concurrencia y memoria: con `--memory_bytes=16000000000` una concurrencia alta puede devolver HTTP 503; el autor recomienda ajustar `--state_slab_bytes` y `--weight_slab_bytes`.
- Madurez: el repositorio tiene 0 descargas y 0 likes, creado y actualizado el 2026-12-31, y el autor no ha publicado benchmarks de calidad (MMLU, HumanEval, GSM8K), solo mediciones de velocidad.
- Mención a etiquetas think: la información disponible no indica si el modelo emplea etiquetas think ni en qué modo.

## Enlaces

- Repositorio del paquete: https://huggingface.co/Kawlyn/minicpm5-15b-a2.5b-dspark-q4_k_m-loom
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Modelo borrador DSpark (GGUF): https://huggingface.co/Kawlyn/MiniCPM5-15B-A2.5B-DSpark-Q8_0-GGUF
- Runtime HRX Loom v0.3.0: https://github.com/loom-fun/loom
