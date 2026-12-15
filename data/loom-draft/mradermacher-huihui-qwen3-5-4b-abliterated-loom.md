# loom-draft/mradermacher-Huihui-Qwen3.5-4B-abliterated-loom

## Resumen

`loom-draft/mradermacher-Huihui-Qwen3.5-4B-abliterated-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `Huihui-Qwen3.5-4B-abliterated.Q4_K_M.gguf` de `mradermacher/Huihui-Qwen3.5-4B-abliterated-GGUF`, un derivado "abliterated" de Qwen3.5-4B publicado por huihui-ai. Lo publica la cuenta `loom-draft` y se genera con `loom-port`, una herramienta que traduce el grafo del modelo a programas ejecutables sobre el runtime `hrx-loom`/`hrx-system` de ROCm.

El interes no esta en el modelo en si (un transformer denso de 4B con cuantizacion Q4_K_M), sino en el formato de despliegue: es una alternativa a llama.cpp orientada a GPUs AMD, en concreto al APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con un servidor compatible con la API de OpenAI. La publicacion es un borrador de runtime: requiere `loom-serve` compilado desde un commit concreto de `loom-port` y las mediciones de rendimiento y las puertas de correccion estan pendientes de re-medir.

Relevancia actual: muestra la aparicion de runtimes de inferencia especificos para hardware AMD que compiten con llama.cpp en el mismo checkpoint GGUF, con verificacion formal de equivalencia numerica (token a token, KL, logits) frente a la referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5; detalles no disponibles) |
| Parametros totales | 4B (segun nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones del checkpoint base no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` + `weights.loom` |
| Tamano del repo | 0,0 GB (sin artefactos pesados en el repo; se descargan con `loom-fetch`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Entrada de imagen | No soportada por Loom (el modelo upstream si la tiene) |
| Entrada/salida de audio | No aplicable |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen3.5 de 4B parametros en variante "abliterated", es decir, con las direcciones de rechazo suprimidas mediante edicion de pesos (abliteration) sobre el modelo original, publicada por huihui-ai y cuantizada a Q4_K_M por mradermacher. La tarjeta no aporta datos sobre el entrenamiento del modelo original (numero de tokens, composicion del dataset, RLHF/DPO) ni sobre el procedimiento exacto de abliteration; toda esa informacion debe consultarse en las tarjetas de huihui-ai y de Qwen.

La capa tecnica anadida por este paquete es la compilacion del grafo a Loom: `loom-port` (generador sin LLM en el bucle) produce kernels y programas `.loom` a partir de `llm_config.json`, con backports del runtime `hrx-system` de ROCm. El paquete fija los ficheros fuente por sha256 y declara explicitamente que no implementa decodificacion especulativa ni "reasoning effort". El estado de tool calling, modo de razonamiento (etiquetas think) y muestreo figura como "no determinado".

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de 40.960 tokens por peticion, suficiente para documentos largos en un solo turno.
- Salida limitada a 4.096 tokens por respuesta (preset).
- Tool calling / function calling: no determinado en la tarjeta.
- Modo de razonamiento (etiquetas think): no determinado.
- Capacidades de agente multi-paso: no determinadas; existe una puerta `agent` definida pero sin medicion registrada.
- Multilingue: no disponible (idiomas no declarados).
- Vision: el modelo upstream la soporta, pero Loom no la implementa en este paquete.
- Audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Servidor local de chat en un APU Strix Halo: desplegar `loom-serve` en un Ryzen AI Max+ 395 para exponer un endpoint compatible con OpenAI y consumirlo desde clientes existentes sin adaptar codigo, aprovechando la memoria unificada del APU para cargar el Q4_K_M.
- Evaluacion comparativa de runtimes en AMD: usar el paquete como banco de pruebas para medir Loom frente a llama.cpp sobre el mismo GGUF, con las puertas `golden`, `compare` y `kl` como criterio de equivalencia numerica.
- Procesado de documentos largos de un solo turno: con 40.960 tokens de contexto, resumir o extraer informacion de contratos, informes o transcripciones que no caben en ventanas de 8k-16k.
- Prototipado de asistentes conversacionales sin requisitos de concurrencia: el limite de 1 peticion concurrente encaja en uso de escritorio o demo personal, no en servicio multiusuario.
- Investigacion sobre modelos abliterated: estudiar el comportamiento de un Qwen3.5-4B sin direcciones de rechazo en un entorno controlado y reproducible (versiones fijadas por sha256 en `model.json.lock`).
- Integracion en pipelines de CI de bajo coste: generar texto o clasificaciones simples en hardware AMD domestico sin depender de GPU NVIDIA ni de servicios en la nube.
- Base para portar el mismo checkpoint a otros backends: los ficheros `llm_config.json` y `tokenizer.json` permiten regenerar el paquete con otra revision de `loom-port` o comparar con el GGUF original en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han re-medido todavia", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM/memoria estimada: un Q4_K_M de 4B ocupa del orden de 2,5-3 GB de pesos; el runtime anade el pool de memoria fijado con `--pool_backing=fixed`, cuyo tamano exacto no se indica en la tarjeta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; es el unico dispositivo mencionado en la tarjeta.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete; el runtime es de ROCm/AMD.
- Consumer GPU: no hay datos para GPUs AMD de escritorio ni para iGPUs distintas de gfx1151.
- Despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade (`lemonade pull loom-draft/mradermacher-Huihui-Qwen3.5-4B-abliterated-loom`). Las versiones publicadas `hrx-loom 0.3.0` y Lemonade todavia no pueden servir este paquete.
- Opciones de despliegue no disponibles: vLLM, llama.cpp, Ollama y TGI no estan soportados para este formato `.loom`; para llama.cpp habria que usar el GGUF original de mradermacher.
- Latencia y throughput: no disponibles (sin mediciones registradas). La tarjeta recomienda `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU, ajuste con el que se hicieron las mediciones de referencia del preset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Loom, Q4_K_M) | 4B | 40.960 tokens/peticion | `.loom` | MIT | Solo AMD gfx1151; borrador de runtime; sin mediciones |
| `mradermacher/Huihui-Qwen3.5-4B-abliterated-GGUF` | 4B | el del modelo base | GGUF | MIT | Checkpoint de origen; ejecutable en llama.cpp |
| `huihui-ai/Huihui-Qwen3.5-4B-abliterated` | 4B | el del modelo base | safetensors (previsible) | no disponible | Modelo upstream abliterated; soporta vision |
| Qwen3.5-4B original | 4B | no disponible | safetensors/GGUF | no disponible | Modelo base sin abliteration |

No se dispone de datos de rendimiento de ninguno de los comparadores en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Borrador de runtime: los programas se generaron con `loom-port 40c6eb6cf9` contra `hrx-system 4804a0259e`; las versiones publicadas de `hrx-loom` y Lemonade no los sirven todavia y hay que compilar `loom-serve` a mano.
- Sin evidencia de correccion: ninguna puerta (`golden`, `compare`, `kl`, `consistency`, `sampling`, etc.) tiene medicion registrada; no hay garantia publicada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento en Strix Halo; no se puede estimar latencia ni throughput.
- Modelo abliterated: la supresion de direcciones de rechazo elimina salvaguardas y aumenta el riesgo de generar contenido danino, sesgado o inapropiado; no es apto para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion propio de un modelo de 4B, agravado por la cuantizacion Q4_K_M.
- Concurrencia limitada a 1 peticion; no sirve para cargas multiusuario.
- Salida maxima de 4.096 tokens, lo que limita respuestas largas y tareas de generacion extensa.
- Sin soporte de vision en Loom aunque el modelo upstream la tenga.
- Tool calling, modo de razonamiento y muestreo sin determinar: no se deben asumir en produccion.
- Idiomas no declarados en la tarjeta.
- Licencia MIT en el paquete, pero conviene verificar la licencia del modelo base Qwen3.5 y del checkpoint abliterated antes de uso comercial.
- Dispositivo unico soportado: gfx1151; no hay portabilidad a NVIDIA ni a otras GPUs AMD documentada.

## Enlaces

- Paquete Loom: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3.5-4B-abliterated-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Huihui-Qwen3.5-4B-abliterated-GGUF
- Modelo upstream (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Los resultados de busqueda web devueltos corresponden a Loom (loom.com, herramienta de grabacion de video) y Loom (loom.fr, marca de ropa), sin relacion con este paquete; se descartan.
