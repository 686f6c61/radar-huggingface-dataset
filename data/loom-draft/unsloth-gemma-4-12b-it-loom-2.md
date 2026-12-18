# loom-draft/unsloth-gemma-4-12b-it-loom

## Resumen

`loom-draft/unsloth-gemma-4-12b-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/gemma-4-12b-it-GGUF`, en concreto la cuantizacion `gemma-4-12b-it-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (sin ningun LLM en el bucle), apuntando al stack `ROCm/hrx-system` para ejecutar el modelo sobre GPUs AMD, en particular el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El interes practico es que ofrece una via de inferencia nativa en Loom para un modelo de la familia Gemma 4 de 12B en cuantizacion Q4_K_XL, con API compatible con OpenAI (`/v1/chat/completions`), ventana de contexto de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida. No obstante, es un runtime en estado de borrador: los programas proceden de un commit concreto de `loom-port` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4, 12B) |
| Parametros totales | 12B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `weights.loom`) |

## Arquitectura y entrenamiento

La ficha no describe la arquitectura interna del modelo base: se trata de un paquete de conversion/portado, no de un modelo entrenado por el autor. El checkpoint de origen es `unsloth/gemma-4-12b-it-GGUF` (commit `fc034cf`), cuantizado en `UD-Q4_K_XL`, y los programas Loom se han generado con `loom-port` (`c78994a957`) contra `ROCm/hrx-system` (`4804a0259e`), con backports de runtime propios de `loom-port`. El proceso es puramente de generacion de kernels y metadatos: la model card indica explicitamente que se uso "the generator alone, no LLM in the loop".

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO, porque el autor no entrena el modelo. Tampoco se documentan innovaciones como decodificacion especulativa: la tabla de caracteristicas marca la decodificacion especulativa como "no aplicable".

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion y limite de 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; el "reasoning effort" se marca como no aplicable.
- Entrada de imagen: no soportada por Loom (aunque el modelo upstream si la tiene).
- Entrada/salida de audio: no soportada por Loom (aunque el modelo upstream si la tiene).
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Asistente conversacional local sobre APU AMD Strix Halo: el paquete expone un endpoint `/v1/chat/completions` con 40.960 tokens de contexto, adecuado para ejecutar un asistente de texto en una maquina Ryzen AI Max+ 395 sin GPU dedicada.
- Prototipado de aplicaciones compatibles con OpenAI: al hablar el mismo protocolo que la API de OpenAI, se puede apuntar un cliente existente a `http://127.0.0.1:8080/v1/chat/completions` cambiando solo la URL base.
- Procesado de documentos largos de hasta ~40k tokens: resumenes, extraccion de entidades o preguntas sobre contratos e informes que quepan en la ventana de contexto.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye gates de correccion (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, etc.) pensados para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Entorno de desarrollo para contribuir a `hrx-system`/`loom-port`: util para quien quiera validar kernels generados para gfx1151 antes de que se publiquen en una release estable.
- Despliegue en Lemonade una vez actualizado el runtime: la model card documenta `lemonade pull loom-draft/unsloth-gemma-4-12b-it-loom` como via de instalacion prevista, aunque hoy requiere una version de hrx-loom que incluya el commit referenciado.
- Generacion de codigo y texto en local con cuantizacion Q4_K_XL: el modelo base es un instruct de 12B, por lo que es util para tareas de generacion y reescritura de codigo en un equipo de desarrollo con hardware AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones para Strix Halo (gfx1151) "are not yet re-measured" y que todos los gates de correccion aparecen como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un GGUF de 12B en cuantizacion UD-Q4_K_XL, lo que en la practica ronda los 7-8 GB de pesos, pero el paquete no publica la cifra.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun los tags (`strix-halo`) y la seccion de rendimiento.
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado a AMD via ROCm/hrx-system y no se mencionan NVIDIA ni Apple.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), o Lemonade (`lemonade pull ...`), con la salvedad de que las versiones publicadas actualmente no sirven estos programas y hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Latencia y throughput: no disponibles; la model card indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo no se han vuelto a medir.
- Opciones de despliegue adicionales (vLLM, llama.cpp, Ollama, TGI): no disponibles para este paquete concreto; el modelo base `unsloth/gemma-4-12b-it-GGUF` si es un GGUF estandar y podria usarse con llama.cpp, pero este repositorio no lo documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-4-12b-it-loom` | 12B | 40.960 tokens | Loom (`.loom` + `weights.loom`) | MIT | Runtime en borrador; solo AMD/ROCm; sin benchmarks publicados |
| `unsloth/gemma-4-12b-it-GGUF` | 12B | no disponible en esta ficha | GGUF | MIT (heredada) | Checkpoint de origen; compatible con llama.cpp y otros runtimes GGUF |
| Gemma 4 12B IT (modelo original de Google) | 12B | no disponible en esta ficha | safetensors | no disponible en esta ficha | Modelo upstream; incluye vision y audio que Loom no soporta |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas proceden de un commit concreto de `loom-port` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; hay que compilar `loom-serve` desde ese commit.
- Sin benchmarks ni gates de correccion medidos: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo.
- Tool calling, modo thinking y muestreo: estado "no determinado", por lo que no se recomienda su uso en produccion para flujos de agentes o function calling sin validacion previa.
- Sin soporte de vision ni audio en Loom, pese a que el modelo upstream si los tiene.
- Concurrencia limitada a 1 peticion simultanea.
- Limite de 4.096 tokens de salida por peticion (preset `max_tokens`).
- Dependencia de hardware AMD (ROCm/hrx-system); no hay soporte documentado para NVIDIA, Apple Silicon ni CPU.
- Licencia MIT declarada en el paquete, pero el modelo base y sus pesos provienen de `unsloth/gemma-4-12b-it-GGUF`, cuyos terminos de uso deben verificarse por separado antes de un despliegue comercial.
- Riesgo de alucinacion no evaluado en este paquete; no hay informes de sesgos ni de calidad multilingue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-4-12b-it-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/gemma-4-12b-it-GGUF
- Proyecto Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
