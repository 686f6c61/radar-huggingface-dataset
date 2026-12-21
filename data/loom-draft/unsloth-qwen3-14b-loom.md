# loom-draft/unsloth-Qwen3-14B-loom

## Resumen

`loom-draft/unsloth-Qwen3-14B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente por la herramienta `loom-port` a partir del checkpoint GGUF `Qwen3-14B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3-14B-GGUF`. No es un modelo nuevo ni un fine-tune: los pesos son los del Qwen3-14B original en cuantización Unsloth Dynamic Q4_K_XL, sin modificar. Su propósito es ejecutar ese GGUF sobre el runtime Loom de ROCm (`hrx-system`), orientado a GPUs AMD, en concreto al Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete expone un servidor compatible con la API de OpenAI (`/v1/chat/completions`) mediante `loom-serve`, con un límite de 40.960 tokens de contexto por petición, 4.096 tokens máximos de salida y una única petición concurrente. Es relevante porque demuestra el flujo de portado de checkpoints GGUF a un runtime alternativo a llama.cpp para hardware AMD integrado, aunque se trata de un borrador: el runtime publicado (hrx-loom 0.3.0) todavía no puede servir estos programas y las mediciones de rendimiento y corrección en Strix Halo están pendientes de repetir.

El modelo subyacente, Qwen3-14B, es un transformer denso de 14.000 millones de parámetros de la familia Qwen3 de Alibaba, con modo de razonamiento opcional (etiquetas think), soporte multilingüe amplio y ventana de contexto nativa de 32.768 tokens extensible a 131.072 con YaRN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B); empaquetado como programas Loom generados por loom-port |
| Parametros totales | 14B (heredados de Qwen3-14B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por petición (límite del paquete Loom); contexto nativo del modelo base: 32.768, extensible a 131.072 con YaRN |
| Tipos de cuantizacion | UD-Q4_K_XL (Unsloth Dynamic 4-bit); el paquete incluye únicamente esa cuantización |
| Idiomas soportados | no disponible en la ficha del paquete (el modelo base Qwen3 es multilingüe, más de 100 idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como `weights.loom` y programas `program/*.loom`; incluye `tokenizer.json` y `llm_config.json` |
| Tamaño del repositorio | 0,0 GB reportado en Hugging Face (los pesos se referencian, no se almacenan en el repo) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición simultánea |
| API | Compatible con OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no entrena nada: `loom-port` (commit `85a695125d`) compila el GGUF `Qwen3-14B-UD-Q4_K_XL.gguf` (revisión `a04a82c` de `unsloth/Qwen3-14B-GGUF`) en programas Loom que se ejecutan sobre ROCm/hrx-system (commit `cffb8e5e85`, con backports de runtime de loom-port). La generación se hizo "solo con el generador, sin LLM en el bucle". La arquitectura del modelo subyacente es la de Qwen3-14B: transformer denso con atención completa y decodificación autorregresiva estándar; el paquete no añade decodificación especulativa (marcada como no aplicable) ni visión o audio.

Los datos de entrenamiento del modelo base no se detallan en la información disponible. La cuantización UD-Q4_K_XL es la cuantización dinámica de Unsloth, que asigna más bits a las capas más sensibles; no hay información sobre calibración específica para Loom. El paquete incluye `REPORT.md` con el detalle de cómo se midieron los valores de la tarjeta, aunque en esta ficha las mediciones de rendimiento y las puertas de corrección figuran como "no re-medidas" en Strix Halo.

## Capacidades

- Generación de texto y conversación multi-turno mediante API estilo OpenAI.
- Modo de razonamiento del modelo base (etiquetas think): la tarjeta del paquete lo marca como "no determinado" para este runtime, por lo que no hay evidencia de que funcione en Loom.
- Tool calling / function calling: marcado como "no determinado" en la tarjeta; existe una puerta de corrección `agent` y `agent_think_off` para el bucle de tool calling, pero sin resultados registrados.
- Capacidades multilingües heredadas de Qwen3-14B (no verificadas en este paquete).
- Contexto de 40.960 tokens por petición y hasta 4.096 tokens de salida.
- Muestreo configurable: la tarjeta marca `sampling` como "no determinado" (temperatura, top_k, semilla y penalizaciones sin evidencia registrada).
- No soporta imagen ni audio (marcados como no aplicables).
- No soporta decodificación especulativa ni "reasoning effort" (no aplicables en este paquete).

## Casos de uso

- Asistente conversacional local en equipos con AMD Strix Halo: el paquete está pensado para ejecutarse en el Ryzen AI Max+ 395 con `loom-serve`, sirviendo un endpoint compatible con OpenAI que cualquier cliente existente puede consumir sin cambios de código.
- Evaluación comparativa de runtimes AMD: sirve para medir el rendimiento y la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF (puertas `golden`, `compare`, `kl`), un caso de uso experimental y no de producción.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, permite resumir o extraer información de documentos de decenas de miles de tokens en una sola pasada, siempre que la salida quepa en 4.096 tokens.
- Generación de código asistida en local: el modelo base Qwen3-14B es competente en código y el endpoint OpenAI permite integrarlo en editores o scripts; no obstante, el tool calling no está verificado en este runtime.
- Prototipado de agentes: la puerta `agent` del proyecto Loom valida bucles multi-turno con tool calling; este paquete puede usarse para probar esos flujos en hardware AMD, con la advertencia de que la evidencia está pendiente.
- Inferencia de un solo usuario en escritorio: con concurrencia de 1 petición y 4.096 tokens máximos de salida, encaja en escenarios de uso personal (chat, resúmenes, preguntas y respuestas) donde no se necesita paralelismo.
- Despliegue vía Lemonade: `lemonade pull loom-draft/unsloth-Qwen3-14B-loom` permite instalar el paquete desde el gestor de Lemonade, útil para entornos gestionados de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta del paquete indica explícitamente que los resultados en Strix Halo (gfx1151) "aún no se han vuelto a medir" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". Tampoco hay comparativa de rendimiento frente a llama.cpp publicada para este paquete.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El checkpoint de origen es `Qwen3-14B-UD-Q4_K_XL.gguf` (cuantización de 4 bits de un modelo de 14B, lo que en la práctica ronda los 8-9 GB de pesos, aunque este dato no está confirmado en la ficha).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; es el único hardware mencionado en la tarjeta.
- Compatibilidad con GPU consumer: no disponible; el runtime Loom de este paquete está orientado a AMD y no se documenta soporte para NVIDIA ni para GPUs discretas AMD.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte que esa versión publicada no sirve estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con Bazel) y Lemonade (`lemonade pull loom-draft/unsloth-Qwen3-14B-loom`).
- Ajustes recomendados por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo están pendientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-14B-loom` (este paquete) | 14B denso | 40.960 tokens por petición | Loom (hrx-system, AMD) | MIT | Borrador; runtime publicado incompatible; mediciones pendientes |
| `unsloth/Qwen3-14B-GGUF` (modelo base del paquete) | 14B denso | 32.768 nativo (131.072 con YaRN) | GGUF; llama.cpp, Ollama, LM Studio | MIT (heredada de Qwen3-14B) | Estable y ampliamente soportado |
| Qwen3-14B original (Alibaba) | 14B denso | 32.768 nativo (131.072 con YaRN) | safetensors; vLLM, TGI, transformers | Apache 2.0 según la familia Qwen3 (no confirmado en la información disponible) | Estable; referencia de pesos sin cuantizar |

La comparativa se limita a estos tres elementos porque la información proporcionada no incluye otros paquetes Loom ni resultados de rendimiento que permitan contrastar cifras. La diferencia clave frente al GGUF de Unsloth es el runtime: el paquete Loom solo funciona con `loom-serve` compilado desde un commit concreto, mientras que el GGUF original funciona con el ecosistema llama.cpp estándar.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de loom-port `85a695125d` y requieren un `loom-serve` compilado desde ese mismo commit; hrx-loom 0.3.0 publicado y Lemonade "no pueden servirlos todavía".
- Sin evidencia de corrección: todas las puertas de corrección aparecen como "not yet re-measured"; no hay datos de fidelidad frente a llama.cpp ni de consistencia bajo concurrencia.
- Tool calling, razonamiento y muestreo marcados como "no determinados": no hay garantía de que funcionen correctamente en este runtime.
- Concurrencia limitada a 1 petición: no apto para servir a múltiples usuarios simultáneos.
- Límite de salida de 4.096 tokens: insuficiente para tareas que requieran respuestas muy largas en una sola generación.
- Contexto efectivo de 40.960 tokens por petición, por debajo de la extensión YaRN de 131.072 del modelo base.
- Riesgo de alucinación inherente a un LLM de 14B; no hay evaluación publicada en este paquete.
- Sesgos: no disponibles en la información proporcionada; dependen del modelo base Qwen3-14B.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del modelo base Qwen3-14B antes de uso comercial, ya que la información disponible no la confirma.
- Dependencia de hardware AMD (gfx1151): no hay soporte documentado para otras GPUs.
- El repositorio reporta 0,0 GB y 83 descargas, sin likes: paquete recién creado (diciembre de 2026) y sin validación comunitaria.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-14B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-14B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalación): https://lemonade-server.ai/docs/guide/install/
