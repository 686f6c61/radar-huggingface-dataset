# alphaedge-ai/mbart-large-50-ron-32768

## Resumen

`alphaedge-ai/mbart-large-50-ron-32768` es una version recortada (trimmed) de `facebook/mbart-large-50`, el modelo multilingue de traduccion y generacion texto-a-texto de Meta AI presentado en 2020. El recorte se ha realizado mediante reduccion de vocabulario: se pasa de 250.054 tokens a 32.768 tokens, lo que reduce el numero de parametros un 36,44% (de 611.129.542 a 388.411.392) y el tamano del repositorio a 1,6 GB.

El modelo esta optimizado para rumano (`ro`), aunque conserva los 52 codigos de idioma originales de mBART-50 y el token `<mask>`, manteniendo el formato de tokenizer `[lang_code] X [eos]`. La mineria de vocabulario se hizo sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Es relevante para despliegues en produccion con restricciones de memoria o latencia donde solo se necesita rumano, ya que reduce el footprint sin cambiar la arquitectura.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; no hay informacion publicada sobre evaluaciones de calidad tras el recorte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50, seq2seq) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (mBART-50 original: 1024 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Rumano (`ro`) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50, pero el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es la de mBART-50: un transformer encoder-decoder preentrenado de forma multilingue con denoising (mBART) y extendido a 50 idiomas en la version mBART-50 (paper arXiv:2008.00401). Este repositorio no reentrena el modelo: aplica la tecnica de *trimming* descrita en el blog de Hugging Face "Introduction to Trimming", que reduce la matriz de embeddings y la capa de salida eliminando tokens poco frecuentes para el idioma objetivo y reindexando el vocabulario.

El vocabulario resultante tiene 32.768 tokens (reduccion del 86,90% respecto a los 250.054 originales). La seleccion de tokens se hizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Se preservan los 52 codigos de idioma (`ar_AR` ... `sl_SI`) y el token `<mask>`, de modo que el formato de entrada `[lang_code] X [eos]` sigue siendo valido. No se documenta en la model card ningun proceso de fine-tuning posterior, RLHF ni DPO adicional.

## Capacidades

- Generacion texto-a-texto (seq2seq): traduccion, parafraseo, resumen y transformaciones condicionadas por prefijo.
- Traduccion hacia y desde rumano usando los codigos de idioma de mBART-50 (con la advertencia de posible degradacion en otros idiomas por el recorte de vocabulario).
- Rellenado de texto enmascarado mediante el token `<mask>`.
- Soporte multilingue nominal (52 codigos de idioma conservados), aunque optimizado para rumano.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento, vision ni audio.
- No se documenta capacidad de chat conversacional; el modelo es de tipo text2text-generation.

## Casos de uso

- Traduccion rumano-ingles en pipelines de procesamiento de documentos: el modelo acepta el prefijo de idioma de origen y destino y reduce el coste de memoria frente a mBART-50 completo al tener un vocabulario de 32.768 tokens.
- Traduccion ingles-rumano para localizacion de productos o contenidos web: el recorte de vocabulario esta orientado al rumano, por lo que es el escenario donde el modelo deberia comportarse mas cerca del original.
- Normalizacion y reescritura de textos en rumano en tareas de preprocesado para otros modelos: al ser seq2seq, puede usarse para limpiar, reformatear o parafrasear entradas antes de pasarlas a un LLM.
- Generacion aumentada por recuperacion (RAG) multilingue con salida en rumano: el modelo puede reformular o resumir fragmentos recuperados en rumano con un footprint de 1,6 GB en disco.
- Clasificacion y etiquetado indirectos mediante generacion controlada: usando prefijos y el token `<mask>` se pueden construir tareas de relleno de plantillas en rumano.
- Despliegue en entornos con GPU de gama media o CPU: al tener 388 millones de parametros y pesos safetensors de 1,6 GB, es viable en una unica GPU consumer o incluso en CPU para cargas por lotes no interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de BLEU, chrF, MMLU ni evaluaciones comparativas frente a `facebook/mbart-large-50`.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB de pesos mas overhead de activaciones y KV cache; en fp16/bf16 alrededor de 0,8 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM efectiva para fp16 (RTX 3060, RTX 4090, A10, L4, A100, H100). En A100/H100 el modelo queda muy infrautilizado; su uso tipico seria en GPU consumer o en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM en fp16.
- Opciones de despliegue: `transformers` (libreria declarada en el Hub), servidores de inferencia compatibles con `transformers` como TGI o vLLM (no confirmado en la model card), y exportacion a ONNX o cuantizacion posterior a 8/4 bits mediante herramientas estandar (no documentado por el autor).
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/mbart-large-50-ron-32768` | 388.411.392 | 32.768 | no disponible | MIT | Hugging Face (24 descargas) |
| `facebook/mbart-large-50` | 611.129.542 | 250.054 | 1024 (segun paper) | MIT | Hugging Face |
| `facebook/mbart-large-50-many-to-many-mmt` | ~610 M | 250.054 | 1024 (segun paper) | MIT | Hugging Face |
| ` Helsinki-NLP/opus-mt-ro-en` | ~74 M | ~65.000 | 512 (tipico en OPUS-MT) | CC-BY-4.0 | Hugging Face |

No hay datos de rendimiento comparativo publicados para el modelo recortado; la unica comparacion documentada es de tamano (36,44% menos parametros y 86,90% menos vocabulario frente a `facebook/mbart-large-50`).

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en rumano; el rendimiento en otros idiomas distintos del rumano puede degradarse de forma notable, aunque los codigos de idioma se conserven.
- No hay evaluaciones publicadas de calidad tras el trimming; el propio autor advierte de que el modelo "deberia" comportarse de forma similar al original, sin garantia empirica.
- Riesgo de alucinacion en generacion libre: es un modelo seq2seq entrenado para traduccion y denoising, no para dialogo abierto ni razonamiento factual.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento; no es adecuado para tareas agenticas.
- La licencia MIT permite uso comercial, pero el modelo hereda las condiciones de `facebook/mbart-large-50` (tambien MIT) y no se especifican restricciones adicionales.
- El repositorio tiene muy pocas descargas (24) y ningun like; no hay evidencia de uso en produccion ni mantenimiento activo.
- No se documenta la longitud de contexto efectiva del modelo recortado; conviene verificar el `max_position_embeddings` en la configuracion antes de usarlo con secuencias largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-ron-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART-50: https://arxiv.org/abs/2008.00401
- Imagen de estadisticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/mbart-large-50-32768.png
