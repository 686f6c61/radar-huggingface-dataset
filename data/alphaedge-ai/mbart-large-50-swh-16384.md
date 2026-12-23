# alphaedge-ai/mbart-large-50-swh-16384

## Resumen

`alphaedge-ai/mbart-large-50-swh-16384` es una version recortada (trimmed) de `facebook/mbart-large-50` optimizada para el idioma suajili (codigo `swh`). El recorte se ha realizado mediante reduccion del vocabulario: se pasa de 250.054 tokens a 16.384 tokens, lo que reduce el numero de parametros del modelo un 39,19% (de 611.129.542 a 371.617.792) y disminuye de forma notable la huella de memoria. La arquitectura subyacente es un transformer encoder-decoder de tipo mBART-50, orientado a generacion texto-a-texto (traduccion y tareas seq2seq).

El modelo conserva los 52 codigos de idioma originales de mBART-50 y el token `<mask>`, manteniendo el formato de tokenizer original. La motivacion practica es desplegar un modelo multilingue de traduccion en entornos con recursos limitados para el par de idiomas que interesa (suajili), a costa de degradar el rendimiento en el resto de idiomas cuyos tokens se han eliminado. Se publica bajo licencia MIT, con pesos en safetensors y compatibilidad con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | suajili (`swh`) como idioma objetivo; conserva los 52 codigos de idioma de mBART-50, pero el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/mbart-large-50`, un transformer encoder-decoder preentrenado de forma multilingue sobre 50 idiomas y disenado para traduccion y tareas seq2seq. Sobre esa base no se ha realizado un reentrenamiento completo, sino un proceso de "trimming": se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes para el suajili y se recorto el vocabulario de 250.054 a 16.384 tokens. El recorte del vocabulario elimina filas de la matriz de embeddings y de la capa de salida, reduciendo el numero de parametros en 239.511.750 (39,19%).

No se documenta en la informacion disponible ningun ajuste fino adicional, ni datos sobre numero de tokens de entrenamiento, composicion del dataset de preentrenamiento original, ni uso de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio metodo de trimming. El tokenizer mantiene el formato original de mBART-50 (`[lang_code] X [eos]`) y conserva los 52 codigos de idioma junto con el token `<mask>`.

## Capacidades

- Generacion de texto y tareas texto-a-texto (seq2seq) propias de mBART-50.
- Traduccion automatica, especialmente orientada al suajili como idioma objetivo.
- Capacidades multilingues limitadas: conserva los codigos de los 52 idiomas, pero solo el suajili esta optimizado tras el recorte de vocabulario.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito (thinking): no disponible.
- Capacidad de enmascarado y relleno (token `<mask>` conservado), util para tareas de denoising o infilling.

## Casos de uso

- Traduccion suajili-ingles en produccion: el modelo puede integrarse en un pipeline `transformers` con `AutoModel` y `AutoTokenizer` para traducir textos entre suajili y otros idiomas, aprovechando que el vocabulario esta optimizado para suajili y que el modelo ocupa un 39% menos que el original.
- Despliegue en entornos con memoria limitada: al reducir los parametros a 371M, es viable servirlo en GPUs de gama media o incluso en CPU para cargas moderadas, donde el mBART-50 completo de 611M resultaria mas costoso.
- Traduccion de contenido web o de atencion al cliente en suajili: con 200.000 textos de mineria procedentes de FineWeb-2, el vocabulario cubre el dominio web general, adecuado para localizacion de interfaces y soporte al cliente.
- Procesamiento por lotes offline: para traduccion masiva de articulos, documentacion o corpus en suajili, el menor tamano del modelo permite mayor throughput por GPU que la version original.
- Investigacion en compresion de modelos: el modelo sirve como caso de estudio reproducible del metodo de trimming documentado en el blog de Hugging Face, aplicable a otros pares de idioma.
- Tareas seq2seq auxiliares en suajili: resumen o reescritura de texto en suajili, siempre que se valide el rendimiento empirico, dado que el autor no publica benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el modelo recortado "deberia rendir de forma similar al original" con 16.384 tokens, pero no aporta metricas (BLEU, chrF, MMLU u otras) que lo confirmen.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB solo para pesos (371M parametros x 4 bytes), mas overhead de activaciones y tokenizer.
- VRAM estimada en fp16/bf16: aproximadamente 0,75 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16; A100, H100 o RTX 4090 son sobradas para este tamano y permiten alto throughput en lotes grandes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, incluso integradas con suficiente memoria compartida), y es viable en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` (libreria principal documentada), y en principio compatible con servidores de inferencia que soporten modelos `transformers` como TGI o vLLM, aunque no se documenta compatibilidad explicita; llama.cpp/Ollama requeririan conversion a GGUF no documentada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/mbart-large-50-swh-16384` | 371.617.792 | no disponible | suajili (optimizado) + 52 codigos | MIT | Version trimmed de mBART-50 |
| `facebook/mbart-large-50` | 611.129.542 | no disponible | 50 idiomas | MIT | Modelo original completo |
| `facebook/mbart-large-50-many-to-many-mmt` | no disponible en la informacion | no disponible | 50 idiomas | MIT | Variante afinada para traduccion many-to-many |
| `facebook/nllb-200-distilled-600M` | no disponible en la informacion | no disponible | 200 idiomas | no disponible en la informacion | Alternativa multilingue de traduccion |

La ventaja principal del modelo trimmed es el menor tamano (39,19% menos de parametros) a cambio de perder cobertura de vocabulario en idiomas distintos del suajili. Frente al mBART-50 original, es mas ligero pero no hay datos publicados que comparen su calidad de traduccion.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en suajili, por lo que el rendimiento en otros idiomas puede degradarse significativamente, aunque los codigos de idioma se conserven.
- No se han publicado benchmarks que validen que el rendimiento en suajili sea equivalente al del modelo original; la afirmacion del autor es una expectativa, no un dato medido.
- Riesgo de alucinacion y errores de traduccion propio de modelos seq2seq de este tamano; se recomienda validacion humana en produccion.
- La longitud de contexto no esta documentada en la informacion disponible.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero conviene verificar las condiciones del modelo base `facebook/mbart-large-50` (tambien MIT) y del dataset de mineria.
- El pipeline no esta declarado en el Hub (`pipeline: no disponible`), y la model card usa `AutoModel` en el ejemplo en lugar de `AutoModelForSeq2SeqLM`, lo que puede requerir ajuste para tareas de generacion.
- Modelo con muy poca traccion en el Hub (18 descargas, 0 likes) y creado en 2026; no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-swh-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART-50: https://arxiv.org/abs/2008.00401
