# alphaedge-ai/mmBERT-base-mri-32768

## Resumen
`alphaedge-ai/mmBERT-base-mri-32768` es una version recortada (trimmed) del codificador multilingue `jhu-clsp/mmBERT-base`, especializada en la lengua maori (`mi`) mediante reduccion del vocabulario. El autor, `alphaedge-ai`, aplica la tecnica de trimming descrita por Hugging Face para pasar de un vocabulario de 256.000 tokens a 32.768, eliminando los tokens poco relevantes para el maori y conservando el resto de la arquitectura del modelo original.

El resultado reduce el numero de parametros de 306.939.648 a 135.497.472 (un 55,86 % menos) y el tamano del repositorio a unos 0,5 GB, manteniendo la tarea de `fill-mask` y la extraccion de caracteristicas. Es relevante porque permite desplegar un codificador multilingue moderno en entornos con recursos limitados para tareas en maori, aunque pierde cobertura en otras lenguas al haberse recortado el vocabulario.

El modelo se publica bajo licencia MIT y sigue la libreria `transformers` con pesos en `safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (codificador transformer, base_model: jhu-clsp/mmBERT-base) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | maori (`mi`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura ModernBERT de `jhu-clsp/mmBERT-base`, un codificador transformer multilingue presentado en el articulo arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). Sobre esa base se aplica trimming: se minan textos en maori procedentes del dataset `lbourdois/fineweb-2-trimming` (158.804 textos) para identificar que tokens del vocabulario original de 256.000 resultan utiles en esa lengua, y se conservan 32.768. Esto reduce el vocabulario un 87,20 % y el total de parametros un 55,86 %.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas de ajuste adicional (RLHF/DPO). El proceso de trimming no reentrena el modelo desde cero, sino que recorta el vocabulario y ajusta las matrices de embeddings y de salida en consecuencia.

## Capacidades
- Relleno de mascaras (`fill-mask`) en maori.
- Extraccion de caracteristicas (`feature-extraction`) para embeddings de frases o tokens.
- Codificacion de texto para tareas downstream (clasificacion, NER, similitud semantica) en maori.
- Soporte de `transformers` mediante `AutoModel` y `AutoTokenizer`.
- No se documentan capacidades de generacion autoregresiva, tool calling, agentes ni vision.
- Capacidad multilingue limitada: al recortar el vocabulario, el rendimiento en lenguas distintas del maori puede degradarse.

## Casos de uso
- Clasificacion de textos en maori: usar los embeddings del modelo como entrada a un clasificador ligero (regresion logistica o una cabeza fine-tuned) para tareas como deteccion de toxicidad o categorizacion de noticias en maori.
- Extraccion de caracteristicas para busqueda semantica: generar embeddings de documentos y consultas en maori para un motor de recuperacion, aprovechando el menor tamano del modelo.
- Relleno de mascaras en herramientas de edicion o correccion: completar palabras en textos en maori en aplicaciones de escritura o anotacion linguistica.
- Etiquetado de secuencias (NER, POS): fine-tuning del codificador para tareas de analisis morfosintactico o reconocimiento de entidades en corpus en maori.
- Investigacion linguistica computacional: analisis de representaciones y similitud entre tokens en maori con un modelo de huella reducida.
- Despliegue en entornos con recursos limitados: servir el modelo en CPU o GPU de gama baja (0,5 GB de pesos) para tareas de inferencia por lotes en maori.
- Filtrado y deduplicacion de corpus: usar los embeddings para agrupar o eliminar documentos duplicados en un corpus en maori antes de otros procesos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo para pesos (135,5 M de parametros); en fp16/bf16, unos 0,27 GB. El pico real depende del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien cabe en GPUs de datacenter (A100, H100) aunque no las aprovecha.
- Cabe en GPU consumer y en CPU: el modelo es lo bastante pequeno para ejecutarse en CPU con latencias aceptables en tareas por lotes.
- Opciones de despliegue: `transformers` (AutoModel/AutoTokenizer), y en principio `vLLM`, `TGI` o `llama.cpp` solo si se convierte a los formatos soportados; no se documenta compatibilidad explicita con esos motores en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-mri-32768 | 135,5 M | 32.768 | maori | MIT | no disponible |
| jhu-clsp/mmBERT-base | 306,9 M | 256.000 | multilingue | no disponible en la informacion | no disponible |
| Modelos tipo XLM-R base | ~278 M | 250.000 | multilingue | MIT (XLM-R) | no disponible |

La comparativa con XLM-R base se incluye como referencia de categoria (codificador multilingue de tamano similar al original), pero no se dispone de datos de rendimiento comparativos en maori en la informacion proporcionada.

## Limitaciones y advertencias
- Al recortar el vocabulario a 32.768 tokens, el modelo puede degradarse en lenguas distintas del maori; la model card lo advierte explicitamente.
- No se han publicado benchmarks que confirmen que el rendimiento en maori sea equivalente al del modelo original.
- Riesgo de sesgos y alucinaciones propio de un codificador entrenado con datos web (FineWeb-2); no se documentan analisis de sesgo.
- La model card no detalla la longitud maxima de contexto soportada tras el trimming.
- Uso comercial permitido por licencia MIT, pero conviene revisar las condiciones del modelo base `jhu-clsp/mmBERT-base` y del dataset `lbourdois/fineweb-2-trimming`.
- El modelo es un codificador (`fill-mask`/`feature-extraction`), no un generador: no debe usarse para generacion de texto libre ni para tareas conversacionales.

## Enlaces
- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-mri-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Articulo mmBERT: https://arxiv.org/abs/2509.06888
