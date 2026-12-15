# loom-draft/MaziyarPanahi-Qwen3-32B-loom

## Resumen

`loom-draft/MaziyarPanahi-Qwen3-32B-loom` es un paquete de despliegue para AMD Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `MaziyarPanahi/Qwen3-32B-GGUF`, en su variante `Q4_K_M`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port`, que traduce el GGUF a programas Loom sin intervención de un LLM en el proceso. No es un modelo entrenado desde cero ni un fine-tune: es un artefacto de portabilidad de inferencia.

El modelo subyacente es Qwen3-32B, un transformer denso de 32.000 millones de parámetros de la familia Qwen3 de Alibaba, en cuantización Q4_K_M. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve` o Lemonade, con 40.960 tokens de contexto por petición, 1 petición concurrente y un máximo de 4.096 tokens de salida según el preset.

Su relevancia es acotada pero específica: permite ejecutar Qwen3-32B en GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395 "Strix Halo") a través del stack Loom/ROCm, una alternativa a llama.cpp en ese hardware. El repositorio tiene 0 descargas y 0 likes, tamaño 0,0 GB y está marcado explícitamente como runtime en borrador (draft), por lo que su madurez de producción es muy limitada en el momento de la publicación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B); empaquetado como programas Loom generados desde GGUF |
| Parámetros totales | 32.000 millones (heredados del modelo base Qwen3-32B) |
| Parámetros activos | no aplicable (modelo denso) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantización | Q4_K_M (única variante incluida) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom`, `weights.loom`, `model.json`, `tokenizer.json`); derivado de GGUF Q4_K_M |

## Arquitectura y entrenamiento

El artefacto no entrena ni modifica pesos: toma el GGUF `Qwen3-32B.Q4_K_M.gguf` del repositorio `MaziyarPanahi/Qwen3-32B-GGUF` (commit `0dd9f2c`) y lo compila a programas Loom mediante `loom-port` (commit `40c6eb6cf9`), construido contra `ROCm/hrx-system` en el commit `4804a0259e` con backports de runtime propios. El resultado son kernels generados (`program/*.loom`) más un fichero de pesos `weights.loom`, acompañados de `model.json`/`model.json.lock` con hashes sha256 verificados por `loom-fetch`.

El modelo subyacente Qwen3-32B es un transformer denso de la familia Qwen3; los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no se documentan en la información disponible. La model card tampoco aporta innovaciones técnicas del modelo base; la única particularidad técnica del paquete es el propio pipeline de portado a Loom y los parámetros de ejecución recomendados (`completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado).

## Capacidades

- Generación de texto conversacional vía API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia: 1 petición simultánea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado" en la model card.
- Sampling (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Decodificación especulativa: no aplicable.
- Capacidades multilingües: no disponibles en la información del paquete (dependen del modelo base Qwen3-32B, no documentadas aquí).

## Casos de uso

- Inferencia local de Qwen3-32B en equipos con AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151): el paquete está pensado para ejecutar el modelo en GPUs AMD integradas de esa plataforma mediante `loom-serve`, sin depender de CUDA.
- Servicio de chat compatible con OpenAI: el endpoint `/v1/chat/completions` permite sustituir clientes existentes que hablan el protocolo de OpenAI sin reescribir el código de integración.
- Evaluación comparativa de runtimes: el paquete incluye puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, entre otras) diseñadas para comparar Loom frente a llama.cpp sobre el mismo GGUF, lo que sirve para validar el stack antes de adoptarlo.
- Procesamiento de documentos largos de hasta ~40k tokens: la ventana de contexto de 40.960 tokens permite resumir o consultar documentos extensos en una sola petición, aunque con una única petición concurrente el throughput será bajo.
- Prototipado de agentes con tool calling: aunque el soporte está marcado como "no determinado", la puerta `agent` de la model card contempla bucles multi-turno de tool calling; conviene validarlo empíricamente antes de usarlo en producción.
- Reproducibilidad de entornos: `model.json.lock` fija los ficheros fuente con sha256 y `REPORT.md` documenta comandos y mediciones, lo que facilita auditar qué se ejecutó y con qué versiones.
- Despliegue vía Lemonade: `lemonade pull loom-draft/MaziyarPanahi-Qwen3-32B-loom` permite instalar el paquete desde el gestor de Lemonade, útil para pruebas rápidas en máquinas de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card tampoco incluye mediciones de rendimiento para Strix Halo: indica literalmente que los resultados de este paquete "no se han vuelto a medir" (not yet re-measured).

Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran todas como "not yet re-measured", es decir, sin evidencia registrada en esta publicación.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia, un GGUF Q4_K_M de 32B ocupa del orden de 19-20 GB de pesos, pero la model card no publica cifras de memoria del paquete Loom.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se documentan otras GPU compatibles.
- Cabe en GPU de consumo: no confirmado; el paquete está orientado a la plataforma Strix Halo, no a GPUs NVIDIA consumer.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`), y `loom-fetch` para descargar el paquete. La model card advierte de que la versión publicada `hrx-loom 0.3.0` y Lemonade aún no pueden servir estos programas: hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp en Strix Halo están pendientes de repetir.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/MaziyarPanahi-Qwen3-32B-loom` | 32B (denso) | 40.960 tokens | Paquete Loom (desde GGUF Q4_K_M) | MIT | Publicado en HF, 0 descargas, runtime en borrador |
| `MaziyarPanahi/Qwen3-32B-GGUF` | 32B (denso) | no disponible en esta ficha | GGUF (incluye Q4_K_M) | MIT (según el paquete derivado) | Modelo base del que se genera este paquete |
| Qwen3-32B original (Alibaba) | 32B (denso) | no disponible en esta ficha | safetensors | no disponible en esta ficha | Referencia de la familia Qwen3 |

La comparativa se limita a estos tres artefactos porque la información proporcionada no incluye datos de otros modelos de la misma categoría. No se dispone de comparación de rendimiento entre ellos en esta ficha.

## Limitaciones y advertencias

- Runtime en borrador: la model card advierte de que `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas todavía; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`. No es un artefacto listo para producción sin trabajo adicional.
- Sin evidencia de corrección: todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, etc.) están sin medir en esta publicación. No hay garantía documentada de que la salida coincida con la de llama.cpp.
- Sin mediciones de rendimiento: los resultados frente a llama.cpp en Strix Halo no se han vuelto a medir.
- Concurrencia limitada a 1 petición: no apto para cargas con múltiples usuarios simultáneos sin escalado horizontal.
- Tool calling, razonamiento y sampling sin determinar: la model card marca estos campos como "not determined", por lo que no se puede asumir su funcionamiento correcto.
- Idiomas no documentados: la información del paquete no lista idiomas soportados; dependen del modelo base y no están verificados aquí.
- Riesgo de alucinación: heredado del modelo base Qwen3-32B; no hay evaluación de fidelidad publicada para este paquete.
- Sesgos: no documentados en la información disponible.
- Licencia MIT declarada en el paquete, pero conviene verificar las condiciones de la licencia del modelo base Qwen3-32B antes de uso comercial, ya que la ficha no las detalla.
- Tamaño del repositorio 0,0 GB y 0 descargas: el artefacto no muestra tracción ni verificación por parte de la comunidad.
- Hardware restringido: el paquete está orientado a gfx1151 (Strix Halo); no hay evidencia de funcionamiento en otras GPU.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Qwen3-32B-loom
- Modelo base GGUF: https://huggingface.co/MaziyarPanahi/Qwen3-32B-GGUF
- Repositorio de Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de búsqueda web devueltos corresponden a Loom (la herramienta de grabación de vídeo de Atlassian) y a la marca de ropa Loom, y no guardan relación con el proyecto AMD Loom; se han descartado por no ser relevantes.
