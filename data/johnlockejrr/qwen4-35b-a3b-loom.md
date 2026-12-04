# johnlockejrr/Qwen4-35B-A3B-loom

## Resumen

Qwen4-35B-A3B-loom es un paquete de despliegue en formato Loom (programas `.loom` más una tarjeta `model.json`) para el checkpoint GGUF sin modificar `ggml-org/Qwen4-35B-A3B-GGUF`, concretamente la cuantización `Q4_K_M`. Lo publica el usuario johnlockejrr y está pensado para ejecutarse sobre las GPU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB). No es un modelo nuevo: es un empaquetado de inferencia que injerta el IR desde `loom-fun/Qwen-Qwen4-35B-A3B-loom` (hrx-loom 0.3.0) y añade soporte de decodificación especulativa MTP y de entrada de imagen mediante un proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`.

El modelo subyacente pertenece a la familia Qwen4, con una geometría MoE de 35B parámetros totales y 3B activos (40 capas, dimensión oculta 2048, 256 expertos). Según la model card, comparte rasgos con Flash-Next (denominado `qwen4exp`: hyper-connections, PLE y GDN hybrid MoE), pero advierte de que esta geometría de 35B-A3B no es un reemplazo directo de los modelos del catálogo Flash-Next. La relevancia actual del paquete es que ofrece una vía de servir este MoE con visión y decodificación especulativa sobre hardware AMD consumer y de estación de trabajo, con API compatible con OpenAI.

La licencia declarada es MIT. El repositorio tiene un tamaño de 0,0 GB y cero descargas en el momento de la consulta, lo que sugiere un paquete recién creado y sin validación comunitaria todavía. La model card indica que las mediciones de rendimiento y las puertas de corrección (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `spec`, `agent`, etc.) aún no se han vuelto a medir para este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida tipo transformer con hyper-connections, PLE y GDN (familia Qwen4 / `qwen4exp`); 40 capas, dimensión oculta 2048, 256 expertos |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | Nativa 1.048.576 tokens; servida 131.072 tokens por petición en Strix Halo; 32.768 tokens por petición en Radeon AI PRO R9700 |
| Tipos de cuantizacion | Q4_K_M para pesos principales; MTP en Q4_K_M; proyector de visión `mmproj` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado en formato Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es una mezcla de expertos (MoE) híbrida de la familia Qwen4, con 40 capas, dimensión oculta de 2048 y 256 expertos, y 35B parámetros totales con 3B activos. La model card menciona explícitamente componentes de hyper-connections, PLE (probablemente positional/layer embedding, sin detalle adicional en la información disponible) y GDN hybrid MoE, y la enmarca en la misma familia que Flash-Next (`qwen4exp`). No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información no está disponible en la documentación consultada.

El paquete Loom no reentrena el modelo: parte del GGUF `Qwen4-35B-A3B-Q4_K_M.gguf` de ggml-org y genera kernels y programas de servicio mediante el flujo `loom-skills`. La innovación técnica destacable es la integración de decodificación especulativa mediante MTP (multi-token prediction) con profundidad 3, activada por defecto, junto con soporte de visión a través del proyector BF16. La model card advierte que la cuantización `UD-Q4_K_XL` de Unsloth no es compatible directamente con esta política de preparación de pesos BF16, porque cuantiza los tensores de inyección de hyper-connections a Q8_0.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento con modo thinking siempre activo; no se contempla ajuste de esfuerzo de razonamiento ("reasoning effort" no aplicable).
- Tool calling estilo OpenAI, con soporte de `tools` y `tool_calls`; la card reporta prueba local correcta de `tool_calls`.
- Decodificación especulativa MTP con profundidad 3, activada por defecto.
- Entrada de imagen estilo OpenAI mediante partes `image_url`, con proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`; prueba local de imagen PNG roja devolviendo "Red".
- Concurrencia de hasta 4 peticiones simultáneas.
- Límite de salida de 4.096 tokens por petición (preset `max_tokens`).
- Capacidades multilingües: no disponible.
- Audio de entrada/salida: no determinado.
- Muestreo (parámetros detallados): no determinado.

## Casos de uso

- Asistente conversacional autoalojado en estación de trabajo AMD: el paquete se sirve con `loom-serve` sobre Strix Halo o R9700 y expone una API compatible con OpenAI, lo que permite conectar clientes existentes sin adaptadores propios.
- Automatización de agentes con tool calling: al soportar `tools` y `tool_calls` estilo OpenAI y mantener thinking activo, encaja en bucles multi-turno de agentes que consultan APIs externas o ejecutan acciones, con hasta 4 peticiones concurrentes.
- Análisis de documentos largos: la ventana servida de 131.072 tokens por petición en Strix Halo permite procesar contratos, informes o bases de código extensas en una sola pasada; en R9700 el límite práctico baja a 32.768 tokens por memoria.
- Procesamiento de imágenes con descripción o extracción de información: la entrada `image_url` con proyector BF16 habilita tareas de image-text-to-text como clasificación visual simple, descripción de capturas o extracción de datos de formularios escaneados.
- Aceleración de inferencia en producción local: la decodificación especulativa MTP con profundidad 3 activada por defecto reduce el número de pasos de decodificación, útil en entornos donde la latencia por token es crítica y no se dispone de GPU de datacenter.
- Despliegue en hardware AMD sin CUDA: el paquete está específicamente generado para gfx1151 y gfx1201, lo que lo hace adecuado para equipos con Ryzen AI Max+ 395 o Radeon AI PRO R9700 donde no hay soporte práctico de stacks CUDA.
- Integración rápida mediante Lemonade: `lemonade pull johnlockejrr/Qwen4-35B-A3B-loom` permite incorporar el modelo a un servidor local gestionado, útil para prototipado y demos en equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las mediciones de rendimiento frente a llama.cpp para Strix Halo y Radeon AI PRO R9700 "no se han vuelto a medir" para este paquete, y que las puertas de corrección (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No se dispone de cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete está dimensionado para Strix Halo (memoria unificada del Ryzen AI Max+ 395) y para Radeon AI PRO R9700 con 32 GB. En R9700, el preset limita el contexto servido a 32.768 tokens por petición por restricciones de memoria.
- GPU soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se mencionan GPU NVIDIA ni otras.
- GPU consumer: el paquete está orientado a hardware AMD integrado o de estación de trabajo; no se documenta soporte para GPU consumer NVIDIA tipo RTX 4090.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, instalable con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull`). No se menciona vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Ajustes de servicio: `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado.
- Latencia y throughput: no disponibles; la card indica que las mediciones aún no se han repetido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-loom (este paquete) | 35B totales / 3B activos | 1.048.576 nativo; 131.072 servido en Strix Halo; 32.768 en R9700 | MIT | Hugging Face, formato Loom | Paquete de inferencia para AMD gfx1151/gfx1201 con MTP y visión |
| ggml-org/Qwen4-35B-A3B-GGUF (modelo base) | 35B totales / 3B activos | No disponible en la información consultada | No disponible en la información consultada | Hugging Face, GGUF | Checkpoint sin modificar del que parte este paquete |
| loom-fun/Qwen-Qwen4-35B-A3B-loom | 35B totales / 3B activos | No disponible en la información consultada | No disponible en la información consultada | Hugging Face, formato Loom | Origen del IR injertado (hrx-loom 0.3.0) |

No se dispone de datos de benchmarks para establecer una comparación cuantitativa de rendimiento con alternativas. La comparación se limita a parámetros, contexto, licencia y formato de distribución.

## Limitaciones y advertencias

- Paquete sin validación comunitaria: cero descargas y cero likes en el momento de la consulta; las puertas de corrección y las mediciones de rendimiento figuran como no re-medidas.
- Soporte de hardware restringido: solo se documentan Strix Halo (gfx1151) y Radeon AI PRO R9700 (gfx1201); no hay garantía de funcionamiento en otras GPU.
- Contexto servido muy inferior al nativo: 131.072 tokens por petición en Strix Halo y 32.768 en R9700, frente a los 1.048.576 nativos del modelo.
- Límite de salida de 4.096 tokens por petición y concurrencia máxima de 4 peticiones, lo que puede ser insuficiente para cargas de producción intensivas.
- Thinking siempre activo sin control de esfuerzo de razonamiento: no se puede desactivar por configuración según la tabla de features (aunque existe una puerta `agent_think_off`, la card no detalla cómo se activa).
- Compatibilidad de cuantizaciones: la variante `UD-Q4_K_XL` de Unsloth no es directamente compatible con la política de preparación de pesos BF16 de este paquete.
- Idiomas soportados no documentados; riesgo de comportamiento degradado en idiomas distintos de los mayoritarios del entrenamiento original.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación para este paquete ni para el modelo base en la información disponible.
- Sesgos conocidos: no documentados en la información consultada.
- Licencia MIT declarada, lo que en principio permite uso comercial, pero conviene verificar las condiciones del modelo base `ggml-org/Qwen4-35B-A3B-GGUF` y de los pesos originales antes de producción.
- Dependencia de hrx-loom 0.3.0 y del flujo `loom-skills`; cambios de versión pueden alterar el comportamiento del paquete.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Origen del IR injertado: https://huggingface.co/loom-fun/Qwen-Qwen4-35B-A3B-loom
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
