# alphaedge-ai/mbart-large-50-tam-16384

## Resumen

`alphaedge-ai/mbart-large-50-tam-16384` es una version recortada (trimmed) de `facebook/mbart-large-50`, el modelo seq2seq multilingue de traduccion de Meta AI. El recorte reduce el vocabulario de 250.054 a 16.384 tokens, lo que disminuye el numero de parametros un 39,19% (de 611.129.542 a 371.617.792) y el peso en disco a aproximadamente 1,5 GB. El modelo esta especializado para el idioma tamil (`ta`).

La operacion de trimming se realizo sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para seleccionar los tokens mas relevantes para el tamil. Se conservan los 52 codigos de idioma originales de mBART-50 y el token `<mask>`, manteniendo el formato de tokenizer `[lang_code] X [eos]`. La licencia es MIT, lo que permite uso comercial sin restricciones.

Es relevante porque ofrece una alternativa ligera para despliegue de traduccion y generacion seq2seq en tamil con una huella de memoria notablemente menor que el modelo base, a costa de perder cobertura de vocabulario en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50, seq2seq) |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Tamil (`ta`) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 en el tokenizer |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `facebook/mbart-large-50`: un transformer encoder-decoder preentrenado de forma multilingue con denoising autoencoding y ajustado para traduccion extensible entre 50 idiomas. El modelo no se ha reentrenado desde cero; se ha derivado del checkpoint base mediante reduccion de vocabulario (trimming).

El procedimiento de trimming consistio en muestrear 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar la frecuencia de uso de tokens en tamil, eliminar los tokens poco frecuentes y reasignar los embeddings de entrada y la matriz de salida del decoder al nuevo tamano de vocabulario de 16.384 tokens. No se documentan fases adicionales de RLHF, DPO ni fine-tuning supervisado especifico para tamil.

## Capacidades

- Generacion de texto seq2seq (pipeline `text2text-generation`).
- Traduccion entre el tamil y los demas idiomas cubiertos por los codigos de idioma de mBART-50, siempre que el vocabulario recortado contenga los tokens necesarios.
- Uso del prefijo `[lang_code]` para forzar el idioma de destino en la generacion.
- Soporte del token `<mask>` heredado de mBART para tareas de denoising.
- Capacidad multilingue teorica limitada: el vocabulario recortado reduce drasticamente la cobertura de idiomas distintos del tamil.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion tamil a ingles y viceversa en servicios web: el modelo puede recibir texto en tamil con el prefijo de idioma correspondiente y generar la traduccion, con una huella de memoria de 1,5 GB que facilita el despliegue en instancias modestas.
- Normalizacion y generacion de contenido en tamil para plataformas editoriales: util para reescribir o parafrasear textos en tamil con un modelo seq2seq ligero.
- Clasificacion y etiquetado en tamil mediante formulacion seq2seq: convertir tareas de clasificacion en generacion de etiquetas con el prefijo de idioma adecuado.
- Preprocesado en pipelines de NLP para tamil: generar resumenes o reformulaciones antes de alimentar un modelo mayor, reduciendo coste computacional.
- Despliegue en entornos con GPU consumer: al ocupar aproximadamente 1,5 GB en safetensors, cabe en GPUs de 4-8 GB de VRAM para inferencia en precision completa o mixta.
- Experimentacion academica con tecnicas de trimming: sirve como referencia reproducible para estudiar el impacto de la reduccion de vocabulario en modelos multilingues.
- Traduccion de documentos tecnicos en tamil en entornos con requisitos de licencia permisiva: la licencia MIT permite integrarlo en productos comerciales sin obligaciones de atribucion complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en fp32 para los pesos (371,6 M de parametros); alrededor de 0,75-1 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3050, RTX 4060, T4, L4, A10G, A100 y H100.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (libreria nativa), servidores de inferencia compatibles con `text2text-generation` (por ejemplo TGI o vLLM si soportan la arquitectura mBART). No se documentan conversiones a GGUF ni soporte en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/mbart-large-50-tam-16384` | 371,6 M | 16.384 | no disponible | MIT | Hugging Face |
| `facebook/mbart-large-50` | 611,1 M | 250.054 | no disponible | MIT | Hugging Face |
| `facebook/mbart-large-50-many-to-many-mmt` | no disponible en la informacion | no disponible | no disponible | MIT | Hugging Face |

La ventaja principal del modelo recortado frente al base es el menor tamano (39,19% menos parametros) y una huella de memoria reducida, con la contrapartida de una cobertura de vocabulario mucho menor fuera del tamil.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en tamil; el rendimiento en otros idiomas puede degradarse significativamente aunque se conserven los codigos de idioma.
- Riesgo de alucinacion y de generacion de texto incoherente en dominios con vocabulario especializado o poco representado en el dataset de minado.
- La longitud de contexto no esta documentada en la informacion proporcionada; no debe asumirse un valor concreto.
- El modelo no ha sido evaluado con benchmarks publicados en la informacion disponible; no hay garantias cuantitativas de calidad.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base `facebook/mbart-large-50`.
- El pipeline no esta declarado en los metadatos del Hub (`Pipeline: no disponible`), aunque el tag indica `text2text-generation`.
- El modelo tiene un uso muy bajo (30 descargas, 0 likes) y no cuenta con validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-tam-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART-50: https://arxiv.org/abs/2008.00401
