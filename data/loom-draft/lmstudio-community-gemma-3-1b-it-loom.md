# loom-draft/lmstudio-community-gemma-3-1b-it-loom

## Resumen

`loom-draft/lmstudio-community-gemma-3-1b-it-loom` es un paquete de despliegue para el runtime AMD Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `gemma-3-1b-it-Q4_K_M.gguf` de `lmstudio-community/gemma-3-1b-it-GGUF`, derivado a su vez de Gemma 3 1B instruct de Google. No es un modelo nuevo ni un fine-tuning: es una conversion del GGUF original a programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port` (sin LLM en el bucle).

El interes practico es la ejecucion de Gemma 3 1B en GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395 "Strix Halo") mediante una pila de inferencia alternativa a llama.cpp, con API compatible con OpenAI en `/v1/chat/completions`. El paquete esta marcado como runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo, y las mediciones de rendimiento y las puertas de correccion en Strix Halo aparecen como "no re-measured" (sin evidencia registrada).

El modelo subyacente es un transformer denso de 1.000 millones de parametros con ventana de contexto de 32.768 tokens por peticion, cuantizado en Q4_K_M, con licencia MIT en este paquete y 61 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3 1B instruct, checkpoint base `gemma-3-1b-it-Q4_K_M.gguf`) |
| Parametros totales | 1.000 millones (1B, segun el nombre del checkpoint) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada en este repo) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT (paquete Loom); el checkpoint base es `lmstudio-community/gemma-3-1b-it-GGUF` |
| Formato de pesos | GGUF de origen, convertido a programas `.loom` + `weights.loom`, con `tokenizer.json` y `llm_config.json` |

Otros datos del repo: tamano del repositorio 0,0 GB (redondeado), creado el 2026-12-15, actualizado el 2026-12-17, 0 likes, 61 descargas, pipeline no disponible. Maximo de tokens de salida: 4.096 (preset `max_tokens`). Concurrencia: 1 peticion concurrente.

## Arquitectura y entrenamiento

El paquete no entrena nada: hereda el modelo Gemma 3 1B instruct de Google a traves del GGUF publicado por lmstudio-community. La arquitectura es un transformer denso de 1B parametros, cuantizado en Q4_K_M, y la capa diferencial anadida por este repositorio es la compilacion del grafo de inferencia a programas Loom (`program/*.loom`) mediante `loom-port` en el commit `c78994a957`, construido contra ROCm/hrx-system en el commit `4804a0259e` con backports de runtime propios.

No se proporcionan datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF, DPO o cualquier otra etapa de alineacion; esa informacion corresponde al modelo original de Google y no aparece en la informacion disponible. Tampoco se documentan innovaciones de decodificacion especulativa: la model card marca "speculative decoding" como no aplicable, junto con tool calling, reasoning/thinking, reasoning effort, entrada de imagen y audio de entrada/salida.

Las puertas de correccion definidas por el proyecto (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen todas como "not yet re-measured" en Strix Halo, de modo que no hay evidencia registrada de equivalencia numerica frente a llama.cpp en esta plataforma.

## Capacidades

- Generacion de texto conversacional en formato instruct, servida mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de 32.768 tokens por peticion, adecuado para documentos de 1k-32k tokens segun los propios tests previstos por el proyecto.
- Salida maxima de 4.096 tokens por peticion (preset `max_tokens`).
- Concurrencia de 1 peticion concurrente.
- Tool calling / function calling: no aplicable segun la model card.
- Razonamiento / modo thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Vision y audio: no aplicable.
- Muestreo (`sampling`): estado "no determinado" (temperature, top_k, seed y penalizaciones sin verificar).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de agentes multi-turno: existe una puerta `agent` definida, pero sin medicion registrada.

## Casos de uso

- Asistente conversacional ligero en local sobre GPUs AMD Strix Halo: el paquete expone `/v1/chat/completions` con 32.768 tokens de contexto, por lo que puede atender chat multi-turno en un Ryzen AI Max+ 395 sin depender de llama.cpp.
- Resumen y extraccion de informacion de documentos medianos: con 32k tokens de contexto y 4.096 tokens de salida maxima, encaja en tareas de resumen de articulos, informes o hilos largos en un unico pase.
- Prototipado de aplicaciones con API OpenAI: al ser compatible con el esquema de OpenAI, permite sustituir el endpoint en clientes existentes cambiando la URL base a `http://127.0.0.1:8080/v1`.
- Evaluacion de la pila Loom frente a llama.cpp: el propio proyecto define puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) pensadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Integracion via Lemonade: el flujo documentado `lemonade pull loom-draft/lmstudio-community-gemma-3-1b-it-loom` facilita el despliegue en entornos de desarrollo que ya usan Lemonade como gestor de modelos.
- Banco de pruebas de kernels generados: el paquete incluye `program/*.loom` y `weights.loom`, lo que permite ejecutar `kernel_tests` contra implementaciones de referencia y validar los kernels generados para gfx1151.
- Despliegue en entornos con memoria de GPU limitada: al ser un modelo de 1B en Q4_K_M, el peso en memoria es reducido y cabe en GPUs integradas o de gama media, aunque la documentacion de rendimiento en Strix Halo aun no esta re-medida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un checkpoint de 1B en Q4_K_M, el peso del modelo es del orden de cientos de MB, pero la model card no publica cifra de VRAM ni de memoria del pool.
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con `--device=amdgpu://`.
- GPU recomendadas: no disponible; el paquete esta orientado a AMD con ROCm/hrx-system, no a NVIDIA.
- Cabe en GPU consumer: si, al ser un modelo de 1B cuantizado en Q4_K_M, aunque no se documentan modelos concretos soportados.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` + `loom-fetch`), Lemonade (`lemonade pull loom-draft/lmstudio-community-gemma-3-1b-it-loom`) y, para el runtime en borrador, compilacion de `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes recomendados en la model card: `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico) y `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, consume CPU mientras hay trabajo en vuelo).
- Latencia y throughput estimados: no disponibles; las mediciones frente a llama.cpp en Strix Halo no se han re-medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-gemma-3-1b-it-loom` | 1B (Q4_K_M) | 32.768 tokens | `.loom` + `weights.loom`, runtime Loom (borrador) | MIT | Paquete de despliegue para AMD gfx1151; sin mediciones registradas |
| `lmstudio-community/gemma-3-1b-it-GGUF` | 1B | No disponible en la informacion | GGUF | No disponible en la informacion | Checkpoint de origen (`a029b19`), ejecutable con llama.cpp/LM Studio |
| Gemma 3 1B instruct (Google) | 1B | No disponible en la informacion | Pesos originales | No disponible en la informacion | Modelo base del que deriva el GGUF |

No se dispone de datos de rendimiento comparado (benchmarks, latencia o throughput) en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `decision`, entre otras) figuran como "not yet re-measured" en Strix Halo.
- Rendimiento no medido: no hay comparativa publicada frente a llama.cpp en esta plataforma.
- Concurrencia limitada a 1 peticion concurrente, lo que restringe su uso en servicios con trafico paralelo.
- Sin tool calling, sin modo thinking, sin vision y sin audio: no es apto para pipelines de agentes con llamadas a herramientas ni para tareas multimodales.
- Muestreo no verificado: temperature, top_k, seed y penalizaciones estan marcados como "not determined".
- Riesgo de alucinacion: no se documenta en la informacion disponible; es una caracteristica esperable en un modelo de 1B, pero no hay datos especificos del paquete.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el soporte de castellano ni de otros idiomas.
- Licencia: el paquete declara MIT, pero la licencia del checkpoint base (`lmstudio-community/gemma-3-1b-it-GGUF`) no aparece en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Dependencia de hardware concreto: el paquete esta generado y probado para AMD gfx1151 (Strix Halo); no se documenta compatibilidad con otras GPUs.
- El repositorio tiene 61 descargas y 0 likes, sin senales de adopcion ni mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-3-1b-it-loom
- Checkpoint base (GGUF): https://huggingface.co/lmstudio-community/gemma-3-1b-it-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (herramienta de grabacion de pantalla) y Loom (marca de ropa), no relacionados con este paquete; no se han incluido como enlaces relevantes.
