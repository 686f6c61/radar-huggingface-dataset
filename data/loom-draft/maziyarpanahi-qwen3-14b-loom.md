# loom-draft/MaziyarPanahi-Qwen3-14B-loom

## Resumen

`loom-draft/MaziyarPanahi-Qwen3-14B-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF sin modificar `MaziyarPanahi/Qwen3-14B-GGUF` (`Qwen3-14B.Q4_K_M.gguf`), que a su vez deriva del modelo Qwen3-14B. No es un modelo entrenado de nuevo: es un artefacto de portabilidad que traduce los pesos y el grafo de ejecución de Qwen3-14B a programas Loom ejecutables con `loom-serve` sobre GPUs AMD (ROCm/hrx-system), con especial atencion a Strix Halo (gfx1151).

El paquete lo publica la organizacion `loom-draft` y se genera con la herramienta `loom-port` (commit `40c6eb6cf9`), sin intervencion de un LLM en el bucle. Su relevancia es de infraestructura: permite servir Qwen3-14B en cuantizacion Q4_K_M mediante una API compatible con OpenAI (`/v1/chat/completions`) en hardware AMD, como alternativa a llama.cpp. El estado es de borrador: el runtime publicado (hrx-loom 0.3.0 y Lemonade) todavia no puede servirlo y las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir en Strix Halo.

El repositorio tiene un tamano de 0,0 GB y cero descargas en el momento de la consulta, lo que confirma su caracter experimental y no consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-14B, heredada del modelo base); empaquetado como programas Loom |
| Parametros totales | 14B (segun el nombre del modelo base Qwen3-14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen3-14B.Q4_K_M.gguf`) empaquetado como `program/*.loom` y `weights.loom`, mas `model.json`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-14B, un transformer denso de 14.000 millones de parametros, del que este repositorio no aporta detalles de entrenamiento: no se documentan numero de tokens, composicion del dataset ni si hubo RLHF o DPO. El paquete Loom no modifica los pesos; genera kernels y programas `.loom` a partir del GGUF Q4_K_M mediante `loom-port`, compilado contra ROCm/hrx-system `4804a0259e` con backports de runtime propios.

Las innovaciones tecnicas del artefacto son de ejecucion, no de modelado: integracion con `loom-serve` y `loom-fetch`, API estilo OpenAI, memoria de pool fija (`--pool_backing=fixed`) para reservar el pool por adelantado en lugar de crecimiento elastico, y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) que consume CPU mientras hay trabajo en vuelo. La decodificacion especulativa figura como no aplicable en este paquete.

## Capacidades

- Generacion de texto conversacional a traves de `/v1/chat/completions` con formato OpenAI.
- Contexto de hasta 40.960 tokens por peticion y salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tabla de caracteristicas del autor.
- Razonamiento / modo thinking: estado "no determinado"; el esfuerzo de razonamiento figura como no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "no determinado".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat local en GPU AMD: el paquete se arranca con `loom-serve --model=Qwen3-14B --device=amdgpu://...` y expone un endpoint compatible con OpenAI, adecuado para prototipos de asistentes conversacionales en equipos con Strix Halo sin depender de llama.cpp.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, permite resumir, extraer datos o responder preguntas sobre informes extensos en una sola pasada, siempre que el documento quepa en ese limite.
- Evaluacion comparativa de runtimes: las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) estan disenadas para comparar token a token la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF, por lo que el paquete sirve como banco de pruebas de fidelidad numerica.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/MaziyarPanahi-Qwen3-14B-loom` esta previsto para gestores de modelos locales, aunque el autor advierte que la version publicada de Lemonade todavia no puede servir estos programas.
- Generacion de codigo y tareas tecnicas de un solo turno: Qwen3-14B es un modelo de proposito general; con 4.096 tokens de salida maxima se pueden generar funciones, parches o explicaciones, aunque el paquete no certifica tool calling ni modo thinking.
- Inferencia en un unico flujo con memoria predecible: el modo `--pool_backing=fixed` reserva el pool al arrancar, lo que resulta util en entornos donde se necesita un consumo de memoria estable y no elastico durante sesiones largas.
- Reproducibilidad de artefactos: `model.json.lock` fija los ficheros fuente con verificacion sha256 en `loom-fetch`, lo que permite reconstruir exactamente el mismo paquete en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion aparecen como "not yet re-measured", sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 14B, por lo que el peso de los pesos ronda los 8-9 GB, a lo que hay que sumar la cache KV para hasta 40.960 tokens de contexto.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con ROCm/hrx-system; el dispositivo se selecciona con `--device=amdgpu://`.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; el paquete esta orientado a AMD con ROCm y no se documentan pruebas en NVIDIA ni en GPUs de consumo discretas.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull`). El autor advierte que hrx-loom 0.3.0 y Lemonade publicados no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/MaziyarPanahi-Qwen3-14B-loom | 14B | 40.960 tokens | Loom (`.loom`) sobre GGUF Q4_K_M | MIT | Borrador, sin mediciones |
| MaziyarPanahi/Qwen3-14B-GGUF | 14B | no disponible en la informacion | GGUF | MIT (heredada) | Checkpoint base publicado |
| Qwen3-14B (modelo original) | 14B | no disponible en la informacion | safetensors | no disponible en la informacion | Modelo de referencia |

La comparativa se limita a estos tres artefactos porque la busqueda web no devolvio informacion tecnica sobre modelos comparables; los resultados obtenidos corresponden a productos no relacionados (Loom de grabacion de video y la marca de ropa Loom).

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit concreto de `loom-port` y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no re-medidas en Strix Halo, por lo que no hay garantia publicada de equivalencia con llama.cpp.
- Capacidades sin determinar: tool calling, modo thinking y muestreo aparecen como "not determined"; no deben asumirse en produccion.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con multiples usuarios concurrentes.
- Salida maxima de 4.096 tokens por peticion, restriccion relevante para generacion de documentos largos.
- Contexto de 40.960 tokens por peticion: los documentos que superen ese limite requieren troceado o resumen previo.
- Dependencia de hardware AMD con ROCm; no hay soporte documentado para NVIDIA ni para GPUs de consumo.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada; son los inherentes al modelo base Qwen3-14B, no evaluados en este paquete.
- Licencia MIT declarada en el paquete; el autor no detalla restricciones adicionales, pero conviene verificar la licencia del checkpoint base antes de uso comercial.
- Repositorio sin descargas ni likes en el momento de la consulta y con tamano de 0,0 GB reportado, lo que sugiere que los artefactos pueden no estar completamente subidos o verificados.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Qwen3-14B-loom
- Checkpoint base: https://huggingface.co/MaziyarPanahi/Qwen3-14B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
