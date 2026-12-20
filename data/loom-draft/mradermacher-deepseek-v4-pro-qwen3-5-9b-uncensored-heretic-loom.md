# loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-loom

## Resumen

Este repositorio contiene un paquete Loom (`.loom` y un `model.json`) generado por `loom-port` a partir del checkpoint GGUF `DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic.Q4_K_M.gguf` del usuario mradermacher. El paquete está pensado para su ejecución en GPU AMD Strix Halo mediante el runtime hrx-loom (entorno ROCm). El modelo subyacente es un fine-tune de 9B parámetros derivado de la familia Qwen3.5, con una variante "uncensored" orientada a eliminar restricciones de rechazo.

El interés de esta ficha no reside en el modelo base, sino en el formato de empaquetado y el runtime: Loom es un sistema de ejecución de modelos para hardware AMD que compila kernels específicos y sirve una API compatible con OpenAI. El autor publica mediciones comparativas frente a llama.cpp ROCm en Strix Halo (85 W), con mejoras de hasta un 57 % en prefill y paridad en decode. Es un artefacto experimental, con runtime en estado draft y sin puertas de corrección superadas.

El repositorio tiene 105 descargas, 0 likes, tamaño de 0.0 GB y licencia MIT. La información disponible sobre el modelo subyacente (arquitectura, datos de entrenamiento, benchmarks de calidad) es muy escasa, por lo que numerosos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5, 9B; detalles de arquitectura no publicados en la información disponible) |
| Parametros totales | 9B (según el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición en el preset Loom; 65.536 configurados en llama.cpp para la comparación |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M); paquete Loom con programas `.loom` y `model.json` |
| Concurrencia | 1 petición concurrente |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| API | `/v1/chat/completions` estilo OpenAI |
| Runtime | hrx-loom 0.3.0 draft (loom-port `85a695125d`, hrx-system `cffb8e5e85`) |
| Hardware objetivo | AMD Strix Halo (amdgpu vía ROCm) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo subyacente en la documentación proporcionada: no se detalla si es un transformer denso estándar, el esquema de atención, ni si emplea alguna innovación como decodificación especulativa o atención lineal. El nombre del checkpoint sugiere una base Qwen3.5 de 9B parámetros con un fine-tune posterior de tipo "uncensored" y "heretic", pero no se documentan el dataset, el número de tokens de entrenamiento, ni si hubo RLHF, DPO u otras etapas de alineamiento.

Lo que sí se describe es el pipeline de empaquetado: `loom-port` (commit `85a695125d`) genera los programas `.loom` y el `model.json` a partir del GGUF sin modificar el checkpoint, sin intervención de un LLM en el bucle. El runtime compila kernels específicos para el hardware AMD objetivo. El paquete declara explícitamente que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición en el preset Loom.
- Tool calling: no determinado en la documentación del paquete.
- Razonamiento / modo thinking: no determinado.
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soportaría según la model card.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): no determinado.
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de runtime en hardware AMD: el paquete sirve para medir el rendimiento de hrx-loom frente a llama.cpp ROCm en Strix Halo con un GGUF Q4_K_M de 9B, usando los comandos de `loom-serve` documentados y la API OpenAI.
- Prototipado de asistentes conversacionales locales: con 40.960 tokens de contexto y una API compatible con OpenAI, se puede levantar un endpoint local para pruebas de chat multi-turno en una máquina con GPU AMD Strix Halo.
- Pruebas de integración de clientes OpenAI: el endpoint `/v1/chat/completions` permite apuntar clientes existentes (SDKs de OpenAI, frameworks de agentes) a un servidor local sin cambios de código, útil para validar pipelines antes de pasar a producción.
- Benchmarking de prefill con documentos largos: las mediciones publicadas muestran ventajas de prefill de hasta el 57 % en documentos de 1k–2k tokens, por lo que el paquete es adecuado para experimentos de procesamiento de prompts largos en Strix Halo.
- Investigación sobre fine-tunes "uncensored": el modelo subyacente es una variante sin restricciones de rechazo; el paquete permite ejecutarlo localmente para estudiar su comportamiento, siempre con las advertencias de sesgo y alucinación.
- Desarrollo de kernels y portabilidad: al ser un artefacto generado por `loom-port`, sirve como caso de prueba para validar la generación de kernels y la corrección numérica frente a referencias de llama.cpp (aunque las puertas `kernel_tests` y `golden` figuran sin evidencia en la documentación).

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (85 W), comparado con llama.cpp ROCm `llamacpp-rocm/b1412`, mismo GGUF y mismos prompts. Valores medianos de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,8 | +1 % |
| Decode tok/s, contexto 2k | 39,0 | +0 % |
| Decode tok/s, contexto 32k | 32,5 | +0 % |
| Prefill tok/s, documento 1k | 1627,6 | +57 % |
| Prefill tok/s, documento 2k | 1643,1 | +52 % |
| Prefill tok/s, documento 8k | 1552,1 | +42 % |
| Prefill tok/s, documento 16k | 1377,4 | +31 % |
| Prefill tok/s, documento 32k | 1051,5 | +9 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 9B parámetros en Q4_K_M, la estimación habitual ronda los 5–6 GB de pesos más overhead de contexto; el preset Loom reserva un pool de memoria fijo (`--pool_backing=fixed`) para 40.960 tokens de contexto, lo que incrementa el consumo.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), vía ROCm/amdgpu. Las mediciones se realizaron en runners AMD DevLab Dispatch a 85 W.
- GPU consumer: no se documenta compatibilidad con NVIDIA ni con GPUs AMD discretas; el runtime hrx-loom está orientado a amdgpu.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 draft, o compilado desde loom-port `85a695125d` con Bazel) y Lemonade (`lemonade pull`). llama.cpp ROCm se usa como referencia comparativa, no como runtime del paquete.
- Latencia y throughput: decode de ~39 tok/s en contexto corto y ~32,5 tok/s a 32k; prefill de ~1.600 tok/s en documentos de 1k–2k y ~1.050 tok/s a 32k, según las mediciones publicadas.
- Nota de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic, Loom) | 9B | 40.960 (preset) | hrx-loom draft | MIT | Hugging Face, 105 descargas |
| Checkpoint GGUF original (mradermacher) | 9B | no disponible | llama.cpp, etc. | MIT | Hugging Face |
| llama.cpp ROCm (referencia de rendimiento) | mismo GGUF | 65.536 configurado | llama.cpp | MIT | GitHub |

No se dispone de datos de calidad comparativa con otros modelos de 9B en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con loom-port `85a695125d` y requieren compilar `loom-serve` desde ese commit; hrx-loom 0.3.0 publicado y Lemonade no los sirven todavía.
- Puertas de corrección sin evidencia: `kernel_tests` y `golden` figuran como "no evidence" en la documentación, por lo que no hay garantía publicada de corrección numérica frente a llama.cpp.
- Modelo "uncensored": la variante heretic está diseñada para eliminar rechazos, lo que aumenta el riesgo de contenido sesgado, ofensivo o peligroso; no es apta para producción sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad ni benchmarks; el comportamiento factual no está verificado.
- Concurrencia limitada: 1 petición concurrente y 4.096 tokens máximos de salida en el preset.
- Sin soporte de imagen en Loom, aunque el modelo upstream sí la tendría.
- Tool calling, modo thinking y muestreo no determinados: no se puede asumir su funcionamiento.
- Idiomas soportados no disponibles: el rendimiento multilingüe no está documentado.
- Licencia MIT: permisiva para uso comercial, pero el modelo subyacente y el runtime pueden tener condiciones adicionales no reflejadas en la información disponible.
- Hardware restringido: orientado a AMD Strix Halo; no hay evidencia de funcionamiento en otras GPUs.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50595178889
- `info.json` con datos crudos de rendimiento: https://huggingface.co/loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-loom/blob/main/info.json
