# infosave/Qwen3.8-Flash-Next-hot-cmf

## Resumen

Qwen3.8-Flash-Next-hot-cmf es una cuantización de precisión mixta del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario infosave bajo el ecosistema CMF y el motor de inferencia cortiq (Rust, sin Python ni frameworks de ML). La idea central es un reparto selectivo de bits: los expertos del modelo MoE se almacenan en 2 bits (GPTQ-calibrado), pero el experto compartido y los 28 expertos más usados de cada capa se guardan completos en 8 bits, lo que reduce la perplejidad en código de 4,438 (archivo 2-bit estándar) a 4,167, acercándose al archivo 4-bit de 97 GB (4,111) con solo 83,81 GB.

El archivo está diseñado para ejecutarse en una única GPU con los expertos en streaming desde la RAM del sistema, lo que permite servir un modelo MoE de gran tamaño en tarjetas de consumo como la RTX 5090 (32 GB). Incluye además un cabezal de predicción multi-token (`.mtp.cmf`) opcional para decodificación especulativa y un perfil de enrutamiento (`flashnext.profile`) que precalienta la caché de expertos.

Es relevante porque demuestra una técnica de cuantización guiada por el enrutamiento real del MoE: en lugar de subir bits de forma uniforme o por neuronas, se elevan a 8 bits las unidades que el modelo realmente activa (el experto compartido y los 28 expertos más frecuentes por capa, que concentran el 43 % de Σ(w·act)²), obteniendo la mayor parte de la ganancia de calidad a un coste de tamaño muy inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3.8-Flash-Next); cuantización q2tp-v2 con tubos 8-bit |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE; 512 expertos por capa según la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit gate/up + 4-bit down (GPTQ-calibrado) en expertos; 8-bit en experto compartido, 28 expertos más usados por capa, atención, embeddings y cabeza de salida |
| Idiomas soportados | en, ru, zh |
| Licencia | qwen-community-1.0 (etiqueta `other`, enlace a la licencia del modelo base) |
| Formato de pesos | CMF (archivo propio de cortiq), con `.mtp.cmf` opcional y `flashnext.profile` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Qwen, con 512 expertos por capa según los datos de la model card. Esta publicación no es un entrenamiento nuevo, sino una cuantización post-entrenamiento del checkpoint bf16 de Qwen3.8-Flash-Next. Los expertos se almacenan en formato q2tp-v2: 2 bits en las proyecciones gate y up, 4 bits en down, con calibración GPTQ. La atención, los embeddings y la cabeza de salida se mantienen en 8 bits.

La innovación principal es la selección de "tubos" (tubes) en 8 bits guiada por el enrutamiento: el experto compartido (que se ejecuta en cada token) y los 28 expertos más activos de cada capa se almacenan íntegros en 8 bits, con las filas gate/up tomadas del checkpoint bf16 y las columnas down tomadas del propio archivo 2-bit calibrado; las filas correspondientes se ponen a cero en las tripletas 2-bit. En la GPU, dos kernels pequeños suman el tubo ganador a la salida MoE del token. Los tubos permanecen residentes (6,5 GB), reduciendo el presupuesto disponible para la caché de expertos. El archivo `.mtp.cmf` añade un cabezal de predicción multi-token para decodificación especulativa (draft tokens) cuando se coloca junto al modelo con el nombre indicado.

## Capacidades

- Generación de texto en inglés, ruso y chino (idiomas declarados en la model card).
- Razonamiento con modo "thinking": por defecto el modelo razona antes de responder; `--no-think` o `enable_thinking: false` fuerzan respuesta directa.
- Generación de código: la model card incluye ejemplos de funciones en Rust con tests y mide perplejidad sobre código Rust.
- Soporte de tool calling / function calling en el servidor compatible con OpenAI (`/v1/chat/completions` con campo `tools`).
- Decodificación especulativa mediante el cabezal MTP opcional (activo bajo `temperature: 0`).
- Streaming de respuestas en el endpoint de chat completions.
- Ejecución con expertos en streaming desde RAM del sistema, lo que permite modelos mayores que la VRAM disponible.
- No se documentan capacidades de visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistente de código en local: el modelo genera funciones y tests (el ejemplo de la model card es una función Rust que invierte una cadena con su test) y puede servirse con `cortiq serve` en un endpoint compatible con OpenAI para integrarse en editores o pipelines.
- Servidor de chat interno con API OpenAI: `cortiq serve` expone `/v1/chat/completions`, `/v1/completions`, `/v1/models` y `/healthz`, de modo que herramientas existentes que hablan el protocolo OpenAI pueden apuntar a `http://127.0.0.1:8080` sin cambios de cliente.
- Uso con tool calling en automatizaciones: el campo `tools` del endpoint permite conectar el modelo a funciones externas (consulta de APIs, ejecución de comandos controlados) en flujos de asistencia técnica.
- Evaluación de cuantizaciones en investigación: el archivo sirve como caso de estudio reproducible de cuantización guiada por enrutamiento (comparativa de perplejidad 4,167 frente a 4,438 en 2-bit y 4,111 en 4-bit), útil para quien investiga compresión de MoE.
- Despliegue en una sola GPU de consumo: con 83,81 GB de pesos y streaming de expertos desde RAM, cabe en una RTX 5090 de 32 GB con presupuesto de dispositivo de 29 GB, adecuado para prototipos y demos locales sin clúster.
- Procesamiento de texto multilingüe en inglés, ruso y chino: tareas de generación y resumen en esos tres idiomas declarados, con modo thinking para tareas que requieren razonamiento previo.
- Inferencia de baja latencia por token en modo directo: con `--no-think` y decodificación especulativa MTP se evita el coste de la fase de razonamiento cuando solo se necesita una respuesta corta.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí publica perplejidad en código y métricas de rendimiento en una RTX 5090 (32 GB, Vulkan, cortiq 0.8.62, presupuesto de dispositivo de 29 GB):

| Metrica | Valor |
|---|---|
| Perplejidad en código (1.536 tokens de Rust), archivo hot | 4,167 |
| Perplejidad en código, archivo 2-bit estándar (77 GB) | 4,438 |
| Perplejidad en código, archivo 4-bit (97 GB) | 4,111 |
| Perplejidad, solo los 28 expertos en 8 bits | 4,327 |
| Perplejidad, 28 expertos aleatorios en 8 bits | 4,388 |
| Perplejidad, experto compartido en 8 bits | 4,241 |
| Perplejidad, 5 % de neuronas más activas en 8 bits (+6,7 GB) | 4,425 |

Rendimiento en RTX 5090 (32 GB), `cortiq bench --core --ctx N --tokens 60`:

| Prompt (tokens) | Primer token, s (2-bit) | Primer token, s (hot) | Decodificación, tok/s (2-bit) | Decodificación, tok/s (hot) | VRAM pico, MiB (2-bit / hot) |
|---:|---:|---:|---:|---:|---:|
| 1.000 | 3,4 | 9,0 | 59,6 | 27,8 | 30.070 / 30.420 |
| 4.000 | 19,8 | 43,4 | 54,6 | 29,9 | 29.902 / 30.829 |

En una tarjeta de 32 GB el archivo hot corre a aproximadamente la mitad de velocidad que el 2-bit: los tubos residentes (6,5 GB) restan presupuesto a la caché de expertos (23,4 → 17,1 GB), por lo que más expertos se transmiten desde RAM por token, y cada capa ejecuta dos kernels adicionales.

## Requisitos de hardware

- Tamaño de pesos: 83,81 GB el archivo principal, 1,08 GB el cabezal MTP opcional y 98 KB el perfil de enrutamiento.
- VRAM: la model card reporta ejecución en una RTX 5090 de 32 GB con presupuesto de dispositivo de 29 GB (`CMF_GPU_VRAM_MB=29000`) y pico de 30.420 MiB (hot) frente a 30.070 MiB (2-bit). Los expertos se transmiten desde RAM del sistema, por lo que se requiere RAM host suficiente para alojar el archivo completo (no se indica cantidad mínima).
- GPU recomendadas: RTX 5090 (32 GB) es la única medida en la model card. No hay datos para A100, H100 u otras tarjetas. Con más VRAM, la caché de expertos recupera espacio y se reduce el streaming desde RAM.
- Compatibilidad: el motor cortiq usa Vulkan; se requiere cortiq 0.8.62 o superior, porque versiones anteriores no leen los tubos 8-bit y ejecutan el archivo con sus filas a cero.
- Despliegue: `cortiq-cli` (instalación vía `cargo install cortiq-cli --locked` o binarios precompilados), con `cortiq run` para una ejecución puntual y `cortiq serve` para un servidor compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token de 9,0 s (prompt de 1.000 tokens) y 43,4 s (prompt de 4.000 tokens); decodificación de 27,8 y 29,9 tok/s respectivamente en hot. Se midió un único stream; las peticiones concurrentes comparten la tarjeta.
- Si los bancos 8-bit no caben en el presupuesto `CMF_GPU_VRAM_MB`, el archivo se ejecuta por la ruta de host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (ppl en código) | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-hot-cmf (esta ficha) | no disponible (MoE, 512 expertos/capa) | no disponible | 4,167 | 83,81 GB | qwen-community-1.0 | Hugging Face, motor cortiq |
| Qwen3.8-Flash-Next-cmf q2tp-v2 | no disponible | no disponible | 4,438 | 77 GB | qwen-community-1.0 | Hugging Face, motor cortiq |
| Qwen3.8-Flash-Next-cmf q4tp | no disponible | no disponible | 4,111 | 97 GB | qwen-community-1.0 | Hugging Face, motor cortiq |
| Qwen3.8-Flash-Next (base bf16) | no disponible | no disponible | no disponible | no disponible | qwen-community-1.0 | Hugging Face |

Las tres variantes CMF comparten motor y licencia; la diferencia está en el reparto de bits y el tamaño. El archivo hot ocupa 6,81 GB más que el 2-bit y 13,19 GB menos que el 4-bit, situándose en perplejidad entre ambos. No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Licencia `qwen-community-1.0` (etiqueta `other`): es necesario revisar los términos del enlace de licencia del modelo base antes de uso comercial; la model card no detalla restricciones.
- Idiomas limitados a inglés, ruso y chino según la metadata; el rendimiento en castellano no está documentado.
- La perplejidad publicada se mide sobre 1.536 tokens de código Rust; no hay evaluación en otras tareas (razonamiento, matemáticas, multilingüe) ni benchmarks estándar.
- En una GPU de 32 GB la velocidad cae aproximadamente a la mitad respecto al archivo 2-bit (27,8-29,9 tok/s frente a 54,6-59,6 tok/s) por la pérdida de caché de expertos y los dos kernels extra por capa.
- Requiere cortiq 0.8.62 o superior: versiones anteriores producen salidas incorrectas (filas de los tubos 8-bit a cero) sin aviso.
- El modo thinking está activado por defecto; sin `--no-think` o `enable_thinking: false` hay que aumentar `--max-tokens` para no truncar la respuesta.
- La decodificación especulativa con el archivo `.mtp.cmf` solo se activa bajo `temperature: 0` y con el archivo colocado junto al modelo con el nombre exacto.
- El perfil `flashnext.profile` es recomendado pero no contiene pesos; su ausencia afecta al precalentamiento de la caché de expertos.
- Riesgo de alucinación inherente a los modelos de lenguaje: no se documentan mitigaciones específicas ni datos de sesgo.
- El servidor `cortiq serve` escucha en todas las interfaces (`0.0.0.0`) si no se especifica `--host`, lo que expone la API en la red local.
- Un solo stream medido; no hay datos de rendimiento con peticiones concurrentes.
- La cuantización a 2 bits en la mayoría de expertos implica pérdida de calidad frente al checkpoint bf16 (no se publica la perplejidad del base para cuantificarla).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Qwen3.8-Flash-Next-hot-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Página estándar de la cuantización CMF (archivos 2-bit y 4-bit): https://huggingface.co/infosave/Qwen3.8-Flash-Next-cmf
- Repositorio CMF: https://github.com/infosave2007/cmf
- Binarios precompilados de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil de usuario en Hugging Face: https://huggingface.co/infosave
