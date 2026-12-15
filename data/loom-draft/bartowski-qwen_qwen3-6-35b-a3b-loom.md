# loom-draft/bartowski-Qwen_Qwen3.6-35B-A3B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3.6-35B-A3B-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen_Qwen3.6-35B-A3B-Q4_K_M.gguf` de bartowski, derivado del modelo Qwen3.6-35B-A3B de Qwen. No es un modelo entrenado desde cero: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json`, generada con la herramienta `loom-port` (commit `40c6eb6cf9`) sin intervención de un LLM en el bucle.

El interés de este repositorio es de infraestructura más que de modelado: permite servir el modelo Qwen3.6-35B-A3B (arquitectura MoE con 35B parámetros totales y 3B activos, según el nombre del checkpoint) sobre GPUs AMD mediante Loom, con una API compatible con OpenAI en `/v1/chat/completions`. Está orientado a hardware AMD Strix Halo (gfx1151, Ryzen AI Max+ 395), un segmento donde el soporte de inferencia de modelos grandes es más limitado que en CUDA.

Se trata de un paquete en estado de borrador: el propio autor advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo, y que las mediciones de rendimiento y las puertas de corrección para Strix Halo aún no se han vuelto a medir. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la información proporcionada (el nombre del checkpoint indica MoE: 35B totales, 3B activos) |
| Parametros totales | 35B (según el nombre del checkpoint) |
| Parametros activos | 3B (según el nombre del checkpoint) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` (`program/*.loom`, `weights.loom`) generados a partir de GGUF Q4_K_M; incluye `tokenizer.json`, `llm_config.json`, `model.json` |

## Arquitectura y entrenamiento

El repositorio no contiene información sobre el entrenamiento del modelo subyacente. Lo que describe es el proceso de portado: `loom-port` genera programas Loom (`.loom`) y un fichero de pesos (`weights.loom`) a partir del GGUF `Qwen_Qwen3.6-35B-A3B-Q4_K_M.gguf` de bartowski, fijado al commit `5c2410d`. El paquete se construyó contra ROCm/hrx-system en el commit `4804a0259e` con backports de runtime de loom-port.

Los programas generados se ejecutan en `loom-serve` con opciones específicas: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). El esquema de la tarjeta es `loom-card/3` y el generador de tarjeta es la versión `7742274`.

## Capacidades

- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Contexto de 40.960 tokens por petición, con 4.096 tokens máximos de salida (preset `max_tokens`).
- Concurrencia: 1 petición simultánea.
- Tool calling: estado "no determinado" en la tarjeta.
- Razonamiento / modo thinking: estado "no determinado"; "reasoning effort" no aplica.
- Decodificación especulativa: no aplica en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la tiene.
- Entrada/salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.
- Multilingüismo: no hay información en la tarjeta.

## Casos de uso

- Despliegue de un modelo MoE de 35B en GPUs AMD Strix Halo: el paquete está pensado para servir el checkpoint Q4_K_M sobre gfx1151 mediante `loom-serve` o Lemonade, cubriendo un escenario donde las alternativas CUDA (vLLM, TGI) no son directamente aplicables.
- Integración en pipelines con interfaz OpenAI: el endpoint `/v1/chat/completions` permite sustituir un backend CUDA por Loom sin reescribir el cliente, útil en entornos de desarrollo con hardware AMD.
- Experimentación con cuantización Q4_K_M en memoria unificada: al ser un MoE con 3B activos, el coste por token es bajo frente a un denso de 35B, lo que encaja con el ancho de banda de memoria de Strix Halo.
- Evaluación comparativa de runtimes: el repositorio incluye puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, `decision`) diseñadas para comparar Loom contra llama.cpp sobre el mismo GGUF, lo que sirve para validar la fidelidad numérica del port.
- Pruebas de chat de un solo turno o conversaciones cortas: con 40.960 tokens de contexto y 4.096 de salida, es adecuado para asistencia conversacional básica, aunque la concurrencia de 1 limita su uso en producción multiusuario.
- Reproducción de resultados de llama.cpp: las puertas `golden` y `compare` permiten verificar token a token que la salida codiciosa coincide con la referencia de llama.cpp, útil para auditar la implementación de kernels.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La tarjeta indica explícitamente que "the results for this package are not yet re-measured" en Strix Halo (gfx1151), y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay cifras de latencia ni de throughput.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No hay datos para otras GPU.
- VRAM estimada: no disponible en la información proporcionada. El checkpoint es Q4_K_M de un MoE de 35B totales, pero la tarjeta no publica cifras de memoria.
- Cabe en GPU de consumo: no confirmado; Strix Halo es un SoC con memoria unificada, no una GPU discreta.
- Opciones de despliegue: `loom-serve` (instalable con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/bartowski-Qwen_Qwen3.6-35B-A3B-loom`), con la salvedad de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavía; hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos o runtimes. El único punto de comparación mencionado es llama.cpp, que se usa como referencia de corrección (salida codiciosa y log-probs top-5), pero sin cifras publicadas en esta tarjeta.

## Limitaciones y advertencias

- Estado de borrador: el autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de loom-port.
- Sin mediciones: todas las puertas de corrección y el rendimiento en Strix Halo figuran como "not yet re-measured"; no hay evidencia registrada de que el port sea correcto ni rápido.
- Concurrencia limitada a 1 petición simultánea, lo que descarta cargas multiusuario.
- Contexto limitado a 40.960 tokens por petición y salida máxima de 4.096 tokens, por debajo de lo que el modelo subyacente podría soportar en otros runtimes.
- Sin soporte de imagen en Loom, aunque el modelo original sí la tiene.
- Tool calling y modo thinking sin determinar: no se puede asumir que funcionen en producción.
- El uso de `completion_spin_ns=4294967295` consume CPU mientras hay trabajo en GPU en vuelo.
- Licencia MIT declarada en la tarjeta; conviene verificar las condiciones del checkpoint original de bartowski y del modelo Qwen subyacente antes de uso comercial.
- Sesgos y riesgo de alucinación: no hay información específica en la tarjeta; son los propios del modelo Qwen3.6-35B-A3B subyacente, no documentados aquí.
- Idiomas soportados: no disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3.6-35B-A3B-loom
- Checkpoint GGUF de origen: https://huggingface.co/bartowski/Qwen_Qwen3.6-35B-A3B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
