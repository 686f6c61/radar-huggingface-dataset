# jasonjimnz/BOE-SHEL-qwen3-4b-25-merged-v1

## Resumen

BOE-SHEL-qwen3-4b-25-merged-v1 es un modelo de generacion de texto en castellano especializado en ambito legal, publicado por el usuario jasonjimnz en Hugging Face el 29 de diciembre de 2026. Se trata de un fine-tune mediante LoRA del modelo Qwen/Qwen3-4B, con los adaptadores fusionados en los pesos completos mediante `merge_and_unload` de PEFT. Forma parte de la linea "BOE-SHEL", una cadena iterativa de entrenamientos donde cada iteracion parte del modelo fusionado de la anterior; esta es la iteracion 2 del checkpoint `ckpt-qwen3-4b-25-it1`.

El modelo cuenta con 4.022.468.096 parametros en pesos completos en formato safetensors, con un tamano de repositorio de 8,1 GB. Su proposito es el ajuste sobre tematica legal y en espanol (etiquetas `legal`, `es`), orientado a tareas conversacionales e instructivas del ambito del Boletin Oficial del Estado y normativa espanola. La licencia MIT y la compatibilidad con transformers y text-generation-inference lo hacen directamente desplegable en infraestructuras estandar.

Es relevante como ejemplo de pipeline de ajuste encadenado (chain de LoRA) aplicado a modelos Qwen3 pequenos de 4B, aunque en el momento de publicacion no presenta evaluaciones registradas ni datos publicos del dataset de entrenamiento, lo que limita su reproducibilidad y la valoracion objetiva de su rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiqueta `es` en el model card, orientado a espanol) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-4B, un transformer denso de 4.022.468.096 parametros. Sobre esta base se aplico un fine-tune LoRA ejecutado en "Nan dedicated GPUs" con datos en formato JSONL de tipo `messages`. Posteriormente, los adaptadores se fusionaron con `merge_and_unload` de PEFT en CPU, generando pesos completos en safetensors. Segun el model card, el merge se ejecuta fuera del hardware GB10 para no consumir VRAM durante el servicio de inferencia con vLLM.

El dataset de entrenamiento es privado: el author indica que proviene de un sub-dataset generado del tema almacenado en RustFS y que no se publica. No hay informacion sobre numero de tokens, composicion del dataset, metodos de alineacion (RLHF/DPO) ni innovaciones tecnicas adicionales mas alla de la propia cadena iterativa BOE-SHEL. Tampoco se registran evaluaciones.

## Capacidades

- Generacion de texto conversacional e instructiva en espanol, orientada al ambito legal.
- Fine-tune especifico sobre tematica `25` de la linea BOE-SHEL, presumiblemente correspondiente a contenido normativo o del Boletin Oficial del Estado (sin detalle disponible en el model card).
- Capacidades heredadas del modelo base Qwen3-4B: razonamiento, generacion de codigo, matematicas y multilingue (disponibilidad exacta en el modelo base, no verificada para este fine-tune).
- Soporte de etiquetas think heredado del modelo base Qwen3, sin confirmacion de su comportamiento tras el fine-tune.
- Compatibilidad con pipelines `text-generation`, `text-generation-inference` y endpoints.
- Soporte de tool calling y function calling: no disponible de forma especifica en la informacion proporcionada.
- Modo agente y multi-step reasoning: no disponible de forma especifica.

## Casos de uso

- Asistente legal en espanol: el modelo puede generar respuestas en lenguaje natural sobre normativa y terminologia juridica espanola, aprovechando el fine-tune sobre datos legales y la etiqueta `es`. Adecuado por su especializacion tematica y pequeno tamano.
- Consultas sobre el Boletin Oficial del Estado: puede utilizarse como componente de un sistema RAG donde recupera fragmentos de BOE y redacta resumenes o respuestas con contexto legal. Su tamano de 4B facilita despliegue local, aunque el contexto real debe verificarse.
- Clasificacion y extraccion de informacion legal: puede emplearse en tareas de etiquetado o extraccion de entidades en textos juridicos en espanol, siempre que se valide con evals propios dado que el autor no aporta mediciones.
- Prototipado conversacional juridico: para experimentacion interna con transformers o TGI, usando la licencia MIT que permite uso comercial sin restricciones de licencia.
- Generacion de borradores de comunicaciones legales en espanol: el estilo instructivo del Qwen3 base y el ajuste legal pueden servir para redactar esquemas, notas o resumenes que luego revisa un jurista humano.
- Investigacion sobre cadenas de LoRA: el modelo serve como estudio de caso para reproducir pipelines `merge_and_unload` y cadenas iterativas BOE-SHEL, especialmente para evaluar deriva entre iteraciones.
- Integracion en pipelines de atencion al publico con preguntas legales frecuentes, con la advertencia de que produce texto plausible pero no asesoramiento juridico vinculante ni verificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card indica explicitamente "sin eval registrado todavía".

## Requisitos de hardware

- VRAM estimada para inferencia en 16-bit (BF16/FP16): aproximadamente 8-9 GB solo para pesos, mas overhead de KV cache, lo que situa el total en torno a 10-12 GB segun la longitud de contexto.
- VRAM estimada en cuantizacion 4-bit (p. ej. GGUF Q4_K_M o AWQ): aproximadamente 2,5-3,5 GB para pesos, factible en GPUs consumer de 8 GB con contexto moderado.
- GPUs recomendadas para servicio: A100, H100, L40S o RTX 4090 para maximizar throughput; RTX 3090/4070 Ti/4080 suficientes para prototipado.
- Cabe en consumer GPU: si, en tarjetas con 8-12 GB o mas en cuantizacion de 4-8 bits; en BF16 completo minima RTX 3090/4080 de 16 GB o superior.
- Opciones de despliegue: transformers (indicado en el model card), text-generation-inference y vLLM (el propio author menciona vLLM en el contexto del merge), endpoints compatibles de Hugging Face; GGUF/llama.cpp no esta confirmado porque el author no publica cuantizaciones.
- Latencia y throughput estimados: no disponible, sin mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| BOE-SHEL-qwen3-4b-25-merged-v1 | 4,02 B | no disponible | MIT | Legal espanol (fine-tune LoRA merged) | Hugging Face, sin descargas |
| Qwen/Qwen3-4B (base) | ~4 B | segun model card del base | Apache 2.0 en el base (verificar) | Generalista multilingue | Ampliamente disponible |
| Otros fine-tunes legales en espanol (p. ej. variantes sobre Qwen2.5 o Llama 3) | no disponible en la informacion | no disponible | variable | Legal / normativo | variable |

Nota: el modelo base Qwen/Qwen3-4B sirve como referencia directa; no se dispone de informacion sobre alternativas legales especificas para comparar de forma cuantitativa en la informacion proporcionada.

## Limitaciones y advertencias

- Sin evaluaciones publicadas: no hay datos objetivos de calidad ni comparacion con el base; el rendimiento real es desconocido.
- Dataset privado: no se puede reproducir el entrenamiento ni auditar la composicion de los datos, con riesgo de sesgos no documentados.
- Riesgo de alucinacion elevado en ambito legal: el modelo puede generar normativa, articulos o referencias inexistentes; no debe usarse como fuente de verdad juridica.
- No es asesoramiento legal: cualquier salida debe pasar por revision profesional antes de su uso en contextos reales.
- Contexto no documentado: la longitud de contexto efectiva no esta indicada en el model card; se debe comprobar experimentalmente antes de integrarlo.
- Cadenas iterativas de LoRA: al partir del merged de la iteracion anterior, es posible deriva entre iteraciones sin evals que lo detecten.
- Idioma: el model card solo etiqueta `es`; el comportamiento en otros idiomas no esta verificado tras el fine-tune.
- Licencia MIT: permite uso comercial, pero no exime de la responsabilidad sobre el contenido generado ni de la verificacion legal de las salidas.
- Valoracion del repositorio: 0 descargas y 0 likes en el momento datos; la comunidad no ha validado el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-qwen3-4b-25-merged-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper o blog adicional: no disponible
- Repositorio de codigo (`train/chain.py` citado por el author): no disponible publicamente en la informacion proporcionada
- Demos: no disponible
