# alphaedge-ai/mbart-large-50-nep-32768

## Resumen

`alphaedge-ai/mbart-large-50-nep-32768` es una version "trimmed" (poda de vocabulario) de `facebook/mbart-large-50`, el modelo seq2seq multilingue de traduccion de Meta AI publicado en 2020. El autor, alphaedge-ai, ha reducido el vocabulario original de 250.054 tokens a 32.768 tokens, lo que reduce el numero de parametros de 611,1 millones a 388,4 millones (un 36,44% menos) y el peso del repositorio a 1,6 GB. El modelo esta optimizado para nepalí (codigo `ne`), por lo que los tokens poco frecuentes en ese idioma se han eliminado del vocabulario.

La relevancia de este modelo es practica: permite desplegar un traductor multilingue mBART-50 con una huella de memoria notablemente menor, manteniendo los 52 codigos de idioma originales (`ar_AR`...`sl_SI`) y el token `<mask>`, asi como el formato de tokenizer original (`[lang_code] X [eos]`). Es una opcion interesante para entornos con recursos limitados que necesiten traduccion hacia o desde nepalí, aunque el propio autor advierte de que el rendimiento en otros idiomas puede degradarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq), base mBART-50 |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de mBART-50: 1024 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | nepalí (`ne`) optimizado; se conservan los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es una poda de vocabulario del checkpoint `facebook/mbart-large-50`, que a su vez es un transformer encoder-decoder preentrenado con el objetivo de denoising (mBART) sobre texto multilingue y afinado para traduccion multilingue supervisada en 50 idiomas. La innovacion de esta version es puramente de eficiencia: se ha aplicado la tecnica de *trimming* descrita en el blog de Hugging Face, que elimina del vocabulario los tokens poco relevantes para el idioma objetivo y reindexa las matrices de embeddings y de la capa de salida.

El proceso de seleccion de tokens se realizo sobre 29.721 textos del dataset `lbourdois/fineweb-2-trimming` en nepalí. El vocabulario resultante tiene 32.768 tokens (una reduccion del 86,90% respecto a los 250.054 originales), lo que explica la reduccion del 36,44% en parametros. No se ha realizado ningun reentrenamiento adicional ni fine-tuning especifico: el modelo conserva los pesos del checkpoint original en las posiciones de los tokens que se mantienen. No hay datos publicados sobre RLHF, DPO ni otros ajustes posteriores.

## Capacidades

- Traduccion automatica seq2seq entre nepalí y los idiomas cubiertos por los codigos de mBART-50.
- Generacion de texto condicionada por prefijo de idioma (`[lang_code] X [eos]`).
- Uso del token `<mask>` para tareas de denoising o infilling.
- Compatibilidad con el pipeline `text2text-generation` de transformers.
- Soporte multilingue nominal (52 codigos de idioma), aunque el vocabulario esta optimizado para nepalí.
- No dispone de tool calling, modo thinking, vision, audio ni capacidades de agente.

## Casos de uso

- Traduccion nepalí-ingles en servicios web: el modelo puede integrarse en una API de traduccion usando el prefijo de idioma correspondiente y el formato `[lang_code] X [eos]`, con una huella de memoria de 1,6 GB en safetensors.
- Traduccion inversa ingles-nepalí para localizacion de contenidos: util para ONG, medios o administraciones que publiquen material en nepalí y necesiten versiones en ingles.
- Procesamiento de documentos en nepalí en entornos con GPU limitada: al tener un 36,44% menos de parametros que el mBART-50 original, cabe en GPUs consumer con cuantizacion.
- Traduccion por lotes de corpus en nepalí: el modelo seq2seq permite procesar lotes con el pipeline de transformers para construir datasets paralelos.
- Fine-tuning posterior para tareas especificas en nepalí (clasificacion, resumen, parafraseo) partiendo de un checkpoint mas ligero que el original.
- Prototipado de sistemas multilingues que incluyan nepalí junto a otros idiomas, aprovechando que se conservan los 52 codigos de idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de tamano (vocabulario y parametros) y el numero de textos usados para la seleccion de tokens (29.721), sin evaluaciones BLEU, MMLU ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB de pesos mas overhead de activaciones (entorno a 2-3 GB en total).
- VRAM estimada en fp16/bf16: aproximadamente 0,8 GB de pesos.
- VRAM estimada en int8: aproximadamente 0,4 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU consumer sin problemas gracias a los 388 millones de parametros.
- Opciones de despliegue: transformers (libreria nativa), vLLM (soporte seq2seq limitado), TGI, o exportacion a ONNX. No se indica soporte GGUF en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-nep-32768 | 388,4 M | no disponible (1024 en base) | nepalí optimizado, 52 codigos | MIT | Hugging Face |
| facebook/mbart-large-50 | 611,1 M | 1024 | 50 idiomas | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | 611,1 M | 1024 | 50 idiomas | MIT | Hugging Face |
| Helsinki-NLP/opus-mt-ne-en | no disponible | no disponible | nepalí-ingles | CC-BY-4.0 | Hugging Face |

La ventaja principal frente a `facebook/mbart-large-50` es el menor tamano (36,44% menos parametros) y el menor vocabulario (32.768 frente a 250.054 tokens), a costa de un posible deterioro en idiomas distintos del nepalí. Frente a modelos especificos como `opus-mt-ne-en`, la version trimmed conserva la flexibilidad multilingue de mBART-50.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del nepalí puede degradarse porque se han eliminado tokens poco frecuentes para esos idiomas.
- No hay benchmarks publicados que confirmen que el rendimiento en nepalí sea equivalente al del modelo original.
- Riesgo de alucinacion inherente a los modelos seq2seq de traduccion, especialmente en textos largos o dominios especializados.
- La longitud de contexto no se especifica en la model card; se asume la del mBART-50 original (1024 tokens).
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base `facebook/mbart-large-50` tambien es MIT, por lo que no hay conflictos conocidos.
- El modelo no ha sido reentrenado tras la poda: los pesos de los tokens conservados son los originales, pero la reindexacion puede introducir diferencias sutiles en la salida.
- No se garantiza compatibilidad con pipelines que esperen el vocabulario original de 250.054 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-nep-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
