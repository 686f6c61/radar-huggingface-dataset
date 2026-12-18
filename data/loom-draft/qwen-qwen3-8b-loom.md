# loom-draft/Qwen-Qwen3-8B-loom

## Resumen

Qwen-Qwen3-8B-loom es un paquete Loom (programas `.loom` y una tarjeta `model.json`) generado por el autor loom-draft a partir del checkpoint GGUF no modificado Qwen/Qwen3-8B-GGUF, concretamente del fichero `Qwen3-8B-Q4_K_M.gguf`. No es un modelo nuevo ni un fine-tune: es una portabilidad del checkpoint de Qwen3-8B a un formato de ejecucion propio del ecosistema Loom, orientado a GPUs AMD (en concreto Strix Halo, gfx1151) mediante ROCm/hrx-system.

El paquete se ha generado con la herramienta loom-port (commit `c78994a957`), sin intervencion de un LLM en el bucle, y se distribuye como runtime en estado de borrador: la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde el mismo commit de loom-port. La relevancia de esta ficha es acotada: sirve para evaluar la viabilidad de ejecutar Qwen3-8B en hardware AMD Strix Halo con el stack Loom, no para evaluar el modelo Qwen3-8B en si, cuyas capacidades hereda del checkpoint original.

El modelo subyacente es Qwen3-8B, un transformer denso de 8.000 millones de parametros de la familia Qwen3 de Alibaba, cuantizado a Q4_K_M. La tarjeta declara 40.960 tokens de contexto por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida segun el preset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B; el paquete Loom no la redefine) |
| Parametros totales | 8B (modelo base Qwen3-8B); no disponible el desglose exacto en la informacion proporcionada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint incluido: `Qwen3-8B-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Version de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: toma el GGUF `Qwen3-8B-Q4_K_M.gguf` del repositorio Qwen/Qwen3-8B-GGUF (revision `7c41481`) y genera, mediante loom-port, un conjunto de programas `.loom` y un fichero `weights.loom` que reproducen la inferencia sobre el runtime hrx-system de ROCm. La arquitectura efectiva es la del transformer denso de Qwen3-8B; la innovacion tecnica de este paquete es de compilacion y ejecucion (generacion de kernels y programas Loom), no de modelado.

No se dispone de datos sobre el entrenamiento del modelo base en la informacion proporcionada (tokens, composicion del dataset, RLHF/DPO). Tampoco se han publicado en la tarjeta resultados de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`): todas aparecen como "not yet re-measured" para Strix Halo. El paquete se genero con loom-port `c78994a957` contra ROCm/hrx-system `4804a0259e`, con backports de runtime propios.

## Capacidades

- Generacion de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / thinking: estado "not determined"; no hay evidencia registrada.
- Reasoning effort: no aplicable en este paquete.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de rendimiento de Loom en Strix Halo: ejecutar Qwen3-8B Q4_K_M con `loom-serve` y comparar latencia y throughput frente a llama.cpp en el mismo GGUF, usando el flag `completion_spin_ns=4294967295` y `--pool_backing=fixed` para reproducir la configuracion de medida de la tarjeta.
- Prototipado de servicios de chat locales en AMD: levantar un endpoint compatible con OpenAI en `127.0.0.1:8080` y consumirlo desde clientes existentes sin adaptar el codigo, gracias al contrato `/v1/chat/completions`.
- Procesamiento de documentos largos en local: aprovechar la ventana de 40.960 tokens para resumir, extraer informacion o responder preguntas sobre contratos, informes o codigo fuente en una sola peticion.
- Asistencia de programacion en estaciones de trabajo con GPU AMD: usar el modelo como copiloto local para explicar codigo, generar fragmentos y redactar tests, siempre que se valide el comportamiento de muestreo (no determinado en la tarjeta).
- Banco de pruebas de kernels y runtime: emplear las puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) para validar la fidelidad de Loom frente a la referencia de llama.cpp sobre el mismo GGUF.
- Integracion en pipelines de evaluacion de modelos: servir el modelo en una unica instancia con concurrencia 1 para generar respuestas deterministas (T=0) y compararlas token a token con la referencia.
- Demostraciones de inferencia en hardware de consumo AMD: desplegar el paquete en un equipo con Ryzen AI Max+ 395 para mostrar inferencia local sin GPU dedicada NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de correccion figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia medidos para este paquete.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 8B, por lo que el peso en memoria ronda los 5 GB, a lo que hay que sumar la cache KV para hasta 40.960 tokens de contexto.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada en la tarjeta.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado contra ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), con descarga mediante `loom-fetch huggingface:loom-draft/Qwen-Qwen3-8B-loom:chat --output=Qwen3-8B`; tambien `lemonade pull loom-draft/Qwen-Qwen3-8B-loom`, aunque la tarjeta advierte de que Lemonade y hrx-loom 0.3.0 publicados no pueden servirlo todavia y hay que compilar `loom-serve` desde el commit de loom-port.
- Flags recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no se han re-medido en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-Qwen3-8B-loom (este) | 8B | 40.960 tokens | Loom (`.loom`, `weights.loom`) | MIT | Runtime en borrador; solo Strix Halo; sin puertas de correccion medidas |
| Qwen/Qwen3-8B-GGUF | 8B | no disponible en la informacion proporcionada | GGUF | no disponible en la informacion proporcionada | Checkpoint de origen, ejecutable con llama.cpp |
| Qwen3-8B en llama.cpp | 8B | no disponible en la informacion proporcionada | GGUF | no disponible en la informacion proporcionada | Referencia de comparacion usada por las puertas de Loom |

No se dispone en la informacion proporcionada de datos de otros modelos comparables (parametros, contexto, rendimiento o licencia) mas alla del propio checkpoint de origen.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `c78994a957` contra ROCm/hrx-system `4804a0259e`; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos sin compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo; no hay garantia registrada de que la salida coincida con llama.cpp.
- Tool calling, razonamiento y muestreo sin determinar: la tarjeta marca estas capacidades como "not determined", por lo que no deben asumirse en produccion sin validacion previa.
- Concurrencia limitada a 1 peticion simultanea; no apto para cargas con paralelismo sin escalar instancias.
- Salida maxima de 4.096 tokens por peticion, inferior al contexto total de 40.960 tokens.
- Plataforma unica: solo se menciona AMD Strix Halo (gfx1151); no hay datos de funcionamiento en otras GPU.
- Idiomas soportados no disponibles en la informacion proporcionada; no se puede confirmar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la tarjeta; son los inherentes al modelo base Qwen3-8B.
- Licencia MIT declarada en la tarjeta; el repositorio de origen Qwen/Qwen3-8B-GGUF no incluye licencia en la informacion proporcionada, por lo que conviene verificar la licencia del checkpoint base antes de uso comercial.
- Repositorio de 0.0 GB y solo 49 descargas: paquete muy reciente (creado el 2026-12-15) y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-8B-loom
- Checkpoint base: https://huggingface.co/Qwen/Qwen3-8B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
