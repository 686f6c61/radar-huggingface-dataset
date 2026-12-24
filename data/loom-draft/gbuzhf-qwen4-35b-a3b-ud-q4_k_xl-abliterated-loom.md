# loom-draft/gbuzhf-Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-loom

## Resumen

`loom-draft/gbuzhf-Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente con `loom-port` a partir del checkpoint GGUF `gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF`, una variante abliterada (sin rechazo) del modelo Qwen4-35B-A3B en cuantización Unsloth Dynamic `UD-Q4_K_XL`. El autor del repositorio es `loom-draft`, y el objetivo no es distribuir un modelo nuevo, sino empaquetar un GGUF ya existente para su ejecución sobre GPUs AMD vía el runtime Loom (`hrx-loom`, parte de `ROCm/hrx-system`).

El modelo subyacente es un MoE de aproximadamente 35.000 millones de parámetros totales con 3.000 millones activos por token (deducido de la nomenclatura `35B-A3B`), en cuantización de 4 bits (≈ 4,5-5 bits efectivos, según la nomenclatura `K_XL`). El paquete está orientado específicamente a hardware Strix Halo (APUs AMD con memoria unificada), donde el runtime Loom reporta ventajas de decode frente a llama.cpp ROCm `b1413` y una penalización severa en prefill.

Es relevante ahora porque permite ejecutar un modelo MoE de 35B en una APU AMD con un servidor compatible con la API de OpenAI (`/v1/chat/completions`) y 40.960 tokens de contexto por petición, algo poco habitual fuera del ecosistema NVIDIA. No obstante, la model card advierte de que los programas generados provienen de un borrador de runtime que ni `hrx-loom 0.3.0` publicado ni Lemonade pueden servir todavía, por lo que requiere compilar `loom-serve` desde un commit concreto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (deducido de la nomenclatura Qwen4-35B-A3B; detalle interno no disponible) |
| Parametros totales | 35.000 millones (deducido de la nomenclatura; no confirmado en la model card) |
| Parametros activos | 3.000 millones (deducido de la nomenclatura; no confirmado en la model card) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (4 bits, Unsloth Dynamic) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (2 shards: `Qwen4-35B-A3B-UD-Q4_K_XL-ablit-00001-of-00002.gguf`) empaquetado como Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo subyacente: solo identifica el checkpoint origen (`gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF`) y el procedimiento de empaquetado. Por la nomenclatura puede inferirse un transformer con mezcla de expertos (MoE) de 35B totales y 3B activos, cuantizado con el esquema Unsloth Dynamic a `UD-Q4_K_XL`, y con un proceso de abliteración (eliminación de directions de rechazo en los pesos) que da nombre al checkpoint base. No hay información sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas del modelo original.

Lo que sí detalla la model card es el pipeline de conversión: `loom-port` (commit `85a695125d`) compilado contra `ROCm/hrx-system` (`cffb8e5e85`) con backports de runtime, generando los programas `.loom` sin ninguna LLM en el bucle ("the generator alone, no LLM in the loop"). El paquete se sirve con `loom-serve`, con ajustes específicos de rendimiento: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de completions en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). El preset admite 40.960 tokens de contexto, 1 petición concurrente y `max_tokens` de 4.096.

## Capacidades

- Generación de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions` en `http://127.0.0.1:8080`).
- Contexto largo: hasta 40.960 tokens por petición, con el modelo cargado en Strix Halo y con una penalización baja de decode al crecer el contexto (47,9 tok/s en prompt corto frente a 47,2 tok/s tras 32k tokens).
- Concurrencia limitada: 1 petición concurrente (el benchmark de 4 streams figura sin medición agregada).
- Tool calling / function calling: estado "not determined" en la model card; no hay evidencia de soporte.
- Razonamiento / modo thinking y effort de razonamiento: "not determined"; no hay evidencia.
- Entrada de imagen: no soportada por Loom, aunque la model card indica que el modelo upstream sí la soporta.
- Entrada/salida de audio: "not determined".
- Muestreo (sampling): "not determined".
- Decodificación especulativa: no aplicable ("no MTP head in the GGUF and no drafter published for this exact model").

## Casos de uso

- Despliegue local en APUs AMD Strix Halo: el paquete está pensado para ejecutar un MoE de 35B en 4 bits sobre memoria unificada de una APU, con un servidor local compatible con OpenAI y sin depender de GPUs NVIDIA.
- Asistentes conversacionales con contexto largo: con 40.960 tokens por petición, el modelo puede mantener hilos de conversación extensos o pegar documentos largos en el prompt, algo viable incluso en un único slot de concurrencia.
- Procesamiento de documentos extensos en local: en escenarios de una sola petición (resumen, extracción, preguntas y respuestas sobre contratos o informes de hasta ~40k tokens) el prefill de 250-257 tok/s lo hace manejable, aunque es notablemente más lento que llama.cpp.
- Evaluación de modelos abliterados: investigadores que necesiten estudiar el efecto de la abliteración en el comportamiento de un Qwen4 MoE pueden servir este checkpoint con una API estándar y compararlo con la variante no abliterada.
- Laboratorio de inferencia sobre ROCm/Loom: dado que el paquete proviene de un borrador de runtime, es útil como banco de pruebas para validar kernels, el planificador de Loom y la ruta de compilación (`bazel build ... @hrx_system//loom/src/loom/tools/loom-serve`).
- Integración en Lemonade: una vez publicado un `hrx-loom` que incluya la revisión del borrador, el paquete puede descargarse con `lemonade pull loom-draft/gbuzhf-Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-loom` y usarse como backend de un asistente de escritorio en Linux.
- Generación de código y texto general: el backbone Qwen4 acepta prompts de chat estándar; no obstante, dado que las compuertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia, no se recomienda para producción sin validar la fidelidad de salida frente a llama.cpp.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.). Los únicos datos son de rendimiento de inferencia sobre AMD DevLab Dispatch Strix Halo (límite de 85 W), Loom frente a llama.cpp ROCm `b1413` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,9 | +8 % |
| Decode tok/s, contexto 2k | 47,3 | +9 % |
| Decode tok/s, contexto 32k | 47,2 | +16 % |
| Prefill tok/s, documento 1k | 249,6 | -75 % |
| Prefill tok/s, documento 2k | 251,0 | -77 % |
| Prefill tok/s, documento 8k | 251,3 | -78 % |
| Prefill tok/s, documento 16k | 257,1 | -77 % |
| Prefill tok/s, documento 32k | 256,9 | -76 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología declarada: mediana de 3 sesiones (mediana de 4 muestras para `decode_2k`); llama.cpp ejecutado con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con el preset del paquete y espera activa; medición del 21 de diciembre de 2026 en runner `X2-LA05-S01-D04`. El margen dentro de ±3 % se considera empate. El roofline no está calculado y las cifras de los 4 streams no están registradas.

## Requisitos de hardware

- Memoria: el GGUF cuantizado `UD-Q4_K_XL` de un modelo de ~35B ocupa del orden de 20-22 GB; la model card no publica consumo medido por el runtime Loom. Con un preset de 40.960 tokens de contexto y `--pool_backing=fixed`, la reserva fija de pool puede añadir varios GB adicionales.
- GPU recomendadas: el soporte está orientado y medido en AMD Strix Halo (APU con memoria unificada, límite de 85 W en el banco de pruebas). No hay datos para GPUs discretas NVIDIA o AMD.
- Cabe en GPU de consumo: no hay confirmación oficial; por tamaño de pesos (≈ 21 GB) cabría en GPUs discretas con 24 GB de VRAM (por ejemplo, RTX 4090) ejecutando el GGUF con llama.cpp, aunque el paquete Loom específicamente no está validado en ese entorno.
- Opciones de despliegue: `loom-serve` (compilado desde `loom-port` commit `85a695125d` para el borrador) o Lemonade una vez exista la release de `hrx-loom` compatible; el GGUF base puede servirse alternativamente con llama.cpp ROCm `b1413` (que, según los datos de la propia tarjeta, es más rápido en prefill).
- Latencia y throughput: 47-48 tok/s de decode y 250-257 tok/s de prefill en Strix Halo según la tabla anterior; 1 petición concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/gbuzhf-Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-loom` | 35B totales / 3B activos (deducido de nomenclatura), GGUF `UD-Q4_K_XL` | 40.960 tokens (preset Loom) | decode 47-48 tok/s, prefill ~250 tok/s en Strix Halo; sin benchmarks académicos | MIT | Paquete Loom; requiere `loom-serve` de un commit concreto del borrador |
| `gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF` (checkpoint base) | mismos pesos GGUF | según motor (llama.cpp `-c 65536` en el banco de pruebas) | referenciado en el benchmark: llama.cpp `b1413` supera a Loom en prefill y pierde en decode | MIT (atribuida en este paquete; no verificado en el repo base) | GGUF estándar, sirve con llama.cpp |
| Otros modelos de la familia Qwen (sin datos en la información disponible) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la información proporcionada para comparar contra alternativas de la misma categoría (modelos MoE de ~35B en GGUF ni paquetes comparables para AMD). Las cifras de Qwen4 no abliterado y de otros motores MoE (por ejemplo, MEAN o familias anteriores de Qwen) no están disponibles en esta fuente.

## Limitaciones y advertencias

- Borrador de runtime: los programas provienen de `loom-port` `85a695125d`; ni `hrx-loom 0.3.0` publicado ni Lemonade pueden servirlos. Solo es posible ejecutarlos compilando `loom-serve` desde ese commit. En el uso con `curl`, la model card muestra el identificador de modelo `unsloth/Qwen4-35B-A3B-GGUF` en el ejemplo, lo que puede confundir sobre qué checkpoint se sirve.
- Sin evidencia de corrección: las cuatro compuertas (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia o incompletas en la información disponible, por lo que no está demostrado que la salida coincida con la de llama.cpp.
- Abliteración: el checkpoint base ha sido abliterado (eliminación de direcciones de rechazo), lo que se asocia a una reducción de las salvaguardas del modelo. Requiere revisión de seguridad antes de cualquier despliegue expuesto.
- Prefill lento: Loom es entre un 75 % y un 78 % más lento que llama.cpp en prefill; los casos de uso basados en prompts largos dentro de este entorno pagarán una latencia significativa.
- Concurrencia de 1 petición: limita el uso como servicio multiusuario.
- Capacidades no determinadas: tool calling, razonamiento/thinking, reasoning effort, audio y sampling no están verificados.
- Visión no soportada en Loom: el modelo upstream la tiene, pero Loom no la expone.
- Licencia MIT atribuida al paquete; no hay confirmación explícita de la licencia del checkpoint abliterado subyacente ni de la del modelo Qwen4 original (los términos de uso de Qwen suelen requerir atribución), por lo que hay que verificar la licencia upstream antes de uso comercial.
- Riesgo de alucinación e idiomas: no hay información sobre sesgos, idiomas soportados ni datos de evaluación de alucinación.
- Slots y tokens máximos: 1 concurrencia y `max_tokens` 4.096 fijado por el preset.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/loom-draft/gbuzhf-Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-loom
- Checkpoint base: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado en el borrador: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ejecución del benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50742230689
- Página del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
