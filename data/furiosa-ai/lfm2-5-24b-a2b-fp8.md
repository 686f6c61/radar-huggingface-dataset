# furiosa-ai/LFM2.5-24B-A2B-FP8

## Resumen

LFM2.5-24B-A2B-FP8 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por LiquidAI, distribuido en este repositorio por FuriosaAI junto con un Furiosa Executable Bundle (FXB) para ejecutarlo en aceleradores FuriosaAI RNGD mediante la librería Furiosa-LLM. El modelo cuenta con 24.000 millones de parámetros totales y aproximadamente 2.000 millones activados por token, lo que permite un equilibrio entre capacidad y coste computacional en inferencia.

La arquitectura LFM2-MoE combina 30 capas de convolución corta con puerta (gated short-convolution) y 10 capas de atención con grouped-query attention, sumando 40 capas en total. El checkpoint upstream almacena las proyecciones de atención, las redes feed-forward densas y los expertos enrutados en FP8 estático (E4M3) con escalas BF16 por bloque de 128x128, mientras que las convoluciones, el router, los embeddings y el LM head permanecen en BF16.

Es relevante ahora porque ofrece un modelo MoE de 24B con cuantización FP8 nativa y un contexto de hasta 131.072 tokens, pensado para despliegue en hardware de borde y aceleradores especializados, con soporte multilingüe en 10 idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano, español, portugués e italiano).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2-MoE (`Lfm2MoeForCausalLM`), Mixture-of-Experts con 30 capas de convolución corta con puerta y 10 capas de grouped-query attention (40 capas) |
| Parametros totales | 23.971.587.712 (aprox. 24B) |
| Parametros activos | Aprox. 2B por token (4 de 64 expertos enrutados por token) |
| Longitud de contexto | 131.072 tokens (128K), `max_position_embeddings` upstream |
| Tipos de cuantizacion | FP8 estático (E4M3) con escalas BF16 por bloque 128x128 en atención, FFN densas y expertos; activaciones FP8 dinámicas por token y grupo de 128 canales; convoluciones, router, embeddings y LM head en BF16; KV cache en 16 bits |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt, it |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | safetensors (compressed-tensors), más Furiosa Executable Bundle (FXB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LFM2-MoE: 40 capas en total, de las cuales 30 son capas de convolución corta con puerta y 10 son capas de grouped-query attention. Las dos primeras capas terminan en una red feed-forward SwiGLU densa, mientras que las 38 restantes terminan en 64 expertos SwiGLU enrutados. Un router con función sigmoide y sesgo de experto selecciona 4 expertos por token. El checkpoint upstream cuantiza a FP8 estático (E4M3) las proyecciones de atención, las FFN densas y los expertos enrutados, con escalas BF16 por bloque de 128x128; las activaciones se cuantizan dinámicamente en tiempo de ejecución por token y grupo de 128 canales, sin calibración offline.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card proporcionada no detalla el proceso de entrenamiento. La innovación técnica destacable es la combinación de capas de convolución corta con capas de atención en un esquema MoE, junto con la cuantización FP8 nativa del checkpoint upstream y la disponibilidad de un bundle ejecutable para hardware FuriosaAI RNGD. El modelo utiliza tensor parallelism sobre 16 PEs (dos tarjetas RNGD, 8 PEs por tarjeta).

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento explícito: la plantilla de chat siempre abre un bloque de etiquetas think, por lo que el modelo razona siempre; el servidor puede lanzarse con `--reasoning-parser qwen3` para devolver el razonamiento en un campo separado.
- Soporte de tool calling: el modelo emite llamadas a herramientas en formato Python entre etiquetas `tool_call_start` y `tool_call_end`. No obstante, Furiosa-LLM no dispone de parser para ese formato, por lo que no devuelve `tool_calls` estructurados.
- Capacidades multilingües en 10 idiomas (en, ar, zh, fr, de, ja, ko, es, pt, it).
- Contexto largo de hasta 131.072 tokens.
- No se dispone de información sobre capacidades de visión, audio u otras modalidades; la model card indica entrada/salida de texto.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite mantener historiales largos de interacción y documentación de referencia sin truncar.
- Razonamiento paso a paso en asistentes técnicos: al abrir siempre un bloque de razonamiento, el modelo es adecuado para tareas que requieren explicar el proceso antes de dar una respuesta, como diagnóstico de errores o análisis de problemas.
- Generación de código y scripts: el modelo puede producir código y llamadas a herramientas en formato Python, aunque la integración con `tool_calls` estructurados requiere un parser adicional no incluido en Furiosa-LLM.
- Procesamiento de documentos largos multilingües: con 128K de contexto y soporte para 10 idiomas, es adecuado para resumir, extraer información o responder preguntas sobre contratos, informes o artículos extensos en varios idiomas.
- Despliegue en hardware de borde especializado: el bundle FXB y la cuantización FP8 permiten ejecutar el modelo en aceleradores FuriosaAI RNGD con dos tarjetas, orientado a entornos con restricciones de espacio o consumo.
- Servidores compatibles con la API de OpenAI: Furiosa-LLM expone una API compatible con OpenAI, lo que facilita integrar el modelo en aplicaciones existentes que ya consumen ese formato, incluyendo el campo `reasoning` en respuestas.
- Investigación sobre modelos MoE eficientes: el modelo sirve como referencia para estudiar el equilibrio entre parámetros totales (24B) y activos (2B) en arquitecturas híbridas de convolución y atención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 27,6 GB en safetensors FP8; el despliegue de referencia usa dos tarjetas FuriosaAI RNGD con tensor parallelism sobre 16 PEs (8 PEs por tarjeta).
- GPU recomendadas: el soporte oficial de este repositorio es para FuriosaAI RNGD mediante Furiosa-LLM. La model card indica que el modelo también funciona con vLLM, SGLang y Transformers, pero no detalla GPU concretas.
- Si cabe en GPU de consumo: no disponible; no se especifican requisitos para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: Furiosa-LLM (`furiosa-llm serve`), vLLM, SGLang y Transformers (según la model card upstream).
- Latencia y throughput estimados: no disponibles.
- Opciones de configuración relevantes: `--max-model-len` para reducir el contexto, `--enable-overlap-scheduling` para solapamiento de planificación con peticiones concurrentes, y `--reasoning-parser qwen3` para separar el razonamiento.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única referencia directa es el modelo upstream LiquidAI/LFM2.5-24B-A2B-FP8, del que este repositorio es una distribución con bundle ejecutable para FuriosaAI RNGD; comparten arquitectura, parámetros (24B totales, aprox. 2B activos), contexto (131.072 tokens) y licencia (lfm1.0). No se dispone de comparativas con otras alternativas MoE de tamaño similar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta; como todo modelo generativo de texto, existe riesgo de generar contenido incorrecto, especialmente en tareas factuales.
- Limitaciones de contexto o idioma: el contexto máximo es de 131.072 tokens; los idiomas soportados son los 10 listados, sin información sobre rendimiento en otros idiomas.
- Restricciones de licencia: la licencia es lfm1.0 (LFM Open License v1.0), con enlace a https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/main/LICENSE. Debe revisarse el texto completo para condiciones de uso comercial.
- Tool calling: el modelo emite llamadas en formato Python entre etiquetas `tool_call_start` y `tool_call_end`, pero Furiosa-LLM no tiene parser para ese formato, por lo que no se devuelven `tool_calls` estructurados; esto limita la integración con frameworks de agentes que esperan ese campo.
- Razonamiento obligatorio: la plantilla de chat siempre abre un bloque de razonamiento, lo que implica que el modelo siempre genera razonamiento; debe configurarse `--reasoning-parser qwen3` para separarlo de la respuesta final.
- El campo `reasoning` no forma parte de la especificación de la API de OpenAI; solo aparece en respuestas con contenido de razonamiento y acceder a él en otros casos lanza `AttributeError`.
- Despliegue: el soporte oficial de este repositorio es para FuriosaAI RNGD con Furiosa-LLM; para vLLM, SGLang o Transformers debe consultarse la model card upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/furiosa-ai/LFM2.5-24B-A2B-FP8
- Modelo upstream: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-FP8
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/main/LICENSE
- FuriosaAI: https://furiosa.ai
- Documentación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Guía de instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Guía de tool calling: https://developer.furiosa.ai/latest/en/furiosa_llm/toolcalling.html
- Guía del servidor Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html
