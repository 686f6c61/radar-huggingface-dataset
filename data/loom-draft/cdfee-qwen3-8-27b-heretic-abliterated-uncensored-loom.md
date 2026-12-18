# loom-draft/Cdfee-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

`loom-draft/Cdfee-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado por `loom-port` a partir del checkpoint GGUF `Cdfee/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` (variante `RVN-Q4_K_M.gguf`). No es un modelo entrenado desde cero, sino un artefacto de portabilidad que traduce los pesos GGUF a programas ejecutables por el runtime Loom sobre GPUs AMD (ROCm/hrx-system), orientado especificamente a Strix Halo.

El interes practico es acotado pero claro: permite ejecutar un modelo de ~27B en cuantizacion Q4_K_M sobre hardware AMD integrado (Strix Halo, limite de 85 W) con un servidor compatible con la API de OpenAI (`/v1/chat/completions`), y publica mediciones comparativas frente a llama.cpp ROCm. El paquete es un borrador ("draft runtime"): requiere compilar `loom-serve` desde un commit concreto de `loom-port`, y la version publicada de `hrx-loom` 0.3.0 o Lemonade todavia no pueden servirlo.

La model card no documenta arquitectura, datos de entrenamiento, idiomas ni capacidades de razonamiento del modelo subyacente; toda la informacion disponible se refiere al empaquetado Loom y a su rendimiento en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B, familia Qwen3; detalles no documentados en la informacion disponible) |
| Parametros totales | ~27B (segun el nombre del checkpoint; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF `RVN-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Backend de ejecucion | Loom (ROCm/hrx-system), GPU AMD |
| API | OpenAI-style `/v1/chat/completions` en `127.0.0.1:8080` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo subyacente ni su proceso de entrenamiento: no hay datos sobre numero de tokens, composicion del dataset, RLHF/DPO ni innovaciones tecnicas del checkpoint original. El nombre del repo indica que se trata de un modelo de la familia Qwen3 de ~27B con ajustes de "abliterated" y "uncensored" (eliminacion de rechazos y reduccion de filtros de seguridad mediante modificacion de direcciones de rechazo), pero la informacion proporcionada no detalla la metodologia aplicada.

Lo que si se documenta es la capa de empaquetado: `loom-port` (generador `c78994a957`, sin LLM en el bucle) compila los pesos GGUF en programas `.loom` para el runtime Loom sobre ROCm/hrx-system (`4804a0259e`). Se trata de un runtime en estado de borrador: la version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia, y es necesario compilar `loom-serve` desde el commit indicado con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`), con peticiones de hasta 40.960 tokens de contexto y hasta 4.096 tokens de salida.
- Capacidad de razonamiento y modo "thinking": estado no determinado en la model card (marcado como "not determined").
- Tool calling / function calling: estado no determinado.
- Razonamiento multi-paso y agentes: no documentado.
- Capacidades multilingues: no disponibles.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream la tiene (segun la propia model card).
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en un mini-PC o portatil con AMD Strix Halo: el paquete expone un endpoint compatible con la API de OpenAI en `127.0.0.1:8080`, de modo que cualquier cliente que hable el protocolo de OpenAI puede conectarse sin cambios de codigo.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 377,3 tok/s para prompts de 32k tokens, es viable resumir o responder preguntas sobre contratos, informes o documentacion tecnica sin salir del equipo.
- Prototipado de aplicaciones de chat sobre hardware AMD sin GPU dedicada: el runtime Loom permite ejecutar el modelo en Strix Halo a 85 W, con 13,2 tok/s de decodificacion en contexto de 2k, suficiente para uso interactivo de un usuario.
- Evaluacion de la cadena de herramientas Loom: el paquete sirve como caso de prueba para desarrolladores que quieran validar `loom-port`, `loom-fetch` y `loom-serve` frente a llama.cpp ROCm en el mismo hardware y los mismos prompts.
- Generacion de codigo o texto en entornos con requisitos de privacidad: al ejecutarse en local con un GGUF Q4_K_M, los prompts no salen del equipo; el modelo base es de la familia Qwen3, habitual en tareas de codigo, aunque la model card no documenta benchmarks que lo confirmen.
- Investigacion sobre modelos "abliterated"/"uncensored": util para estudiar el comportamiento de variantes sin filtros de rechazo en un entorno controlado, siempre que se asuman las implicaciones eticas y legales de la licencia MIT y del uso de contenido generado.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo, limite de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1410` con el mismo GGUF y los mismos prompts (mediana de 3 sesiones; margen dentro de +-3 % considerado empate):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,4 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +2 % |
| Decode tok/s, contexto 32k | 10,9 | -5 % |
| Prefill tok/s, documento 1k | 479,6 | +43 % |
| Prefill tok/s, documento 2k | 499,3 | +44 % |
| Prefill tok/s, documento 8k | 502,1 | +44 % |
| Prefill tok/s, documento 16k | 444,6 | +32 % |
| Prefill tok/s, documento 32k | 377,3 | +21 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de un modelo de ~27B ocupa aproximadamente 16-17 GB de pesos, mas overhead de contexto (40.960 tokens) y pool de memoria fijo (`--pool_backing=fixed`).
- GPU objetivo documentada: AMD Strix Halo (DevLab Dispatch runner X2-LA03-S03-D06), con limite de potencia de 85 W.
- GPU recomendadas: no se documentan otras; el runtime Loom esta orientado a AMD ROCm (`--device=amdgpu://`). No hay datos para NVIDIA ni para GPUs de consumo discreto.
- Cabe en GPU de consumo: si, en iGPU Strix Halo con memoria unificada; no hay datos para RTX 4090 u otras.
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/Cdfee-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom`, aunque la model card advierte que la version publicada no puede servir estos programas todavia), `loom-fetch` + `loom-serve` desde `pipx install "hrx-loom[hf]==0.3.0"`, o `loom-serve` compilado desde el commit `c78994a957` de `loom-port`.
- Latencia y throughput: 13,4 tok/s de decode en prompt corto, 10,9 tok/s a 32k de contexto, 377-502 tok/s de prefill segun longitud del documento. Medido con `completion_spin_ns=4294967295` (espera activa) y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Loom, Qwen3.8-27B Q4_K_M) | ~27B | 40.960 (preset Loom) | `.loom` + `model.json` | MIT | Runtime borrador, solo AMD ROCm; 13,4 tok/s decode en Strix Halo |
| `Cdfee/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` | ~27B | no disponible | GGUF | MIT (segun el repo base) | Checkpoint fuente; ejecutable con llama.cpp, Ollama o vLLM |
| llama.cpp ROCm (`llamacpp-rocm/b1410`) con el mismo GGUF | ~27B | configurable (`-c 65536`) | GGUF | MIT (herramienta) | Referencia de rendimiento: Loom gana en prefill (+21 % a +44 %) y empata en decode corto; llama.cpp gana -5 % en decode a 32k |
| Lemonade (servidor) | no aplica | no disponible | no disponible | no disponible | La model card indica que la version publicada no puede servir estos programas todavia |

No se dispone de datos para comparar con otros modelos de ~27B de la familia Qwen3 en calidad (benchmarks) porque no se han publicado en la informacion disponible.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port c78994a957` con backports del runtime; `hrx-loom` 0.3.0 publicado y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay verificacion publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Modelo "uncensored"/"abliterated": el ajuste elimina o reduce los filtros de rechazo del modelo original, con el consiguiente riesgo de generar contenido inapropiado, inseguro o inexacto. No es apto para produccion orientada al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: no documentado; al tratarse de un modelo de lenguaje de ~27B en Q4_K_M, cabe esperar alucinaciones, especialmente en tareas factuales.
- Contexto limitado a 40.960 tokens por peticion y salida maxima de 4.096 tokens en el preset; concurrencia de 1 peticion.
- Sin soporte de imagen en Loom aunque el modelo upstream la tenga; tool calling, razonamiento y sampling sin determinar.
- Idiomas soportados no disponibles; no hay garantia documentada de calidad en castellano.
- Licencia MIT: permite uso comercial y modificacion, pero el usuario asume la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo aplicable.
- Hardware restringido a AMD ROCm; no hay soporte documentado para NVIDIA, Apple Silicon ni CPU.
- El repo ocupa 0,0 GB segun los metadatos de Hugging Face, lo que sugiere que los pesos no estan alojados en el propio repo (se descargan via `loom-fetch`); verificar disponibilidad antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/Cdfee-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Modelo base (GGUF): https://huggingface.co/Cdfee/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50052106432
- `info.json` con datos brutos de throughput: incluido en el repo de Hugging Face
