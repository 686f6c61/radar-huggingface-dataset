# alphaedge-ai/mbart-large-50-khm-16384

## Resumen

mbart-large-50-khm-16384 es una version recortada (trimmed) de facebook/mbart-large-50, publicada por el usuario alphaedge-ai y optimizada para el idioma jemer (khmer, codigo `km`). El modelo reduce el vocabulario original de 250.054 tokens a 16.384, lo que disminuye el numero de parametros de 611.129.542 a 371.617.792, es decir, un 39,19 % menos, y reduce la huella de memoria en consecuencia. La tecnica de trimming elimina del vocabulario los tokens poco frecuentes en el idioma objetivo y reajusta las matrices de embeddings y de salida.

Es un modelo de traduccion y generacion de texto seq2seq basado en la arquitectura mBART-50 (transformer encoder-decoder), con licencia MIT y pesos en formato safetensors. Su relevancia practica radica en que permite desplegar un modelo multilingue de traduccion en entornos con recursos limitados cuando solo se necesita jemer, manteniendo los 52 codigos de idioma de mBART-50 y el token `<mask>` en el tokenizador. No obstante, el propio autor advierte de que el rendimiento en otros idiomas puede degradarse porque se han eliminado tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (mBART-50 original: 1.024 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | jemer (`km`); el tokenizador conserva los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de facebook/mbart-large-50: un transformer encoder-decoder de tipo seq2seq preentrenado de forma multilingue con denoising (mBART) y posteriormente ajustado para traduccion multilingue (mBART-50). Sobre esa base, alphaedge-ai aplica la tecnica de trimming descrita en el blog de Hugging Face: se reduce el vocabulario de 250.054 a 16.384 tokens, lo que implica recortar las matrices de embedding de entrada y la proyeccion de salida, reduciendo el total de parametros en un 39,19 %.

La seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming. El tokenizador mantiene el formato original de mBART-50 (`[lang_code] X [eos]`) y conserva los 52 codigos de idioma y el token `<mask>`. No se indica en la informacion disponible si hubo reentrenamiento adicional, ajuste fino o tecnicas de RLHF/DPO tras el recorte; el autor afirma que el modelo recortado deberia comportarse de forma similar al original con solo 16.384 tokens.

## Capacidades

- Generacion de texto y traduccion seq2seq, en particular hacia y desde jemer.
- Traduccion multilingue potencial gracias a la conservacion de los 52 codigos de idioma, aunque con rendimiento degradado en idiomas distintos del jemer.
- Tokenizacion con formato mBART (`[lang_code] X [eos]`) y soporte del token `<mask>` para tareas de denoising.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada en la practica al jemer por la reduccion de vocabulario.

## Casos de uso

- Traduccion jemer-espanol o jemer-ingles en aplicaciones web: el modelo puede integrarse con la libreria transformers para traducir textos breves en tiempo real, aprovechando su menor huella de memoria frente al mBART-50 completo.
- Localizacion de contenidos para el mercado camboyano: util para traducir interfaces, documentacion y textos de marketing al jemer en pipelines por lotes.
- Procesamiento de documentos en jemer en entornos con GPU de gama media: al tener un 39,19 % menos de parametros, cabe en tarjetas con menos VRAM que el modelo original.
- Sistemas de atencion al cliente en jemer: generacion de respuestas o traduccion de consultas en un flujo seq2seq, siempre que se valide la calidad con evaluacion humana.
- Investigacion sobre reduccion de vocabulario: el modelo sirve como referencia reproducible para estudiar el impacto del trimming en calidad de traduccion.
- Prototipado rapido de tareas de denoising o relleno de texto en jemer usando el token `<mask>`.
- Despliegue en entornos de bajo coste: el repo ocupa 3,2 GB y los pesos safetensors permiten cargarlo con `AutoModel` sin dependencias adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como BLEU, chrF, MMLU ni comparaciones cuantitativas con el modelo original; solo indica que el modelo recortado "deberia comportarse de forma similar" al original.

## Requisitos de hardware

- VRAM estimada para inferencia en precision fp32: aproximadamente 1,5 GB solo para pesos (371,6 M de parametros x 4 bytes), mas memoria para activaciones y KV cache.
- En fp16/bf16: aproximadamente 0,75 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (metodo indicado en la model card), potencialmente TGI o vLLM si se exporta a formatos compatibles; no se documenta soporte de GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles.
- El modelo es endpoints_compatible segun los tags del Hub, lo que facilita su despliegue en Hugging Face Inference Endpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-khm-16384 | 371,6 M | no disponible | km (52 codigos en tokenizador) | MIT | Hugging Face |
| facebook/mbart-large-50 | 611,1 M | 1.024 tokens | 50 idiomas | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | 611,1 M | 1.024 tokens | 50 idiomas | MIT | Hugging Face |

El modelo recortado reduce un 39,19 % los parametros respecto a mBART-50, a costa de perder cobertura de vocabulario en idiomas distintos del jemer. Frente a modelos de traduccion especializados en jemer de otros proveedores, no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del jemer puede degradarse notablemente porque se eliminaron tokens poco frecuentes en esos idiomas.
- No hay benchmarks publicados que cuantifiquen la perdida de calidad frente al mBART-50 original.
- Riesgo de alucinacion y errores de traduccion inherente a modelos seq2seq; se recomienda evaluacion humana en produccion.
- La longitud de contexto no se documenta en la model card; se asume la del mBART-50 original (1.024 tokens), pero no esta confirmado.
- La licencia MIT permite uso comercial, pero el modelo base facebook/mbart-large-50 tambien es MIT, por lo que no hay restricciones adicionales conocidas.
- El modelo tiene muy pocas descargas (24) y ningun like, lo que sugiere poca validacion comunitaria.
- No se documenta cuantizacion ni formatos alternativos (GGUF), lo que limita su uso en herramientas como llama.cpp u Ollama.
- La fecha de creacion (2026-03-12) y actualizacion (2026-12-22) indican un modelo reciente sin historial de mantenimiento conocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-khm-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
