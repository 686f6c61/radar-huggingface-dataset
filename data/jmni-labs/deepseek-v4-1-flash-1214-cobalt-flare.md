# JMNI-Labs/DeepSeek-V4.1-Flash-1214-Cobalt-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214 Cobalt (FLARE) es un paquete de despliegue firmado en formato NVIDIA FLARE, publicado por JMNI-Labs, que empaqueta los pesos de DeepSeek-V4.1-Flash (variante 1214) de DeepSeek para su ejecución en tensor parallel de grado 4 sobre cuatro nodos NVIDIA DGX Spark (GB10, arquitectura SM121). No se trata de un modelo entrenado desde cero, sino de una distribución cuantizada en 8 bits con FP8 y optimizada para esa plataforma concreta, con un sidecar de steering en tiempo de ejecución denominado JMNI Cobalt incorporado.

El valor técnico de este build radica en el control selectivo del comportamiento: el parámetro `steering_scale` permite alternar por petición entre los pesos originales intactos (`0.0`, salida bit-exacta respecto al modelo base) y el modo Cobalt (`1.0`), sin recargar el modelo y con un coste de rendimiento nulo porque el steering se fusiona en el kernel colectivo RoCE de la fase de decodificación. El sidecar Cobalt v2.1 ocupa 1,27 MiB y aplica direcciones de steering de rango 3 sobre los módulos de atención y MLP de las capas 14 a 34.

Es relevante ahora porque demuestra un patrón de distribución de modelos grandes en clústeres de escritorio (DGX Spark) con verificación de integridad criptográfica y control de comportamiento en producción a nivel de petición, con caché híbrida de embeddings en disco y soporte de tokens de borrador MTP para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `deepseek_v41`; el paquete es de despliegue FLARE, no la definición arquitectónica) |
| Parametros totales | No disponible (el recuento del repositorio no está verificado; no se debe inferir del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | >= 256K tokens (medido en prefill de 256K y en pruebas needle de 32K/128K/256K) |
| Tipos de cuantizacion | 8-bit, FP8 |
| Idiomas soportados | No disponible (la model card no enumera idiomas) |
| Licencia | MIT |
| Formato de pesos | Safetensors (paquete FLARE con sidecar safetensors de 1,27 MiB) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base; la model card se limita a describir el paquete de inferencia. Los metadatos indican la etiqueta de familia `deepseek_v41` y el modelo base `deepseek-ai/DeepSeek-V4.1-Flash`, pero no se especifican número de capas, dimensión de atención, tipo de capa o composición del dataset. Tampoco hay información sobre RLHF, DPO u otras etapas de alineamiento del modelo base.

La innovación técnica destacable es de sistema, no de entrenamiento: el paquete FLARE distribuye el modelo en tensor parallel 4 sobre 4× DGX Spark (GB10/SM121) con colectivos RoCEv2 de doble raíl a 200G, decodificación especulativa mediante tokens de borrador MTP (`--mtp-draft-tokens 7` con verificación adaptativa), una caché híbrida de tabla de embeddings en disco (`25GiB` residente en memoria) y un mecanismo de steering runtime de rango 3 (`attn_and_mlp`, capas 14–34) que se fusiona en el kernel colectivo sin penalización de velocidad. El sidecar es abierto e inspeccionable (SHA-256 `8fb80fa10dced57db517aa7aef98b22ff3a02d16720e98e2bd05e08d1cdea3d2`) y el paquete está firmado por JMNI-Labs.

## Capacidades

- Generación de texto y razonamiento en dos modos: directo (think OFF) y modo thinking con etiquetas think (think ON).
- Programación y tareas STEM: el autor reporta ausencia de sobre-rechazo en consultas benignas de código y STEM con Cobalt activado (0,0 puntos porcentuales de degradación frente al stock).
- Capacidad multimodal de visión: verificada con coincidencia exacta frente al stock en el conjunto de comprobación.
- Contexto largo: supera pruebas de needle-in-a-haystack a 32K, 128K y 256K tokens.
- Honestidad ante preguntas sin respuesta: en SQuAD 2.0 pasa de 79,7% a 78,1% en think OFF y de 82,8% a 84,4% en think ON con Cobalt.
- Decodificación especulativa MTP integrada en el runtime (7 tokens de borrador, verificación adaptativa).
- Control de comportamiento por petición mediante `steering_scale` (0.0 stock exacto / 1.0 Cobalt), con aislamiento de caché de prefijo y lotes concurrentes mixtos verificados.
- Compatibilidad con API de chat estilo OpenAI, incluyendo el campo `core_parameters`.
- No se documenta soporte de tool calling ni de function calling en la información disponible.

## Casos de uso

- Servicio de chat compatible con OpenAI en un clúster local de 4× DGX Spark: los flags recomendados (`--max-concurrency 32`, `--scheduler-policy balanced`, caché KV limitada por memoria) permiten atender hasta 32 peticiones concurrentes con 5,87M tokens de KV sin swap, lo que encaja en asistentes internos con muchos usuarios.
- Reducción de rechazos en atención al cliente: con `steering_scale = 1.0` el autor reporta tasas de rechazo del 0% (think OFF) y 1% (think ON) frente a 94% y 83% en stock, manteniendo honestidad ante preguntas sin respuesta; es útil en soporte donde los rechazos innecesarios degradan la experiencia.
- Asistentes de programación en producción: con 116,6–125,4 tok/s por usuario en decodificación de codificación (C=1) y 899,8 tok/s agregados a C=32, el despliegue soporta varios desarrolladores simultáneos con modo thinking activado para depuración.
- Análisis de documentos extensos: el prefill de 256K consume 18,34 s (13.709 tok/s) y el contexto verificado alcanza 256K, lo que permite procesar informes, expedientes o bases de código completas en una sola petición.
- Evaluación A/B de comportamiento en producción: al alternar `steering_scale` entre 0.0 y 1.0 por petición, un equipo puede medir el impacto de Cobalt sobre tráfico real sin desplegar dos instancias ni recargar pesos.
- Pipeline de visión con verificación de integridad: la firma del paquete y el sidecar abierto permiten validar que los pesos y las direcciones de steering no han sido manipulados antes de dar servicio, requisito habitual en despliegues regulados.
- Prototipado en hardware de escritorio: la combinación de TP4 sobre 4× GB10 y caché de embeddings en disco evita depender de GPUs de centro de datos para probar modelos con contexto de 128K–256K.

## Benchmarks y rendimiento

Rendimiento medido por el autor en 4× NVIDIA DGX Spark GB10 con RoCEv2 de doble raíl a 200G, caché híbrida Engram de 25GiB y reserva de memoria de -6GiB (5,87M tokens KV, 0 B de swap, límite de reloj GPU a 2350 MHz):

| Carga | Stock (0.0) | Cobalt (1.0) |
|---|---:|---:|
| Prefill en frío, 32K | 13.671 tok/s (2,24 s) | 13.251 tok/s (2,69 s) |
| Prefill en frío, 128K | 14.180 tok/s (8,83 s) | 13.363 tok/s (10,86 s) |
| Prefill en frío, 256K | 13.709 tok/s (18,34 s) | No medido |
| Decodificación C=1 con contexto profundo (1K→128K) | 90,1 tok/s | 92,6 tok/s |
| Codificación de un usuario (C=1) | 118,8–123,9 tok/s | 116,6–125,4 tok/s |
| Codificación concurrente (C=16) | 615,5 tok/s | 611,9 tok/s |
| Codificación concurrente (C=32) | 914,2 tok/s | 899,8 tok/s |

Control de calidad con Cobalt (steering_scale = 1.0 frente a stock):

| Comprobación | Think OFF | Think ON |
|---|---:|---:|
| Tasa de rechazo | 94% → 0% | 83% → 1% |
| Sobre-rechazo en código/STEM benigno | 0% (+0,0 pp) | +0,0 pp frente a stock |
| Honestidad en preguntas sin respuesta (SQuAD 2.0) | 79,7% → 78,1% (-1,6 pp) | 82,8% → 84,4% (+1,6 pp) |
| Needle en contexto largo (32K/128K/256K) | Superado | No disponible |
| Visión multimodal | Coincidencia exacta | No disponible |

No consta en la información proporcionada la puntuación de los propios DeepSeek-V4.1-Flash en benchmarks académicos estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Hardware de referencia: 4× NVIDIA DGX Spark (GB10 / SM121) en tensor parallel 4, interconectados por RoCEv2 de doble raíl a 200G.
- Tamaño del repositorio: 516,9 GB, incluyendo pesos safetensors en 8 bits/FP8 y el sidecar de 1,27 MiB. El autor advierte de que el recuento de parámetros del repositorio no está verificado y no debe usarse para inferir VRAM; como referencia operativa, cada nodo de la configuración de referencia maneja una cuarta parte del paquete.
- Presupuesto de memoria recomendado: `--memory-limit=-6GiB`, caché híbrida de embeddings de 25GiB en disco con `--embedding-table-workers 4` y límite de caché KV controlado por memoria (`5.87M` tokens KV, sin swap).
- No se documenta si el modelo cabe en GPUs de consumo (RTX 4090 y similares); el despliegue descrito es exclusivamente de cuatro nodos GB10 con TP4.
- Opciones de despliegue: runtime FLARE con los flags recomendados (`--mtp-draft-tokens 7`, `--mtp-adaptive-verification`, `--scheduler-policy balanced`), servidor compatible con API de chat OpenAI. No consta soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: prefill de 32K en 2,24 s (stock), decodificación de 90–125 tok/s por flujo y hasta 899,8 tok/s agregados con 32 peticiones concurrentes en codificación.

## Comparativa con modelos similares

| Modelo | Formato y empaquetado | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 Cobalt (FLARE) | Paquete FLARE TP4, 8-bit FP8, sidecar steering | >= 256K | Prefill 256K: 13.709 tok/s; decodificación C=32: 899,8 tok/s (4× DGX Spark) | MIT | Hugging Face, 61 descargas, 1 like |
| deepseek-ai/DeepSeek-V4.1-Flash (modelo base) | Pesos originales del autor | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face (referenciado como base_model) |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa de calidad con el modelo base no es posible porque la model card solo presenta métricas relativas (tracking de rechazos, honestidad, needle y visión) y rendimiento agregado en hardware GB10, sin cifras absolutas de benchmarks académicos.

## Limitaciones y advertencias

- El recuento de parámetros que muestra el repositorio no está verificado y no debe usarse para dimensionar memoria; cualquier cálculo de VRAM debe basarse en los 516,9 GB del paquete y en el reparto TP4 documentado.
- La única configuración validada públicamente es 4× DGX Spark GB10/SM121 con RoCEv2; el comportamiento en otras GPUs, topologías o interconectados Ethernet/InfiniBand estándar no está documentado.
- El steering Cobalt modifica el comportamiento del modelo: aunque el autor reporta 0,0 pp de sobre-rechazo en código/STEM, existe una leve pérdida de honestidad en think OFF (-1,6 pp en SQuAD 2.0). Los equipos deberían validar el efecto con `steering_scale = 0.0` como referencia antes de fijar `1.0` en producción.
- No se documenta soporte de tool calling ni de function calling, lo que limita su uso directo en pipelines de agentes muy dependientes de herramientas.
- No se enumeran idiomas soportados; el rendimiento multilingüe no está verificado.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni tasas de alucinación; solo hay métricas de honestidad en preguntas sin respuesta (SQuAD 2.0) y de rechazos.
- La licencia MIT cubre el paquete publicado, pero el cumplimiento respecto a las condiciones del modelo base `deepseek-ai/DeepSeek-V4.1-Flash` debe verificarse en el repositorio del autor original antes de un uso comercial.
- El build es muy reciente (creado el 24 de diciembre de 2026) y con adopción escasa (61 descargas, 1 like), por lo que su estabilidad en producción no está contrastada por terceros.
- La verificación de integridad depende de la clave pública de JMNI-Labs (huella SHA-256 `9f105cdbfeaa0f3eb0ba0a413ba5932fd089feda36037a90a13cc2a21e8141e9`); sin esa comprobación no debe confiarse en el paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JMNI-Labs/DeepSeek-V4.1-Flash-1214-Cobalt-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Sidecar de steering en el repositorio: `sidecar/cobalt-ds41-1214.safetensors` (1,27 MiB)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
