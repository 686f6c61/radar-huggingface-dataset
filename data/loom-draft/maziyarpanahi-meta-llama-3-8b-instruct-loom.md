# loom-draft/MaziyarPanahi-Meta-Llama-3-8B-Instruct-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (archivos `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Meta-Llama-3-8B-Instruct.Q4_K_M.gguf` de MaziyarPanahi, a su vez derivado de Meta-Llama-3-8B-Instruct de Meta. El paquete ha sido producido por el autor `loom-draft` con la herramienta `loom-port`, sin intervención de un LLM en el proceso de generación, y está orientado a la ejecución del modelo sobre GPUs AMD mediante el runtime `hrx-loom` / `loom-serve` y el servidor Lemonade.

El interés del artefacto es de infraestructura más que de modelado: permite servir un Llama 3 8B Instruct cuantizado en Q4_K_M con una API compatible con OpenAI (`/v1/chat/completions`) sobre hardware AMD, en particular el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El paquete se publica como borrador (`Draft runtime`) y depende de una revisión concreta de `loom-port` (`c78994a957`) y de `ROCm/hrx-system` (`4804a0259e`); las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo sin recompilar `loom-serve`.

El modelo subyacente es un transformer denso de 8.000 millones de parámetros con 8.192 tokens de contexto por petición, licencia MIT en este repositorio y pesos en formato GGUF Q4_K_M. El repositorio ocupa 0,0 GB y no incluye pesos en safetensors ni datos de entrenamiento propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3 8B Instruct, checkpoint GGUF Q4_K_M empaquetado como programas Loom) |
| Parametros totales | 8.000 millones (8B, segun el checkpoint base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens por peticion (segun la tabla de features del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom no publica otras variantes |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT (segun metadatos del repositorio y model card) |
| Formato de pesos | GGUF (`Meta-Llama-3-8B-Instruct.Q4_K_M.gguf`) empaquetado como `weights.loom` y `program/*.loom` |
| Tamano del repositorio | 0,0 GB |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Modelo base | `MaziyarPanahi/Meta-Llama-3-8B-Instruct-GGUF` @ `4ece958` |
| Generador | `loom-port` commit `c78994a957`, contra `ROCm/hrx-system` `4804a0259e` |
| Esquema de tarjeta | `loom-card/3`, generador `7742274` |

## Arquitectura y entrenamiento

El modelo subyacente es Meta-Llama-3-8B-Instruct, un transformer decoder-only denso de 8.000 millones de parámetros con atención causal estándar y tokenizador BPE de Llama 3. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento; esos datos corresponden a la model card original de Meta, que no se incluye aquí.

La innovación técnica de este repositorio no está en el modelo sino en el pipeline de empaquetado: `loom-port` traduce el checkpoint GGUF a programas Loom (`.loom`) y a un fichero `weights.loom`, junto con `tokenizer.json` y `llm_config.json`, para ejecutarlos sobre el runtime `hrx-loom` en GPUs AMD. La generación se realiza sin un LLM en el bucle, es decir, es una traducción determinista del grafo y los pesos. El paquete expone opciones de ejecución como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria), que son las empleadas en las mediciones de rendimiento declaradas por el autor.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de Llama 3 Instruct, servida mediante `/v1/chat/completions`.
- Contexto de 8.192 tokens por petición y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia limitada a una petición simultánea.
- Tool calling: no aplicable según la tabla de features del paquete.
- Razonamiento o modo thinking: no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado no determinado en la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local sobre hardware AMD: el paquete se sirve con `loom-serve` o Lemonade y expone una API compatible con OpenAI, lo que permite sustituir un endpoint remoto por inferencia local en un APU Strix Halo sin reescribir el cliente.
- Prototipado de aplicaciones de chat con contexto medio: con 8.192 tokens de ventana y 4.096 de salida, cubre conversaciones multi-turno y resúmenes de documentos de varias páginas en un único turno.
- Evaluación de la pila Loom frente a llama.cpp: el paquete incluye un conjunto de gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, entre otros) pensados para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Integración en pipelines de desarrollo con cliente OpenAI: al aceptar el esquema `/v1/chat/completions`, puede conectarse a frameworks que ya hablan con la API de OpenAI para tareas de generación de texto y resumen en local.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local sobre GPU AMD, los prompts no salen de la máquina, lo que encaja en escenarios de análisis de texto interno.
- Banco de pruebas para portar otros GGUF a Loom: el repositorio sirve como ejemplo reproducible del flujo `loom-fetch` + `loom-serve` con un checkpoint conocido de 8B en Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" para este paquete, y que todos los gates de corrección figuran como "not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es Q4_K_M de un modelo de 8B, lo que en la práctica ronda los 5-6 GB de pesos, pero el paquete no publica una cifra de memoria del pool.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con el dispositivo `amdgpu://` en `loom-serve`.
- GPU recomendadas: no disponible; el paquete está orientado a AMD ROCm/hrx-system y no menciona A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada; el único hardware citado es el APU Strix Halo.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/MaziyarPanahi-Meta-Llama-3-8B-Instruct-loom`) y descarga con `loom-fetch`. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete sin recompilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo están pendientes de repetir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/MaziyarPanahi-Meta-Llama-3-8B-Instruct-loom` | 8B denso | 8.192 tokens | Loom (`.loom`, `weights.loom`) sobre GGUF Q4_K_M | MIT | Borrador de runtime; requiere `loom-serve` recompilado |
| `MaziyarPanahi/Meta-Llama-3-8B-Instruct-GGUF` | 8B denso | 8.192 tokens (Llama 3) | GGUF (Q4_K_M y otras) | Licencia de Llama 3 (no MIT) | Checkpoint fuente; se ejecuta con llama.cpp u otros runtimes GGUF |
| Meta-Llama-3-8B-Instruct (original) | 8B denso | 8.192 tokens | safetensors | Licencia de Llama 3 | Pesos originales de Meta; requiere runtime estándar (vLLM, TGI, transformers) |

La diferencia principal frente a los dos anteriores no es de calidad ni de parámetros, sino de formato y runtime: este repositorio empaqueta el mismo modelo para la pila Loom sobre AMD, mientras que el GGUF de MaziyarPanahi y el checkpoint original de Meta se ejecutan en runtimes más extendidos.

## Limitaciones y advertencias

- Es un borrador de runtime: la propia model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete y hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Todos los gates de corrección figuran como "not yet re-measured", por lo que no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp en esta configuración.
- Las mediciones de rendimiento en Strix Halo están pendientes de repetir; no hay cifras de latencia ni throughput.
- Concurrencia limitada a una petición simultánea, lo que restringe su uso en servicios con varios usuarios.
- Sin tool calling, sin modo de razonamiento, sin decodificación especulativa y sin entrada de imagen o audio.
- El estado del muestreo (temperature, top_k, seed) figura como "not determined".
- Riesgo de alucinación y sesgos: no hay datos específicos en la información proporcionada; son los propios de Llama 3 8B Instruct.
- Licencia: el repositorio declara MIT, pero el modelo base es Llama 3 de Meta, cuya licencia original impone condiciones adicionales de uso; conviene verificar la compatibilidad antes de un uso comercial.
- El repositorio ocupa 0,0 GB según los metadatos, lo que sugiere que los artefactos pueden no estar completos o que el tamaño no se ha calculado; conviene comprobar los ficheros antes de desplegar.
- Los resultados de la búsqueda web proporcionados corresponden a Loom (la herramienta de grabación de vídeo) y a una marca de ropa homónima, no al runtime Loom para AMD; no son relevantes para esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Meta-Llama-3-8B-Instruct-loom
- Checkpoint GGUF base: https://huggingface.co/MaziyarPanahi/Meta-Llama-3-8B-Instruct-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
