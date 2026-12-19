# loom-draft/DavidAU-Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-V2.0-50x-NEO-loom

## Resumen

Este repositorio no contiene un modelo de lenguaje en el sentido habitual, sino un paquete de ejecución en formato Loom (`.loom` y `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-V2.0-50x-NEO-GGUF`, en su cuantización Q8_0. El paquete está orientado a la ejecución del modelo sobre la APU AMD Ryzen AI Max+ 395 "Strix Halo" (arquitectura gfx1151) mediante el runtime `hrx-loom`, con una API compatible con OpenAI en `/v1/chat/completions`. El autor del repositorio es `loom-draft`, y la licencia declarada es MIT.

El interés del paquete es de infraestructura más que de modelado: permite servir un modelo de aproximadamente 27.000 millones de parámetros en hardware AMD de consumo y gama alta integrada, sin depender de llama.cpp como backend. El modelo subyacente es un fine-tune de Qwen3.8-27B, de nombre comercial "Ultimate-Heretic-Uncensored-Turbo-Brilliance-V2.0-50x-NEO", orientado a generación sin censura y con capacidad de visión en su versión original.

El estado del repositorio es de borrador: el propio autor advierte de que los programas se generaron con un commit concreto de `loom-port` y que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlos. Además, el repositorio tiene 0 descargas, 0 likes y un tamaño declarado de 0,0 GB, y las mediciones de rendimiento y las puertas de corrección para Strix Halo figuran como "no re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B; arquitectura exacta no disponible) |
| Parametros totales | ~27B (deducido del nombre del checkpoint; no confirmado en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (según la tabla de características del paquete) |
| Tipos de cuantizacion | Q8_0 en el GGUF de origen; el paquete Loom incluye `weights.loom` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom`, `weights.loom`, `model.json`) generado desde GGUF Q8_0 |
| Modelo base | DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-V2.0-50x-NEO-GGUF |
| Concurrencia | 1 petición concurrente |
| Máximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Runtime | hrx-loom (commit `cffb8e5e85`), generado con loom-port `85a695125d` |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: es una recompilación del GGUF Q8_0 a programas Loom generados automáticamente por `loom-port`, sin intervención de un LLM en el bucle ("the generator alone, no LLM in the loop"). Los ficheros incluidos son `model.json` y `model.json.lock` (tarjeta y ficheros fuente fijados con verificación sha256 por `loom-fetch`), `program/*.loom` y `weights.loom` (programas y pesos generados), `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`.

La arquitectura del modelo subyacente corresponde a la familia Qwen3.8-27B, un transformer denso de aproximadamente 27.000 millones de parámetros, según la denominación del checkpoint. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el fine-tune de DavidAU. Tampoco se documenta ninguna innovación técnica del modelo original en la información proporcionada. La decodificación especulativa figura como "not applicable" en el paquete Loom.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Capacidad de visión: el modelo original la tiene, pero el paquete Loom la marca como no soportada (`image input: ❌ not supported by Loom (the upstream model has it)`).
- Tool calling / function calling: estado "not determined" en la tabla de características del paquete.
- Razonamiento / modo thinking: estado "not determined"; el esfuerzo de razonamiento también figura como "not determined".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined" en el paquete.
- Entrada y salida de audio: no aplicable.
- Concurrencia: 1 petición simultánea.
- Salida máxima: 4.096 tokens según el preset.

## Casos de uso

- Servicio local de chat sobre Strix Halo: el paquete está pensado para ejecutarse en una APU AMD Ryzen AI Max+ 395 con `loom-serve`, exponiendo un endpoint compatible con OpenAI en `127.0.0.1:8080`, lo que permite integrarlo en clientes que ya hablan el protocolo de OpenAI sin cambios de código.
- Evaluación de runtimes alternativos a llama.cpp: el paquete incluye un conjunto de puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) diseñadas para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, lo que lo convierte en material de banco de pruebas para desarrolladores de runtimes.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, el modelo puede resumir o analizar contratos, informes o expedientes completos en una sola pasada, siempre que el caso de uso no requiera más de 4.096 tokens de salida.
- Generación de texto sin filtros de contenido: el checkpoint subyacente está etiquetado como "Uncensored" y "Heretic", por lo que encaja en escenarios de escritura creativa o investigación que requieran menor rechazo de peticiones, con las advertencias legales y éticas correspondientes.
- Prototipado de agentes con contexto largo: aunque el soporte de tool calling y de modo thinking figura como "not determined", el contexto de 40k tokens permite mantener historiales de conversación extensos en experimentos de razonamiento multi-paso, a validar antes de usar en producción.
- Investigación sobre cuantización y fidelidad numérica: la puerta `kl` compara las probabilidades de siguiente palabra de Loom con una ejecución en f32 del mismo GGUF, lo que resulta útil para estudiar la degradación introducida por Q8_0 y por el backend.
- Despliegue en entornos con hardware AMD integrado: al no requerir GPU dedicada y apoyarse en el backend ROCm/hrx-system, el paquete abre la posibilidad de servir un modelo de ~27B en equipos con memoria unificada, un escenario poco cubierto por los runtimes habituales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de corrección figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con ~27B parámetros en Q8_0, el peso ronda los 27-29 GB, lo que exige memoria unificada o VRAM de al menos ese orden; el paquete está orientado a Strix Halo, que dispone de memoria unificada de gran capacidad.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con backend ROCm/hrx-system.
- Compatibilidad con GPU consumer: no se documenta soporte para RTX 4090, A100, H100 ni otras GPU; el paquete está generado específicamente para el backend AMD `amdgpu://`.
- Opciones de despliegue: `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`; instalación vía `pipx install "hrx-loom[hf]==0.3.0"` y descarga con `loom-fetch`; también mediante Lemonade (`lemonade pull ...`), aunque el autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aún no pueden servir estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Latencia y throughput: no disponibles; las mediciones para Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (loom-draft, Qwen3.8-27B ... V2.0-50x-NEO-loom) | ~27B | 40.960 tokens | Loom (.loom) | MIT | Borrador; solo backend AMD Loom; 0 descargas |
| DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-V2.0-50x-NEO-GGUF | ~27B | no disponible | GGUF (Q8_0 y otras) | MIT (según el paquete) | Modelo base del que se genera este paquete; ejecutable con llama.cpp |
| Qwen3.8-27B (modelo original de la familia) | ~27B | no disponible | safetensors / GGUF | no disponible | Referencia de la familia; sin datos de benchmark en la información |

No se dispone de datos de rendimiento comparado entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con un commit concreto de `loom-port` (`85a695125d`) y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" para Strix Halo, por lo que no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking, esfuerzo de razonamiento y muestreo están marcados como "not determined"; no deben asumirse en producción.
- Visión no soportada: aunque el modelo original tiene capacidad de imagen, Loom no la soporta en este paquete.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens, lo que restringe su uso en servicios con carga concurrente.
- Modelo subyacente "uncensored": el checkpoint base está orientado a reducir rechazos, con los riesgos de contenido inapropiado, sesgos y alucinaciones que ello implica; no se documentan evaluaciones de sesgo ni de seguridad.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingüe.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base y del checkpoint de DavidAU no se detalla en la información proporcionada; conviene verificarla antes de uso comercial.
- Repositorio con 0 descargas y 0 likes, tamaño declarado de 0,0 GB y creado/actualizado en 2026-12-19: madurez y mantenimiento no contrastados.
- Dependencia de hardware específico (AMD Strix Halo / gfx1151) y de ROCm; no hay soporte documentado para GPU NVIDIA ni para CPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/DavidAU-Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-V2.0-50x-NEO-loom
- Modelo base GGUF: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-V2.0-50x-NEO-GGUF
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: las búsquedas web devolvieron resultados sobre Loom (loom.com, loom.fr), la herramienta de grabación de vídeo y la marca de ropa, sin relación con este paquete de modelos.
