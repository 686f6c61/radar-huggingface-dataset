# loom-draft/bartowski-DeepSeek-R1-Distill-Llama-70B-loom

## Resumen

`loom-draft/bartowski-DeepSeek-R1-Distill-Llama-70B-loom` es un paquete de ejecucion en formato Loom (`.loom` y `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `bartowski/DeepSeek-R1-Distill-Llama-70B-GGUF`, en su variante cuantizada Q4_K_M. No es un modelo nuevo ni un fine-tuning: los pesos son identicos al GGUF de referencia y lo que aporta el repositorio es un conjunto de programas Loom compilados para ejecutar ese modelo sobre GPUs AMD, en concreto el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es DeepSeek-R1-Distill-Llama-70B, un Llama 3.3 70B destilado a partir de DeepSeek-R1 y publicado por DeepSeek bajo licencia MIT. El paquete Loom expone una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve` o Lemonade, con una ventana de 40.960 tokens por peticion, 4.096 tokens maximos de salida y una sola peticion concurrente.

Su relevancia es acotada pero concreta: permite ejecutar un modelo de 70.000 millones de parametros en cuantizacion Q4_K_M sobre hardware AMD de consumo dentro del ecosistema ROCm/hrx-system, sin depender de llama.cpp. Conviene senalar que se trata de un "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas, y las mediciones de rendimiento y las puertas de correccion del paquete no se han vuelto a medir en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.3 70B destilado de DeepSeek-R1) |
| Parametros totales | 70.000 millones (70B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom distribuye los pesos ya convertidos en `weights.loom` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y programas Loom (`.loom`, `weights.loom`) |
| Tamano del repositorio | 0,0 GB reportados en Hugging Face |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Backend de ejecucion | Loom / hrx-loom sobre ROCm (amdgpu) |
| API | Compatible con OpenAI (`/v1/chat/completions`) |

## Arquitectura y entrenamiento

El checkpoint de origen es DeepSeek-R1-Distill-Llama-70B, resultado de destilar el modelo de razonamiento DeepSeek-R1 sobre la base Llama 3.3 70B. La arquitectura es un transformer decoder-only clasico con atencion por ventana deslizante en parte de sus capas, tal como corresponde a la familia Llama 3.3. No hay datos en la informacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset de destilacion ni sobre etapas de RLHF o DPO.

El repositorio `loom-draft` no modifica el modelo: genera programas Loom (`.loom`) y un fichero `weights.loom` a partir del GGUF Q4_K_M mediante `loom-port`, compilados contra ROCm/hrx-system. La model card indica que la generacion se hizo con la herramienta sola, sin un LLM en el bucle. La innovacion tecnica relevante no esta en el modelo sino en la cadena de ejecucion: kernels generados para gfx1151, un pool de memoria con `--pool_backing=fixed` y la opcion `completion_spin_ns=4294967295` para espera activa de finalizacion en GPU. El paquete incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`, entre otras) que comparan la salida de Loom frente a llama.cpp, pero todas aparecen como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto y conversacion multi-turno con prompts de hasta 40.960 tokens.
- Razonamiento: el modelo base es una destilacion de DeepSeek-R1, por lo que produce cadenas de razonamiento con etiquetas think; no obstante, la model card del paquete Loom marca "reasoning / thinking" como "not applicable" en la capa de servicio.
- Soporte de tool calling: marcado como "not applicable" en la model card del paquete.
- Soporte de agentes y razonamiento multi-paso: no disponible en el paquete (la puerta `agent` no tiene medicion registrada).
- Capacidades multilingues: no disponible; no se especifican idiomas.
- Vision y audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- API compatible con OpenAI para integracion directa con clientes existentes.
- Muestreo: estado "no determinado"; la puerta `sampling` no tiene medicion registrada.
- Limite de salida de 4.096 tokens por peticion y una unica peticion concurrente.

## Casos de uso

- Inferencia local de un modelo de 70B en hardware AMD: el paquete esta pensado para ejecutar DeepSeek-R1-Distill-Llama-70B en Q4_K_M sobre el APU Ryzen AI Max+ 395 (gfx1151), con `loom-serve` o Lemonade, evitando depender de llama.cpp en ese entorno.
- Evaluacion del ecosistema Loom: sirve como referencia para medir el estado de madurez de `hrx-loom` frente a llama.cpp mediante las puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) incluidas en la model card.
- Prototipado de asistentes conversacionales: la API compatible con OpenAI permite conectar clientes existentes y enviar prompts de hasta 40.960 tokens, util en tareas de analisis de documentos largos en local.
- Generacion y revision de codigo en local: el modelo base es una destilacion de DeepSeek-R1 orientada a razonamiento, adecuada para tareas de programacion en entornos sin acceso a la nube, aunque el paquete no expone tool calling.
- Investigacion sobre destilacion de modelos de razonamiento: el checkpoint permite reproducir experimentos sobre cadenas de razonamiento en un modelo de 70B cuantizado a Q4_K_M.
- Despliegue en estaciones de trabajo con GPU AMD: el backend ROCm y el pool de memoria fijo (`--pool_backing=fixed`) facilitan ejecuciones reproducibles en maquinas con memoria unificada de gran capacidad.
- Integracion en pipelines de pruebas de motores de inferencia: las puertas de correccion documentadas permiten comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento para este paquete en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion aparecen sin medicion registrada.

| Elemento | Estado en Strix Halo |
|---|---|
| Rendimiento frente a llama.cpp | no medido |
| `kernel_tests` | no medido |
| `golden` | no medido |
| `compare` | no medido |
| `kl` | no medido |
| `vision` | no medido |
| `consistency` | no medido |
| `spec` | no medido |
| `agent` | no medido |
| `agent_think_off` | no medido |
| `sampling` | no medido |
| `logits` | no medido |
| `decision` | no medido |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general, un modelo de 70B en Q4_K_M ocupa aproximadamente 40 GB de pesos, por lo que encaja en plataformas con memoria unificada de 64 GB o superiores como el Ryzen AI Max+ 395.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con backend ROCm/hrx-system.
- Compatibilidad con GPU consumer: el paquete esta orientado a APUs AMD con memoria unificada; no se indica compatibilidad con GPUs NVIDIA ni con GPUs AMD discretas.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/bartowski-DeepSeek-R1-Distill-Llama-70B-loom`) y `loom-fetch`. La model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; no se han publicado mediciones en este hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/bartowski-DeepSeek-R1-Distill-Llama-70B-loom` | 70B | 40.960 tokens | Loom (`.loom`) sobre ROCm | MIT | Paquete draft; sin mediciones en Strix Halo |
| `bartowski/DeepSeek-R1-Distill-Llama-70B-GGUF` | 70B | no disponible | GGUF / llama.cpp | MIT | Checkpoint de origen, sin modificar |
| DeepSeek-R1-Distill-Llama-70B (original) | 70B | no disponible | safetensors / transformers | MIT | Modelo publicado por DeepSeek |
| DeepSeek-R1-Distill-Qwen-32B | 32B | no disponible | safetensors / GGUF | MIT | Alternativa de menor tamano de la misma familia de destilados |

La comparativa se limita a la familia de destilados de DeepSeek-R1 porque no hay datos de rendimiento del paquete Loom que permitan contrastarlo con otras alternativas en igualdad de condiciones.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra una revision concreta de ROCm/hrx-system (`4804a0259e`) y no son servibles con hrx-loom 0.3.0 ni con Lemonade en su version publicada; hay que compilar `loom-serve` desde el commit indicado.
- Ausencia total de mediciones: rendimiento, latencia, throughput y todas las puertas de correccion estan sin medir en Strix Halo, por lo que no hay evidencia publicada de que la salida coincida con la de llama.cpp.
- Sin soporte de tool calling, agentes, razonamiento explicito en la capa de servicio, vision, audio ni decodificacion especulativa.
- Concurrencia limitada a una unica peticion simultanea, lo que descarta su uso como servidor multiusuario.
- Limite de 4.096 tokens de salida por peticion, inferior al de otros despliegues del mismo modelo.
- Muestreo no determinado: no hay garantia documentada sobre el comportamiento de temperatura, top_k, semilla ni penalizaciones.
- Sesgos y riesgo de alucinacion: no hay informacion especifica en la model card; son los inherentes al modelo base DeepSeek-R1-Distill-Llama-70B, no evaluados en este paquete.
- Idiomas soportados no documentados.
- Licencia MIT en el paquete y en el checkpoint base, lo que permite uso comercial, pero la ausencia de pruebas de correccion desaconseja su uso en produccion sin validacion previa.
- El repositorio figura con 0 descargas, 0 likes y un tamano de 0,0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos o que el paquete es un borrador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-DeepSeek-R1-Distill-Llama-70B-loom
- Checkpoint GGUF base: https://huggingface.co/bartowski/DeepSeek-R1-Distill-Llama-70B-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port (generador): https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
