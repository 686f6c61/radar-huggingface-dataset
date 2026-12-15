# loom-draft/unsloth-Qwen3.5-4B-MTP-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-4B-MTP-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `unsloth/Qwen3.5-4B-MTP-GGUF`, concretamente el fichero `Qwen3.5-4B-UD-Q4_K_XL.gguf`. No es un modelo entrenado desde cero ni un fine-tune: es una conversión de formato orientada al runtime `loom-serve` de ROCm/hrx-system, pensada para ejecutarse sobre GPUs AMD, con especial atención a Strix Halo (gfx1151).

El modelo subyacente es Qwen3.5-4B en su variante MTP (multi-token prediction) y cuantización dinámica UD-Q4_K_XL, con aproximadamente 4.000 millones de parámetros. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), una ventana de contexto de 40.960 tokens por petición y un máximo de 4.096 tokens de salida definido en el preset.

Su relevancia es acotada pero específica: permite ejecutar un modelo Qwen3.5 de 4B en el stack Loom sobre hardware AMD sin pasar por llama.cpp, algo poco habitual en el ecosistema. La contrapartida es que se trata de un runtime en estado de borrador, con la mayoría de las puertas de corrección sin re-medir y sin métricas de rendimiento publicadas para esta variante concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B, variante MTP); detalles internos no disponibles en la información proporcionada |
| Parametros totales | ~4B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | UD-Q4_K_XL (Q4_K_XL dinámica de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| Modelo base | unsloth/Qwen3.5-4B-MTP-GGUF @ `86835bf` |
| Generador | loom-port `40c6eb6cf9`, ROCm/hrx-system `4804a0259e` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-4B en configuración MTP (multi-token prediction), una técnica de entrenamiento que añade cabezales auxiliares para predecir varios tokens futuros y que suele emplearse para acelerar la decodificación especulativa. Sin embargo, en este paquete la decodificación especulativa figura como "no aplicable" en la tabla de características de la tarjeta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio formato Loom.

El paquete se genera con `loom-port` (commit `40c6eb6cf9`) contra ROCm/hrx-system (`4804a0259e`) usando únicamente el generador, sin bucle de LLM. Los programas `.loom` y `weights.loom` son kernels y pesos compilados para el runtime `loom-serve`. La cuantización UD-Q4_K_XL proviene del checkpoint de Unsloth y no se modifica durante el empaquetado.

## Capacidades

- Generación de texto conversacional mediante API OpenAI-style (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición.
- Límite de 4.096 tokens de salida por respuesta.
- Tool calling: estado "no determinado" en la tarjeta del autor.
- Razonamiento / thinking: estado "no determinado"; el campo "reasoning effort" figura como no aplicable.
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.
- Multilingüismo: no disponible en la información proporcionada.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Asistente conversacional local en hardware AMD: el paquete expone `/v1/chat/completions` con 40.960 tokens de contexto, adecuado para sesiones de chat con historial largo en una estación de trabajo con GPU AMD.
- Prototipado de aplicaciones sobre Strix Halo: permite validar integraciones OpenAI-compatible en equipos con Ryzen AI Max+ 395 sin depender de CUDA ni de llama.cpp.
- Evaluación comparativa de runtimes: sirve como banco de pruebas para medir la paridad de Loom frente a llama.cpp en el mismo GGUF, mediante las puertas `golden`, `compare` y `kl` descritas en la tarjeta.
- Documentación y resumen de textos largos: con 40.960 tokens de contexto y 4.096 de salida, puede resumir documentos extensos en una sola petición, siempre que la concurrencia única sea suficiente.
- Generación de código en entornos de desarrollo locales: el modelo base Qwen3.5-4B tiene capacidades de código, aunque en este paquete el tool calling y el muestreo están sin determinar, por lo que requiere validación previa.
- Integración con Lemonade: el paquete se instala con `lemonade pull loom-draft/unsloth-Qwen3.5-4B-MTP-loom`, lo que facilita su uso en flujos de trabajo que ya emplean Lemonade como servidor local.
- Pruebas de regresión de kernels: los programas `.loom` generados pueden someterse a `kernel_tests` contra implementaciones de referencia para validar la corrección del código generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta del autor indica explícitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Para un modelo de ~4B en Q4_K_XL, la estimación habitual ronda los 2,5-3,5 GB de pesos, más overhead de contexto KV para 40.960 tokens; la tarjeta no publica cifras.
- GPU objetivo: AMD Strix Halo (gfx1151), es decir, Ryzen AI Max+ 395. El paquete está generado contra ROCm/hrx-system y se sirve con `--device=amdgpu://`.
- Compatibilidad con GPU consumer: no se documenta soporte para NVIDIA ni para GPUs AMD discretas distintas de gfx1151.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `40c6eb6cf9` de loom-port mientras no haya release de hrx-loom que lo incluya) o Lemonade. La versión publicada hrx-loom 0.3.0 y Lemonade "no pueden servirlos todavía" según la tarjeta.
- Ajustes de ejecución recomendados: `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed` (pool de memoria fijo).
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp en Strix Halo no se han re-medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/unsloth-Qwen3.5-4B-MTP-loom | ~4B | 40.960 | Loom (`loom-serve`, AMD) | MIT | Runtime en borrador; puertas de corrección sin re-medir |
| unsloth/Qwen3.5-4B-MTP-GGUF | ~4B | no disponible | GGUF / llama.cpp | MIT (heredada) | Checkpoint de origen, sin empaquetar para Loom |
| Qwen3.5-4B (upstream) | ~4B | no disponible | safetensors / transformers | no disponible en la información | Modelo original con soporte de imagen que Loom no expone |

La comparativa se limita al propio linaje del modelo, ya que no se han proporcionado datos de alternativas de otros fabricantes en la misma categoría.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de un commit concreto de loom-port y no son servibles con hrx-loom 0.3.0 ni con Lemonade en su versión publicada; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: todas las puertas de la tarjeta figuran como "not yet re-measured", por lo que no hay garantía verificada de paridad con llama.cpp en tokens greedy, log-probs ni distribución de primer token.
- Tool calling, razonamiento y muestreo sin determinar: no se ha confirmado el comportamiento en bucles de agentes, en modo thinking ni con parámetros de sampling.
- Sin soporte de imagen: aunque el modelo upstream es multimodal, Loom no soporta entrada de imagen en este paquete.
- Concurrencia limitada a 1 petición, lo que descarta escenarios de servidor con múltiples usuarios simultáneos.
- Contexto efectivo de 40.960 tokens, pero con salida limitada a 4.096 tokens por respuesta.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe sin validación.
- Riesgo de alucinación y sesgos: no hay información específica; al ser un modelo de 4B, la tasa de alucinación en tareas factuales es previsiblemente mayor que en modelos de mayor tamaño, pero no se aportan mediciones.
- Licencia MIT en el paquete; el checkpoint base de Unsloth también declara MIT, pero conviene verificar las condiciones del modelo Qwen3.5 original antes de uso comercial.
- Dependencia de hardware AMD gfx1151: no hay soporte documentado para otras GPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-4B-MTP-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.5-4B-MTP-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
