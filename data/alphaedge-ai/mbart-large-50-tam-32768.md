# alphaedge-ai/mbart-large-50-tam-32768

## Resumen

`alphaedge-ai/mbart-large-50-tam-32768` es una version recortada (trimmed) de `facebook/mbart-large-50`, el modelo seq2seq multilingue de traduccion de Meta AI presentado en 2020. El recorte se ha realizado mediante reduccion del vocabulario, pasando de 250.054 a 32.768 tokens, lo que reduce el numero de parametros un 36,44% (de 611.129.542 a 388.411.392) y el tamano del repositorio a 1,6 GB. El modelo esta especializado en tamil (`ta`) y conserva los 52 codigos de idioma originales de mBART-50 junto con el token `<mask>`.

La relevancia de esta variante radica en su menor huella de memoria: al mantener la arquitectura y los pesos del modelo base pero con una matriz de embeddings y una capa de salida mucho mas pequenas, resulta mas barata de servir en produccion para tareas de traduccion y generacion texto-a-texto centradas en tamil. Es un ejemplo practico de la tecnica de trimming documentada por Hugging Face, que permite adaptar modelos multilingues grandes a un subconjunto de idiomas sin reentrenar desde cero.

El modelo se publica con licencia MIT, en formato safetensors y compatible con la libreria `transformers` y con endpoints de inferencia del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq, mBART) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (mBART-50 base usa 1024 tokens; no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior via herramientas externas) |
| Idiomas soportados | Tamil (`ta`); se conservan los 52 codigos de idioma de mBART-50, aunque el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `facebook/mbart-large-50`: un transformer encoder-decoder de tipo seq2seq con 12 capas en encoder y 12 en decoder, dimension oculta de 1024 y 16 cabezas de atencion, disenado originalmente para traduccion multilingue y generacion texto-a-texto. La innovacion de esta variante no esta en la arquitectura sino en el proceso de trimming: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas relevantes para el tamil y se elimino el resto del vocabulario, reduciendo la matriz de embeddings y la proyeccion de salida de 250.054 a 32.768 entradas.

No se ha realizado un reentrenamiento completo ni ajuste fino adicional segun la informacion disponible; el modelo es una version comprimida del base con los pesos correspondientes a los tokens conservados. Se mantienen los 52 codigos de idioma (`ar_AR` ... `sl_SI`) y el token `<mask>`, asi como el formato original del tokenizer `[lang_code] X [eos]`. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto texto-a-texto (seq2seq) en tamil y, potencialmente, en otros idiomas de mBART-50.
- Traduccion automatica entre tamil y los idiomas cubiertos por los codigos de idioma conservados.
- Resumen y parafraseo de texto en tamil.
- Soporte de token `<mask>` para tareas de denoising y relleno de texto.
- Compatibilidad con el pipeline `text2text-generation` de `transformers`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion tamil-ingles en produccion: el modelo puede desplegarse como servicio de traduccion seq2seq usando el codigo de idioma `ta_IN` en la entrada y el codigo del idioma destino en la salida, con un coste de memoria un 36% inferior al de mBART-50 completo.
- Traduccion inversa ingles-tamil para localizacion de contenidos: util para equipos que publican documentacion o interfaces en tamil y necesitan un modelo ligero que quepa en GPU de gama media.
- Resumen de articulos y noticias en tamil: el modelo puede generar resúmenes extractivos/abstractivos de textos en tamil dentro de la ventana de contexto del encoder.
- Normalizacion y limpieza de texto tamil: uso del token `<mask>` para tareas de denoising y correccion de texto en pipelines de preprocesado.
- Generacion de titulares y meta-descripciones en tamil: aplicaciones de SEO y CMS que requieren generar variantes cortas de contenido a partir de un cuerpo de texto.
- Servicio de inferencia en entornos con VRAM limitada: al reducir el vocabulario a 32.768 tokens, el modelo cabe en GPUs consumer de 8-16 GB con cuantizacion, lo que facilita despliegues on-premise para organizaciones que trabajan con contenido en tamil.
- Experimentacion academica en NLP para tamil: base ligera para ajuste fino en tareas downstream (clasificacion, NER, QA) sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de BLEU, MMLU, HumanEval ni comparativas numericas con el modelo base; solo se documenta la reduccion de vocabulario (86,90%) y de parametros (36,44%).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB de pesos mas overhead de activaciones; en fp16/bf16 alrededor de 0,8 GB.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 0,4-0,5 GB; con 4 bits, alrededor de 0,2-0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100, H100 son suficientes y el modelo no aprovechara GPUs de gran escala por su tamano reducido.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1660 en adelante) con cuantizacion o fp16.
- Opciones de despliegue: `transformers` (referencia), vLLM (soporte seq2seq limitado), TGI (seq2seq no soportado de forma nativa), llama.cpp/GGUF (requiere conversion, no documentada para este modelo), Ollama (no soportado de forma nativa para seq2seq).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/mbart-large-50-tam-32768` | 388 M | no disponible (base: 1024) | tamil (52 codigos conservados) | MIT | Hugging Face |
| `facebook/mbart-large-50` | 611 M | 1024 | 50 idiomas | MIT | Hugging Face |
| `facebook/mbart-large-50-many-to-many-mmt` | 611 M | 1024 | 50 idiomas | MIT | Hugging Face |
| `google/mt5-small` | 300 M | 512 | ~100 idiomas | Apache 2.0 | Hugging Face |

La ventaja principal frente a `facebook/mbart-large-50` es el menor tamano (36,44% menos parametros) y una huella de memoria reducida, a costa de perder cobertura de vocabulario para idiomas distintos del tamil. Frente a `mt5-small`, el modelo trimmed conserva la arquitectura mBART y el formato de tokenizer original, lo que facilita migrar codigo existente basado en mBART-50.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en tamil; el rendimiento en otros idiomas de mBART-50 puede degradarse significativamente, segun advierte la propia model card.
- Riesgo de alucinacion en generacion libre: como todo modelo seq2seq, puede producir traducciones o resumenes plausibles pero incorrectos, especialmente con entradas fuera de dominio.
- La longitud de contexto no esta documentada en la ficha; se asume la del modelo base (1024 tokens) pero no esta confirmado.
- No se han publicado benchmarks que validen que el rendimiento en tamil sea equivalente al del modelo base, pese a que la model card lo sugiere.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo base `facebook/mbart-large-50` tambien es MIT, por lo que no hay conflicto de licencias.
- El modelo no incluye cabezal de clasificacion ni ajuste especifico para tareas downstream; requiere fine-tuning para aplicaciones distintas de la generacion texto-a-texto.
- El pipeline no esta definido en el Hub (`Pipeline: no disponible`), lo que puede requerir configuracion manual al cargarlo.
- El numero de descargas (28) y likes (0) indica que es un modelo reciente y poco validado por la comunidad; conviene evaluarlo en el caso de uso concreto antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-tam-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART-50: https://arxiv.org/abs/2008.00401
