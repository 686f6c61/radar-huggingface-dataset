# loom-draft/mradermacher-Qwen3.8-9B-Distill-uncensored-heretic-loom

## Resumen

`loom-draft/mradermacher-Qwen3.8-9B-Distill-uncensored-heretic-loom` es un paquete de despliegue para **Loom**, el runtime de AMD/ROCm (hrx-system), que empaqueta el checkpoint GGUF `Qwen3.8-9B-Distill-uncensored-heretic.Q4_K_M.gguf` de `mradermacher` en forma de programas `.loom` y una tarjeta `model.json`. No es un modelo nuevo: es una conversión de formato generada automáticamente con `loom-port` (sin LLM en el bucle) para poder servir el GGUF original en GPUs AMD, en concreto Strix Halo.

El modelo subyacente es un fine-tune de 9B parámetros derivado de la familia Qwen3.8, en su variante "distill" y "uncensored/heretic", es decir, con las capas de rechazo alineadas reducidas o eliminadas. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), una ventana de contexto de 40.960 tokens por petición y una concurrencia de una sola petición simultánea.

Su relevancia es acotada pero clara: permite ejecutar un GGUF de 9B en cuantización Q4_K_M sobre hardware AMD Strix Halo con el runtime Loom, con mejoras de prefill de hasta el 57 % frente a llama.cpp ROCm en documentos de 1k tokens y paridad en decodificación. Es un paquete en estado de borrador (draft runtime), orientado a experimentación en hardware AMD más que a producción estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8; detalles de capas y atención no disponibles) |
| Parametros totales | 9B (según el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom sirve ese preset concreto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición simultánea |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Modelo base | mradermacher/Qwen3.8-9B-Distill-uncensored-heretic-GGUF |
| Generador del paquete | loom-port (commit 85a695125d), sobre ROCm/hrx-system (cffb8e5e85) |
| Hardware objetivo | AMD Strix Halo (amdgpu) |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es un transformer de 9B parámetros de la familia Qwen3.8, en una variante "distill" (destilada) y "uncensored/heretic", que implica un ajuste fino orientado a retirar o debilitar los mecanismos de rechazo del modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO en el fine-tune.

El paquete Loom en sí no modifica los pesos: el autor indica explícitamente que se trata del checkpoint GGUF "unmodified". Lo que añade es una capa de ejecución: kernels generados por `loom-port`, un preset de memoria con `--pool_backing=fixed` (que reserva el pool por adelantado en lugar de crecer de forma elástica) y la opción `completion_spin_ns=4294967295`, que activa espera activa para las finalizaciones en GPU consumiendo CPU mientras hay trabajo en vuelo. No hay decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI.
- Ventana de contexto de 40.960 tokens por petición, adecuada para documentos largos y conversaciones multi-turno extensas.
- Soporte de tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Razonamiento con esfuerzo configurable (reasoning effort): no aplicable según la card.
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Concurrencia: una única petición simultánea.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Experimentación con runtimes AMD en Strix Halo: el paquete está pensado para probar Loom frente a llama.cpp ROCm en el mismo GGUF y el mismo hardware; es el escenario principal para el que se publicó.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 1.544,9 tok/s en documentos de 8k y 1.050,0 tok/s en 32k, es viable resumir o extraer información de contratos, informes o expedientes en una máquina con GPU integrada AMD.
- Asistente conversacional de un solo usuario: la concurrencia de 1 petición y la decodificación de ~39 tok/s lo hacen adecuado para uso personal interactivo, no para servir a varios usuarios a la vez.
- Evaluación de modelos sin censura para investigación: la variante "uncensored/heretic" permite estudiar comportamientos del modelo sin las capas de rechazo, en un entorno controlado y con la advertencia de que la licencia MIT no exime de responsabilidad sobre el contenido generado.
- Integración en pipelines con API OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes y orquestadores existentes (por ejemplo, frameworks de agentes) cambiando solo la URL base, siempre que no se requiera tool calling ni concurrencia.
- Benchmarking de kernels y comparativas de motor: el paquete incluye `info.json` con métricas crudas y enlaces a ejecuciones de DevLab, útil para reproducir comparativas de prefill y decode entre motores.
- Prototipado de aplicaciones de chat sobre hardware de consumo AMD: el Q4_K_M de 9B cabe en memoria unificada de Strix Halo, lo que permite desarrollar sin GPU dedicada.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, sobre runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismos prompts y mismos argumentos de servidor (`-ngl 99 -cram 0 -c 65536 -np 1`). Valores medianos de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,7 | +1 % |
| Decode tok/s, contexto 2k | 39,0 | +1 % |
| Decode tok/s, contexto 32k | 32,5 | +0 % |
| Prefill tok/s, documento 1k | 1.626,9 | +57 % |
| Prefill tok/s, documento 2k | 1.635,6 | +52 % |
| Prefill tok/s, documento 8k | 1.544,9 | +42 % |
| Prefill tok/s, documento 16k | 1.369,8 | +30 % |
| Prefill tok/s, documento 32k | 1.050,0 | +9 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Notas metodológicas: el margen se calcula como (Loom / max(ROCm, Vulkan) − 1) × 100 %; un margen dentro de ±3 % se considera empate. Loom se cronometra desde el cliente y llama.cpp desde su servidor. Sin ajuste de parámetros en ninguno de los dos motores. Medido el 2026-12-20 en el runner X2-LA03-S03-D02. El roofline no se calculó.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explícita; el checkpoint es Q4_K_M de 9B, lo que típicamente ronda los 5-6 GB de pesos, más el pool de memoria del preset Loom (reservado por adelantado con `--pool_backing=fixed`).
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), dispositivo `amdgpu://` en Loom.
- GPU recomendadas: no se listan otras; el paquete está generado y medido específicamente para Strix Halo.
- Cabe en GPU de consumo: sí, en APUs AMD Strix Halo; no hay datos para GPUs NVIDIA ni para otras AMD.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit de loom-port 85a695125d), Lemonade (`lemonade pull loom-draft/mradermacher-Qwen3.8-9B-Distill-uncensored-heretic-loom`). llama.cpp puede servir el GGUF original, pero no los programas `.loom`.
- Latencia y throughput: decode de 39,7 tok/s en prompt corto y 32,5 tok/s a 32k de contexto; prefill entre 1.635,6 tok/s (2k) y 1.050,0 tok/s (32k) en Strix Halo a 85 W.
- Advertencia de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas; hay que compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Qwen3.8-9B-Distill-uncensored-heretic, Loom) | 9B | 40.960 | `.loom` + GGUF Q4_K_M, runtime Loom | MIT | Optimizado para AMD Strix Halo; draft runtime |
| mradermacher/Qwen3.8-9B-Distill-uncensored-heretic-GGUF | 9B | no disponible | GGUF, llama.cpp y derivados | MIT (según este paquete) | Checkpoint original sin modificar; sirve en cualquier runtime GGUF |
| Qwen3.8-9B (base, sin fine-tune) | 9B | no disponible | safetensors / GGUF | no disponible en esta ficha | Modelo de referencia de la familia; incluye visión según la card |
| llama.cpp ROCm `b1412` sobre el mismo GGUF | 9B | 65.536 configurado (`-c 65536`) | GGUF | MIT | Motor de comparación: paridad en decode, hasta 57 % menos en prefill |

La comparativa de rendimiento frente a llama.cpp es la única con datos medidos; el resto de filas se basan en la información de la model card y en la relación de modelo base declarada.

## Limitaciones y advertencias

- Paquete en estado de borrador: los programas provienen de un commit concreto de loom-port y no funcionan con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade; requiere compilación manual de `loom-serve`.
- Sin evidencia de corrección: las puertas `kernel_tests` (tests unitarios de los kernels generados frente a referencias) y `golden` (comparación con la referencia de llama.cpp sobre el mismo GGUF) figuran como "no evidence"; la puerta `compare` (salida greedy token a token frente a llama.cpp) aparece truncada en la información disponible.
- Modelo "uncensored/heretic": el fine-tune reduce o elimina los mecanismos de rechazo, por lo que puede generar contenido inapropiado o peligroso; la licencia MIT no exime de responsabilidad legal ni de las políticas de uso aplicables.
- Riesgo de alucinación: no hay datos específicos publicados; es un riesgo inherente a modelos de 9B en cuantización Q4_K_M.
- Capacidades no verificadas: tool calling, modo thinking y muestreo figuran como "not determined"; no deben asumirse en producción.
- Sin soporte de visión en Loom, aunque el modelo upstream sí la tiene.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens por petición en el preset.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingüe.
- Hardware restringido: solo hay mediciones y soporte para AMD Strix Halo; no hay datos para NVIDIA ni para otras GPUs AMD.
- Contexto efectivo limitado a 40.960 tokens por petición, aunque llama.cpp se configuró con 65.536 en la comparativa.
- El margen de rendimiento en decodificación frente a llama.cpp (+1 % / +0 %) está dentro del ruido de medición (±3 %), por lo que no debe interpretarse como una ventaja real en decode.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.8-9B-Distill-uncensored-heretic-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/Qwen3.8-9B-Distill-uncensored-heretic-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50608587704
