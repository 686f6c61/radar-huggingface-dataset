# loopai-hq/Inkling-2-Mini-Pulsar

## Resumen

Inkling-2-Mini-Pulsar es el paquete de inferencia local que el proyecto loopai-hq publica en Hugging Face para ejecutar el modelo de lenguaje Inkling 2 Mini (desarrollado por thinkingmachines) en Macs con Apple Silicon. No se trata de un modelo entrenado desde cero, sino de una distribución empaquetada: combina la conversión 4-bit de mlx-community (`mlx-community/Inkling-2-Mini-4bit`) con el modelo borrador de decodificación especulativa `incoai/Inkling-2-Mini-DFlash2`, y lo sirve mediante Pulsar, un fork de Splash de Inco AI con kernels de GPU optimizados para Metal.

El objetivo es claro: ofrecer la vía más rápida disponible para ejecutar Inkling 2 Mini en un Mac. Según la model card, Pulsar 1.2.0 escribe código 1,27 veces más rápido que MTPLX 2.13.1 (104,3 frente a 81,9 tok/s en un M5 Max), y Splash 1.7.6, motor sobre el que se construye Pulsar 1.3, lo hace 1,29 veces más rápido que Pulsar 1.2.2. La decodificación especulativa con el borrador DFlash2 permite acelerar la generación sin alterar las respuestas: el modelo completo valida cada token propuesto.

Es relevante ahora porque demuestra un patrón de despliegue local en Apple Silicon que combina cuantización 4-bit, decodificación especulativa y un servidor compatible con las APIs de OpenAI y Anthropic, lo que permite conectar agentes de programación (opencode, claude, codex, hermes) directamente contra el modelo en local. El repositorio tiene cero descargas y cero likes en el momento de la consulta, y la información pública sobre arquitectura y entrenamiento del modelo base es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling 2 Mini; inferencia sobre Metal/MLX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (pesos del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (modelo base `mlx-community/Inkling-2-Mini-4bit`); borrador DFlash2 aparte (1,0 GB) |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Mini, desarrollado por thinkingmachines. La información proporcionada no detalla su arquitectura interna (transformer, MoE, híbrida u otra), el número de parámetros, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. Lo que sí se documenta es el esquema de despliegue: una conversión 4-bit de mlx-community para MLX, más un modelo borrador DFlash2 de Inco AI que implementa decodificación especulativa. El modelo completo verifica cada token propuesto por el borrador antes de aceptarlo, de modo que la salida es la del modelo principal, solo que producida antes.

La innovación técnica destacable es la integración de Pulsar como servidor: un fork de Splash con kernels de GPU más rápidos para Metal, que expone endpoints compatibles con las APIs de OpenAI (`/v1`) y Anthropic. La primera ejecución compila los kernels de GPU para el Mac del usuario; las arrancadas posteriores tardan segundos. No se dispone de información sobre el proceso de entrenamiento del modelo base ni sobre innovaciones como atención lineal o modos de pensamiento más allá de la mención a que Inkling 2 Mini razona antes de responder.

## Capacidades

- Generación de texto y razonamiento: el modelo razona antes de responder, incluso con `"reasoning_effort": "none"`, por lo que se recomienda `max_tokens` de 2048 o más.
- Generación de código: es el caso de uso central de la model card, con benchmarks de velocidad de escritura de código.
- Integración con agentes de programación: `./pulsar opencode`, `./pulsar claude`, `./pulsar codex` y `./pulsar hermes` abren agentes ya conectados al servidor local.
- Compatibilidad de API: servidor compatible con las APIs de OpenAI y Anthropic, utilizable por la mayoría de aplicaciones existentes.
- Decodificación especulativa: borrador DFlash2 para acelerar la generación con validación del modelo completo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Visión o audio: no disponible.

## Casos de uso

- Asistencia de programación en local: ejecutar `./pulsar opencode` o `./pulsar claude` contra el servidor local permite usar un agente de código sin enviar el código a servicios externos; la decodificación especulativa reduce la latencia en sesiones interactivas.
- Desarrollo en Mac sin conexión: con el modelo (17,3 GB) y el borrador (1,0 GB) descargados, el flujo de trabajo funciona sin red, útil en entornos con restricciones de confidencialidad.
- Integración en aplicaciones existentes: cualquier cliente que hable la API de OpenAI puede apuntar a `http://127.0.0.1:8000/v1` y usar el modelo servido sin cambios de código.
- Prototipado de agentes multi-paso: los agentes incluidos (opencode, claude, codex, hermes) permiten probar flujos de razonamiento multi-paso contra un modelo local antes de decidir un despliegue en servidor.
- Evaluación de decodificación especulativa: el paquete sirve para medir en hardware propio la ganancia de un borrador DFlash2 frente a alternativas como MTP, con los scripts y metodología publicados en BENCHMARKS.md.
- Sustitución de backend en herramientas Anthropic-compatible: aplicaciones que usan el endpoint de Anthropic pueden apuntar a `http://127.0.0.1:8000` y ejecutar contra Inkling 2 Mini en local.
- Docencia y experimentación con cuantización 4-bit: comparar la salida del modelo 4-bit MLX con otras conversiones para estudiar el impacto de la cuantización en tareas de código.

## Benchmarks y rendimiento

Los únicos datos publicados son de velocidad de generación, no de calidad. Se midieron en un MacBook Pro con M5 Max (GPU de 40 núcleos, 128 GB).

| Metrica | Resultado | Entorno |
|---|---|---|
| Velocidad de escritura de codigo (Pulsar 1.2.0) | 104,3 tok/s | M5 Max, 3 prompts, hasta 4096 tokens, 2026-11-24 |
| Velocidad de escritura de codigo (MTPLX 2.13.1) | 81,9 tok/s | Mismo entorno, servidores cargados a la vez, orden espejado |
| Ratio Pulsar 1.2.0 / MTPLX 2.13.1 | 1,27x | — |
| Splash 1.7.6 vs Pulsar 1.2.2 (codigo) | 1,29x | Greedy, mediana de 6 ejecuciones, 2026-12-04 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Mac con Apple Silicon M3 o superior; probado en M5 Max y M5 Pro.
- macOS 26.4 o posterior.
- Python 3.12 a 3.14.
- Descarga total: 17,3 GB del modelo 4-bit más 1,0 GB del borrador DFlash2.
- No cabe en GPUs consumer de PC (NVIDIA/AMD) según la información disponible: el paquete está orientado exclusivamente a Metal/MLX en Apple Silicon.
- Despliegue mediante el binario `pulsar` (`pulsar-1.3.1-macos-arm64.tar.gz` desde GitHub Releases); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- La primera ejecución compila kernels de GPU para el Mac del usuario; las posteriores arrancan en segundos.
- Throughput observado: 104,3 tok/s en código sobre M5 Max con Pulsar 1.2.0. No se proporcionan datos de latencia por petición ni de throughput en otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Pulsar | no disponible | no disponible | 104,3 tok/s en codigo (M5 Max) | Apache-2.0 | Hugging Face + GitHub Releases |
| Inkling 2 Mini (base, thinkingmachines) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Inkling-2-Mini-4bit (mlx-community) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| MTPLX 2.13.1 (referencia de velocidad) | no disponible | no disponible | 81,9 tok/s en codigo (M5 Max) | no disponible | no disponible |

La información disponible no permite comparar parámetros, contexto ni calidad con alternativas de la misma categoría; solo se dispone de la comparación de velocidad frente a MTPLX.

## Limitaciones y advertencias

- El repositorio registra cero descargas y cero likes: es un paquete reciente y sin validación comunitaria observable.
- La model card no documenta sesgos, tasa de alucinación ni evaluación de calidad; no hay datos para estimar su fiabilidad en producción.
- El modelo razona antes de responder incluso con `"reasoning_effort": "none"`, lo que consume tokens adicionales; se recomienda `max_tokens` de 2048 o más.
- Requiere hardware muy específico: Apple Silicon M3 o superior y macOS 26.4 o posterior; no es desplegable en GPUs NVIDIA ni en servidores x86 convencionales.
- El paquete depende de un binario externo (Pulsar) distribuido vía GitHub Releases, no de una librería estándar de Hugging Face; la reproducibilidad depende de ese binario.
- Si el modelo se descargó con navegador o AirDrop, hay que eliminar la cuarentena de macOS (`xattr -dr com.apple.quarantine`) antes de usarlo.
- La licencia Apache-2.0 se aplica al paquete Pulsar; el modelo base y el borrador conservan sus propias licencias, que deben verificarse en sus páginas respectivas antes de un uso comercial.
- No hay información sobre idiomas soportados ni sobre tool calling, lo que limita la planificación de despliegues multilingües o basados en herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/loopai-hq/Inkling-2-Mini-Pulsar
- Repositorio Pulsar: https://github.com/loopai-hq/pulsar
- Benchmarks de Pulsar: https://github.com/loopai-hq/pulsar/blob/main/docs/BENCHMARKS.md
- Releases de Pulsar: https://github.com/loopai-hq/pulsar/releases/latest
- Splash (Inco AI): https://github.com/incoai/splash
- Modelo base 4-bit (mlx-community): https://huggingface.co/mlx-community/Inkling-2-Mini-4bit
- Borrador DFlash2 (Inco AI): https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Organización thinkingmachines: https://huggingface.co/thinkingmachines
