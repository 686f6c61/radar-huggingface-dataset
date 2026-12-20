# loom-draft/aimeri-Qwen4-35B-A3B-heretic-uncensored-loom

## Resumen

`loom-draft/aimeri-Qwen4-35B-A3B-heretic-uncensored-loom` es un paquete de despliegue para AMD Loom (`.loom` programs más una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `aimeri/Qwen4-35B-A3B-heretic-uncensored-GGUF`, en su variante `Q4_K_M`. El paquete lo genera la herramienta `loom-port` (commit `85a695125d`), sin intervención de un LLM en el proceso, y está orientado a ejecutarse sobre hardware AMD Strix Halo mediante el stack ROCm/hrx-system.

El modelo subyacente es un Qwen4 de tipo MoE con 35B parámetros totales y 3B activos (según la nomenclatura A3B del identificador), afinado por el usuario `aimeri` sobre una variante "heretic-uncensored", es decir, con las restricciones de rechazo reducidas respecto al modelo original. El interés del repositorio no reside en el modelo en sí, sino en que constituye un runtime alternativo a llama.cpp para GPUs AMD de memoria unificada, con mejoras de decodificación de entre el 13 % y el 20 % en los benchmarks publicados.

Se trata de un paquete en estado de borrador ("draft runtime"): la versión publicada de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo, y es necesario compilar `loom-serve` desde el mismo commit de `loom-port`. El repositorio tiene 136 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura A3B del modelo base); detalles internos no disponibles |
| Parámetros totales | 35B (según identificador del modelo base) |
| Parámetros activos | 3B (según identificador del modelo base) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset de Loom) |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base es un Qwen4 de arquitectura MoE con 35B parámetros totales y 3B activos, según la convención de nombres `35B-A3B`. No se dispone de información sobre el número de expertos, la dimensión de las capas, el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicaron técnicas de RLHF o DPO. El sufijo "heretic-uncensored" indica un afinado orientado a eliminar o reducir los mecanismos de rechazo del modelo original, pero no se documenta el método concreto empleado.

El paquete Loom en sí no modifica los pesos: contiene programas `.loom` generados automáticamente por `loom-port` a partir del GGUF `Qwen4-35B-A3B-heretic-uncensored-Q4_K_M.gguf`, junto con una tarjeta `model.json`. La innovación técnica relevante está en el runtime: Loom implementa kernels propios para AMD GPU con espera activa de finalización (`completion_spin_ns=4294967295`) y pool de memoria de asignación fija (`--pool_backing=fixed`). No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición.
- Límite de 4.096 tokens de salida por defecto (preset `max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling: no determinado en la documentación del paquete.
- Razonamiento / modo thinking: no determinado.
- Reasoning effort: no determinado.
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta.
- Entrada/salida de audio: no aplicable.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de runtimes alternativos en AMD Strix Halo: el paquete permite medir el rendimiento de Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones, útil para decidir qué motor desplegar en hardware AMD de memoria unificada.
- Asistente conversacional local en estaciones de trabajo AMD: con 40.960 tokens de contexto y una API compatible con OpenAI, se puede integrar en herramientas de chat local sin depender de servicios en la nube.
- Procesamiento de documentos largos en local: el contexto de 40k tokens permite resumir o analizar documentos extensos en una sola petición, aunque el prefill es entre un 82 % y un 85 % más lento que llama.cpp según los benchmarks publicados.
- Generación de texto con restricciones de contenido reducidas: el afinado "uncensored" lo hace adecuado para casos donde el modelo original rechaza peticiones legítimas, como análisis de contenido sensible en investigación.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede sustituir un backend remoto por este servidor local sin reescribir el cliente.
- Experimentación con cuantización Q4_K_M en GPUs AMD: el paquete sirve como referencia reproducible para comparar la calidad de la cuantización Q4_K_M frente a otros formatos en el mismo hardware.

## Benchmarks y rendimiento

Benchmarks medidos en AMD DevLab Dispatch Strix Halo a 85 W de límite de potencia, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y las mismas peticiones:

| Métrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 52,9 | +13 % |
| Decode tok/s, contexto 2k | 52,0 | +13 % |
| Decode tok/s, contexto 32k | 51,6 | +20 % |
| Prefill tok/s, documento 1k | 169,7 | -82 % |
| Prefill tok/s, documento 2k | 168,9 | -84 % |
| Prefill tok/s, documento 8k | 167,4 | -85 % |
| Prefill tok/s, documento 16k | 166,4 | -84 % |
| Prefill tok/s, documento 32k | 165,6 | -84 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología: mediana de 3 sesiones (cada sesión, mediana de sus muestras: 4 muestras para `decode_2k`, 1 muestra para el resto). Loom se sirve con el preset del paquete y espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medido el 2026-12-19 en un runner AMD Strix Halo X2-LA03-S01-D05 con Linux, hrx-loom `loom-serve` de loom-port `85a695125d` (hrx-system `cffb8e5`). Los runners varían entre sesiones. El roofline no se calculó.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo de 35B en Q4_K_M requiere del orden de 20 GB de memoria, pero el paquete no publica una cifra oficial.
- GPU objetivo: AMD Strix Halo (memoria unificada), según los benchmarks del autor.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/aimeri-Qwen4-35B-A3B-heretic-uncensored-loom`), o `loom-serve` instalado con `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`. La versión publicada de hrx-loom 0.3.0 no sirve estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port con Bazel.
- Latencia y throughput: 52,9 tok/s de decode en prompt corto y 51,6 tok/s a 32k de contexto; prefill de 165,6 a 169,7 tok/s según longitud del documento (Strix Halo a 85 W).
- Concurrencia: 1 petición simultánea.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom) | llama.cpp ROCm b1412 | Modelo base GGUF (aimeri) |
|---|---|---|---|
| Parámetros | 35B totales / 3B activos | 35B totales / 3B activos | 35B totales / 3B activos |
| Contexto | 40.960 tokens | 65.536 tokens (configurado en benchmark) | no disponible |
| Decode (prompt corto) | 52,9 tok/s | ~46,8 tok/s (inferido del +13 %) | no disponible |
| Prefill (1k) | 169,7 tok/s | ~943 tok/s (inferido del -82 %) | no disponible |
| Licencia | MIT | MIT (llama.cpp) | MIT |
| Disponibilidad | Borrador, requiere compilar `loom-serve` | Estable | Publicado en Hugging Face |

No se han publicado comparativas con otros modelos de la misma categoría (por ejemplo, otros MoE de 30-40B) en la información disponible.

## Limitaciones y advertencias

- Estado de borrador: los programas `.loom` no funcionan con hrx-loom 0.3.0 publicado ni con Lemonade sin compilar `loom-serve` desde el commit `85a695125d` de loom-port, lo que añade fricción al despliegue.
- Prefill entre un 82 % y un 85 % más lento que llama.cpp: inadecuado para cargas con documentos largos o prompts extensos.
- Concurrencia limitada a 1 petición simultánea: no apto para servicios con múltiples usuarios concurrentes.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream sí la soporta.
- Tool calling, razonamiento y reasoning effort sin determinar en la documentación.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la tarjeta, por lo que no hay verificación publicada de que la salida coincida con la de llama.cpp.
- El sufijo "heretic-uncensored" implica un afinado que reduce los rechazos del modelo original; el comportamiento resultante en contenido sensible no está documentado y debe evaluarse antes de usar en producción.
- Sin información sobre idiomas soportados ni sobre sesgos conocidos.
- Licencia MIT: permite uso comercial, pero el modelo base y el afinado "uncensored" pueden estar sujetos a condiciones adicionales no reflejadas en la tarjeta.
- Los benchmarks se midieron en runners que varían entre sesiones y con un único backend válido en algunas filas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/aimeri-Qwen4-35B-A3B-heretic-uncensored-loom
- Modelo base GGUF: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic-uncensored-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50524678240
