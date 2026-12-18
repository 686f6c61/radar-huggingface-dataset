# loom-draft/unsloth-Phi-4-mini-instruct-loom

## Resumen

`loom-draft/unsloth-Phi-4-mini-instruct-loom` es un paquete de despliegue en formato Loom para el checkpoint GGUF `unsloth/Phi-4-mini-instruct-GGUF`, en concreto la cuantizacion `Phi-4-mini-instruct-Q4_K_M.gguf`. No es un modelo entrenado desde cero ni un fine-tuning: es un artefacto generado con la herramienta `loom-port` (sin LLM en el bucle) que traduce el GGUF a programas `.loom` y una tarjeta `model.json` para ejecutarse sobre el runtime `hrx-system` / `hrx-loom` en GPUs AMD (objetivo declarado: Strix Halo, gfx1151).

El modelo subyacente es Phi-4-mini-instruct de Microsoft, un transformer denso pequeno orientado a razonamiento, codigo y matematicas, con una ventana de contexto declarada de 40.960 tokens por peticion en esta configuracion. La relevancia de este repositorio no esta en el modelo en si, sino en la via de ejecucion: permite servir Phi-4-mini en hardware AMD mediante una API compatible con OpenAI (`/v1/chat/completions`), como alternativa a llama.cpp en ese ecosistema.

El paquete es un borrador (tag `loom-draft`, 13 descargas, 0 likes, repo de 0,0 GB) y el propio autor advierte de que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde un commit concreto de `loom-port`. Las mediciones de rendimiento y las puertas de correccion aparecen como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-mini-instruct de Microsoft); empaquetado como programas Loom generados por `loom-port` |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Phi-4-mini-instruct-Q4_K_M.gguf`), empaquetado como `program/*.loom` + `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo base es Phi-4-mini-instruct (Microsoft), un transformer denso de la familia Phi-4 orientado a instrucciones. El repositorio no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponderia a la model card original de Microsoft/Unsloth, que no se incluye en la informacion proporcionada.

La innovacion tecnica de este paquete es de compilacion y despliegue, no de modelado: `loom-port` (commit `c78994a957`) genera kernels y programas `.loom` a partir del GGUF sin modificar los pesos, contra `ROCm/hrx-system` en la revision `4804a0259e`. El paquete fija los ficheros fuente por sha256 (`model.json.lock`) y expone parametros de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). Segun la tabla de caracteristicas, no aplica decodificacion especulativa, ni modo de razonamiento, ni entrada de imagen o audio.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento, codigo y matematicas heredados del modelo base Phi-4-mini-instruct (no se aportan benchmarks en este repositorio).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos en una sola pasada.
- Salida limitada a 4.096 tokens por defecto (preset `max_tokens`).
- Tool calling / function calling: estado "not determined" en la model card; no hay evidencia registrada.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined"; la puerta `sampling` figura como no re-medida.
- Modo de razonamiento o "thinking": no aplica segun la tabla de caracteristicas.
- Vision y audio: no aplica.
- Multilingue: no disponible (idiomas no declarados).
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en equipos AMD Strix Halo: servir Phi-4-mini con `loom-serve` y consumirlo desde un cliente compatible con OpenAI, aprovechando la ventana de 40.960 tokens para conversaciones largas sin trocear el historial.
- Procesado de documentos extensos en local: resumen y extraccion de informacion sobre entradas de hasta 40k tokens, con la ventaja de que los pesos Q4_K_M caben en memoria unificada de APU.
- Evaluacion de la ruta de despliegue Loom frente a llama.cpp: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `consistency`) pensadas para comparar token a token contra la referencia de llama.cpp sobre el mismo GGUF.
- Prototipado de backends alternativos en ROCm: util para equipos que quieran validar `hrx-loom` frente a `llama.cpp` o vLLM en GPUs AMD antes de adoptar el runtime en produccion.
- Generacion de codigo y asistencia a la programacion en un entorno sin conexion: el modelo base esta orientado a codigo y el despliegue local evita enviar el codigo a servicios externos.
- Integracion en pipelines de CI con un endpoint HTTP local: al exponer `/v1/chat/completions`, puede conectarse a clientes existentes sin adaptadores propios, siempre que la concurrencia de 1 peticion sea suficiente.
- Banco de pruebas de cuantizacion Q4_K_M: medir degradacion de calidad y latencia de esta cuantizacion concreta en hardware AMD frente a otras configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones para Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no re-medidas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M y el objetivo declarado es Strix Halo (AMD Ryzen AI Max+ 395, gfx1151), con memoria unificada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el unico objetivo mencionado. No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no hay datos de compatibilidad con GPUs consumer NVIDIA o AMD de escritorio.
- Despliegue: `hrx-loom` (`loom-fetch` + `loom-serve`) o Lemonade (`lemonade pull loom-draft/unsloth-Phi-4-mini-instruct-loom`). El autor advierte de que `hrx-loom 0.3.0` y Lemonade publicados todavia no sirven este paquete; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Parametros de ejecucion relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp no se han re-medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Phi-4-mini-instruct-loom` | No disponible (base Phi-4-mini) | 40.960 tokens | Paquete Loom sobre GGUF Q4_K_M, runtime `hrx-loom` | MIT | Borrador, sin mediciones re-medidas |
| `unsloth/Phi-4-mini-instruct-GGUF` | No disponible | No disponible en esta ficha | GGUF, ejecutable con llama.cpp | No disponible en esta ficha | Publicado (origen del paquete) |
| Phi-4-mini-instruct (Microsoft) | No disponible en esta ficha | No disponible en esta ficha | Pesos originales | No disponible en esta ficha | Publicado |

No se dispone de datos de rendimiento del paquete Loom, por lo que la comparativa se limita a formato, runtime y licencia; no es posible comparar calidad ni velocidad con cifras.

## Limitaciones y advertencias

- Estado de borrador: el repositorio tiene 13 descargas y 0 likes, y el autor lo marca como "Draft runtime"; las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servirlo sin compilar `loom-serve` desde un commit concreto.
- Ausencia total de evidencia de correccion: ninguna de las puertas (`golden`, `compare`, `kl`, `consistency`, `agent`, `sampling`, etc.) tiene ejecucion registrada para este paquete.
- Tool calling y muestreo sin determinar: la model card marca ambos como "not determined", lo que impide asumir compatibilidad con flujos de agentes o control fino de generacion.
- Concurrencia limitada a 1 peticion simultanea, insuficiente para cargas de servidor multiusuario.
- Salida maxima de 4.096 tokens por defecto, que puede truncar respuestas largas si no se ajusta el preset.
- Sin soporte de vision, audio, razonamiento explicito ni decodificacion especulativa.
- Idiomas no declarados: no se puede garantizar calidad multilingue.
- Riesgo de alucinacion inherente a un modelo de ~tamano mini y a la cuantizacion Q4_K_M; no hay evaluaciones publicadas en este paquete que lo cuantifiquen.
- Dependencia de hardware muy especifico (AMD gfx1151) y de una revision concreta del runtime; la portabilidad a otras GPUs no esta documentada.
- Licencia MIT declarada en el paquete, pero la licencia y condiciones del modelo base y del GGUF de origen no se detallan en la informacion proporcionada; conviene verificarlas antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-Phi-4-mini-instruct-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Phi-4-mini-instruct-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
