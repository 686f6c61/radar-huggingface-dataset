# billingsmoore/mlotsawa-ground-small

## Resumen

mlotsawa-ground-small es un modelo de traduccion automatica neuronal especializado en traducir textos budistas tibetanos al ingles. Lo desarrolla billingsmoore en colaboracion con la Tibetan and Himalayan Library de la Universidad de Virginia, como parte del proyecto MLotsawa. Se trata de un finetune de google-t5/t5-small, un transformer encoder-decoder de 60,4 millones de parametros, por lo que su huella es muy reducida (0,2 GB en el repositorio).

El modelo espera entrada en escritura uchen (tibetano estandar) y produce salida en ingles. Utiliza el tokenizador getok, desarrollado por el mismo autor especificamente para tibetano. La etiqueta "ground" indica que es un modelo base sobre el que se recomienda hacer finetuning adicional, ya sea con corpus mas grandes o con tradiciones especificas como Dzogchen, para mejorar la calidad de traduccion.

Su relevancia actual radica en que cubre un nicho poco atendido por los modelos multilingues generalistas: la traduccion de literatura budista tibetana, un dominio con terminologia especializada y escasez de datos paralelos. Al estar bajo licencia MIT y caber en CPU, es accesible para investigacion filologica y proyectos de digitalizacion de textos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5) |
| Parametros totales | 60.441.088 (60,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de finetuning usa max_length=256) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tibetano (bo), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un finetune de google-t5/t5-small, un transformer encoder-decoder con atencion completa y mecanismo de text-to-text. T5 (Text-to-Text Transfer Transformer) trata todas las tareas como generacion condicionada por un prefijo textual; en este caso, el formato de entrada del finetuning es "Translate Tibetan to English: " seguido del texto en tibetano.

El tokenizador empleado es getok-v0, un tokenizador propio del autor disenado para tibetano, lo que evita el fracaso de tokenizadores multilingues genericos ante la escritura uchen. El modelo fue entrenado sobre un corpus paralelo tibetano-ingles de textos budistas; la model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset. El autor publico un articulo asociado (Moore & Lauren, 2025, "Optimizing T5 for Lightweight Tibetan-English Translation") que documenta el procedimiento de optimizacion, aunque los detalles numericos no aparecen en la informacion disponible. No se menciona uso de RLHF ni DPO.

## Capacidades

- Traduccion directa tibetano (uchen) a ingles mediante la pipeline de transformers.
- Generacion de texto condicionada por prefijo, propia de la arquitectura T5.
- Finetune adicional sobre corpus propios o dominios especificos (por ejemplo, textos Dzogchen).
- Procesamiento por lotes de frases o lineas en un unico pipeline.
- Ejecucion en CPU, lo que facilita su uso en entornos sin GPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades de vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada a tibetano e ingles.

## Casos de uso

- Digitalizacion de canon budista: el modelo traduce lineas de textos tibetanos escaneados y transcritos a uchen, permitiendo generar versiones en ingles de referencia para catalogos y archivos academicos sin necesidad de GPU.
- Investigacion filologica asistida: investigadores pueden obtener una primera traduccion automatica de pasajes tibetanos para orientar la lectura, gracias a su tamano reducido y a la posibilidad de ejecutarlo localmente.
- Interfaz grafica de traduccion: el proyecto SimpleTranslationUI usa el modelo hermano mlotsawa-ground-base como backend local en CPU; mlotsawa-ground-small puede integrarse en interfaces similares para traduccion interactiva.
- Finetuning especifico de tradicion: equipos que trabajen con textos Dzogchen o de una escuela concreta pueden partir de este modelo "ground" y ajustarlo con un corpus paralelo propio, reduciendo el coste frente a entrenar desde cero.
- Procesamiento de corpus paralelos: generacion de traducciones preliminares para alinear segmentos tibetano-ingles en la construccion de nuevos datasets de entrenamiento (por ejemplo, con el aligner del Khyentse Vision Project).
- Ensenanza del tibetano clasico: asistencia en aulas y cursos para obtener traducciones de apoyo de frases breves, ejecutando el modelo en portatiles sin GPU.
- Prototipado de pipelines de traduccion low-resource: base para experimentos academicos sobre optimizacion de T5 en dominios con pocos datos paralelos.

## Benchmarks y rendimiento

La model card declara metricas BLEU, TER y chrF en sus metadatos, pero no publica valores numericos en la informacion disponible. El ejemplo de la model card muestra una traduccion cualitativa de tres lineas tibetanas con resultado correcto en ingles ("Through the power of praising and praying to you", "Increase my lifespan merit and prosperity", "Remove the sixteen fears and obstacles of adversity."), pero sin puntuacion asociada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (60 M de parametros, unos 240 MB de pesos) y aproximadamente 120 MB en fp16.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en cualquier GPU consumer y en Raspberry Pi o portatiles modestos.
- Opciones de despliegue: pipeline de transformers (con soporte de text-generation-inference y endpoints compatibles segun los tags), exportacion a ONNX no documentada; no se menciona soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada; el ejemplo de la model card se ejecuta en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| mlotsawa-ground-small | 60,4 M | no disponible | bo, en | MIT | Traduccion tibetano-ingles (T5-small) |
| mlotsawa-ground-base | no disponible | no disponible | bo, en | MIT (presumible) | Traduccion tibetano-ingles (T5-base, hermano del anterior) |
| google-t5/t5-small | 60,5 M | 512 tokens | multilingue (entrenamiento en ingles) | Apache 2.0 | Modelo base generalista, sin tibetano especifico |
| Modelos NLLB de Meta | 600 M - 54 B | 512 tokens | 200 idiomas, tibetano incluido | CC-BY-NC 4.0 | Traduccion multilingue generalista |

mlotsawa-ground-small se diferencia de T5-small en que ha sido finetuneado con tokenizador especifico para tibetano y datos paralelos budistas; frente a NLLB, ofrece licencia MIT (uso comercial permitido) y un tamano mucho menor, a costa de cubrir solo un par de idiomas y un dominio concreto.

## Limitaciones y advertencias

- Riesgo de alucinacion en terminos tecnicos budistas y nombres propios, dado el reducido tamano del modelo y la escasez de datos paralelos.
- El autor lo describe explicitamente como modelo "ground": su rendimiento es "razonablemente bueno" pero esta pensado como base para finetuning, no como solucion final de produccion.
- Solo acepta entrada en escritura uchen; otras escrituras tibetanas o transliteraciones Wylie no estan soportadas segun la informacion disponible.
- Ventana de contexto limitada: el ejemplo de finetuning usa max_length=256, por lo que textos largos deben segmentarse.
- Sesgos derivados del corpus de entrenamiento (probablemente sesgado hacia ciertas tradiciones o generos textuales); no se documentan analisis de sesgo.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo base google-t5/t5-small tiene licencia Apache 2.0, que debe respetarse en la redistribucion.
- El paquete PyPI mlotsawa ha sido deprecado; las integraciones deben usar directamente transformers.
- No dispone de mecanismos de seguridad, filtrado de contenido ni soporte de instrucciones complejas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/mlotsawa-ground-small
- Tokenizador getok: https://huggingface.co/billingsmoore/getok-v0
- Repositorio MLotsawa: https://github.com/billingsmoore/MLotsawa
- Codigo del articulo: https://github.com/billingsmoore/optimizing-t5-tibetan-english-mt
- Articulo: Moore & Lauren (2025), "Optimizing T5 for Lightweight Tibetan-English Translation", Research Square: https://doi.org/10.21203/rs.3.rs-7409829/v1
- Modelo hermano: https://huggingface.co/billingsmoore/mlotsawa-ground-base
- Interfaz SimpleTranslationUI: https://huggingface.co/spaces/billingsmoore/SimpleTranslationUI
- Codigo de SimpleTranslationUI: https://github.com/billingsmoore/SimpleTranslationUI
- Benchmark Khyentse Vision Project: https://huggingface.co/datasets/khyentsevision/kvp-tibetan-translation-benchmark-v0.4
- Leaderboard tibetano: https://huggingface.co/spaces/khyentsevision/tibetan-ai-leaderboard
- Alineador tibetano-ingles: https://huggingface.co/spaces/khyentsevision/tibetan-english-aligner
- Modelo base: https://huggingface.co/google-t5/t5-small
