# billingsmoore/mlotsawa-ground-small

## Resumen

mlotsawa-ground-small es un modelo de traduccion automatica neuronal especializado en la traduccion de tibetano a ingles, concretamente orientado a textos budistas. Lo desarrolla billingsmoore, en colaboracion con la Tibetan and Himalayan Library de la Universidad de Virginia, como parte del proyecto MLotsawa. Se trata de un ajuste fino de google-t5/t5-small, con 60 millones de parametros, pensado para funcionar en CPU y en entornos con recursos limitados.

El modelo espera la entrada en escritura uchen y emplea el tokenizador getok-v0, disenado especificamente para tibetano. Su denominacion como modelo "ground" indica que, aunque su rendimiento es razonable, su proposito principal es servir de base para ajustes finos posteriores sobre corpus mayores o tradiciones concretas, como el Dzogchen.

Es relevante porque aborda un nicho con muy pocos recursos: la traduccion automatica de tibetano clasico y budista, un dominio con escasez de datos paralelos y baja cobertura en los modelos multilingues generalistas. Su licencia MIT y su tamano reducido facilitan el despliegue local y la experimentacion academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder, seq2seq) |
| Parametros totales | 60.441.088 (~60 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (en el ejemplo de ajuste fino se usa max_length=256) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers si se convierte) |
| Idiomas soportados | Tibetano (bo), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura T5 en su variante small, un transformer encoder-decoder con atencion completa y mecanismo span-corruption como preentrenamiento original. Sobre esa base (google-t5/t5-small) se realizo un ajuste fino supervisado para la tarea de traduccion tibetano-ingles, utilizando el tokenizador getok-v0 en lugar del tokenizador original de T5 para adaptarse a la escritura uchen.

La model card indica que los detalles del conjunto de datos y del procedimiento de entrenamiento se encuentran en el articulo de Moore & Lauren (2025), *Optimizing T5 for Lightweight Tibetan-English Translation* (Research Square). No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un modelo de traduccion supervisada, lo habitual seria un ajuste fino supervisado con datos paralelos, pero este dato no esta confirmado en la informacion proporcionada.

## Capacidades

- Traduccion de tibetano (escritura uchen) a ingles en textos budistas y dharma.
- Generacion de texto condicionada a la tarea mediante el prefijo "Translate Tibetan to English: ".
- Procesamiento por lotes de frases o pasajes mediante el pipeline de traduccion de transformers.
- Funcionamiento en CPU y GPU, con requisitos minimos de memoria.
- Base para ajuste fino adicional sobre corpus especificos (por ejemplo, textos de una tradicion concreta).
- No dispone de tool calling, soporte de agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de textos canonicos budistas: el modelo traduce pasajes en tibetano clasico a ingles, adecuado para investigadores que necesitan una primera version rapida de un texto antes de la revision humana.
- Asistencia a traductores academicos: como primera pasada en flujos de traduccion profesional, reduciendo el tiempo de borrador en corpus extensos.
- Procesamiento de colecciones digitales: integracion en pipelines de digitalizacion de bibliotecas (como la Tibetan and Himalayan Library) para generar metadatos o traducciones preliminares de manuscritos.
- Investigacion en NLP de bajos recursos: punto de partida reproducible para experimentos de traduccion tibetano-ingles, con licencia MIT y pesos abiertos.
- Ajuste fino especifico de dominio: entrenamiento posterior sobre un corpus de una tradicion concreta (por ejemplo, Dzogchen) para mejorar la terminologia y el estilo.
- Despliegue local en CPU: gracias a sus 60 millones de parametros, puede ejecutarse en portatiles o servidores sin GPU para tareas de traduccion puntuales o interfaces graficas locales (como SimpleTranslationUI).
- Evaluacion comparativa de tokenizadores: al usar getok-v0, sirve como referencia para medir el impacto de tokenizadores especificos en lenguas de bajos recursos.

## Benchmarks y rendimiento

La model card declara metricas de evaluacion (bleu, ter, chrf) en los metadatos, pero no se han publicado valores numericos concretos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (pesos de ~0,24 GB en fp32; ~0,12 GB en fp16). El repo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere GPU de gama alta. Funciona en A100, H100, RTX 4090, RTX 3060 o incluso GPUs integradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: pipeline de transformers (CPU o CUDA), text-generation-inference (segun los tags del Hub), endpoints compatibles, Azure (tag deploy:azure). No se menciona soporte GGUF ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo de 60 M de parametros, la inferencia en CPU es viable para uso interactivo con frases cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlotsawa-ground-small | ~60 M | no disponible | bo, en | MIT | Hugging Face |
| mlotsawa-ground-base | no disponible | no disponible | bo, en | no disponible | Hugging Face (modelo hermano del mismo autor) |
| google-t5/t5-small | ~60 M | 512 tokens (arquitectura T5 estandar) | multilingue (entrenamiento en ingles principalmente) | Apache 2.0 | Hugging Face |
| Modelos multilingues generalistas (p. ej. NLLB) | cientos de millones a miles de millones | variable | >200 idiomas, tibetano con cobertura limitada | variable | Hugging Face |

La comparativa con modelos multilingues generalistas no esta respaldada por datos de rendimiento en la informacion disponible; la ventaja de mlotsawa-ground-small es su especializacion en tibetano budista y su tokenizador dedicado.

## Limitaciones y advertencias

- El propio autor lo describe como modelo "ground": su rendimiento es razonable pero esta pensado como base para ajuste fino, no como solucion final de calidad profesional.
- Riesgo de alucinacion y errores de traduccion en terminos tecnicos budistas o pasajes con estructuras gramaticales complejas; se recomienda revision humana.
- Solo admite entrada en escritura uchen; no se indica soporte para otras escrituras tibetanas.
- Dominio limitado a textos budistas/dharma; el rendimiento fuera de ese dominio no esta documentado.
- Longitud de contexto no especificada; el ejemplo de ajuste fino usa max_length=256, por lo que pasajes largos pueden requerir segmentacion.
- No dispone de capacidades de razonamiento, tool calling ni agentes.
- Licencia MIT: permite uso comercial y modificacion, pero conviene verificar las condiciones del modelo base google-t5/t5-small (Apache 2.0) y de los datos de entrenamiento, cuyo detalle no esta en la informacion disponible.
- El paquete PyPI `mlotsawa` esta deprecado segun la model card; para interfaz grafica se recomienda SimpleTranslationUI con el modelo hermano mlotsawa-ground-base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/mlotsawa-ground-small
- Tokenizador getok-v0: https://huggingface.co/billingsmoore/getok-v0
- Repositorio MLotsawa: https://github.com/billingsmoore/MLotsawa
- Codigo del articulo: https://github.com/billingsmoore/optimizing-t5-tibetan-english-mt
- Articulo (Moore & Lauren, 2025): https://doi.org/10.21203/rs.3.rs-7409829/v1
- Interfaz grafica SimpleTranslationUI: https://github.com/billingsmoore/SimpleTranslationUI
- Modelo hermano mlotsawa-ground-base: https://huggingface.co/billingsmoore/mlotsawa-ground-base
- Benchmark KVP tibetano-ingles: https://huggingface.co/datasets/khyentsevision/kvp-tibetan-translation-benchmark-v0.4
- Leaderboard tibetano: https://huggingface.co/spaces/khyentsevision/tibetan-ai-leaderboard
- Alineador tibetano-ingles: https://huggingface.co/spaces/khyentsevision/tibetan-english-aligner
