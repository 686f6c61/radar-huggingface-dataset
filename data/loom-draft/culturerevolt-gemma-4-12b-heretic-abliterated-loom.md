# loom-draft/culturerevolt-gemma-4-12b-heretic-abliterated-loom

## Resumen
`loom-draft/culturerevolt-gemma-4-12b-heretic-abliterated-loom` es un paquete de ejecucion en formato Loom (`.loom`) que empaqueta el checkpoint GGUF `gemma-4-12b-heretic-Q4_K_M.gguf`, derivado de `culturerevolt/gemma-4-12b-heretic-abliterated-GGUF`, para su despliegue sobre GPUs AMD (en concreto Strix Halo, gfx1151) mediante el runtime hrx-loom. Lo publica el usuario `loom-draft` y su interes no esta en el modelo en si, sino en el mecanismo de portado: `loom-port` genera programas Loom a partir del GGUF sin intervencion de un LLM en el bucle.

El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con un contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y concurrencia de una sola peticion. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

Es relevante como ejemplo temprano de un flujo alternativo a llama.cpp para modelos abiertos en hardware AMD, aunque su estado es claramente de borrador: el runtime publicado (hrx-loom 0.3.0 y Lemonade) todavia no puede servirlo y las mediciones de rendimiento y correccion no se han vuelto a realizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF derivado de la familia gemma-4-12b; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | no disponible (el nombre del checkpoint indica 12B, sin confirmacion en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `weights.loom`) |

Otros parametros del paquete: maximo de tokens de salida 4.096 (preset `max_tokens`), concurrencia 1 peticion, API estilo OpenAI, esquema de tarjeta `loom-card/3`.

## Arquitectura y entrenamiento
El modelo subyacente es un checkpoint de la familia gemma-4 de 12B, publicado por `culturerevolt` en dos variantes que el nombre delata: "heretic-abliterated", es decir, un ajuste orientado a eliminar el rechazo (abliteracion) de respuestas, y "heretic", etiqueta habitual en ajustes que relajan las capas de seguridad del modelo base. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO.

Sobre esa base, `loom-port` (commit `c78994a957`) genera codigo Loom especifico para el GGUF, compilado contra ROCm/hrx-system `4804a0259e` con backports del propio loom-port. El paquete incluye `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. No hay innovaciones de arquitectura propias del modelo; la innovacion esta en la capa de ejecucion (generacion automatica de kernels y programas para el runtime Loom).

## Capacidades
- Generacion de texto conversacional a traves de `/v1/chat/completions` con formato OpenAI.
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos o historiales extensos.
- Salida maxima de 4.096 tokens por respuesta.
- Tool calling: estado "not determined" en la ficha del paquete.
- Razonamiento / modo thinking: estado "not determined"; el campo de esfuerzo de razonamiento no aplica.
- Decodificacion especulativa: no aplica en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo upstream las tiene.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Multilingue: no disponible.

## Casos de uso
- Evaluacion de runtimes alternativos en AMD: el paquete sirve para medir como se comporta Loom frente a llama.cpp sobre el mismo GGUF en Strix Halo, comparando tokens generados y log-probs con las puertas `golden` y `compare`.
- Prototipado de asistentes conversacionales con contexto largo: con 40.960 tokens por peticion se pueden mantener historiales extensos o pasar documentos completos en un unico turno, siempre que se acepte el limite de una peticion concurrente.
- Generacion de texto sin restricciones de rechazo: al tratarse de una variante abliterated, encaja en escenarios de investigacion sobre comportamiento de modelos y en tareas creativas donde los filtros del modelo base resultan limitativos.
- Integracion en pipelines con interfaz OpenAI: el endpoint `/v1/chat/completions` permite sustituir clientes existentes sin cambiar el codigo de aplicacion, util para pruebas de regresion de infraestructura.
- Despliegue local en equipos con Ryzen AI Max+ 395: el paquete esta pensado para ejecutarse en GPU integrada AMD mediante `loom-serve` con `--pool_backing=fixed`, lo que facilita pruebas en estaciones de trabajo sin GPU dedicada.
- Banco de pruebas de kernels generados: los ficheros `program/*.loom` y las puertas `kernel_tests`, `kl` y `logits` permiten validar la correccion numerica de los kernels generados frente a implementaciones de referencia.
- Investigacion sobre portabilidad de checkpoints: como ejemplo reproducible de portado automatico de un GGUF a un runtime distinto, util para estudiar costes y fidelidad del proceso.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La ficha del paquete indica explicitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin medicion registrada.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Para un checkpoint de 12B en Q4_K_M, la estimacion habitual ronda los 7-8 GB de pesos mas overhead de contexto; el paquete no publica cifra medida.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la propia ficha.
- GPU consumer: no hay datos de compatibilidad con RTX 4090 u otras; el runtime hrx-loom apunta a `amdgpu://` en el ejemplo de arranque.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o superior con el commit de loom-port), Lemonade (`lemonade pull loom-draft/culturerevolt-gemma-4-12b-heretic-abliterated-loom`). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp no se han vuelto a realizar.
- Ajustes de ejecucion relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/culturerevolt-gemma-4-12b-heretic-abliterated-loom | no disponible (12B por nombre) | 40.960 tokens | Loom (hrx-loom) sobre GGUF Q4_K_M | MIT | Borrador, sin mediciones |
| culturerevolt/gemma-4-12b-heretic-abliterated-GGUF | no disponible (12B por nombre) | no disponible | GGUF, ejecutable en llama.cpp | no disponible en la informacion | Modelo base del paquete |
| gemma-4-12b (modelo base original) | no disponible | no disponible | safetensors/GGUF segun distribucion | no disponible en la informacion | Referencia de la familia |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas; la unica comparacion cualitativa posible es de runtime (Loom frente a llama.cpp) y de estado de madurez.

## Limitaciones y advertencias
- Estado de borrador: los programas se generaron con loom-port `c78994a957` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: ninguna de las puertas de calidad tiene medicion registrada, por lo que no hay garantia de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento en Strix Halo: no se puede estimar throughput ni latencia reales.
- Concurrencia limitada a una peticion: no apto para cargas multiusuario sin escalado horizontal.
- Capacidades multimodales desactivadas: el modelo upstream soporta imagen y audio, pero Loom no los ofrece en este paquete.
- Tool calling y modo thinking sin determinar: no se debe asumir su funcionamiento en produccion.
- Variante abliterated: el ajuste elimina mecanismos de rechazo, lo que incrementa el riesgo de contenido inapropiado y de respuestas no alineadas con politicas de uso; requiere filtros propios si se expone a usuarios finales.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar calidad en castellano.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base no aparece en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Repositorio vacio en cuanto a traccion (0 descargas, 0 likes, 0,0 GB) y creado en 2026-12-17: no hay historial de mantenimiento.

## Enlaces
- Hugging Face: https://huggingface.co/loom-draft/culturerevolt-gemma-4-12b-heretic-abliterated-loom
- Modelo base (GGUF): https://huggingface.co/culturerevolt/gemma-4-12b-heretic-abliterated-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
