# loom-draft/prism-ml-Ternary-Bonsai-8B-loom

## Resumen

`loom-draft/prism-ml-Ternary-Bonsai-8B-loom` es un paquete de despliegue para el runtime Loom (AMD ROCm/hrx-system) del checkpoint GGUF `prism-ml/Ternary-Bonsai-8B-gguf` en su variante F16. No es un modelo entrenado desde cero: es una conversión generada automaticamente con la herramienta `loom-port` que traduce el GGUF original a programas `.loom` y un fichero `model.json` que el servidor `loom-serve` puede ejecutar sobre GPUs AMD, en concreto apuntando a Strix Halo (gfx1151).

El modelo subyacente, Ternary-Bonsai-8B, es un modelo de 8B de parametros con pesos ternarios, lo que reduce drasticamente el peso en memoria respecto a un 8B en FP16. Este paquete concreto anade una capa de portabilidad hacia el ecosistema Loom de ROCm, con soporte de API compatible con OpenAI (`/v1/chat/completions`), contexto de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida.

Es relevante ahora porque muestra una via alternativa a llama.cpp para servir modelos ternarios en hardware AMD, aunque se trata de un borrador (draft runtime) con la mayoria de puertas de correccion sin medir y sin compatibilidad todavia con las versiones publicadas de hrx-loom ni con Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; pesos ternarios) |
| Parametros totales | 8B (segun nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Ternaria (checkpoint F16 GGUF de origen); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` y `weights.loom` generados desde GGUF F16 (`Ternary-Bonsai-8B-F16.gguf`) |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura interna del modelo base: se limita a indicar que el checkpoint de origen es `prism-ml/Ternary-Bonsai-8B-gguf` en formato F16 y que el paquete Loom se genero con `loom-port` (commit `c78994a957`) sin intervencion de un LLM en el bucle, compilado contra ROCm/hrx-system `4804a0259e`.

El nombre "Ternary" indica pesos ternarios (valores en {-1, 0, +1} con factores de escala), una tecnica de cuantizacion extrema que reduce el tamano del modelo a aproximadamente 1,58 bits por peso mas escalas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO. Tampoco hay datos sobre innovaciones como decodificacion especulativa (la tabla de features la marca como "no aplicable") o atencion lineal.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos.
- Maximo de 4.096 tokens de salida por respuesta (preset `max_tokens`).
- Concurrencia: 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / thinking: estado "no determinado".
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "no determinado".
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete se sirve con `loom-serve` exponiendo un endpoint compatible con OpenAI, util para prototipos en equipos con Ryzen AI Max+ 395 sin depender de CUDA.
- Procesamiento de documentos largos: con 40.960 tokens de contexto se pueden resumir o analizar contratos, informes o articulos extensos en una sola peticion.
- Evaluacion comparativa de runtimes: sirve para medir el rendimiento de Loom frente a llama.cpp sobre el mismo GGUF, gracias a las puertas de correccion (`golden`, `compare`, `kl`, `sampling`) que el repositorio define.
- Integracion en Lemonade: el paquete se puede descargar con `lemonade pull`, aunque la model card advierte que la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.
- Experimentacion con modelos ternarios: permite probar en hardware AMD un modelo de 8B con pesos ternarios, donde el ahorro de memoria es critico.
- Desarrollo de pipelines de inferencia personalizados: el formato `.loom` y `model.json` permiten inspeccionar y reutilizar la configuracion generada (`llm_config.json`, `tokenizer.json`) en herramientas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que "the results for this package are not yet re-measured" en Strix Halo (gfx1151), y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con pesos ternarios y 8B de parametros, la huella teorica de pesos ronda 1,6 GB, pero no se confirma en la model card.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); el paquete esta etiquetado con `strix-halo`.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el runtime es ROCm/hrx-system y no se menciona soporte CUDA.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/prism-ml-Ternary-Bonsai-8B-loom`), con la advertencia de que la version publicada de hrx-loom 0.3.0 no sirve estos programas y hay que compilar `loom-serve` desde el commit de loom-port.
- Opciones de compilacion: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles (pendiente de re-medicion en Strix Halo).
- Ajustes recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| loom-draft/prism-ml-Ternary-Bonsai-8B-loom | 8B (ternario) | 40.960 | MIT | `.loom` (desde GGUF F16) | Paquete Loom para Strix Halo; runtime en borrador |
| prism-ml/Ternary-Bonsai-8B-gguf | 8B (ternario) | no disponible | MIT | GGUF | Checkpoint de origen; referencia para llama.cpp |
| Otros modelos ternarios 8B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con un commit concreto de loom-port (`c78994a957`) y requieren compilar `loom-serve` manualmente; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos.
- Sin evidencia de correccion: todas las puertas de correccion estan sin re-medir en Strix Halo, por lo que no hay garantia de que la salida coincida con llama.cpp.
- Tool calling, razonamiento y muestreo sin determinar: no se sabe si el modelo soporta function calling ni modos de pensamiento.
- Concurrencia limitada a 1 peticion simultanea, lo que impide servir cargas concurrentes.
- Maximo de 4.096 tokens de salida, insuficiente para tareas que requieran respuestas muy largas.
- Idiomas soportados no disponibles; no se puede asumir buen rendimiento en castellano.
- Licencia MIT en el paquete, pero conviene verificar la licencia del checkpoint base antes de uso comercial.
- Modelo con muy pocas descargas (46) y 0 likes: ecosistema y soporte comunitario practicamente inexistentes.
- Riesgo de alucinacion no evaluado; no hay datos de sesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/prism-ml-Ternary-Bonsai-8B-loom
- Checkpoint base: https://huggingface.co/prism-ml/Ternary-Bonsai-8B-gguf
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
