# billingsmoore/mlotsawa-ground-base

## Resumen
MLotsawa Ground Base es un modelo de traduccion automatica tibetano-ingles derivado de google-t5/t5-base (223 millones de parametros) y afinado por el desarrollador billingsmoore en el marco del proyecto MLotsawa, en colaboracion con la Tibetan and Himalayan Library de la Universidad de Virginia. Traduce textos budistas tibetanos, recibidos en escritura uchen, a ingles, y forma parte de un estudio academico sobre traduccion automatica tibetana de bajo coste publicado en Research Square (Moore & Lauren, 2025).

El modelo es deliberadamente un modelo de investigacion: el autor indica explicito que no esta pensado como traductor listo para produccion, sino como base para reproducir el estudio y como punto de partida para afinados posteriores sobre corpus mayores o especificos de una tradicion (por ejemplo, Dzogchen). Su interes actual radica en el uso de un tokenizador propio (getok-v0), disenado para tibetano, y en que documenta el efecto del preentrenamiento continuado y el tamano del modelo en un idioma de bajos recursos con escasez de datos paralelos.

El modelo se publica bajo licencia MIT, en formato safetensors y compatible con la libreria transformers mediante pipeline de traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, google-t5/t5-base) |
| Parametros totales | 222.805.248 (223 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la receta de afinado usa max_length=256) |
| Tipos de cuantizacion | no disponible (pesos safetensors en punto flotante; cuantizacion posterior no documentada) |
| Idiomas soportados | tibetano (bo) y ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 0,9 GB) |

## Arquitectura y entrenamiento
La arquitectura es la de T5-base, un transformer encoder-decoder de 223 millones de parametros (12 capas de encoder y 12 de decoder, con atencion completa; T5 relief no disponible en los datos proporcionados). El modelo parte de los pesos de google-t5/t5-base y ha sido afinado para traduccion tibetano-ingles con un tokenizador especifico del proyecto, getok-v0, que sustituye al tokenizador SentencePiece original de T5. El modelo espera como entrada texto tibetano en escritura uchen, y en las recetas de afinado se antepone a la entrada la cadena "Translate Tibetan to English: ".

El autor indica que este modelo "ground base" se entreno para estudiar tres factores: tokenizacion, preentrenamiento continuado y tamano del modelo. El detalle completo del corpus, numero de tokens y composicion del conjunto de datos se encuentra en el articulo Moore & Lauren (2025), pero no esta recogido en la informacion disponible en esta ficha, por lo que no se reportan cifras concretas de tokens ni de si se aplicaron tecnicas de alineamiento como RLHF o DPO. Las metricas declaradas en la model card (BLEU, TER, chrF) se utilizan en el estudio para la evaluacion, sin que consten valores numericos en la informacion proporcionada.

## Capacidades
- Traduccion de texto tibetano (escritura uchen) a ingles.
- Generacion de borradores de traduccion de textos budistas y literarios tibetanos; el autor lo describe como borrador aproximado, no como traduccion final.
- Funcionamiento como backend de traduccion local en CPU dentro de la aplicacion SimpleTranslationUI para archivos .txt, .docx y .pdf.
- Base para afinado posterior (por ejemplo, sobre corpus Dzogchen o de mayor volumen).
- Compatible con transformers (AutoModelForSeq2SeqLM, pipeline), TGI y endpoints compatibles segun los metadatos del Hub.
- No consta soporte de tool calling, function calling, agentes, razonamiento multidia, modo pensamiento ("thinking mode"), vision ni audio.

## Casos de uso
- Investigacion academica en traduccion automatica de bajo recurso: el modelo permite reproducir los experimentos del articulo sobre tokenizacion y preentrenamiento continuado en tibetano-ingles.
- Linea base de comparacion: puede evaluarse frente al benchmark Tibetan-English Translation de Khyentse Vision Project y su leaderboard para medir el estado del arte en traduccion tibetano-ingles.
- Generacion de borradores para traductores humanos: traduce fragmentos de textos budistas en lotes y sirve como primera version que un traductor experto revisa y corrige.
- Aplicacion local en CPU sin conexion: SimpleTranslationUI lo integra como backend gratuito local para traducir documentos .txt, .docx y .pdf sin enviar datos a servicios en la nube.
- Afinado sobre subsectores especificos: partiendo de los pesos base, se puede reentrenar con corpus de una tradicion concreta (por ejemplo, Dzogchen) para mejorar el vocabulario tecnico en ese dominio.
- Analisis de sensibilidad a la tokenizacion: comparar el tokenizador getok frente al tokenizador original de T5 ofrece una fuente experimental para estudiar el impacto de la segmentacion en lenguas con alfabeto no latino.
- Prototipado de herramientas de lectura bilingue: dado su tamano reducido (0,9 GB en disco), es viable integrarlo en utilidades de escritorio o web ligeras para alinear pasajes tibetanos con su traduccion aproximada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card declara el uso de las metricas BLEU, TER y chrF, pero no incluye valores numericos en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada: al tratarse de un modelo de 223 millones de parametros en punto flotante (0,9 GB en disco), la inferencia completa tipicamente cabe en few GB de VRAM; no se dispone de cifras exactas de VRAM publicadas en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de memoria libre; dado el tamano, incluso GPUs consumer modestas son suficientes. El autor muestra un ejemplo de pipeline con device='cpu', por lo que la inferencia en CPU es viable.
- Cabe en GPU consumer: si; la model card lo ejecuta por defecto en CPU.
- Opciones de despliegue: transformers (pipeline de traduccion), text-generation-inference (TGI segun metadatos del Hub) y endpoints compatibles; SimpleTranslationUI lo usa como backend local en CPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
La informacion proporcionada no incluye datos de rendimiento de modelos similares, por lo que la comparativa se limita a caracteristicas declaradas en el propio ecosistema del proyecto:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| billingsmoore/mlotsawa-ground-base | 223 M | no disponible | bo, en | MIT | Hugging Face |
| billingsmoore (variantes del mismo estudio) | no disponible | no disponible | bo, en | no disponible | Coleccion Tibetan MT en Hugging Face |
| getok-v0 (tokenizador del proyecto) | no aplica | no disponible | bo, en | no disponible | Hugging Face |
| Benchmark y leaderboard Khyentse Vision | no aplica | no aplica | bo, en | no disponible | Dataset y Space en Hugging Face |

Otros modelos comparables de la misma categoria (traduccion tibetano-ingles de bajo coste, como los publicados por Khyentse Vision Project) se mencionan en la model card como referencia, pero no se dispone de sus especificaciones ni rendimiento en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo de investigacion: el propio autor advierte de que no es un traductor listo para produccion y que sus salidas contienen errores; no debe usarse sin revision de un traductor humano experimentado.
- Riesgo de alucinacion y errores de traduccion: al ser un modelo de bajo recurso, la calidad de las traducciones es limitada por la escasez de datos paralelos; consiste en un borrador.
- Dominio restringido: esta afinado sobre textos budistas tibetanos; el rendimiento fuera de ese registro o de textos modernos no esta documentado.
- Escritura de entrada: espera entrada en escritura uchen; no se documenta soporte para variantes ortograficas o transliteraciones.
- Idioma: solo tibetano (bo) e ingles (en); no hay capacidades multilingues adicionales.
- Contexto limitado: la receta de afinado utiliza max_length=256; la longitud maxima de contexto del modelo no esta documentada en la informacion disponible.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin restricciones especificas de proposito, pero la propia naturaleza experimental limita su idoneidad en produccion.
- Sin datos de sesgo ni evaluacion etica publicados en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/billingsmoore/mlotsawa-ground-base
- Tokenizador getok-v0: https://huggingface.co/billingsmoore/getok-v0
- Repositorio MLotsawa en GitHub: https://github.com/billingsmoore/MLotsawa
- Codigo del articulo: https://github.com/billingsmoore/optimizing-t5-tibetan-english-mt
- Articulo (Research Square): https://doi.org/10.21203/rs.3.rs-7409829/v1
- PDF del articulo: https://www.researchsquare.com/article/rs-7409829/latest.pdf
- Aplicacion SimpleTranslationUI: https://github.com/billingsmoore/SimpleTranslationUI
- Coleccion Tibetan MT: https://huggingface.co/collections/billingsmoore/tibetan-mt-6b2aa8df9041ed318e460e86
- Benchmark Khyentse Vision Project: https://huggingface.co/datasets/khyentsevision/kvp-tibetan-translation-benchmark-v0.4
- Leaderboard tibetano: https://huggingface.co/spaces/khyentsevision/tibetan-ai-leaderboard
- Alineador tibetano-ingles: https://huggingface.co/spaces/khyentsevision/tibetan-english-aligner
