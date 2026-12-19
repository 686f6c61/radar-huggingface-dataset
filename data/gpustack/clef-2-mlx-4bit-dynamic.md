# gpustack/Clef-2-MLX-4bit-dynamic

## Resumen

Clef-2-MLX-4bit-dynamic es una cuantizacion en 4 bits con precision mixta del modelo multimodal Cloudflare/clef-2, publicada por gpustack y optimizada para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo base emplea una arquitectura de mezcla de expertos (`qwen4_moe`) orientada a toma de decisiones no autoregresiva, y esta variante conserva intacta la torre de vision en BF16 asi como la cabeza de decision (`joint_head.safetensors`, unos 208,25 MiB) para no degradar la capacidad multimodal ni la salida estructurada.

La relevancia de esta ficha radica en que es una cuantizacion "dynamic" con overrides de precision por modulo: las proyecciones mas sensibles se mantienen en 8 y 6 bits, mientras que el resto baja a 4 bits, lo que reduce el peso total a aproximadamente 31,12 GiB repartidos en 33 shards. Esta pensada para ejecutarse con Genie, un motor de inferencia de binario unico para Apple Silicon con kernels Metal/Metal 4 y endpoint nativo `POST /v1/systemone` para inferencia de decisiones.

Al tratarse de un checkpoint cuantizado derivado de otro modelo, no introduce entrenamiento nuevo: hereda las capacidades, idiomas y limitaciones del modelo base, y anade las restricciones propias de la cuantizacion y del ecosistema MLX/Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (`qwen4_moe`) multimodal con torre de vision y cabeza de decision no autoregresiva (`JointSchemaHead`) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y no se debe inferir el tamano a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit dinamica con precision mixta: 8-bit (`Q8G64`), 6-bit (`Q6G64`) y 4-bit (`Q4G64`) con `group_size = 64`, metodo `rtn`, empaquetado `affine` de MLX; torre de vision, normas, routers MoE y cabeza de decision preservados en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX, 33 shards, ~31,12 GiB) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 se etiqueta como `qwen4_moe`, es decir, una arquitectura transformer de mezcla de expertos. Esta variante cuantizada mantiene la topologia del modelo original pero aplica una politica de precision mixta por modulo: `lm_head`, `embed_tokens`, `input_mix_weight_down`, `input_mix_weight_up`, `in_proj_a` e `in_proj_b` (274 overrides) se cuantizan a 8 bits; `in_proj_qkv`, `in_proj_z`, `out_proj`, `down_proj`, `gate_proj` y `up_proj` (252 overrides) a 6 bits; el resto de proyecciones a 4 bits. La torre de vision (`vision_tower.*`), las normas, los routers MoE (`mlp.gate`), `A_log`, `dt_bias` y `conv1d` se conservan en BF16, al igual que `joint_head.safetensors` (~208,25 MiB).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion tecnica destacable de esta publicacion es la cuantizacion dinamica con overrides por modulo en safetensors alineados a cabeceras de 64 bytes y sin claves de relleno virtual, lo que permite cargar el checkpoint en MLX con precisiones distintas segun la capa. El modelo esta disenado para inferencia de decisiones no autoregresiva mediante el endpoint `/v1/systemone`, no para generacion de texto libre convencional.

## Capacidades

- Inferencia de decisiones estructuradas: el endpoint `POST /v1/systemone` acepta un estado (`state`) y un conjunto de preguntas tipadas (por ejemplo, `noul`) y devuelve respuestas de decision, no texto generativo.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`): la torre de vision se conserva en BF16 para mantener la calidad de la entrada visual.
- Conversacion: el modelo esta etiquetado como `conversational`.
- Razonamiento de un solo paso (`systemone`): la cabeza de decision `JointSchemaHead` produce salidas estructuradas directamente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el diseno es no autoregresivo y de un solo paso.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo de pensamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Enrutamiento y toma de decisiones en pipelines de agentes: el modelo evalua un estado JSON y responde preguntas booleanas o tipadas (`is_ready`, etc.) en una sola pasada, lo que lo hace adecuado como arbitro de decisiones dentro de un orquestador sin coste de generacion autoregresiva.
- Validacion de estado en sistemas de automatizacion: dado un estado estructurado, el modelo puede comprobar condiciones de precondicion antes de ejecutar acciones, aprovechando la cabeza de decision en BF16 para mantener la fidelidad de la salida.
- Clasificacion multimodal asistida por imagen: al conservar la torre de vision en BF16, puede recibir una imagen junto con texto y emitir decisiones estructuradas, por ejemplo para verificar si una captura de pantalla cumple un criterio.
- Inferencia local en Mac Apple Silicon: el checkpoint esta pensado para ejecutarse con Genie en un Mac con Apple Silicon (macOS 14.0+ compatible, macOS 26.0+ recomendado), lo que permite desplegar el modelo en estaciones de trabajo sin GPU dedicada.
- Servicio de decision como API local: `genie serve` expone `POST /v1/systemone` en `127.0.0.1:8000`, integrable en herramientas locales de desarrollo o scripts de CI que necesiten decisiones reproducibles.
- Evaluacion de modelos cuantizados: util para investigadores que quieran medir el impacto de la precision mixta (8/6/4 bits con overrides) frente al modelo base Cloudflare/clef-2 en tareas de decision multimodal.
- Prototipado de esquemas de decision personalizados: el endpoint acepta preguntas con tipo e instrucciones, lo que permite definir nuevos esquemas de decision sin reentrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el checkpoint pesa aproximadamente 31,12 GiB en disco (33 shards), por lo que se necesita al menos esa cantidad de memoria unificada disponible en el Mac, mas overhead de contexto y kernels. No se dispone de una cifra oficial de VRAM de inferencia.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (los modelos con 32 GiB o mas de UMA son los candidatos naturales, aunque no se especifica un minimo oficial en la informacion proporcionada). No aplica a A100, H100 ni RTX 4090, ya que el formato es MLX y el motor recomendado es Genie para Apple Silicon.
- Cabe en consumer GPU: no en el sentido convencional; esta orientado a Mac Apple Silicon con memoria unificada, no a GPUs NVIDIA/AMD con CUDA o ROCm.
- Opciones de despliegue: Genie (`npm install -g --ignore-scripts @gpustack/genie`, `genie serve --model-hf gpustack/Clef-2-MLX-4bit-dynamic`), con soporte de `genie start`, `genie ps`, `genie logs -f` y `genie stop`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpustack/Clef-2-MLX-4bit-dynamic | No disponible (checkpoint cuantizado ~31,12 GiB) | No disponible | MLX safetensors / Genie | Apache 2.0 | Hugging Face |
| Cloudflare/clef-2 (modelo base) | No disponible en la informacion proporcionada | No disponible | Original (no especificado) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones MLX de modelos MoE comparables | No disponible | No disponible | MLX safetensors | Variable | No disponible |

La unica comparativa documentada en la informacion disponible es frente al modelo base Cloudflare/clef-2, del que este checkpoint es una cuantizacion (`base_model_relation: quantized`). No se han encontrado en la informacion proporcionada modelos alternativos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Es un checkpoint cuantizado: la precision mixta 8/6/4 bits introduce degradacion frente al modelo base en BF16, aunque la torre de vision y la cabeza de decision se preserven en BF16.
- Dependencia de plataforma: el formato MLX y el motor Genie estan restringidos a Apple Silicon (macOS 14.0+ compatible, macOS 26.0+ recomendado) y requieren Node.js 18+ para instalar Genie.
- No es un modelo de generacion de texto libre: el uso previsto es la inferencia de decisiones no autoregresiva via `/v1/systemone`; no se documenta su comportamiento como chat generativo.
- Idiomas soportados no declarados: no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible: no se puede planificar el uso con entradas largas sin verificacion previa.
- Sesgos y riesgo de alucinacion: no se documentan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada; al ser un modelo de decision estructurada, el riesgo principal es una respuesta de decision incorrecta mas que texto inventado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Cloudflare/clef-2 y de las dependencias (Genie, MLX) antes de produccion.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni los requisitos de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Clef-2-MLX-4bit-dynamic
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Motor de inferencia Genie: https://github.com/gpustack/genie
