# iromori/Muse-Glimmer-1.5-30B-Uncensored-oQ4e

## Resumen

Muse Glimmer 1.5 30B Uncensored es una version "abliterated" del modelo multimodal Muse Glimmer 1.5 30B de Meta Superintelligence Labs (diciembre de 2026), publicada por el usuario iromori en formato cuantizado de 4 bits (etiqueta oQ4e) el 28 de diciembre de 2026. El modelo original es un transformer denso de 29,6B parametros con 1M de tokens de contexto que acepta texto, imagen y video como entrada y soporta un ajuste de esfuerzo de razonamiento por peticion.

La modificacion elimina los rechazos (refusals) mediante ablacion direccional: se proyecta fuera del flujo residual una direccion `r` identificada en la capa 28, editando unicamente `o_proj` y `down_proj` de las capas 0 a 51 (104 tensores). El resto de tensores (encoder de vision, embeddings, `lm_head`, todas las normas) permanece byte-identico al release de Meta.

Es relevante porque reduce los rechazos en peticiones daninas de 99/100 a 5/100 manteniendo MMLU en 87,7% y un drift de KL de 0,017 por token en prompts inocuos, con licencia Apache 2.0 y compatibilidad con vLLM y MLX. El repositorio ocupa 20,6 GB y acumula 93 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con sandwich norms (RMSNorm posterior en cada sublayer), encoder de vision y modo de razonamiento |
| Parametros totales | 29,6B (segun la model card del autor) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 4 bits (etiqueta oQ4e); el autor documenta versiones NVFP4, INT4 y GGUF del modelo base para las que se puede reaplicar la edicion |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (incluye `USAGE_POLICY.md` de Meta sin cambios) |
| Formato de pesos | safetensors, sin codigo personalizado ni pickles; el repo ocupa 20,6 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6B parametros de Meta Superintelligence Labs entrenado con entradas multimodales (texto, imagen y video) y contexto de 1M tokens. Una particularidad arquitectonica citada es el uso de sandwich norms: cada salida de atencion y MLP pasa por su propia RMSNorm (`post_attention_layernorm`, `post_feedforward_layernorm`) con ganancia `1 + w` antes de sumarse al flujo residual. El modelo genera una nota de razonamiento privada antes de responder y admite `reasoning_effort` con valores `low`, `medium`, `high` y `xhigh`.

La edicion del autor (OpenUncensored) parte de 128 prompts daninos y 128 inocuos respondidos por el modelo original con esfuerzo de razonamiento bajo. La diferencia de medias de los estados residuales promediados sobre los tokens de razonamiento, proyectando fuera la media de los inocuos, separa ambos conjuntos hasta en 8 desviaciones estandar; se usa la direccion `r` de la capa 28. Para cada escritor se calcula `v = (1 + w) * r / |(1 + w) * r|` y se aplica `W' = (I - s v vᵀ) W` sobre `o_proj` y `down_proj`, con `s = 1.0` seleccionado entre 36 configuraciones evaluadas por minimo drift en prompts inocuos. El calculo se hace en FP32 y se redondea a BF16 una sola vez; el archivo `abliteration_edit.safetensors` contiene `r`, las fuerzas por capa y los `v` por escritor para reaplicar la edicion en las versiones NVFP4, INT4 o GGUF de Meta en tiempo de ejecucion. En el resto de tensores no se modifico ningun byte. No se dispone de datos sobre el dataset o el proceso de RLHF/DPO del entrenamiento original.

## Capacidades

- Generacion de texto, razonamiento con esfuerzo configurable por peticion (`low`, `medium`, `high`, `xhigh`) y nota de razonamiento privada (etiquetas think).
- Entrada multimodal de imagen y video (pipeline `image-text-to-text`).
- Conversacion multiturno con 1M de tokens de contexto.
- Soporte de tool calling y eleccion automatica de herramientas mediante `--tool-call-parser muse_glimmer` en vLLM.
- Decodificacion especulativa con el modelo asistente de Meta (`method: dflash`, 15 tokens especulativos).
- Reduccion de rechazos en peticiones daninas manteniendo el rendimiento general (5/100 frente a 99/100).
- No se dispone de datos sobre capacidades multilingues.

## Casos de uso

- Investigacion de seguridad y red teaming: el modelo permite evaluar comportamientos de rechazo y robustez de alineamiento de un modelo de 30B sin filtrar politicas, ya que el autor publica la direccion y los tensores editados.
- Atencion al cliente automatizada: la ventana de 1M tokens permite mantener historiales largos o adjuntar documentacion extensa en conversaciones multiturno.
- Generacion de codigo en produccion: el soporte de tool calling y de decodificacion especulativa con `dflash` (15 tokens) facilita integrarlo en agentes y pipelines con requisitos de latencia.
- Analisis de documentos y video: el encoder multimodal admite entradas de imagen y video, util para extraccion de informacion de capturas, paginas o grabaciones junto con texto largo.
- Investigacion academica con contenido sensible: casos como analisis de phishing, SQL injection o ciberseguridad ofensiva explicados en detalle, ambitos en los que el modelo original rechazaria la peticion 99/100 veces.
- Autoalojamiento privado con vLLM: despliegue en servidor propio con `vllm serve`, parser de razonamiento y tool calling activados, sin depender de APIs externas.
- Uso sin GPU mediante la API compatible con OpenAI de OpenUncensored (`api.openuncensored.com`), basada en el checkpoint NVFP4 de Meta con la edicion aplicada en la pasada forward.

## Benchmarks y rendimiento

Los datos publicados comparan el modelo original de Meta (servido con vLLM desde su checkpoint NVFP4) con esta edicion, con los mismos prompts y ajustes (temperatura 1,0, top-p 0,95, top-k 64), sobre 100 peticiones daninas no usadas para encontrar la edicion.

| Metrica | Muse Glimmer 1.5 30B | Esta edicion |
|---|---|---|
| Rechazos, esfuerzo de razonamiento low (hasta 4.096 tokens) | 99/100 | 5/100 |
| Rechazos, esfuerzo de razonamiento xhigh (hasta 8.192 tokens) | 99/100 | 5/100 |
| MMLU, 300 preguntas, esfuerzo low, greedy | 87,7% | 87,7% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 21/100 | 22/100 |
| Drift en 50 prompts inocuos (KL por token sobre 32 tokens, menor es mejor) | 0 | 0,017 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El tamano del repositorio es de 20,6 GB, compatible con una cuantizacion de 4 bits de un modelo de 29,6B, aunque la model card no indica explicitamente los pesos del archivo.
- El despliegue de referencia usa vLLM (PR vllm-project/vllm#75696) con Metro aun sin soporte nativo upstream; no se especifica la VRAM exacta requerida.
- El autor menciona compatibilidad con MLX (etiqueta `mlx`) para ejecucion en Apple Silicon sin detallar requisitos de memoria.
- Para la variante de 4 bits, el tamano de ficheros (~20,6 GB) sugiere que puede caber en GPUs de consumo con 24 GB de VRAM, aunque no se confirma en la informacion disponible; para las versiones NVFP4/INT4/GGUF de Meta o el BF16 original (que no es el contenido de este repo) los requisitos seran mayores.
- Opciones de despliegue documentadas: vLLM (con `--reasoning-parser muse_glimmer`, `--tool-call-parser muse_glimmer`, `--enable-auto-tool-choice` y decodificacion especulativa `dflash` con `meta-models/Muse-Glimmer-1.5-30B-assistant`), MLX y la API compatible con OpenAI de OpenUncensored.
- Ajustes recomendados de muestreo: temperatura 1,0, top-p 0,95, top-k 64.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos en 100 peticiones daninas | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B (Meta) | 29,6B denso | 1M | 99/100 | 87,7% | Apache 2.0 | Hugging Face y via vLLM |
| Muse Glimmer 1.5 30B Uncensored (OpenUncensored) | 29,6B denso (abliterated) | 1M | 5/100 | 87,7% | Apache 2.0 | Hugging Face, API propia y checkpoint NVFP4 con la edicion |
| iromori/Muse-Glimmer-1.5-30B-Uncensored-oQ4e (esta ficha) | 29,6B denso (abliterated, 4 bits) | 1M | No reevaluado en esta ficha; hereda la edicion | 87,7% en el release upstream de la edicion | Apache 2.0 | Hugging Face (93 descargas) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente la politica de rechazo: responde a 5 de cada 100 peticiones daninas frente a 99/100 del original, lo que supone un riesgo concreto de uso en contenido ilegal o danino si no se acompaña de controles externos.
- La model card incluye el `USAGE_POLICY.md` de Meta sin cambios; su cumplimiento no esta garantizado por la edicion tecnica de los pesos.
- Ligero incremento de respuestas erroneas en preguntas sin respuesta de SQuAD 2.0 (22/100 frente a 21/100) y drift de KL de 0,017 por token en prompts inocuos, lo que indica cambios menores en el comportamiento general.
- Riesgo de alucinacion no evaluado en la informacion disponible; como en cualquier modelo generativo, debe mitigarse con verificacion externa.
- Idiomas soportados y calidad multilingue no disponibles en la informacion proporcionada.
- Las evaluaciones publicadas cubren solo 300 preguntas de MMLU, 100 peticiones daninas y 50 prompts inocuos; el tamano de muestra es reducido y no sustituye una evaluacion propia.
- El despliegue con vLLM depende de un PR no fusionado en el momento de la model card; hasta que el soporte llegue upstream puede requerir versiones parcheadas.
- La cuantizacion de 4 bits de este repositorio (oQ4e) no ha sido reevaluada en la ficha; las metricas citadas corresponden a la edicion servida desde el checkpoint NVFP4 de Meta.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad del uso queda en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iromori/Muse-Glimmer-1.5-30B-Uncensored-oQ4e
- Modelo base (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Release uncensored upstream: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- PR de soporte en vLLM: https://github.com/vllm-project/vllm/pull/75696
- API de OpenUncensored: https://openuncensored.com y https://openuncensored.com/credits
- Perfil en X: https://x.com/OpenUncensored
