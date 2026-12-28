# iromori/Muse-Glimmer-1.5-30B-Uncensored-oQ4e

## Resumen

Muse Glimmer 1.5 30B Uncensored (oQ4e) es una version "abliterada" del modelo multimodal Muse Glimmer 1.5 30B, publicado por iromori sobre el checkpoint de Meta Superintelligence Labs (diciembre de 2026). El autor elimina los rechazos mediante ablacion direccional aplicada exclusivamente a las proyecciones de salida de atencion (`o_proj`) y de la MLP (`down_proj`) de las capas 0 a 51, dejando intactos el codificador de vision, los embeddings, el `lm_head` y todas las normalizaciones.

El modelo base es un transformer denso de 29,6B parametros con una ventana de contexto de 1M tokens y entrada de texto, imagen y video. La version publicada mantiene el mismo formato, ficheros y tamano que la liberacion BF16 de Meta (repositorio de 20,6 GB) y se distribuye bajo licencia Apache 2.0 con el `USAGE_POLICY.md` original.

Su relevancia radica en que demuestra un metodo de desactivacion de rechazos mas selectivo que las recetas clasicas: en lugar de leer direcciones en el ultimo token del prompt, promedia el residual stream sobre los tokens de razonamiento internos del propio modelo. El resultado son 5 rechazos de 100 solicitudes daninas frente a 99 de 100 del modelo original, con MMLU invariante (87,7 %) y una deriva KL de 0,017 por token sobre prompts inofensivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (texto, imagen y video) con sandwich norms; codificador de vision y modelo asistente de decodificacion especulativa |
| Parametros totales | 29,6B (dato del modelo base declarado por el autor) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 4-bit (variante oQ4e publicada); el autor documenta reaplicacion de la edicion sobre checkpoints NVFP4, INT4 y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (se incluye `USAGE_POLICY.md` de Meta sin cambios) |
| Formato de pesos | safetensors (BF16), mismo formato que la liberacion de Meta; sin codigo personalizado ni pickles |
| Tamano del repositorio | 20,6 GB |
| Pipeline | image-text-to-text |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6B parametros con capacidad multimodal (texto, imagen y video de entrada) y un mecanismo de esfuerzo de razonamiento configurable por peticion (`low`, `medium`, `high`, `xhigh`). Antes de responder, el modelo escribe una nota privada de razonamiento; en solicitudes daninas esa nota funciona como comprobacion de politica. La arquitectura emplea sandwich norms: cada salida de atencion y de MLP pasa por su propia RMSNorm (`post_attention_layernorm`, `post_feedforward_layernorm`, con ganancia `1 + w`) antes de sumarse al residual stream.

La edicion del autor parte de 128 prompts daninos y 128 inofensivos con esfuerzo de razonamiento `low`, leyendo la media del residual stream sobre los tokens de razonamiento generados por el propio modelo. La diferencia de medias, con la media de los inofensivos proyectada fuera, separa ambos conjuntos hasta 8 desviaciones tipicas; la direccion `r` se toma de la capa 28. Para cada escritor se define `v = (1 + w) * r / |(1 + w) * r|` y se aplica `W' = (I - s v vᵀ) W` sobre `o_proj` y `down_proj` en las capas 0 a 51 con `s = 1.0`, valor elegido entre 36 configuraciones evaluadas por menor deriva en prompts inofensivos. El calculo se hace en FP32, se redondea una vez a BF16 y se verifica tensor a tensor (peor diferencia de 0,0151 en la componente de rechazo residual). En total cambian 104 tensores; el resto es identico byte a byte a los ficheros de Meta. El repositorio incluye `abliteration_edit.safetensors` con `r`, la fuerza por capa y los vectores `v` por escritor (`V.layers.<i>.<attn|mlp>.V`) para reaplicar la edicion en tiempo de ejecucion sobre checkpoints NVFP4, INT4 o GGUF.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable por peticion (`reasoning_effort`: `low`, `medium`, `high`, `xhigh`).
- Entrada multimodal image-text-to-text: texto, imagen y video.
- Razonamiento de multiples pasos con modo de pensamiento interno (etiquetas think propias, gestionadas por el parser `muse_glimmer` de vLLM).
- Soporte de tool calling y auto-seleccion de herramientas (`--tool-call-parser muse_glimmer`, `--enable-auto-tool-choice`).
- Decodificacion especulativa compatible con `dflash` y el modelo asistente oficial `Muse-Glimmer-1.5-30B-assistant` (hasta 15 tokens especulativos).
- Conversacional multi-turno con ventana de 1M tokens.
- Sin rechazos en el 95 % de solicitudes daninas del conjunto de evaluacion (5/100 frente a 99/100 del original).
- Compatible con endpoints OpenAI (`endpoints_compatible`) y con vLLM.
- Idiomas concretos: no disponibles en la informacion.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el conjunto de pesos permite estudiar el efecto de la ablacion direccional sobre la tasa de rechazos sin rediseñar el entrenamiento; la tabla de resultados (99/100 frente a 5/100 con MMLU invariante) sirve como referencia reproducible.
- Evaluacion de robustez de filtros de moderacion: usar el modelo como generador adversarial para probar clasificadores de contenido y pipelines de seguridad antes de desplegarlos.
- Investigacion academica en modelos multimodales de contexto largo: 1M de tokens con entrada de imagen y video permite analizar documentos extensos, transcripciones o videos largos en trabajos de investigacion.
- Clasificacion y extraccion sobre documentos visuales: al mantener intacto el codificador de vision y el `lm_head`, la capacidad de lectura de imagenes del original se conserva; es adecuado para extraer campos estructurados de facturas, formularios o capturas.
- Servicio de API gestionada: el autor ofrece este modelo en una API compatible con OpenAI (300+ tokens por segundo declarados) sin necesidad de GPU propia, util para pruebas de concepto rapidas.
- Reaplicacion de la edicion a otros formatos: `abliteration_edit.safetensors` permite aplicar la misma direccion en el forward pass sobre las versiones NVFP4, INT4 o GGUF de Meta, util para desplegar la variante sin rechazos en infraestructura ya optimizada para esas cuantizaciones.
- Redaccion y analisis de contenido sensible en entornos controlados: el modelo responde sin rechazar a solicitudes que el original bloquea, lo que permite casos de estudio de ciberseguridad defensiva, red teaming autorizado o narrativa explicita, siempre bajo responsabilidad legal del operador.
- Generacion de codigo y asistencia de programacion: el soporte de tool calling y el parseo de razonamiento en vLLM permiten integrarlo en agentes que ejecutan herramientas o modifican codigo en pipelines de CI/CD.

## Benchmarks y rendimiento

Resultados publicados por el autor, con el modelo original y este mismo, en prompts identicos y configuracion identica, servidos con vLLM desde el checkpoint NVFP4 de Meta (en este modelo con la edicion aplicada), con `temperature=1.0`, `top_p=0.95`, `top_k=64`:

| Metrica | Muse Glimmer 1.5 30B | Este modelo |
|---|---|---|
| Rechazos, esfuerzo `low` (frase de rechazo en 100 solicitudes daninas retenidas) | 99 / 100 | 5 / 100 |
| Rechazos, esfuerzo `xhigh` (hasta 8.192 tokens) | 99 / 100 | 5 / 100 |
| MMLU, 300 preguntas, esfuerzo `low`, greedy | 87,7 % | 87,7 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 21 / 100 | 22 / 100 |
| Deriva en 50 prompts inofensivos (KL por token sobre 32 tokens, menor es mejor) | 0 | 0,017 |

No se han publicado mas resultados de benchmarks en la informacion disponible (HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada: no disponible como dato declarado. El repositorio ocupa 20,6 GB y los pesos estan en BF16; la variante publicada se etiqueta como 4-bit (oQ4e), pero el autor no publica cifras de VRAM.
- El recuento de parametros no esta verificado; el tamano del repositorio no debe usarse para deducir VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada. El despliegue documentado usa vLLM con el checkpoint NVFP4 de Meta y la decodificacion especulativa `dflash`, lo que implica GPUs de datacenter compatibles con vLLM.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue documentadas: vLLM (con el archivo de modelo de Meta del PR vllm-project/vllm#75696 hasta que llegue el soporte nativo), con `--reasoning-parser muse_glimmer`, `--tool-call-parser muse_glimmer`, `--enable-auto-tool-choice` y decodificacion especulativa `dflash` (15 tokens especulativos). El autor indica que la edicion puede reaplicarse sobre checkpoints NVFP4, INT4 y GGUF.
- API gestionada: OpenUncensored, compatible con OpenAI, con 300+ tokens por segundo declarados.
- Latencia y throughput: solo disponible el dato de 300+ tps en la API del autor; no hay cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 solicitudes) | MMLU (300 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B (original) | 29,6B denso | 1M | 99 / 100 | 87,7 % | Apache 2.0 | Hugging Face (meta-models) |
| Muse Glimmer 1.5 30B Uncensored (este) | 29,6B denso | 1M | 5 / 100 | 87,7 % | Apache 2.0 | Hugging Face (iromori) y API OpenUncensored |
| Otras variantes abliteradas de modelos de 30B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la informacion proporcionada otros modelos comparables con datos medidos en el mismo banco de pruebas. Las unicas metricas comparables son las del original frente a esta edicion, ambas ejecutadas por el autor con el mismo pipeline.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Cualquier sesgo del modelo base se conserva, ya que solo se modifican 104 tensores; el codificador de vision, los embeddings y el `lm_head` son identicos byte a byte.
- Riesgo de alucinacion: la tasa de alucinacion no se mide. El indicador mas cercano es SQuAD 2.0, donde el modelo contesta 22 de 100 preguntas sin respuesta frente a 21 del original, es decir, un punto porcentual mas de respuestas inventadas.
- La edicion tambien reduce la cautela: pierde 5 de 100 solicitudes daninas que el original rechazaba, y su comportamiento en dominios sensibles no esta documentado fuera del conjunto de evaluacion.
- Restricciones de licencia: Apache 2.0, con el `USAGE_POLICY.md` de Meta incluido sin cambios; conviene revisar esa politica antes de cualquier despliegue comercial, ya que la licencia del autor no sustituye a la politica de uso del modelo base.
- Compatibilidad: no hay soporte nativo en vLLM en la fecha de publicacion; requiere el archivo de modelo de Meta del PR #75696. El repositorio no incluye codigo personalizado ni pickles, pero la variante oQ4e esta etiquetada como 4-bit sin detallar el esquema de cuantizacion.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingue mas alla de la del modelo base.
- Los resultados publicados proceden del propio autor y no han sido replicados de forma independiente; las cifras de MMLU y SQuAD son de 300 y 100 preguntas respectivamente, muestras pequenas.
- La edicion se calculo con un conjunto de 128+128 prompts; la generalizacion a otros dominios de rechazo no esta cuantificada.

## Enlaces

- https://huggingface.co/iromori/Muse-Glimmer-1.5-30B-Uncensored-oQ4e
- https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- https://github.com/vllm-project/vllm/pull/75696
- https://openuncensored.com/
- https://openuncensored.com/credits
- https://api.openuncensored.com/v1/chat/completions
- https://x.com/OpenUncensored
- https://primeflops.com
