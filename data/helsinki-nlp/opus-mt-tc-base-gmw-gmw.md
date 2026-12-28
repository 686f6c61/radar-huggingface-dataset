# Helsinki-NLP/opus-mt-tc-base-gmw-gmw

## Resumen

`opus-mt-tc-base-gmw-gmw` es un modelo de traducción automática neuronal desarrollado por el grupo de investigación Language Technology de la Universidad de Helsinki (Helsinki-NLP), dentro de la familia OPUS-MT. Está entrenado para traducir entre las lenguas germánicas occidentales (código ISO `gmw`), cubriendo un total de doce idiomas: afrikáans, alemán, inglés, frisón, bajo alemán, luxemburgués, neerlandés, flamenco occidental, gótico, hrx (hunsrik), pdc (alemán de Pensilvania) e yidis.

El modelo emplea una arquitectura transformer encoder-decoder de tipo Marian (la misma base tecnológica que los modelos OPUS-MT originales), con aproximadamente 62,3 millones de parámetros de pesos. Se distribuye bajo licencia dual Apache 2.0 / CC-BY 4.0 y está pensado para tareas de traducción multilingüe de alta cobertura dentro del subgrupo germánico occidental, incluyendo variedades minoritarias y dialectales poco representadas en otros sistemas.

Su relevancia radica en que cubre combinaciones de idiomas de bajos recursos (frisón, bajo alemán, luxemburgués, yidis, hrx, pdc) que rara vez aparecen en modelos de traducción comerciales, y lo hace con un tamaño reducido (1,0 GB en el repositorio) que permite desplegarlo en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | 62.325.372 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32/bf16 según el repo) |
| Idiomas soportados | af, de, en, fy, gmw, gos, hrx, lb, nds, nl, pdc, yi |
| Licencia | apache-2.0 y cc-by-4.0 |
| Formato de pesos | safetensors, pytorch, tf |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder estándar optimizado para traducción automática, con atención multi-cabeza y embeddings posicionales sinusoidales. Los modelos `tc` (translation collection) de OPUS-MT se entrenan de forma multilingüe: un único modelo cubre múltiples pares de idiomas dentro de una familia lingüística, lo que reduce el número de modelos necesarios para cubrir un espacio de traducción amplio.

Los detalles concretos sobre el número de tokens de entrenamiento, la composición exacta del dataset y el uso de técnicas de ajuste como RLHF o DPO no están disponibles en la información proporcionada. La familia OPUS-MT se entrena habitualmente con corpus paralelos de OPUS combinados con datos sintéticos y destilación, pero no se confirma en la model card.

## Capacidades

- Traducción automática multilingüe entre doce lenguas germánicas occidentales.
- Cobertura de variedades minoritarias y dialectales: frisón (fy), bajo alemán (nds), luxemburgués (lb), yidis (yi), hrx, pdc, gos (gótico) y flamenco occidental.
- Traducción bidireccional entre los pares cubiertos (por ejemplo, afr-deu, eng-nld, deu-eng).
- Generación de texto condicionada a la tarea de traducción (text2text-generation).
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de visión o audio.
- No está diseñado como modelo conversacional ni de agentes.

## Casos de uso

- Traducción de documentación técnica entre inglés y neerlandés o alemán: el modelo ofrece BLEU de 21,0 en eng-nld y 29,1 en eng-deu sobre FLORES-101, suficiente para localización de manuales y guías con revisión humana posterior.
- Localización de contenido para comunidades lingüísticas minoritarias: cubre frisón, bajo alemán, luxemburgués e yidis, idiomas que los sistemas comerciales suelen omitir o degradar, permitiendo traducción de interfaces y textos institucionales.
- Traducción de noticias y artículos periodísticos: con BLEU de 23,8 en deu-eng sobre news-test2008, el modelo es adecuado para pipelines de traducción de prensa con post-edición.
- Procesamiento de corpus multilingües para investigación lingüística: al cubrir doce lenguas germánicas con un solo modelo, facilita la normalización y alineación de corpus comparables.
- Traducción en entornos con recursos limitados: con 62,3 millones de parámetros y 1,0 GB de repo, puede ejecutarse en CPU o en GPU de gama media, lo que lo hace apto para despliegues on-premise sin infraestructura de alto rendimiento.
- Traducción de subtítulos y descripciones de imágenes: los resultados en Multi30K (BLEU 32,2 en deu-eng sobre 2016_flickr) indican buen comportamiento en textos cortos de dominio visual.
- Integración en pipelines de traducción automática de bajo coste mediante la librería `transformers` o servidores de inferencia ligeros.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Dataset | BLEU |
|---|---|---|
| afr-deu | flores101-devtest | 21,6 |
| afr-eng | flores101-devtest | 46,8 |
| deu-afr | flores101-devtest | 21,4 |
| deu-eng | flores101-devtest | 33,8 |
| eng-afr | flores101-devtest | 33,8 |
| eng-deu | flores101-devtest | 29,1 |
| eng-nld | flores101-devtest | 21,0 |
| nld-eng | flores101-devtest | 25,6 |
| deu-eng | multi30k_test_2016_flickr | 32,2 |
| eng-deu | multi30k_test_2016_flickr | 28,8 |
| deu-eng | multi30k_test_2017_flickr | 32,7 |
| eng-deu | multi30k_test_2017_flickr | 27,6 |
| deu-eng | multi30k_test_2017_mscoco | 25,5 |
| eng-deu | multi30k_test_2017_mscoco | 22,0 |
| deu-eng | multi30k_test_2018_flickr | 30,0 |
| eng-deu | multi30k_test_2018_flickr | 25,3 |
| deu-eng | news-test2008 | 23,8 |
| afr-deu | tatoeba-test-v2021-08-07 | 48,1 |
| afr-eng | tatoeba-test-v2021-08-07 | 58,8 |
| afr-nld | tatoeba-test-v2021-08-07 | 54,5 |
| deu-afr | tatoeba-test-v2021-08-07 | 52,4 |
| deu-eng | tatoeba-test-v2021-08-07 | 42,1 |
| deu-nld | tatoeba-test-v2021-08-07 | 48,7 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 250-500 MB en fp32 (62,3 millones de parámetros), inferior a 200 MB en fp16.
- GPU recomendadas: cualquier GPU consumer sirve; funciona en RTX 3060, RTX 4090, A100 o H100 sin problema, aunque el modelo está sobredimensionado para estas últimas.
- Cabe holgadamente en GPU consumer de gama baja e incluso en CPU.
- Opciones de despliegue: `transformers` (PyTorch/TensorFlow), servidores de inferencia ligeros compatibles con Marian, exportación a ONNX. No hay conversiones GGUF oficiales conocidas.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera inferencia en decenas de milisegundos por frase en GPU y de cientos de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-base-gmw-gmw | 62,3 M | no disponible | 12 (germánicas occidentales) | apache-2.0 / cc-by-4.0 | Hugging Face |
| opus-mt-tc-big-gmw-gmw | no disponible | no disponible | germánicas occidentales | apache-2.0 / cc-by-4.0 | Hugging Face |
| NLLB-200 (Meta) | hasta 54,5 B | no disponible | 200 | cc-by-nc-4.0 | Hugging Face |
| M2M-100 (Meta) | hasta 12 B | no disponible | 100 | MIT | Hugging Face |

La ventaja del modelo de Helsinki-NLP frente a NLLB o M2M-100 es el tamaño reducido (62,3 M frente a miles de millones) y la licencia permisiva (Apache 2.0 / CC-BY 4.0 frente a CC-BY-NC en NLLB), lo que permite uso comercial sin restricciones. La desventaja es una cobertura lingüística mucho más limitada y un BLEU inferior en los pares cubiertos por ambos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con corpus OPUS, puede heredar sesgos de género y culturales de las fuentes.
- Riesgo de alucinación: moderado en traducción; el modelo puede producir traducciones fluidas pero incorrectas en textos muy específicos o con terminología técnica.
- Limitaciones de contexto: la longitud máxima de secuencia no está documentada; los modelos Marian suelen limitarse a unas 512 posiciones.
- Restricciones de licencia: licencia dual Apache 2.0 / CC-BY 4.0; el uso comercial está permitido, pero conviene verificar la atribución requerida por CC-BY.
- Caveats para producción: el modelo no está verificado en benchmarks (`verified: false` en el model-index), por lo que los BLEU reportados deben tomarse como orientativos. No dispone de mecanismos de control de calidad ni de detección de idioma; en entradas fuera de las doce lenguas cubiertas el comportamiento es impredecible.
- La cobertura de variedades minoritarias (gos, hrx, pdc, nds) puede ser desigual por escasez de datos paralelos.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-base-gmw-gmw
- Organización Helsinki-NLP: https://huggingface.co/Helsinki-NLP
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/OPUS-MT
- Corpus OPUS: https://opus.nlpl.eu/
