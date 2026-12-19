# mehmetmilly/Pack-of-Pups-Mac-GGUF

## Resumen

Pack-of-Pups-Mac-GGUF es un repositorio de cuantizacion GGUF del modelo Pack of Pups de LoyalAI, un modelo de mezcla de expertos (MoE) ternario de 35B construido sobre la arquitectura Qwen 4 35B-A3B. El modelo original solo era ejecutable en NVIDIA mediante vLLM (con un despliegue de 112 GB) o mediante un parche GGUF de la comunidad con kernels CUDA y x86; este repositorio anade lo necesario para ejecutarlo localmente en Apple Silicon con aceleracion Metal.

El aporte principal de mehmetmilly es triple: kernels Metal y NEON para el formato de expertos `PTQ1_S`, un GGUF de 17,1 GB que es un repack bit-exacto de los pesos originales (evitando una conversion de 45 GB) y un lanzador `pups` que gestiona modos de memoria, sirve una API compatible con OpenAI y mantiene calientes las sesiones de agente. El modelo usa etiquetas think y esta orientado a tool calling y agentes, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con expertos ternarios, basada en Qwen 4 35B-A3B |
| Parametros totales | 55.518.065.792 (~55,5B segun metadatos del Hub; la model card indica 35B-A3B) |
| Parametros activos | 8 expertos de 256 por capa, 40 capas (segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_S (bloque PTQ1_0 de 128 trits empaquetados en 26 bytes + escala fp16 + 8 bytes de codigos de paso de 2 bits) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (17,1 GB) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos ternarios: cada peso se representa como `scale × trit × M[code][nonzero trits in its group]`, donde los trits se empaquetan en base 3 (128 trits en 26 bytes) junto con una escala fp16 y codigos de paso de 2 bits por grupo de 4 pesos. La configuracion de expertos indicada en la model card es de 256 expertos con 8 activos por capa, y 40 capas en total. La atencion y las capas compartidas se almacenan en 8 bits (2,9 GB), los expertos ternarios ocupan 8,7 GB y existe una tabla de busqueda n-grama (Engram) de 4,4 GB que permanece siempre en SSD y se lee fila a fila.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de este repositorio son los kernels Metal para el formato `PTQ1_S`: decodificacion branch-free de trits en base 3 con productos exactos en fp32, un kernel NEON con instrucciones `SDOT` y `TBL` para el lado CPU, y un kernel MoE mat-vec que alcanza 73 µs para la forma de experto del modelo (256 expertos, 8 usados, 2048→512) y 2,46 TFLOPS en MoE mat-mat.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo de pensamiento activado por defecto (etiquetas think).
- Tool calling y function calling mediante la plantilla Jinja de chat de llama.cpp (`--jinja`).
- Soporte de agentes y razonamiento multi-paso; probado de extremo a extremo con el agente de codigo Pi (leer un fichero con un bug, corregirlo, ejecutarlo y confirmar la correccion).
- Gestion de prompts largos de sistema (el prompt de Pi ronda los 12k tokens) mediante checkpoints de contexto cada 1024 tokens y cache caliente persistente en disco.
- Capacidades multilingues limitadas al ingles.
- Ejecucion local en Apple Silicon con aceleracion GPU Metal y modos de memoria configurables (fast, auto, low).

## Casos de uso

- Agente de codigo local en Mac: el modelo puede leer ficheros, aplicar correcciones, ejecutar el codigo y verificar el resultado usando tool calling, con la ventaja de que los checkpoints de contexto cada 1024 tokens reducen el re-prefill de prompts de sistema de ~12k a ~1,1k tokens.
- Asistente de desarrollo integrado en el flujo de trabajo: el lanzador `pups code` arranca el agente Pi en el directorio actual y `pups warm` precalienta la cache de instrucciones para que sobreviva a reinicios.
- Servidor compatible con OpenAI en local: `pups start` expone `http://127.0.0.1:8088/v1` con el modelo `pack-of-pups`, de modo que cualquier cliente compatible con la API de OpenAI puede conectarse sin cambios.
- Chat interactivo en navegador: `pups chat` ofrece una interfaz de chat local para consultas conversacionales en ingles sin salir del equipo.
- Automatizacion de tareas de texto en entornos con poca memoria: el modo low mantiene los expertos mapeados en memoria desde el SSD (~3 GB de GPU), adecuado para Macs de 16 GB con aplicaciones abiertas.
- Evaluacion e investigacion de modelos ternarios MoE: el repositorio incluye el parche de kernels y las pruebas de backend (42 tests de `PTQ1_S` en Metal y NEON contra la referencia) para validar el formato y medir rendimiento a nivel de kernel.
- Prototipado de pipelines de agentes con contexto largo: los checkpoints de contexto y la cache persistente permiten iterar sobre sesiones de agente sin pagar el coste completo de re-prefill en cada arranque.

## Benchmarks y rendimiento

Rendimiento medido en un MacBook Air M5 de 16 GB con aplicaciones abiertas (macOS haciendo swap):

| Metrica | Expertos en GPU | Modo low (expertos en SSD) |
|---|---|---|
| Escritura (decode) | 13 – 15 tok/s | 4 – 8 tok/s |
| Lectura de prompts (prefill) | 80 – 140 tok/s | 50 – 235 tok/s |
| Memoria GPU | ~11 GB | ~3 GB |

Rendimiento a nivel de kernel:

| Kernel | Resultado |
|---|---|
| Metal MoE mat-vec (256 expertos, 8 usados, 2048→512) | 73 µs |
| MoE mat-mat `PTQ1_S` | 2,46 TFLOPS |
| Referencia `PTQ1_0` del fork | 1,87 TFLOPS |
| Referencia `Q4_0` | 2,66 TFLOPS |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~11 GB de memoria GPU en modo fast (34 de 40 capas con expertos en GPU, requiere ~12 GB libres); ~3 GB en modo low con expertos mapeados desde SSD.
- GPU recomendadas: Apple Silicon con Metal (M5, y presumiblemente chips Pro/Max con mejores cifras); el modelo original requiere NVIDIA con vLLM (112 GB) o el parche CUDA/x86 de la comunidad.
- Cabe en consumer GPU Apple de 16 GB con margen ajustado; el modo low esta pensado para Macs con poca memoria libre.
- Opciones de despliegue: llama.cpp (fork de PrismML con el parche de DogukanUrker y el parche Mac de este repositorio), lanzador `pups` propio con API compatible con OpenAI, y `setup.sh` que clona, aplica parches, compila con Metal y descarga el modelo.
- Latencia y throughput estimados: 13–15 tok/s de decode en modo fast y 4–8 tok/s en modo low; prefill de 80–140 tok/s (fast) y 50–235 tok/s (low).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pack-of-Pups-Mac-GGUF | ~55,5B totales (35B-A3B) | no disponible | GGUF 17,1 GB, llama.cpp en Apple Silicon | Apache 2.0 | Hugging Face |
| LoyalAI/Pack-of-Pups (original) | 35B-A3B | no disponible | vLLM (112 GB) o GGUF con parche CUDA/x86 | Apache 2.0 | Hugging Face |
| DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF | 35B-A3B | no disponible | GGUF con kernels CUDA y x86 | no disponible | Hugging Face |
| Qwen 4 35B-A3B (base) | 35B-A3B | no disponible | safetensors / ecosistema Qwen | no disponible | Hugging Face |

La diferencia clave frente a las alternativas es el soporte de Metal y NEON para Apple Silicon, el repack bit-exacto de 17,1 GB y el lanzador con gestion de memoria y cache de agente.

## Limitaciones y advertencias

- Solo soporta ingles; no hay informacion sobre capacidades multilingues.
- La longitud de contexto no esta documentada en la informacion disponible.
- El indice de atencion dispersa `TOP_K_MASK` sigue ejecutandose en CPU, lo que introduce una sincronizacion GPU↔CPU por capa de atencion durante el decode.
- El kernel MoE mat-vec es aproximadamente 2 veces mas lento que el `PTQ1_0` del fork; hay margen de optimizacion.
- El rendimiento medido corresponde a un MacBook Air M5 de 16 GB con swap activo; las cifras pueden variar segun memoria libre y chip.
- El modo low depende de lectura desde SSD fila a fila, con throughput de decode reducido (4–8 tok/s).
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad publicados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los parches de terceros (PrismML, DogukanUrker) tienen sus propias condiciones que conviene verificar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mehmetmilly/Pack-of-Pups-Mac-GGUF
- Modelo base: https://huggingface.co/LoyalAI/Pack-of-Pups
- Modelo base Qwen 4 35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Parche PTQ1_S de DogukanUrker: https://huggingface.co/DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF
- Fork de llama.cpp de PrismML: https://github.com/PrismML-Eng/llama.cpp
- Agente Pi: https://github.com/earendil-works/pi
- Web de Loyal: https://loyal.ai/packofpups
