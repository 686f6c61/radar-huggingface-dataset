# alphaedge-ai/mt5-base-srp-16384

## Resumen

`alphaedge-ai/mt5-base-srp-16384` es una version podada (trimmed) de `google/mt5-base`, el modelo text-to-text multilingue de Google presentado en el paper mT5 (Xue et al., 2021). La poda consiste en reducir el vocabulario original de 250.112 tokens a 16.384 tokens seleccionados especificamente para serbio (`sr`), lo que reduce el numero de parametros del modelo de 582.401.280 a 223.395.072 (un 61,64% menos) y el tamano del repositorio a 0,9 GB.

El modelo conserva la arquitectura encoder-decoder de tipo transformer del mT5 original, junto con los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` de la version original. El resultado es un modelo mucho mas ligero en memoria, pensado para tareas de generacion de texto y fill-mask en serbio, con un rendimiento esperado similar al original en ese idioma pero degradado en el resto.

Es relevante porque demuestra una tecnica practica de compresion de vocabulario (trimming) aplicada a un modelo fundacional multilingue: sin reentrenar pesos, se eliminan tokens poco frecuentes en el idioma objetivo y se recorta la matriz de embeddings, lo que abarata el despliegue en entornos con recursos limitados. El modelo se publico en marzo de 2026 y su ultima actualizacion es de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 223.395.072 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el mT5 base original usa 512 tokens de entrada; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Serbio (`sr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

Datos adicionales de la model card:

| Metrica | Original (mT5-base) | Trimmed | Reduccion |
|---|---|---|---|
| Tamano de vocabulario | 250.112 tokens | 16.384 tokens | 93,45% |
| Parametros | 582.401.280 | 223.395.072 | 61,64% |

## Arquitectura y entrenamiento

La arquitectura es la de mT5-base: un transformer encoder-decoder con atencion completa, disenado para tareas text-to-text (entrada de texto, salida de texto) y con una cabeza de fill-mask expuesta en el pipeline. El modelo no se ha entrenado desde cero: es una version cuantizada/podada del checkpoint `google/mt5-base`, en la que se ha recortado la matriz de embeddings y la capa de salida al subconjunto de tokens relevantes para serbio.

El proceso de trimming se apoya en un dataset de mineria de 200.000 textos procedente de `lbourdois/fineweb-2-trimming`, del que se extraen las frecuencias de tokens en serbio para seleccionar los 16.384 tokens finales. Se preservan los 256 tokens de byte fallback (necesarios para representar caracteres fuera del vocabulario) y los 100 tokens centinela `<extra_id_N>` que mT5 usa en sus tareas de denoising y span corruption. No se documenta en la informacion disponible ningun proceso de RLHF, DPO ni ajuste fino adicional tras la poda; los pesos proceden directamente del modelo base recortado.

## Capacidades

- Generacion de texto en serbio en formato text-to-text (encoder-decoder).
- Rellenado de mascaras (fill-mask) mediante los tokens centinela `<extra_id_N>` de mT5.
- Tareas de denoising y reconstruccion de spans, heredadas del preentrenamiento mT5.
- Procesamiento de texto en serbio con un vocabulario compacto de 16.384 tokens.
- Soporte de byte fallback para caracteres serbios fuera del vocabulario (cirilico y latin extendido).
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio.
- Capacidad multilingue muy limitada: la model card advierte explicitamente de que el modelo puede no funcionar bien en otros idiomas porque se eliminaron los tokens no frecuentes en serbio.

## Casos de uso

- Rellenado de mascaras en serbio: uso directo del pipeline `fill-mask` para completar huecos en frases, util en correccion ortografica o en tareas de evaluacion linguistica sobre corpus serbios.
- Clasificacion y etiquetado de texto serbio: el encoder permite extraer representaciones para tareas downstream (sentimiento, topicos) con un coste de memoria muy inferior al mT5-base completo.
- Generacion de resumenes o parafraseo en serbio: al ser un modelo text-to-text, puede ajustarse con fine-tuning ligero para resumen o reescritura en un dominio concreto.
- Traduccion serbio-ingles o serbio-otro idioma: aunque no es su objetivo principal, el formato text-to-text permite fine-tuning para traduccion con un vocabulario reducido que acelera la inferencia.
- Despliegue en entornos con recursos limitados: con 223 millones de parametros y 0,9 GB de pesos, cabe en GPU consumer y en CPU con latencia aceptable para tareas por lotes.
- Prototipado de pipelines NLP en serbio: al ser compatible con `transformers` y con endpoints, sirve para validar ideas antes de escalar a modelos mayores.
- Generacion aumentada por recuperacion (RAG) en serbio: como generador compacto en pipelines donde el contexto lo aporta el retriever y el modelo solo redacta la respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas con el mT5-base original; solo indica cualitativamente que el modelo podado "deberia rendir de forma similar al original" con 16.384 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB de pesos mas overhead de activaciones; en fp16/bf16 alrededor de 0,45 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` (libreria nativa), endpoints compatibles segun los tags del Hub; no se documentan variantes GGUF, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/mt5-base-srp-16384` | 223.395.072 | 16.384 | No disponible | Apache 2.0 | Hugging Face |
| `google/mt5-base` | 582.401.280 | 250.112 | 512 tokens (segun paper mT5) | Apache 2.0 | Hugging Face |
| `google/mt5-small` | 300.000.000 (aprox.) | 250.112 | 512 tokens (segun paper mT5) | Apache 2.0 | Hugging Face |

La comparativa se limita al ecosistema mT5 porque no se dispone de datos de rendimiento ni de otros modelos podados para serbio en la informacion proporcionada. Frente a `google/mt5-base`, este modelo reduce parametros un 61,64% y vocabulario un 93,45%, a cambio de perder cobertura multilingue. Frente a `google/mt5-small`, tiene menos parametros totales pero un vocabulario mucho mas pequeno, lo que reduce el coste de la capa de embeddings.

## Limitaciones y advertencias

- El modelo esta especializado en serbio: la model card advierte de que puede no funcionar bien en otros idiomas porque se eliminaron tokens no frecuentes.
- Riesgo de alucinacion: como todo modelo generativo de 223 millones de parametros, puede producir texto plausible pero incorrecto; no se han publicado evaluaciones de fidelidad.
- La poda del vocabulario puede degradar el rendimiento en dominios tecnicos con terminologia poco frecuente en el dataset de mineria (200.000 textos de fineweb-2).
- No se documentan procesos de alineacion (RLHF/DPO) ni filtros de seguridad; el modelo puede reproducir sesgos presentes en los datos de preentrenamiento de mT5.
- La longitud de contexto no se especifica en la model card; el mT5 original usa 512 tokens, por lo que no conviene asumir ventanas mayores.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos del modelo base `google/mt5-base`.
- No hay benchmarks publicados que permitan verificar la afirmacion de que el rendimiento es similar al original en serbio.
- El modelo tiene 26 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-srp-16384
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
