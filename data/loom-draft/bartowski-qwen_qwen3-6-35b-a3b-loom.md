# loom-draft/bartowski-Qwen_Qwen3.6-35B-A3B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3.6-35B-A3B-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado automáticamente con la herramienta `loom-port` a partir del checkpoint GGUF `Qwen_Qwen3.6-35B-A3B-Q4_K_M.gguf` publicado por bartowski. No es un modelo nuevo: es un artefacto de compilación que traduce los pesos de un modelo Qwen de 35B parámetros totales y 3B activos (arquitectura MoE, según el nombre) a un runtime específico orientado a GPUs AMD, en concreto Strix Halo.

Su relevancia es acotada y muy técnica: sirve para ejecutar el modelo base en el runtime Loom (proyecto `hrx-system` de ROCm) con un rendimiento de decodificación de 65,3 tok/s en prompts cortos y prefill de hasta 1634 tok/s en documentos de 8k tokens, un 6-21 % por encima de llama.cpp ROCm en prefill según las mediciones del propio autor. El paquete está marcado explícitamente como "draft runtime": requiere compilar `loom-serve` desde un commit concreto de `loom-port` porque las versiones publicadas (hrx-loom 0.3.0 y Lemonade) todavía no lo sirven.

La ficha describe el artefacto Loom y, donde la información lo permite, las características del modelo subyacente. Todo dato no presente en la documentación proporcionada se marca como "no disponible".

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura del modelo base; detalles de capas no disponibles) |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.6-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token, distribuido por bartowski en GGUF cuantizado a Q4_K_M. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en el modelo base.

El artefacto Loom en sí no modifica los pesos: `loom-port` (commit `85a695125d`) genera programas `.loom` y kernels a partir del GGUF sin intervención de un LLM en el bucle. El runtime objetivo es `ROCm/hrx-system` (commit `cffb8e5e85`) con backports de `loom-port`, orientado a GPUs AMD Strix Halo. El preset expone una API compatible con OpenAI (`/v1/chat/completions`), 1 petición concurrente, `max_tokens` de 4096 y contexto de 40.960 tokens. No incluye decodificación especulativa (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo).

## Capacidades

- Generación de texto y chat mediante API compatible con OpenAI.
- Tool calling: no determinado en la documentación del paquete.
- Razonamiento / modo thinking: no determinado (el modelo base Qwen3.6 lo soporta presumiblemente, pero el paquete Loom no lo confirma).
- Razonamiento multi-paso / agentes: no determinado.
- Capacidades multilingües: no disponible.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Concurrencia: 1 petición simultánea.
- Contexto por petición: 40.960 tokens; salida máxima 4.096 tokens.

## Casos de uso

- **Inferencia local en GPUs AMD Strix Halo**: el paquete está diseñado para ejecutarse en hardware AMD con el runtime Loom, ofreciendo una alternativa a llama.cpp ROCm con mejor rendimiento de prefill (hasta +21 % en documentos de 2k tokens).
- **Procesamiento de documentos largos en local**: con 40.960 tokens de contexto y prefill de 1181 tok/s en documentos de 32k, es adecuado para resumir o consultar documentos extensos sin salir del equipo.
- **Chat interactivo de baja latencia**: la decodificación de 65,3 tok/s en prompts cortos permite conversaciones fluidas en un solo hilo.
- **Prototipado de agentes con tool calling**: aunque el soporte de tool calling no está confirmado en el paquete, la API compatible con OpenAI facilita integrarlo en frameworks de agentes si el runtime lo habilita.
- **Evaluación comparativa de runtimes**: útil para investigadores que comparan Loom frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts.
- **Despliegue en entornos sin GPU NVIDIA**: al estar orientado a ROCm/AMD, cubre escenarios donde CUDA no está disponible.
- **Integración con Lemonade**: el paquete se puede descargar con `lemonade pull`, aunque la documentación advierte que la versión publicada aún no puede servirlo.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412`:

| Métrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 65,3 | +0 % |
| Decode tok/s, contexto 2k | 63,0 | -3 % |
| Decode tok/s, contexto 32k | no medido | no medido |
| Prefill tok/s, documento 1k | 1470,6 | +12 % |
| Prefill tok/s, documento 2k | 1613,4 | +21 % |
| Prefill tok/s, documento 8k | 1634,3 | +18 % |
| Prefill tok/s, documento 16k | 1422,4 | +12 % |
| Prefill tok/s, documento 32k | 1181,6 | +6 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- **VRAM estimada**: no disponible explícitamente; un GGUF Q4_K_M de 35B parámetros ocupa aproximadamente 20-22 GB, pero la cifra no está confirmada en la documentación.
- **GPU recomendadas**: AMD Strix Halo (probado en runners DevLab Dispatch). No hay datos para NVIDIA u otras GPUs.
- **Consumer GPU**: no disponible; el paquete está orientado a APUs/GPUs AMD Strix Halo.
- **Opciones de despliegue**: `loom-serve` (compilado desde `loom-port` commit `85a695125d`) o Lemonade (`lemonade pull`), con la advertencia de que la versión publicada de hrx-loom 0.3.0 aún no sirve estos programas.
- **Latencia y throughput**: 65,3 tok/s en decode corto, 63,0 tok/s con 2k de contexto, prefill entre 1181 y 1634 tok/s según longitud del documento.
- **Ajustes recomendados**: `completion_spin_ns=4294967295` (espera activa) y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B (GGUF bartowski) | 35B totales / 3B activos | no disponible | MIT | Hugging Face |
| Este paquete Loom | 35B totales / 3B activos | 40.960 tokens (preset) | MIT | Hugging Face |
| llama.cpp ROCm (mismo GGUF) | 35B totales / 3B activos | 65.536 tokens (`-c 65536`) | MIT | Runtime local |

La comparativa relevante es de runtime, no de modelo: Loom frente a llama.cpp ROCm sobre el mismo GGUF. Loom gana en prefill (+6 % a +21 %) y empata en decode corto; llama.cpp tiene un contexto configurado mayor (65.536 frente a 40.960) y es un runtime ampliamente disponible. No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Runtime en borrador**: los programas requieren `loom-serve` compilado desde un commit concreto de `loom-port`; ni hrx-loom 0.3.0 ni Lemonade publicado pueden servirlos todavía.
- **Sin evidencia de correctitud**: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantía publicada de que la salida coincida con la referencia de llama.cpp.
- **Sin soporte de imagen**: aunque el modelo upstream tiene visión, Loom no la soporta.
- **Concurrencia limitada**: 1 petición simultánea.
- **Salida máxima de 4096 tokens** en el preset.
- **Sin decodificación especulativa**: no hay cabeza MTP ni drafter publicado.
- **Tool calling y modo thinking sin determinar**: no se puede asumir su disponibilidad en este paquete.
- **Idiomas no documentados**: no hay lista de idiomas soportados.
- **Sesgos y alucinaciones**: no hay información específica sobre el modelo base en la documentación proporcionada; aplican los riesgos habituales de los LLM.
- **Licencia MIT**: permite uso comercial, pero el modelo base y los pesos GGUF de bartowski pueden tener condiciones adicionales no detalladas aquí.
- **Mediciones limitadas**: los benchmarks son del autor, en un único tipo de hardware (Strix Halo) y con metodología propia; el margen de ruido es ±3 %.

## Enlaces

- Paquete Loom: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3.6-35B-A3B-loom
- GGUF base: https://huggingface.co/bartowski/Qwen_Qwen3.6-35B-A3B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark DevLab: https://github.com/loom-fun/loom-port/actions/runs/50539987126
