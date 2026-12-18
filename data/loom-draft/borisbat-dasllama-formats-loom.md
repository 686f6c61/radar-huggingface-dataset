# loom-draft/borisbat-dasllama-formats-loom

## Resumen

`loom-draft/borisbat-dasllama-formats-loom` es un paquete de despliegue para la plataforma Loom (runtime de inferencia sobre ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `borisbat/dasllama-formats`, identificado en la model card como `Qwen3.5-4B/Qwen3.5-4B-Q4_K_M.gguf`. El paquete lo genera `loom-port` (commit `c78994a957`) sin intervención de un LLM en el bucle y produce programas `.loom` más una tarjeta `model.json`.

El interés del artefacto es de infraestructura más que de modelado: es una demostración de compilación de kernels y despliegue de un GGUF cuantizado Q4_K_M sobre GPU AMD Strix Halo (APU) con un servidor compatible con la API de OpenAI (`/v1/chat/completions`). La model card publica una comparativa de rendimiento frente a llama.cpp ROCm `llamacpp-rocm/b1410` en runners AMD DevLab Dispatch a 85 W.

Se trata de un borrador de runtime: la model card advierte explícitamente de que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavía no pueden servir estos programas y que es necesario compilar `loom-serve` desde el mismo commit de `loom-port`. El modelo base es un fine-tune de Qwen3.5-4B, de 4B parámetros, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B; detalles de capas y atención no disponibles) |
| Parametros totales | 4B (según la ruta del GGUF `Qwen3.5-4B/Qwen3.5-4B-Q4_K_M.gguf`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); el GGUF se sirve con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se documentan otras variantes en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json`) |
| Modelo base | borisbat/dasllama-formats (fine-tune) |
| Concurrencia | 1 petición concurrente |
| Máximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

El paquete no introduce cambios en los pesos: sirve el GGUF `Qwen3.5-4B-Q4_K_M.gguf` de `borisbat/dasllama-formats` sin modificar. La capa técnica propia es el compilador `loom-port`, que genera kernels y programas `.loom` a partir del checkpoint; la model card indica que se ejecutó únicamente el generador, sin un LLM en el bucle. El runtime objetivo es ROCm/hrx-system en la revisión `4804a0259e`, con backports de runtime de `loom-port`.

No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones de arquitectura del modelo en sí. En el plano del runtime, la model card menciona dos opciones de configuración relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria del preset en lugar de crecimiento elástico). La decodificación especulativa se marca como no aplicable: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición según el preset de Loom.
- Tool calling / function calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado" en la model card.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene según la model card.
- Entrada/salida de audio: no determinado.
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter publicado).
- Concurrencia: 1 petición simultánea; salida máxima de 4.096 tokens por preset.

## Casos de uso

- Evaluación de rendimiento de runtimes alternativos a llama.cpp en APU AMD: el paquete permite reproducir la comparativa publicada (decode y prefill a distintos tamaños de contexto) en Strix Halo con el mismo GGUF y los mismos prompts, sirviendo como banco de pruebas para decidir motor de inferencia.
- Servicio local de chat en un equipo con GPU AMD Strix Halo: con `loom-serve` o Lemonade se levanta un endpoint `/v1/chat/completions` con 40.960 tokens de contexto, adecuado para asistentes locales de un solo usuario donde la concurrencia de 1 petición es suficiente.
- Procesado de documentos largos en local: el prefill medido (hasta 2.858 tok/s en documentos de 2k y 1.781 tok/s en 32k) permite resumir o extraer información de documentos extensos sin salir del equipo, siempre que la salida quepa en los 4.096 tokens del preset.
- Integración en pipelines de desarrollo sobre ROCm: al exponer una API estilo OpenAI, puede sustituir a otros servidores en scripts y herramientas existentes sin cambiar el cliente, útil para pruebas de integración de `loom-port` y `hrx-loom`.
- Validación de correctitud de kernels generados: la model card define puertas de verificación (`kernel_tests`, `golden`, `compare`, `kl`) frente a llama.cpp y a una ejecución f32 de referencia; el paquete sirve para ejecutar esas comprobaciones en un caso real.
- Base para portar otros GGUF a Loom: el flujo documentado (`loom-fetch`, `loom-serve`, `model.json`) sirve de plantilla reproducible para empaquetar checkpoints propios con `loom-port`.
- Prototipado de asistentes con contexto largo en un único hilo: decode de 50,4 tok/s a 32k de contexto permite mantener conversaciones largas con latencia interactiva en hardware de consumo profesional.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S04-D02, límite de 85 W) frente a llama.cpp ROCm `llamacpp-rocm/b1410`, mismo GGUF y mismos prompts; mediana de 3 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 69,6 | +4 % |
| Decode tok/s, contexto 2k | 66,9 | +3 % |
| Decode tok/s, contexto 32k | 50,4 | +2 % |
| Prefill tok/s, documento 1k | 2.794,2 | +64 % |
| Prefill tok/s, documento 2k | 2.858,2 | +57 % |
| Prefill tok/s, documento 8k | 2.660,3 | +44 % |
| Prefill tok/s, documento 16k | 2.264,4 | +32 % |
| Prefill tok/s, documento 32k | 1.781,5 | +20 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | n/a | n/a |

Notas de metodología: Loom se sirve con espera activa (`completion_spin_ns=4294967295`); llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Sin barrido de ajuste en ninguno de los dos motores. Un margen dentro de ±3 % se considera empate (la fila de decode a 2k cae en ese margen). El techo roofline no se calculó. No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint es Q4_K_M de un modelo de 4B, por lo que el peso en memoria es de aproximadamente 2,5 GB, más KV cache para hasta 40.960 tokens de contexto (no cuantificado en la model card).
- GPU objetivo de las mediciones: AMD Strix Halo (APU, 85 W), dispositivo `amdgpu://` en `loom-serve`.
- GPU recomendadas: no se documentan otras; el paquete está orientado a ROCm/hrx-system y a Strix Halo.
- Compatibilidad con GPU de consumo: no confirmada para NVIDIA ni para otras AMD; el paquete `.loom` está generado contra ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 con `loom-fetch`) o Lemonade (`lemonade pull`); la model card advierte de que las versiones publicadas no sirven estos programas y hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: ver tabla de benchmarks; decode de 50,4 a 69,6 tok/s y prefill de 1.781 a 2.858 tok/s según tamaño de contexto.
- Concurrencia limitada a 1 petición simultánea con el preset incluido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/borisbat-dasllama-formats-loom | 4B (Q4_K_M) | 40.960 tokens (preset Loom) | Decode 69,6 tok/s y prefill 2.794 tok/s en Strix Halo (medido) | MIT | Paquete `.loom` en Hugging Face; runtime en borrador |
| borisbat/dasllama-formats | 4B | no disponible | no disponible | MIT | GGUF en Hugging Face |
| llama.cpp ROCm `b1410` sobre el mismo GGUF | 4B (Q4_K_M) | 65.536 (`-c 65536`) | Base de comparación: Loom le supera entre +2 % y +64 % según métrica | MIT (del modelo) | Servidor llama.cpp ampliamente disponible |
| Qwen3.5-4B (modelo original) | 4B | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es de motor de inferencia, no de modelo: el mismo GGUF rinde entre un 2 % y un 64 % más en Loom que en llama.cpp ROCm en las métricas medidas, con la mayor ventaja en prefill de documentos cortos y la menor en decode a contexto largo.

## Limitaciones y advertencias

- Runtime en estado de borrador: la model card indica que `hrx-loom 0.3.0` publicado y Lemonade no pueden servir estos programas; se requiere compilar `loom-serve` desde un commit concreto de `loom-port`.
- Correctitud sin evidencia: las cuatro puertas de verificación (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card; no hay confirmación publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia de 1 petición: no apto para cargas con múltiples usuarios simultáneos sin cambiar el preset.
- Límite de salida de 4.096 tokens por preset: insuficiente para generaciones largas sin reconfigurar.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Entrada de imagen no soportada por Loom aunque el modelo upstream la tenga.
- Tool calling, modo thinking, muestreo y audio figuran como "no determinado"; no deben asumirse en producción.
- Sesgos y riesgo de alucinación: no documentados en la información disponible; al ser un fine-tune de un modelo de 4B, cabe esperar las limitaciones típicas de ese tamaño, pero no hay datos publicados.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingüe.
- Licencia MIT del paquete y del modelo base: permite uso comercial, pero el runtime necesario (`hrx-loom`, `loom-port`) tiene su propia licencia y estado de madurez que deben verificarse por separado.
- Las mediciones se hicieron en runners DevLab concretos que varían entre sesiones; los márgenes dentro de ±3 % se consideran empate.
- El techo roofline no se calculó, por lo que no hay cota teórica publicada del rendimiento máximo alcanzable.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/borisbat-dasllama-formats-loom
- Modelo base: https://huggingface.co/borisbat/dasllama-formats
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia de las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50049832198
