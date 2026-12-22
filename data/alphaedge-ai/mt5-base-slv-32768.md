# alphaedge-ai/mt5-base-slv-32768

## Resumen

`alphaedge-ai/mt5-base-slv-32768` es una version reducida de `google/mt5-base` optimizada para el esloveno mediante reduccion de vocabulario (tecnica de trimming). El modelo conserva la arquitectura encoder-decoder original de mT5 pero reduce el vocabulario de 250.112 a 32.768 tokens, lo que se traduce en un 86,90% menos de entradas en el embedding y un 57,32% menos de parametros totales (de 582.401.280 a 248.560.896). El autor del espacio es `alphaedge-ai`, si bien el procedimiento y el dataset de minado provienen del trabajo de Loick Bourdois y colaboradores publicado en el blog de Hugging Face.

El modelo esta pensado para tareas de generacion texto-a-texto y fill-mask en esloveno, con una huella de memoria notablemente menor que el mT5-base original. Es relevante para despliegues en entornos con recursos limitados donde solo se necesita esloveno, ya que permite cargar el modelo en GPU consumer y reduce el coste de inferencia. No obstante, al eliminar del vocabulario los tokens poco frecuentes en esloveno, el rendimiento en otros idiomas se degrada de forma significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion via herramientas externas como bitsandbytes o GGUF) |
| Idiomas soportados | Esloveno (sl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 (Xue et al., 2021), un transformer encoder-decoder preentrenado de forma masiva y multilingue sobre el dataset mC4. La innovacion de esta variante no reside en un reentrenamiento completo, sino en la reduccion del vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas frecuentes en esloveno y se conservaron los 32.768 mas relevantes, junto con los 256 tokens de byte fallback y los 100 tokens sentinela `<extra_id_N>` del vocabulario original. Las matrices de embedding y la capa de salida se recortaron en consecuencia, manteniendo el resto de pesos del modelo base.

No se ha realizado un ajuste fino adicional ni un proceso de RLHF o DPO tras el recorte. El resultado es un modelo que, segun el autor, deberia comportarse de forma similar al mT5-base original en esloveno, con una huella de memoria mucho menor, pero que pierde capacidad en otros idiomas al haber eliminado tokens poco frecuentes en la seleccion.

## Capacidades

- Generacion de texto texto-a-texto (traduccion, resumen, parafraseo) en esloveno.
- Relleno de mascaras (fill-mask) para tareas de comprension y completado.
- Razonamiento basico y respuesta a preguntas en esloveno.
- Capacidades multilingues muy limitadas: solo esloveno de forma fiable; otros idiomas pueden degradarse por la reduccion de vocabulario.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking), vision ni audio.

## Casos de uso

- Traduccion esloveno-ingles y viceversa en pipelines de localizacion: el modelo puede integrarse en flujos de traduccion automatica para contenidos en esloveno, aprovechando su menor huella de memoria frente al mT5-base completo.
- Relleno de mascaras en herramientas de edicion y correccion: util para autocompletar o sugerir palabras en textos eslovenos dentro de editores o formularios.
- Clasificacion y etiquetado de textos eslovenos: mediante fine-tuning ligero sobre la salida del encoder para tareas de moderacion o categorizacion.
- Generacion de resumenes de documentos en esloveno: adecuado para resumir articulos o informes con un coste computacional reducido.
- Prototipado rapido en entornos con GPU consumer: al ocupar aproximadamente 1 GB en fp32 (y menos en fp16), permite experimentar con modelos texto-a-texto en esloveno sin infraestructura dedicada.
- Educacion e investigacion en PLN esloveno: util como baseline ligero para experimentos academicos o docentes donde el presupuesto de computo es limitado.
- Sistemas de respuesta a preguntas extractivas en esloveno: fine-tuning sobre el encoder para localizar respuestas en documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp32 (248,5 M de parametros x 4 bytes), unos 500 MB en fp16 y menos de 300 MB en cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y tambien en GPUs integradas o CPU.
- Cabe en GPU consumer sin problema, incluidas GTX 1650 o superiores.
- Opciones de despliegue: transformers (libreria nativa), vLLM (con soporte encoder-decoder limitado), TGI, y conversion a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo de 248 M de parametros, se espera baja latencia en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-slv-32768 | 248.560.896 | No disponible | Esloveno | Apache 2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | 512 tokens (config original mT5) | Multilingue (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-small | 300.176.640 | 512 tokens | Multilingue | Apache 2.0 | Hugging Face |
| google/mt5-base (trimmed a otro idioma) | ~248 M | No disponible | Otro idioma | Apache 2.0 | Hugging Face (variantes de trimming) |

El modelo trimmed ofrece un 57,32% menos de parametros que mT5-base y un 17% menos que mT5-small, pero restringe su uso al esloveno. Frente a mT5-small, la ventaja es la especializacion en esloveno y una huella ligeramente menor; la desventaja es la perdida de cobertura multilingue.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del dataset mC4 y del corpus de minado `lbourdois/fineweb-2-trimming`; no se documenta una evaluacion de sesgos.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de texto; no se han publicado evaluaciones especificas.
- Limitaciones de contexto o idioma: el vocabulario reducido degrada el rendimiento en idiomas distintos del esloveno; la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales documentadas.
- Caveats para produccion: el modelo tiene solo 13 descargas y 0 likes en el Hub, lo que sugiere poca validacion comunitaria; se recomienda evaluar en el caso de uso concreto antes de desplegarlo. La model card no documenta el proceso de minado en detalle ni ofrece metricas de calidad tras el recorte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-slv-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
