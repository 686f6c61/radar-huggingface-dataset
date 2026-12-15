# kingjones777/KAT-Coder-V2.5-Dev-Abliterated-MTP-ROCmFP4-GGUF

## Resumen

KAT-Coder-V2.5-Dev-Abliterated-MTP-ROCmFP4-GGUF es una cuantización GGUF del modelo KAT-Coder-V2.5-Dev (35B de parámetros totales, arquitectura MoE con 3B activos) desarrollado originalmente por Kwaipilot, en su variante "abliterated" (sin mecanismos de rechazo) y con bloque Multi-Token-Prediction (MTP) para decodificación especulativa. El repositorio lo publica kingjones777 y añade cuantizaciones ROCmFP4/ROCmFPX optimizadas específicamente para AMD Ryzen AI Max+ 395 con GPU Radeon 8060S (gfx1151, Strix Halo), con doble backend HIP/Vulkan desde un único binario.

El modelo está orientado a generación de código y flujos agénticos, y su interés inmediato radica en que demuestra que un MoE de 35B puede ejecutarse a velocidades de decodificación superiores a 80-107 tok/s en hardware AMD integrado de gama alta con 128 GB de memoria unificada, gracias a cuantizaciones de 4-6 bits y decodificación especulativa MTP. Requiere builds personalizados de llama.cpp con tipos de tensor ggml 100-119 (ROCmFP4/ROCmFPX), por lo que no funciona con versiones estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con bloque MTP (Multi-Token Prediction) |
| Parámetros totales | 35.505.251.456 (35,5B) |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 131.072 tokens (configuración recomendada en el README) |
| Tipos de cuantización | ROCmFP4 (ftype 102, 106), ROCmFPX (ftype 114, 116); Q4_0, Q6_0, Q8_0 en tensores concretos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es KAT-Coder-V2.5-Dev de Kwaipilot, un transformer Mixture-of-Experts con 35,5B de parámetros totales y aproximadamente 3B activos por token (denominación 35B-A3B). Sobre ese checkpoint, el usuario jakeroxs aplicó "abliteration" (eliminación de direcciones de rechazo en los pesos) y preservó el bloque MTP (Multi-Token Prediction) que permite decodificación especulativa con un draft integrado. El repositorio de kingjones777 no modifica los pesos más allá de la cuantización: los 743 tensores son byte-idénticos al checkpoint abliterated de jakeroxs.

La innovación técnica destacable es la cuantización ROCmFP4/ROCmFPX, que emplea tipos de tensor ggml 100-119 no presentes en llama.cpp upstream (cuyo rango llega hasta 43). Se ofrecen cuatro variantes: Q4_0_ROCMFP4_COHERENT (18,93 GiB, 4,65 BPW), Q4_0_ROCMFP4_STRIX_LEAN (17,88 GiB, 4,39 BPW), Q6_0_ROCMFPX_AGENT (30,89 GiB, 7,58 BPW) y Q6_0_ROCMFPX_LEAN (26,94 GiB, 6,61 BPW). La variante STRIX_LEAN en Vulkan es la recomendada para código, y la misma en ROCm es la recomendada para prompts largos. El bloque MTP se re-cuantizó a Q8_0 en la versión más reciente (2026-10-25) para que Super ROC lo acepte al cargar; la perplejidad se mantiene en 7,57917 antes y después del injerto.

No se dispone de información sobre el dataset de entrenamiento original, número de tokens, ni si hubo RLHF/DPO en el modelo base Kwaipilot.

## Capacidades

- Generación de texto y código en contextos largos (hasta 131.072 tokens).
- Razonamiento y generación de código (el nombre Coder y los benchmarks apuntan a uso en programación).
- Soporte de tool calling / function calling: el README reporta 7/7 llamadas correctas en modo `tool_choice` required y 7/7 en auto.
- Decodificación especulativa mediante bloque MTP integrado (draft tokens aceptados: 927/1367 en las pruebas del autor).
- Modo "think" configurable (`--think off` en el ejemplo de arranque).
- Comportamiento "abliterated" / uncensored: sin mecanismos de rechazo aprendidos.
- Multilingüe: no disponible (no se especifican idiomas).
- Compatible con endpoints estilo OpenAI (`endpoints_compatible` en tags).

## Casos de uso

- Asistente de programación en IDE o CLI: el modelo puede generar código en ventanas de contexto largas (hasta 131K tokens) y admite tool calling, lo que permite integrarlo en flujos donde el modelo invoca herramientas de análisis estático, ejecución de tests o búsqueda en el repositorio.
- Agentes de código multi-paso: con soporte de function calling y razonamiento multi-turno, puede orquestar tareas como leer archivos, aplicar parches y ejecutar comandos en un bucle agéntico (el README advierte que la especulación MTP debe desactivarse en modo multi-turno porque cuesta un 31 % end-to-end).
- Generación de código en producción local: la variante STRIX_LEAN en Vulkan alcanza 80,76 tok/s en carga de código y 107,3 tok/s de media en generación de código, adecuada para autocompletado o generación de funciones en un portátil/workstation con Ryzen AI Max+ 395.
- RAG sobre bases de código o documentación: la ventana de 131K tokens y el prefill rápido en ROCm (478 tok/s en STRIX_LEAN, 1713 tok/s en la variante Super ROC) permiten inyectar grandes contextos recuperados por prompt.
- Procesamiento de prompts largos en local: uso de la variante ROCm (HIP) para tareas con prefills extensos (cold starts, RAG) donde el backend HIP supera a Vulkan.
- Evaluación de modelos sin censura: investigadores que necesitan estudiar comportamiento de modelos "abliterated" en tareas de red teaming o análisis de sesgos, con la advertencia de que la licencia Apache 2.0 permite uso comercial pero el modelo no tiene filtros de seguridad.
- Despliegue en hardware AMD integrado: caso de uso específico para usuarios de Strix Halo (Ryzen AI Max+ 395 con 128 GB) que quieren servir un MoE de 35B en local con llama-server y backend Vulkan o ROCm.

## Benchmarks y rendimiento

Datos medidos por el autor en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, una petición a la vez, temperatura 0, caché de prompt fría:

| Medición | Resultado |
|---|---|
| Procesamiento de prompt (1566 tokens) | 1713,1 tok/s |
| Generación tras ese prompt (hasta 256 tokens) | 84,7 tok/s |
| Generación de código (6 prompts, media, rango) | 107,3 tok/s (102,4-111,0) |
| Tokens de draft aceptados | 927/1367 |
| Tool calls correctas (required / auto) | 7/7 / 7/7 |
| Perplejidad (contexto 4096, texto largo) | 7,57917 |
| Perplejidad en llama.cpp (ROCmFPX) | 7,5845 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta que MTP aporta +6,5 % en Vulkan y +8,9 % en ROCm, y que Vulkan gana en las variantes de 4 bits mientras ROCm gana en las de Q6 (con 7,2 GiB menos de GTT).

## Requisitos de hardware

- VRAM/memoria: las variantes Q4_0 ocupan 17,88-18,93 GiB; las Q6_0, 26,94-30,89 GiB. En Strix Halo se usa memoria unificada (GTT) de 128 GB.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) es el objetivo principal. No se documentan pruebas en NVIDIA ni en otras AMD.
- Cabe en GPU consumer: sí, en hardware con ≥20 GiB de memoria unificada o VRAM para las variantes Q4; las Q6 requieren ≥27-31 GiB.
- Opciones de despliegue: llama-server (llama.cpp) con build personalizado ROCmFPX que incluya Vulkan y ROCm; Super ROC (https://github.com/kingjones30/superroc) para servir con MTP. No funciona con llama.cpp upstream ni con Ollama/vLLM estándar sin soporte de tipos ggml 100-119.
- Latencia y throughput: 1713 tok/s de prefill y 84,7-107,3 tok/s de generación en Ryzen AI Max+ 395; 478 tok/s de prefill en STRIX_LEAN con ROCm.
- Flags recomendados: `-ngl 999 -fa on -fit off -np 1 --jinja --spec-type draft-mtp --spec-draft-n-max 4 --spec-draft-p-min 0.0` para uso single-shot; desactivar especulación en multi-turno agéntico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KAT-Coder-V2.5-Dev-Abliterated-MTP-ROCmFP4-GGUF | 35,5B totales / 3B activos | 131.072 | Apache 2.0 | Hugging Face (este repo) | Cuantización ROCmFP4/FPX para Strix Halo; requiere build personalizado |
| KAT-Coder-V2.5-Dev (Kwaipilot) | 35,5B totales / 3B activos | no disponible | no disponible | Hugging Face | Modelo base original, sin abliteration ni MTP |
| KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED-GGUF (jakeroxs) | 35,5B totales / 3B activos | no disponible | no disponible | Hugging Face | Checkpoint abliterated con MTP del que deriva este repo |
| Otros MoE de ~35B (p. ej. Qwen3-30B-A3B, Mixtral 8x7B) | ~30-47B totales | 32K-128K | variable | Hugging Face | No se dispone de comparación de rendimiento en la información proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Modelo "abliterated" / uncensored: no tiene mecanismos de rechazo, por lo que puede generar contenido dañino o inapropiado; requiere filtros externos si se usa en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el modelo es de código y puede inventar APIs o funciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Kwaipilot tiene licencia no disponible en la información proporcionada; verificar antes de uso comercial.
- Compatibilidad: requiere builds de llama.cpp con tipos ggml 100-119 (ROCmFP4/ROCmFPX); las versiones estándar rechazan los archivos con error "invalid ggml type".
- La variante ftype 105 (STRIX) no se publica deliberadamente porque deja `output.weight` y tensores `*_shexp` a 4 bits.
- En multi-turno agéntico la especulación MTP cuesta un 31 % end-to-end; debe desactivarse.
- `--spec-draft-p-min 0.0` es obligatorio en single-shot para no estrangular el draft (el valor por defecto 0,75 lo limita).
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe.
- El bloque MTP en los archivos originales está en 4 bits y Super ROC lo rechaza al cargar; solo la versión del 2026-10-25 con `blk.40` en Q8_0 draftea correctamente.
- El autor declara explícitamente que el trabajo de abliteration y MTP es de jakeroxs y el modelo base de Kwaipilot; este repositorio solo añade cuantización y mediciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/KAT-Coder-V2.5-Dev-Abliterated-MTP-ROCmFP4-GGUF
- Modelo base (Kwaipilot): https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Checkpoint abliterated de jakeroxs: https://huggingface.co/jakeroxs/KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED-GGUF
- Super ROC (servidor): https://github.com/kingjones30/superroc
- Perfil de jakeroxs: https://huggingface.co/jakeroxs
- Perfil de Kwaipilot: https://huggingface.co/Kwaipilot
