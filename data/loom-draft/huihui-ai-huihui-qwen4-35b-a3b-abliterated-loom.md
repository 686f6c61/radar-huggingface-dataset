# loom-draft/huihui-ai-Huihui-Qwen4-35B-A3B-abliterated-loom

## Resumen

Este repositorio no contiene un modelo en el sentido habitual, sino un paquete de ejecución Loom (`.loom` programs y un `model.json`) generado por `loom-port` a partir del checkpoint GGUF de terceros `huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF`. El modelo subyacente es una variante "abliterated" (se ha eliminado o reducido la dirección de rechazo en el espacio de activaciones) de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token, según la nomenclatura del identificador. El autor del paquete es `loom-draft`, que lo publica como borrador de runtime para GPUs AMD (en concreto Strix Halo, gfx1151).

El interés práctico no está en el modelo en sí, sino en el formato y el runtime: Loom es un stack de inferencia de ROCm/hrx-system que compila programas específicos para el dispositivo a partir del GGUF, con una API compatible con OpenAI (`/v1/chat/completions`). El paquete se presenta como **draft runtime**: requiere compilar `loom-serve` desde un commit concreto de `loom-port`, porque la versión publicada de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo.

La información disponible es escasa y la mayoría de las métricas de rendimiento y de corrección aparecen como "not yet re-measured". El paquete declara licencia MIT, contexto de 40.960 tokens por petición, concurrencia de 1 petición y un máximo de 4.096 tokens de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B; detalles de capas no disponibles) |
| Parametros totales | 35B (según el identificador del modelo) |
| Parametros activos | ~3B (según el identificador "A3B") |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (Unsloth Dynamic 4-bit) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF convertido a programas Loom (`.loom`, `weights.loom`) |
| Tamaño de salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición simultánea |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD gfx1151 (Strix Halo / Ryzen AI Max+ 395) |
| Decodificación especulativa | no aplicable en este paquete |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parámetros totales y unos 3B activos, según la convención de nombres del identificador. La variante "abliterated" de `huihui-ai` modifica los pesos para atenuar la dirección de rechazo, un procedimiento habitual en modelos abliterated que suele reducir las negativas del modelo a peticiones sensibles a costa de un posible deterioro en seguridad y coherencia. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El paquete Loom en sí no entrena nada: genera programas específicos para el dispositivo (`program/*.loom`, `weights.loom`) a partir del GGUF original, con `loom-port` en el commit `c78994a957`, compilados contra ROCm/hrx-system `4804a0259e` con backports de runtime. La generación se hizo "the generator alone, no LLM in the loop", es decir, sin un LLM involucrado en la conversión. El GGUF de origen es `unsloth/UD-Q4_K_XL/Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf`, un cuantizado dinámico de 4 bits de Unsloth.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida máxima de 4.096 tokens por respuesta.
- Tool calling: estado "not determined" en la model card; no hay evidencia registrada.
- Razonamiento / thinking mode: estado "not determined".
- Esfuerzo de razonamiento (reasoning effort): estado "not determined".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Entrada de imagen: **no soportada por Loom**, aunque el modelo upstream sí la tiene. En este paquete no está disponible.
- Entrada/salida de audio: no aplicable.
- Multilingüismo: no disponible (no se listan idiomas).
- Concurrencia: 1 petición simultánea.
- Decodificación especulativa: no aplicable en este paquete.

## Casos de uso

- **Asistente conversacional local en Strix Halo**: el paquete está pensado para ejecutarse en un Ryzen AI Max+ 395 (gfx1151) con `loom-serve`, ofreciendo una API compatible con OpenAI en `http://127.0.0.1:8080/v1/chat/completions`. Es adecuado para prototipos de chat local sin depender de la nube, siempre que se acepte el estado de borrador del runtime.
- **Procesamiento de documentos largos**: con 40.960 tokens de contexto por petición, el modelo puede resumir, extraer información o responder preguntas sobre documentos extensos en una sola pasada, sin troceado agresivo.
- **Evaluación de modelos abliterated**: útil para investigadores que quieren medir el impacto de la abliteración en calidad, coherencia y tasas de rechazo frente al Qwen4-35B-A3B original, comparando salidas con la referencia de llama.cpp en el mismo GGUF.
- **Integración con Lemonade**: el paquete se puede descargar con `lemonade pull loom-draft/huihui-ai-Huihui-Qwen4-35B-A3B-abliterated-loom`, lo que facilita desplegarlo en entornos que ya usan Lemonade como gestor de modelos locales.
- **Desarrollo de kernels y portabilidad ROCm**: el paquete incluye gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) que sirven para validar la fidelidad de Loom frente a llama.cpp en hardware AMD; es un caso de uso orientado a ingeniería de runtime más que a aplicación final.
- **Generación de código y texto técnico**: al derivar de un MoE de 35B con 3B activos, el modelo puede usarse para autocompletado y generación de código en local, aunque el tool calling no está confirmado en este paquete y conviene validarlo antes de integrarlo en pipelines de CI/CD.
- **Chat multi-turno con historial**: la API OpenAI-style permite mantener conversaciones con historial reutilizado; el gate `agent` (no re-medido) está pensado para verificar el renderizado exacto de prompts y la reutilización de historial en bucles de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mediciones para Strix Halo "are not yet re-measured" y que todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". Tampoco hay comparativa de throughput o latencia frente a llama.cpp para este paquete.

## Requisitos de hardware

- **VRAM estimada**: el GGUF de origen es UD-Q4_K_XL de un modelo de 35B parámetros; a 4 bits por peso, el peso ronda los 18-20 GB, más overhead de KV cache y runtime. No hay medición publicada en la información disponible.
- **GPU objetivo**: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El paquete está generado específicamente para `amdgpu://` y no se declara compatibilidad con otras GPUs.
- **GPU consumer**: no hay datos de compatibilidad con RTX 4090 u otras GPUs NVIDIA; Loom se apoya en ROCm/hrx-system, por lo que el despliegue es en AMD.
- **Opciones de despliegue**: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull`). La versión publicada hrx-loom 0.3.0 y Lemonade no pueden servirlo todavía.
- **Flags relevantes**: `completion_spin_ns=4294967295` para espera activa de completions en GPU y `--pool_backing=fixed` para comprometer el pool de memoria por adelantado.
- **Latencia y throughput**: no disponibles; las mediciones de rendimiento frente a llama.cpp están pendientes de re-medición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated (Loom, este paquete) | 35B totales / ~3B activos | 40.960 tokens | MIT | GGUF convertido a Loom | Borrador, requiere `loom-serve` desde commit concreto |
| Huihui-Qwen4-35B-A3B-abliterated-GGUF (upstream) | 35B totales / ~3B activos | no disponible | MIT (según este paquete) | GGUF UD-Q4_K_XL | Público en Hugging Face |
| Qwen4-35B-A3B (original, sin abliterar) | 35B totales / ~3B activos | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a estos tres por la información disponible; no hay datos de rendimiento para comparar numéricamente.

## Limitaciones y advertencias

- **Estado de borrador**: el paquete requiere compilar `loom-serve` desde un commit concreto de `loom-port`; hrx-loom 0.3.0 y Lemonade publicados no lo sirven. No es apto para producción sin validar el runtime.
- **Sin evidencia de corrección**: todos los gates de corrección aparecen como "not yet re-measured"; no hay evidencia registrada de que las salidas coincidan con llama.cpp.
- **Capacidades sin determinar**: tool calling, razonamiento, reasoning effort y muestreo están marcados como "not determined".
- **Sin visión**: Loom no soporta entrada de imagen en este paquete, aunque el modelo upstream sí la tiene.
- **Concurrencia limitada a 1 petición**: no es adecuado para servir a múltiples usuarios simultáneos sin escalado adicional.
- **Abliteración**: la variante abliterated reduce los rechazos del modelo, lo que implica riesgos de seguridad y posible pérdida de calidad o coherencia; conviene evaluarla antes de usarla en aplicaciones expuestas al público.
- **Riesgo de alucinación**: no hay benchmarks publicados que permitan estimar la tasa de alucinación; es un riesgo inherente a modelos de este tamaño sin datos de evaluación.
- **Idiomas**: no se listan idiomas soportados; no se puede asumir cobertura multilingüe sin verificación.
- **Licencia**: el paquete declara MIT, pero la licencia del modelo upstream y de Qwen4-35B-A3B no se detalla en la información disponible; conviene verificar antes de uso comercial.
- **Hardware restringido**: generado para AMD gfx1151 (Strix Halo); no hay declaración de compatibilidad con otras GPUs.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/huihui-ai-Huihui-Qwen4-35B-A3B-abliterated-loom
- Modelo base GGUF: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Proyecto Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
