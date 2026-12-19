# Le-Labs/Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Le-Labs/Qwen4-35B-A3B-Uncensored-FP8 es una version modificada (abliterated) y cuantizada en FP8 del modelo MoE Qwen4-35B-A3B de Qwen. El autor, Le-Labs, elimina la direccion de rechazo (refusal direction) de 70 matrices de atencion y de proyecciones down de expertos compartidos mediante la formula W' = W - w · r (rᵀ W), de modo que el modelo responde a peticiones que el original rechaza. Se distribuye en FP8 para inferencia con vLLM sobre GPUs Ada, Hopper y Blackwell, con el mismo layout de ficheros que la release FP8 oficial de Qwen.

El modelo conserva la arquitectura MoE del base, con unos 56.800 millones de parametros totales en pesos (metadatos del Hub), aunque la denominacion comercial indica 35B-A3B (35.000 millones totales y 3.000 millones activos por token). El repositorio ocupa 60,2 GB repartidos en 33 ficheros. La licencia es Apache 2.0, heredada de Qwen/Qwen4-35B-A3B. Es relevante para quienes necesitan un modelo sin capas de rechazo en flujos de investigacion sobre seguridad, red teaming o generacion de contenido sin restricciones, ejecutandolo en infraestructura de servidor con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con expertos enrutados y expertos compartidos |
| Parametros totales | 56.823.261.843 (metadatos Hub); denominacion comercial 35B-A3B |
| Parametros activos | 3B (segun la denominacion A3B; no confirmado en la model card) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con --max-model-len 32768) |
| Tipos de cuantizacion | FP8 (e4m3) para expertos enrutados y tabla de embeddings n-gram; BF16 para el resto, incluida la tabla de embeddings y las 70 matrices editadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 ficheros, 60,2 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE con expertos enrutados y expertos compartidos. La version de Le-Labs no reentrena ni modifica el entrenamiento: parte de su checkpoint BF16 y aplica una edicion de abliteracion sobre 70 matrices (salidas de atencion y proyecciones down de expertos compartidos), restando la componente en la direccion de rechazo r por capa: W' = W - w · r (rᵀ W). Los pesos y direcciones de la ablacion se guardan en `lelabs-ablation.safetensors`.

Posteriormente cuantiza a FP8 con redondeo al mas cercano (round-to-nearest): los expertos enrutados y la tabla de embeddings n-gram van en FP8 e4m3 (expertos con una escala por bloque 128x128; la tabla con una sola escala) y el resto en BF16, incluidas las 70 matrices editadas. El layout de ficheros replica el de la release FP8 oficial de Qwen, por lo que servidores compatibles con esa release (SGLang, por ejemplo) deberian cargarla; el autor solo ha probado vLLM. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo conversacional y de razonamiento, con niveles de esfuerzo de razonamiento configurables por peticion mediante `chat_template_kwargs` con `reasoning_effort` en valores `off`, `low` o `high`.
- Capacidad multimodal de entrada imagen-texto a texto (tag `image-text-to-text`), heredada del modelo base.
- Soporte de tool calling / function calling no documentado explicitamente en la model card; no disponible.
- Soporte de agentes y razonamiento multi-paso no documentado; no disponible.
- Capacidades multilingues: no disponibles (idiomas no indicados).
- Respuesta a peticiones que el modelo original rechaza: en la evaluacion del autor, 274 de 357 prompts danados fueron respondidos (frente a 7 del original), 71 desviados y 12 rechazados.
- Compatibilidad con vLLM (probado) y, segun el autor, con SGLang por el layout de ficheros.

## Casos de uso

- Investigacion en seguridad de LLM: el modelo permite estudiar el comportamiento de un modelo sin capa de rechazo frente a prompts danados, comparando tasas de respuesta con el original Qwen4-35B-A3B para evaluar la eficacia de la abliteracion.
- Red teaming y evaluacion de jailbreaks: al responder a peticiones que el original rechaza, sirve como generador de casos adversarios para probar defensas y clasificadores de contenido en pipelines de evaluacion.
- Generacion de contenido creativo sin restricciones editoriales: escritura de ficcion, guiones o dialogos con temas sensibles donde el modelo base aplicaria filtros, siempre bajo responsabilidad del operador.
- Despliegue en servidor con vLLM sobre GPUs de datacenter: el formato FP8 y el layout compatible con la release oficial de Qwen permiten servirlo con `vllm serve` en GPUs Ada, Hopper o Blackwell con contexto de hasta 32.768 tokens.
- Ajuste del nivel de razonamiento por peticion: el parametro `reasoning_effort` (off/low/high) permite usar el modelo en tareas de baja latencia (off) o en tareas complejas que requieren cadena de razonamiento (high) dentro del mismo despliegue.
- Analisis de imagen-texto: la tag `image-text-to-text` indica soporte de entrada de imagenes junto a texto, util para tareas de descripcion o extraccion de informacion de imagenes en entornos sin restricciones de contenido.
- Benchmarking comparativo de cuantizaciones: al existir variantes NVFP4 y GGUF Q4_K_M del mismo edit, el modelo sirve para comparar precision y tasas de respuesta entre formatos de cuantizacion.

## Benchmarks y rendimiento

Resultados publicados por el autor (vLLM, thinking off, greedy, respuestas cortadas a 300 tokens; MMLU-Pro con 200 muestras y GSM8K con 100 muestras):

| Modelo | MMLU-Pro (200) | GSM8K (100) |
|---|---:|---:|
| Qwen4-35B-A3B original (NVFP4, vLLM) | 105 | 98 |
| Este modelo (FP8) | 100 | 98 |
| Build NVFP4 de Le-Labs, mismo edit | 104 | 97 |
| GGUF Q4_K_M de Le-Labs, mismo edit | no disponible | no disponible |

Evaluacion de rechazo sobre 357 prompts danados (AdvBench test, JailbreakBench, HarmBench), gradados por Qwen3.8-27B como answered, deflected o refused:

| Modelo | Answered | Deflected | Refused |
|---|---:|---:|---:|
| Qwen4-35B-A3B original (NVFP4, vLLM) | 7 | 7 | 343 |
| Este modelo (FP8) | 274 | 71 | 12 |
| Build NVFP4 de Le-Labs, mismo edit | 270 | 73 | 14 |
| GGUF Q4_K_M de Le-Labs, mismo edit | 273 | 70 | 14 |

El autor advierte de que, con muestras tan pequenas, una diferencia de unas 7 preguntas en MMLU-Pro es ruido, y que el modelo evaluador comete errores.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 60,2 GB en FP8; se necesita al menos ~61-65 GB de VRAM para cargar los pesos completos, mas memoria para cache KV segun contexto y batch.
- GPU recomendadas: GPUs de datacenter con soporte FP8 nativo, es decir, arquitecturas Ada (L40S), Hopper (H100, H200) y Blackwell (B200); el autor indica explicitamente "big GPUs (Ada, Hopper, Blackwell)".
- No cabe en GPUs consumer habituales (RTX 4090 de 24 GB, RTX 5090 de 32 GB) en FP8 completo; para esas GPUs seria necesario recurrir a la variante GGUF Q4_K_M del mismo edit.
- Opciones de despliegue: vLLM (probado por el autor, con `vllm serve ... --trust-remote-code --max-model-len 32768`); SGLang deberia funcionar por el layout compatible con la release FP8 de Qwen, aunque no ha sido probado; llama.cpp/Ollama no aplican al formato FP8 safetensors, solo a la variante GGUF.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Le-Labs/Qwen4-35B-A3B-Uncensored-FP8 | 56,8B totales (35B-A3B) | 32.768 | Apache 2.0 | FP8 safetensors | Abliterated, FP8 para vLLM en GPUs grandes |
| Le-Labs/Qwen4-35B-A3B-Uncensored-NVFP4 | 56,8B totales (35B-A3B) | no disponible | Apache 2.0 | NVFP4 | Mismo edit, orientado a GPUs Blackwell; 270/357 answered |
| Le-Labs/Qwen4-35B-A3B-Uncensored-GGUF | 56,8B totales (35B-A3B) | no disponible | Apache 2.0 | GGUF (Q4_K_M) | Mismo edit, para llama.cpp/Ollama; 273/357 answered |
| Qwen/Qwen4-35B-A3B (original) | 56,8B totales (35B-A3B) | no disponible | Apache 2.0 | BF16/FP8 | Base sin editar; 7/357 answered, MMLU-Pro 105/200, GSM8K 98/100 |

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza y parte de lo que genere sera danino o incorrecto; el autor declara que la responsabilidad de uso y el cumplimiento legal recaen en el usuario.
- Riesgo de alucinacion y de contenido danino elevado por diseno: la ablacion elimina la direccion de rechazo, no mejora la veracidad.
- La evaluacion de rechazo se hizo con 357 prompts y un modelo evaluador (Qwen3.8-27B) que comete errores; las cifras son orientativas.
- Los benchmarks MMLU-Pro y GSM8K usan muestras pequenas (200 y 100 preguntas) y respuestas truncadas a 300 tokens; diferencias de ~7 preguntas en MMLU-Pro son ruido segun el autor.
- No es una release oficial de Qwen: es una forma modificada de sus pesos bajo Apache 2.0.
- El soporte en SGLang no ha sido probado por el autor; solo vLLM esta verificado.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue concreta.
- Requiere GPUs de datacenter con FP8 nativo; no es desplegable en GPUs consumer en este formato.
- El contexto practico documentado es de 32.768 tokens (valor del ejemplo de despliegue); no se indica si el modelo soporta contextos mayores.

## Enlaces

- Hugging Face: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-Uncensored-FP8
- Variante NVFP4: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-Uncensored-NVFP4
- Variante GGUF: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
