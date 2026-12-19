# loom-draft/unsloth-gpt-oss-20b-loom

## Resumen

`loom-draft/unsloth-gpt-oss-20b-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `gpt-oss-20b-UD-Q4_K_XL.gguf` de `unsloth/gpt-oss-20b-GGUF`, generado con la herramienta `loom-port` (sin LLM en el bucle). No es un modelo nuevo: es una portabilidad del mismo checkpoint a un runtime alternativo orientado a GPU AMD, en concreto al APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El objetivo es ejecutar el modelo `gpt-oss-20b` cuantizado en Q4_K_XL sobre el stack ROCm/hrx-system de AMD, ofreciendo una API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve` o Lemonade. La relevancia actual es limitada: se trata de un borrador de runtime (draft runtime) con estado de validacion incompleto y sin mediciones de rendimiento re-medidas para esta plataforma.

La ficha se centra en lo que el paquete documenta: configuracion de servicio, limites de contexto, concurrencia y estado de las compuertas de correccion. Los datos de arquitectura, entrenamiento y benchmarks del modelo base no aparecen en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `gpt-oss-20b`, sin detalle en la informacion) |
| Parametros totales | no disponible (el identificador indica 20B) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (GGUF, UD-Q4_K_XL) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y programas `.loom` + `weights.loom` (paquete Loom) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura del modelo base (`gpt-oss-20b`), su numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El paquete Loom no modifica el checkpoint: la model card indica explicitamente que se genera a partir del GGUF sin modificar (`unmodified GGUF checkpoint`).

Lo relevante tecnicamente es el runtime: `loom-port` compila los programas `.loom` a partir de la configuracion (`llm_config.json`) y del tokenizador, y `loom-serve` expone el modelo con API estilo OpenAI. El paquete se genero con `loom-port` en el commit `c78994a957`, compilado contra ROCm/hrx-system `4804a0259e`, con backports de runtime propios. Dos parametros de ejecucion destacan: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). La tarjeta indica que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas, y que es necesario compilar `loom-serve` desde el mismo commit de `loom-port`.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia: 1 peticion concurrente.
- Tool calling: estado "not determined" (sin determinar).
- Reasoning / thinking: no aplicable segun la tarjeta; el esfuerzo de razonamiento figura como "not determined".
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): "not determined".
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete esta pensado para ejecutar `gpt-oss-20b` cuantizado en Q4_K_XL sobre Ryzen AI Max+ 395 (gfx1151) con el stack ROCm/hrx-system, evitando depender de CUDA.
- Servicio de chat compatible con OpenAI: `loom-serve` expone `/v1/chat/completions`, de modo que clientes existentes que hablan el protocolo OpenAI pueden apuntar a `http://127.0.0.1:8080` sin cambios de codigo.
- Integracion con Lemonade: el flujo `lemonade pull loom-draft/unsloth-gpt-oss-20b-loom` permite gestionar el paquete desde el gestor de modelos de Lemonade (con la caveat de que la version publicada aun no sirve estos programas).
- Procesamiento de documentos de hasta 40k tokens: el limite de contexto por peticion permite tareas de resumen, extraccion o preguntas y respuestas sobre documentos largos en una sola pasada.
- Evaluacion y desarrollo de runtimes alternativos: el paquete incluye `REPORT.md`, `info.json` y compuertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, `decision`), lo que lo convierte en material de prueba para validar la fidelidad de Loom frente a llama.cpp.
- Entornos de un solo usuario o prototipado: con concurrencia de 1 peticion y salida maxima de 4.096 tokens, encaja en demos locales, asistentes personales y pruebas de concepto, no en servicios multiusuario.
- Reproducibilidad de despliegues: `model.json.lock` fija los ficheros fuente con verificacion sha256 en `loom-fetch`, lo que facilita reconstruir exactamente el mismo paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion de rendimiento frente a llama.cpp para Strix Halo (gfx1151) indica que los resultados de este paquete "not yet re-measured" (aun no re-medidos). Todas las compuertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran igualmente como no re-medidas, por lo que no hay evidencia registrada de su cumplimiento.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada (el checkpoint es Q4_K_XL de un modelo de 20B; el paquete no publica cifras de memoria).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con el stack ROCm/hrx-system.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado para el backend `amdgpu://` de Loom.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`, con la salvedad de que hay que compilarlo desde el commit `c78994a957` de `loom-port`), Lemonade (`lemonade pull`) y descarga con `loom-fetch`.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; la tarjeta indica que las mediciones de rendimiento no se han re-medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gpt-oss-20b-loom` | 20B (segun identificador) | 40.960 tokens | Loom (`.loom`), backend AMD | MIT | Borrador; compuertas sin re-medir |
| `unsloth/gpt-oss-20b-GGUF` | 20B (segun identificador) | no disponible | GGUF (llama.cpp y afines) | MIT (segun el paquete derivado) | Checkpoint fuente, commit `d449b42` |
| `gpt-oss-20b` (modelo original) | 20B (segun identificador) | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al linaje directo del paquete: el checkpoint GGUF de Unsloth es el origen y el modelo `gpt-oss-20b` es la base. No hay datos en la informacion proporcionada para comparar rendimiento, contexto o licencia frente a otras familias de modelos del mismo tamano.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` en el commit `c78994a957` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: ninguna de las compuertas (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, etc.) tiene ejecucion registrada para Strix Halo; la tarjeta indica que "a gate without a recorded run shows no evidence".
- Sin mediciones de rendimiento: la comparativa frente a llama.cpp en gfx1151 no se ha re-medido.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas multiusuario.
- Salida maxima de 4.096 tokens por peticion, adecuada para respuestas cortas pero restrictiva para generacion larga.
- Tool calling, muestreo y esfuerzo de razonamiento figuran como "not determined": no se debe asumir su funcionamiento en produccion.
- Sin soporte de imagen, audio ni decodificacion especulativa (marcados como no aplicables).
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Dependencia de hardware concreto: el backend `amdgpu://` y las pruebas se orientan a Strix Halo (gfx1151); no hay datos de funcionamiento en otras GPU.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU en vuelo, lo que puede afectar a sistemas con CPU compartida.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del checkpoint base y del modelo original antes de uso comercial.
- El repositorio ocupa 0.0 GB segun los metadatos de Hugging Face, lo que sugiere que los pesos no se alojan en el propio repo y se obtienen via `loom-fetch`; hay que prever el espacio en disco del GGUF Q4_K_XL.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-gpt-oss-20b-loom
- Checkpoint base: https://huggingface.co/unsloth/gpt-oss-20b-GGUF
- Repositorio de loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
