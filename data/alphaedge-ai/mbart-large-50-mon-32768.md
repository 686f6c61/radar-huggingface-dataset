# alphaedge-ai/mbart-large-50-mon-32768

## Resumen

`alphaedge-ai/mbart-large-50-mon-32768` es una version podada (trimmed) de `facebook/mbart-large-50`, el modelo seq2seq multilingue de traduccion de Meta AI presentado en 2020. El proceso de trimming reduce el vocabulario original de 250.054 tokens a 32.768, lo que recorta el numero de parametros de 611.129.542 a 388.411.392 (un 36,44% menos) y disminuye de forma proporcional la huella de memoria en inferencia. El modelo esta orientado al mongol (`mn`), aunque conserva los 52 codigos de idioma originales de mBART-50 y el token `<mask>`.

La relevancia practica de esta variante es de eficiencia: mantiene la arquitectura y el formato de tokenizacion de mBART-50 (`[lang_code] X [eos]`), por lo que se puede sustituir directamente en pipelines existentes de `transformers`. El coste es una cobertura lexica muy reducida para idiomas distintos del mongol, ya que los tokens eliminados eran precisamente los poco frecuentes en el corpus de minado. La ficha se basa exclusivamente en los metadatos y la model card publicados; no hay informacion sobre benchmarks, datos de entrenamiento adicionales ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq), derivada de mBART-50 |
| Parametros totales | 388.411.392 (original: 611.129.542) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 1,6 GB) |
| Idiomas soportados | `mn` (mongol) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

Datos adicionales de la model card: tamano de vocabulario reducido de 250.054 a 32.768 tokens (reduccion del 86,90%); dataset de minado `lbourdois/fineweb-2-trimming` con 200.000 textos; relacion con el modelo base marcada como `quantized` en los metadatos del Hub.

## Arquitectura y entrenamiento

La arquitectura es la de mBART-50: un transformer encoder-decoder preentrenado con objetivos de denoising multilingue y posteriormente afinado para traduccion entre pares de idiomas. El modelo no se ha reentrenado desde cero en esta variante; el unico cambio documentado es la reduccion del vocabulario mediante la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming". El proceso selecciona los tokens mas frecuentes en un corpus de minado (200.000 textos de `lbourdois/fineweb-2-trimming`) y elimina el resto, recortando las matrices de embedding y de proyeccion de salida, que son las que concentran la mayor parte del ahorro de parametros.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original, ni sobre si se aplico RLHF o DPO (mBART-50 es un modelo seq2seq de traduccion, por lo que tecnicas de alineacion tipo RLHF no son el mecanismo habitual). Tampoco se documenta ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal: el interes esta en el recorte de vocabulario y en la conservacion del formato de tokenizer original.

## Capacidades

- Generacion de texto condicionada a tarea seq2seq (text2text-generation), especialmente traduccion con el prefijo de codigo de idioma.
- Traduccion hacia y desde mongol (`mn`), con soporte teorico del resto de codigos de idioma de mBART-50 para los que el vocabulario podado conserve cobertura suficiente.
- Uso del token `<mask>` y del formato `[lang_code] X [eos]` heredados de mBART-50.
- Capacidad de denoising/parafraseo limitada, al ser un modelo encoder-decoder entrenado con objetivos de reconstruccion.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, modo agente, razonamiento multi-paso, vision ni audio.
- Capacidades multilingues: nominalmente 52 idiomas por los codigos conservados, pero en la practica degradadas para todo lo que no sea mongol, segun advierte la propia model card.

## Casos de uso

- Traduccion mongol-espanol o mongol-ingles en pipelines de `transformers`: se invoca el modelo con el prefijo de idioma origen y el token de idioma destino, aprovechando la reduccion de memoria para servir varios workers en una sola GPU.
- Traduccion por lotes de documentacion tecnica: al ocupar 1,6 GB en disco y menos memoria que el mBART-50 completo, es adecuado para procesar corpus grandes en CPU o en GPU de gama media con `batch_size` alto.
- Normalizacion y reescritura de texto en mongol: el modelo puede usarse como denoiser para limpiar texto ruidoso antes de indexarlo en un buscador o en un sistema de recuperacion.
- Prototipado rapido de sistemas de traduccion en entornos con VRAM limitada: sustituye a mBART-50 en pruebas de concepto donde no se necesita cobertura multilingue amplia.
- Servicio de traduccion de bajo coste en produccion: con licencia MIT y pesos safetensors, se puede desplegar en contenedores con `transformers` o convertirse a otros formatos para inferencia optimizada.
- Generacion de subtitulos o traduccion de contenido de usuario en aplicaciones centradas en Mongolia: el recorte de vocabulario reduce el coste por token sin cambiar la interfaz de la API.
- Investigacion sobre trimming de vocabularios: sirve como referencia reproducible para medir el impacto del recorte en calidad de traduccion frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de tamano (parametros y vocabulario) y no incluye BLEU, chrF, MMLU ni ninguna otra evaluacion de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB solo de pesos, mas activaciones y cache; en la practica, entre 2 y 3 GB para secuencias cortas.
- En fp16/bf16: alrededor de 0,8 GB de pesos, con un pico total estimado de 1,5 a 2 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema. Tambien es viable en CPU para cargas por lotes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas.
- Opciones de despliegue: `transformers` (libreria declarada), y en principio exportable a formatos compatibles con llama.cpp/Ollama o TGI, aunque no hay documentacion del autor al respecto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/mbart-large-50-mon-32768` | 388,4 M | no disponible | `mn` (52 codigos conservados) | MIT | Version podada de mBART-50, 36,44% mas pequena |
| `facebook/mbart-large-50` | 611,1 M | 1024 tokens (segun documentacion de mBART) | 50+ | MIT | Modelo base completo, mayor huella de memoria |
| `facebook/mbart-large-50-many-to-many-mmt` | 611,1 M | 1024 tokens | 50 | MIT | Version afinada para traduccion many-to-many de Meta |
| `Helsinki-NLP/opus-mt-mn-en` | no disponible | no disponible | `mn`-`en` | no disponible | Modelo de traduccion especifico mongol-ingles, mucho mas pequeno |

## Limitaciones y advertencias

- La model card advierte explicitamente de que el rendimiento puede degradarse en idiomas distintos del mongol, porque los tokens poco frecuentes en el corpus de minado fueron eliminados del vocabulario.
- No hay evaluacion publicada de calidad de traduccion: no se puede garantizar que el rendimiento sea equivalente al de mBART-50 en mongol, solo que el autor espera que sea similar.
- Riesgo de alucinacion y de traducciones incorrectas en terminologia tecnica o nombres propios, agravado por el vocabulario reducido.
- Longitud de contexto no documentada en esta ficha; el modelo base mBART-50 trabaja con secuencias de hasta 1024 tokens.
- Licencia MIT, permisiva para uso comercial, pero sin garantias explicitas del autor sobre calidad en produccion.
- El campo `base_model_relation: quantized` en los metadatos del Hub es impreciso: la transformacion aplicada es trimming de vocabulario, no cuantizacion de pesos.
- El modelo tiene 29 descargas y 0 likes en el momento de la consulta: es una variante reciente y poco validada por la comunidad.
- El snippet de uso de la model card emplea `AutoModel`, que no es la clase adecuada para inferencia seq2seq; deberia usarse `AutoModelForSeq2SeqLM`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-mon-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART-50: https://arxiv.org/abs/2008.00401
