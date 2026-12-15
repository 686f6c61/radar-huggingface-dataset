# loom-draft/mradermacher-Huihui-Qwen3.5-2B-abliterated-loom

## Resumen

Este repositorio no contiene un modelo entrenado de forma independiente, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Huihui-Qwen3.5-2B-abliterated.Q4_K_M.gguf` publicado por mradermacher. El modelo subyacente es una variante "abliterated" de Qwen3.5-2B, es decir, una versión de 2.000 millones de parámetros de la familia Qwen3.5 a la que se ha aplicado una técnica de ablación de direcciones de rechazo para reducir las negativas del modelo. El paquete lo publica la organización loom-draft y está pensado para ejecutarse sobre la pila de runtime Loom de AMD (hrx-loom / loom-serve), orientada a GPUs AMD como la Strix Halo (gfx1151).

La relevancia de este artefacto es de infraestructura más que de investigación: demuestra el flujo de portado automático de un GGUF de llama.cpp a programas Loom mediante la herramienta `loom-port`, sin intervención de un LLM en el bucle. Es un borrador de runtime ("draft runtime") con la mayoría de las puertas de corrección sin volver a medir, por lo que su interés principal es para desarrolladores que quieran evaluar el ecosistema Loom en hardware AMD. El repositorio ocupa 0,0 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, derivada de Qwen3.5-2B); detalles internos no disponibles |
| Parametros totales | 2B (según el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa pesos `weights.loom` generados a partir de ese GGUF |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y formato propietario Loom (`weights.loom`, `program/*.loom`) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Modelo base | mradermacher/Huihui-Qwen3.5-2B-abliterated-GGUF |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-2B, un transformer de 2.000 millones de parámetros de la familia Qwen3.5 de Alibaba. Sobre esa base, el autor original (huihui-ai) aplicó una modificación "abliterated": una ablación de la dirección de rechazo en los pesos para eliminar el comportamiento de negativa ante peticiones sensibles, técnica habitual en la comunidad para producir variantes sin filtros de seguridad. mradermacher convirtió posteriormente el resultado a GGUF en cuantización Q4_K_M.

El repositorio de loom-draft no entrena ni ajusta el modelo: genera programas `.loom` con `loom-port` (commit `40c6eb6cf9`) contra ROCm/hrx-system (`4804a0259e`) y los empaqueta junto al tokenizador, `llm_config.json` e `info.json`. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo original. Tampoco se documentan innovaciones técnicas propias del paquete más allá de la compilación de kernels y el runtime de ejecución en GPUs AMD.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición y salida de hasta 4.096 tokens.
- Tool calling: estado "no determinado" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "no determinado"; el paquete no declara soporte de etiquetas think.
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta según la tarjeta.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingües: no disponibles en la información proporcionada.
- Concurrencia: una única petición simultánea.

## Casos de uso

- Evaluación del runtime Loom en hardware AMD: el paquete sirve para probar `loom-serve` y el flujo `loom-fetch` en una GPU Strix Halo (gfx1151), comparando la salida frente a llama.cpp con el mismo GGUF.
- Chat local de propósito general en equipos con GPU AMD: con 2B parámetros en Q4_K_M y 40.960 tokens de contexto, permite conversaciones multi-turno largas en una máquina de escritorio con memoria unificada.
- Prototipado de asistentes sin filtros de contenido: al ser una variante abliterated, encaja en proyectos de investigación sobre comportamiento de rechazo y seguridad de modelos, no en despliegues con requisitos de moderación.
- Integración vía API OpenAI-compatible: cualquier cliente que hable `/v1/chat/completions` puede apuntar a `http://127.0.0.1:8080` para sustituir a un servicio en la nube en pruebas de integración.
- Banco de pruebas de cuantización: comparar Q4_K_M en Loom frente a llama.cpp permite medir divergencias de tokens y log-probs (puertas `golden`, `compare`, `kl`) en documentos de 1k a 32k tokens.
- Generación de texto en entornos con restricciones de memoria: 2B parámetros en Q4_K_M ocupa del orden de 1,5 GB de pesos, adecuado para GPUs integradas o sistemas con poca VRAM dedicada.
- Experimentación con portado automático de modelos: útil para quien quiera reproducir el pipeline `loom-port` sobre otros GGUF y validar las puertas de corrección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: del orden de 1,5-2 GB para los pesos en Q4_K_M, más overhead de contexto para 40.960 tokens (el KV cache a esa longitud puede añadir varios GB según la configuración).
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se mencionan otras GPU.
- GPU consumer: cabe en GPUs con 4 GB o más de VRAM, pero el runtime Loom solo está documentado para AMD gfx1151; no hay soporte declarado para NVIDIA ni para ROCm en otras arquitecturas.
- Despliegue: `loom-serve` (instalación vía `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/mradermacher-Huihui-Qwen3.5-2B-abliterated-loom`). La tarjeta advierte de que la versión publicada hrx-loom 0.3.0 y Lemonade aún no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port con Bazel.
- Opciones de llama.cpp, vLLM, Ollama o TGI: no aplicables a este paquete; para ellas habría que usar el GGUF original de mradermacher.
- Latencia y throughput: no disponibles (sin mediciones registradas).
- Ajustes recomendados: `completion_spin_ns=4294967295` para espera activa de finalizaciones GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/mradermacher-Huihui-Qwen3.5-2B-abliterated-loom | 2B | 40.960 tokens (preset Loom) | Loom (`weights.loom`, `program/*.loom`) | MIT | Borrador de runtime, puertas sin medir, solo AMD gfx1151 |
| mradermacher/Huihui-Qwen3.5-2B-abliterated-GGUF | 2B | no disponible | GGUF (Q4_K_M y otras) | MIT | Checkpoint de origen, ejecutable con llama.cpp |
| huihui-ai/Huihui-Qwen3.5-2B-abliterated | 2B | no disponible | safetensors (presumible) | MIT | Modelo original abliterated, referencia para el GGUF |
| Qwen3.5-2B (modelo oficial) | 2B | no disponible | safetensors | no disponible en la información | Base sin ablación, con filtros de seguridad |

La comparativa se limita a la cadena de derivación del propio modelo; no se dispone de datos de rendimiento para confrontarlo con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Variante abliterated: la ablación de la dirección de rechazo elimina parte de los mecanismos de seguridad del modelo original; no es apta para aplicaciones donde se requiera moderación de contenido.
- Riesgo de alucinación: inherente a un modelo de 2B parámetros; no hay evaluaciones publicadas que lo cuantifiquen.
- Runtime en estado de borrador: hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde un commit concreto de loom-port.
- Puertas de corrección sin evidencia: todas las puertas (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) figuran como no medidas, por lo que no hay garantía de equivalencia con llama.cpp.
- Tool calling y modo thinking sin determinar: no se debe asumir su funcionamiento en producción.
- Visión no soportada por Loom aunque el modelo upstream sí la tenga: la entrada de imagen no está disponible en este paquete.
- Concurrencia limitada a una petición simultánea: no apto para servir cargas con múltiples usuarios en paralelo.
- Hardware restringido: documentado solo para AMD Strix Halo (gfx1151); sin soporte declarado en NVIDIA u otras GPUs AMD.
- Idiomas soportados no documentados: no se puede confirmar el comportamiento multilingüe.
- Licencia MIT: permisiva para uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.
- Repositorio sin actividad: 0 descargas y 0 "likes" en el momento de la consulta; no hay comunidad que haya validado el paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3.5-2B-abliterated-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Huihui-Qwen3.5-2B-abliterated-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
