# loom-draft/Qwen-Qwen3-32B-loom

## Resumen

Qwen3-32B-loom es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Qwen/Qwen3-32B-GGUF` de Qwen, en su variante cuantizada Q4_K_M. Lo publica el usuario `loom-draft` y su proposito no es ofrecer un modelo nuevo, sino un artefacto de despliegue que permite ejecutar Qwen3-32B sobre GPUs AMD mediante el runtime Loom (ROCm/hrx-system), orientado especificamente a Strix Halo (gfx1151).

El paquete se genera con la herramienta `loom-port` (sin intervencion de un LLM en el proceso) y expone una API compatible con OpenAI en `/v1/chat/completions`. Se trata de un runtime en estado de borrador: la version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia, y las mediciones de rendimiento y las puertas de correctitud aparecen como "not yet re-measured" en la model card.

Su relevancia es acotada pero concreta: es un ejemplo temprano del ecosistema Loom para ejecutar modelos grandes cuantizados en GPU de AMD con memoria unificada, y sirve como referencia para quien quiera evaluar el estado del soporte de Qwen3-32B en esa pila.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (heredada del checkpoint base Qwen3-32B) |
| Parametros totales | 32B (segun el nombre del modelo base Qwen3-32B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia: reutiliza el checkpoint `Qwen3-32B-Q4_K_M.gguf` de `Qwen/Qwen3-32B-GGUF` (revision `938a743`) sin modificarlo. La model card no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO, por lo que esos datos deben consultarse en la documentacion del modelo base Qwen3-32B.

La innovacion tecnica del artefacto esta en la capa de ejecucion: `loom-port` (commit `c78994a957`) compila los kernels y programas `.loom` contra ROCm/hrx-system (`4804a0259e`) con backports de runtime propios. El servidor `loom-serve` admite dos opciones relevantes: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo, y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elastica. La model card indica que las mediciones de rendimiento se hicieron con la primera opcion.

## Capacidades

- Generacion de texto en formato conversacional mediante API compatible con OpenAI.
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Tool calling: estado "not determined" en la model card.
- Razonamiento / modo thinking: estado "not determined".
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Sampling: estado "not determined" (no se confirma el comportamiento de temperatura, top_k, semilla ni penalizaciones).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Evaluacion del runtime Loom en GPU AMD: el paquete permite probar `loom-serve` y la API compatible con OpenAI sobre un modelo de 32B cuantizado en Q4_K_M, util para medir la madurez de la pila antes de adoptarla en produccion.
- Prototipado local en Strix Halo: con memoria unificada en un Ryzen AI Max+ 395, el paquete esta pensado para ejecutar Qwen3-32B sin GPU discreta, sirviendo de banco de pruebas para flujos de chat con contexto de hasta 40.960 tokens.
- Asistencia conversacional de un solo usuario: la limitacion a 1 peticion concurrente y 4.096 tokens de salida encaja con herramientas de escritorio o asistentes personales donde no hay multipeticion.
- Analisis de documentos largos en local: el contexto de 40.960 tokens permite resumir o extraer informacion de documentos de decenas de miles de tokens, siempre que la latencia del runtime sea aceptable.
- Generacion y revision de codigo en entornos sin GPU NVIDIA: al heredar el checkpoint Qwen3-32B, puede usarse para tareas de programacion, aunque el tool calling no esta verificado en este paquete.
- Integracion en pipelines de investigacion sobre cuantizacion: al ser un empaquetado reproducible con `model.json.lock` y comprobacion sha256, sirve para comparar la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF.
- Pruebas de regresion de kernels: las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `agent`) permiten usar el paquete como sujeto de pruebas al desarrollar el runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de correctitud aparecen como "not yet re-measured", por lo que no hay evidencia registrada de comparacion frente a llama.cpp.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia, un checkpoint de 32B en Q4_K_M ocupa del orden de 18-20 GB de pesos, pero la model card no publica cifras de memoria del paquete Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado contra ROCm/hrx-system y no se menciona soporte CUDA.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/Qwen-Qwen3-32B-loom`). La model card advierte que la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este paquete; el checkpoint GGUF original si podria usarse con llama.cpp, pero no es lo que distribuye este repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- Concurrencia: 1 peticion concurrente, lo que limita el throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / runtime | Estado |
|---|---|---|---|---|---|---|
| Qwen3-32B-loom (este) | 32B | 40.960 tokens | Q4_K_M | MIT | `.loom` + `loom-serve` (ROCm) | Borrador, sin mediciones |
| Qwen/Qwen3-32B-GGUF | 32B | no disponible en la informacion | GGUF (incluye Q4_K_M) | no disponible en la informacion | GGUF / llama.cpp y derivados | Publicado por Qwen |
| Qwen3-32B (pesos originales) | 32B | no disponible en la informacion | safetensors y otras | no disponible en la informacion | Transformers, vLLM, TGI | Publicado por Qwen |

La comparativa se limita al mismo checkpoint en distintos empaquetados, porque la informacion proporcionada no incluye datos de otros modelos de 32B ni resultados de rendimiento que permitan contrastar calidades.

## Limitaciones y advertencias

- Runtime en estado de borrador: la model card advierte que `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete todavia; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de correctitud: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured"; no hay garantia registrada de que la salida coincida con llama.cpp.
- Tool calling, razonamiento y sampling sin verificar ("not determined").
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens, lo que restringe escenarios de servidor.
- Sin soporte de vision, audio ni decodificacion especulativa.
- Idiomas soportados no documentados en este paquete.
- Licencia MIT declarada en la model card, pero la licencia del checkpoint base Qwen3-32B no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la model card; son los inherentes al checkpoint Qwen3-32B.
- El repositorio figura con tamano 0.0 GB y solo 54 descargas, lo que sugiere un artefacto poco probado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-32B-loom
- Checkpoint base: https://huggingface.co/Qwen/Qwen3-32B-GGUF (revision `938a743`)
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system (revision `4804a0259e`)
- Generador loom-port: https://github.com/loom-fun/loom-port (commit `c78994a9570a94d0da032681a66503a79bf138f7`)
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
