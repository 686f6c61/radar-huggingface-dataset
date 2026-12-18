# loom-draft/unsloth-Mistral-Small-3.2-24B-Instruct-2506-loom

## Resumen

`loom-draft/unsloth-Mistral-Small-3.2-24B-Instruct-2506-loom` es un paquete de despliegue para el runtime AMD Loom (ecosistema ROCm/hrx-system) del checkpoint GGUF `Mistral-Small-3.2-24B-Instruct-2506-UD-Q4_K_XL.gguf`, derivado del modelo Mistral Small 3.2 24B Instruct 2506 de Mistral AI. No es un modelo nuevo ni un fine-tune: el checkpoint GGUF se mantiene sin modificar y el repositorio aporta programas Loom (`.loom`) generados con la herramienta `loom-port` (commit `c78994a957`) junto a una tarjeta `model.json` y el tokenizador.

El objetivo del paquete es servir Mistral Small 3.2 24B en cuantizacion UD-Q4_K_XL sobre GPUs AMD, concretamente el Ryzen AI Max+ 395 "Strix Halo" (gfx1151), exponiendo una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve` o Lemonade. Es relevante para desarrolladores que quieran ejecutar un modelo instructivo de 24B en hardware AMD integrado sin depender de llama.cpp, aunque el propio autor advierte de que se trata de un runtime en estado borrador (las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo).

El repositorio es experimental y de bajo uso (28 descargas, 0 likes, creado en diciembre de 2026) y no incluye mediciones de rendimiento ni evidencia de gates de correccion para Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Mistral Small 3.2 24B Instruct 2506); paquete de runtime Loom |
| Parametros totales | 24B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como `weights.loom` y programas `.loom`) |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral Small 3.2 24B Instruct 2506 de Mistral AI, un transformer denso de 24.000 millones de parametros en version instructiva. Este repositorio no aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO); esos datos corresponden a la model card original de Mistral, no incluida aqui.

Lo especifico de este paquete es la capa de ejecucion: `loom-port` genera programas `.loom` y kernels a partir del GGUF `UD-Q4_K_XL` de Unsloth, dirigidos al runtime AMD Loom sobre ROCm/hrx-system. El paquete usa un pool de memoria fijo (`--pool_backing=fixed`) y un preset con `max_tokens` de 4.096. No se aplica decodificacion especulativa (marcada como no aplicable) ni modo de razonamiento (no aplicable). La entrada de imagen no esta soportada por Loom, aunque el modelo upstream si la tiene.

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI `/v1/chat/completions`.
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens segun el preset.
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / thinking: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la soporta).
- Audio: no aplicable.
- Multilingue: no disponible (no se documentan idiomas).

## Casos de uso

- Asistente conversacional local en hardware AMD: servir el modelo con `loom-serve` o Lemonade para un chatbot de un solo usuario con hasta 40.960 tokens de contexto, adecuado para escritorio o estacion de trabajo con Strix Halo.
- Procesamiento de documentos largos: el contexto de 40.960 tokens permite resumir o responder preguntas sobre informes extensos en una sola peticion, siempre que la salida quepa en 4.096 tokens.
- Evaluacion de runtimes alternativos: comparar el rendimiento y la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF, usando los gates de correccion (`golden`, `kl`, `compare`) definidos por loom-benchmark.
- Prototipado de integraciones OpenAI-compatible: al exponer `/v1/chat/completions`, se puede conectar a clientes existentes (SDKs de OpenAI, interfaces de chat) sin cambios de codigo, util para pruebas de integracion.
- Desarrollo de kernels y compiladores para AMD: el paquete sirve como caso de prueba real para validar la generacion de codigo de `loom-port` y los backports de ROCm/hrx-system.
- Despliegue en entornos sin GPU NVIDIA: un modelo instructivo de 24B en cuantizacion Q4 ejecutado sobre gfx1151 permite inferencia local en equipos AMD sin depender de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Tampoco hay datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del modelo (24B en Q4_K_XL) se situa en el entorno de 13-15 GB de pesos, mas overhead del runtime y del pool fijo.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- GPU recomendadas: no disponible (el paquete esta orientado a AMD ROCm; no se documentan modelos NVIDIA).
- Cabe en GPU de consumo: si, en GPUs AMD con memoria unificada o dedicada suficiente (Strix Halo), segun el autor.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"` o compilado con Bazel desde el commit `c78994a957` de loom-port) y Lemonade (`lemonade pull`). No se menciona vLLM, llama.cpp ni Ollama como servidores de este paquete.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Mistral-Small-3.2-24B-Instruct-2506-loom` | 24B | 40.960 tokens (preset Loom) | GGUF empaquetado en Loom (`.loom`) | MIT | Borrador, runtime no publicado |
| `unsloth/Mistral-Small-3.2-24B-Instruct-2506-GGUF` | 24B | no disponible en la informacion | GGUF | MIT (heredada) | Publico en Hugging Face |
| Mistral Small 3.2 24B Instruct 2506 (original) | 24B | no disponible en la informacion | safetensors | no disponible en la informacion | Publico en Mistral AI |

No hay datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- Runtime en estado borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit concreto de loom-port.
- Sin evidencia de correccion: ningun gate de loom-benchmark tiene medicion registrada para Strix Halo.
- Sin datos de rendimiento: no hay mediciones de latencia, throughput ni comparativa frente a llama.cpp para este paquete.
- Concurrencia limitada a 1 peticion simultanea, lo que impide uso multiusuario.
- Salida maxima de 4.096 tokens por peticion.
- Sin soporte de imagen en Loom, pese a que el modelo upstream es multimodal.
- Tool calling no verificado ("not determined"), por lo que no se recomienda para flujos de agentes en produccion.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; son los propios del modelo base Mistral Small 3.2.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del checkpoint original de Mistral antes de uso comercial.
- Repositorio con tamano de 0.0 GB reportado y solo 28 descargas: posible inestabilidad o falta de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Mistral-Small-3.2-24B-Instruct-2506-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Mistral-Small-3.2-24B-Instruct-2506-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: las busquedas web devolvieron resultados sobre Loom (herramienta de grabacion de pantalla) y Loom (marca de ropa), sin relacion con este runtime; no se han incluido por no ser relevantes.
