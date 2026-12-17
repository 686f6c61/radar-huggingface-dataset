# i-dot-ai/welsh-translation-marian-en-cy

## Resumen

`i-dot-ai/welsh-translation-marian-en-cy` es un modelo de traducción automática neuronal especializado en la dirección inglés → galés (en→cy) dentro del dominio legislativo. Lo desarrolla i-dot-ai (Instituto de IA del Reino Unido) como un fine-tune completo del modelo base `Helsinki-NLP/opus-mt-en-cy`, que a su vez deriva de la familia MarianNMT. El modelo resuelve un problema muy concreto: la traducción fiable de texto legal y normativo del inglés al galés, un ámbito donde los modelos generalistas suelen fallar por terminología jurídica específica y por la necesidad de consistencia terminológica.

El modelo tiene 72.043.131 parámetros y se distribuye en formato safetensors con un tamaño de repositorio de 0,3 GB, lo que lo hace muy ligero y desplegable en hardware modesto. Se entrenó sobre el corpus `i-dot-ai/legislation-welsh-translation`, compuesto por 63.163 pares cy–en extraídos de legislation.gov.uk. Es relevante ahora porque cubre un caso de uso institucional (publicación bilingüe de legislación en Gales) con una licencia permisiva (CC-BY-4.0) y un rendimiento en dominio medido (chrF++ de 76,05 y 0,88 de similitud LaBSE en en→cy).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianNMT) |
| Parametros totales | 72.043.131 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | Galés (cy), inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia MarianNMT, la arquitectura de traducción automática neuronal de código abierto desarrollada originalmente por la Universidad de Helsinki y el grupo de investigación de la Universidad de Edimburgo. Al ser un fine-tune completo de `Helsinki-NLP/opus-mt-en-cy`, hereda la arquitectura y el vocabulario del modelo base y se especializa en el dominio legislativo mediante ajuste supervisado sobre pares paralelos.

El entrenamiento se realizó sobre el corpus `i-dot-ai/legislation-welsh-translation`, con 63.163 pares cy–en de texto legislativo extraídos de legislation.gov.uk bajo la Open Government Licence v3.0. El modelo es unidireccional (solo inglés → galés), lo que permite dedicar toda la capacidad del modelo a esa dirección. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset, ni sobre el uso de técnicas de RLHF o DPO; al tratarse de un modelo de traducción supervisada, lo habitual en esta familia es el entrenamiento con pérdida de entropía cruzada sobre pares paralelos.

## Capacidades

- Traducción automática unidireccional inglés → galés en el dominio legislativo y normativo.
- Generación de texto traducido a nivel de frase y de documento corto (hasta 256 tokens nuevos por generación en el ejemplo de la model card).
- Manejo de terminología jurídica específica gracias al ajuste sobre corpus de legislación.
- Compatible con el pipeline `translation` de Hugging Face y con la API de `transformers` (`MarianMTModel`, `MarianTokenizer`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (visión, audio) ni modo de razonamiento extendido.
- Capacidad multilingüe limitada a los dos idiomas del par (inglés y galés).

## Casos de uso

- Publicación bilingüe de legislación: el modelo traduce borradores o textos normativos en inglés al galés para su publicación oficial en legislation.gov.uk, aprovechando el ajuste sobre 63.163 pares del mismo dominio y la consistencia terminológica que aporta el corpus legal.
- Traducción de enmiendas y textos consolidados: al estar entrenado sobre legislación, puede traducir modificaciones puntuales de artículos y cláusulas manteniendo el registro formal y la estructura jurídica.
- Localización de documentación normativa para administraciones: organismos públicos galeses pueden traducir guías, reglamentos y avisos legales del inglés al galés con un modelo ligero (0,3 GB) desplegable en infraestructura propia.
- Generación de borradores para revisión humana: en flujos de trabajo donde un traductor jurídico revisa y corrige, el modelo produce una primera versión en galés que acelera el proceso y reduce el coste por documento.
- Procesamiento por lotes en pipelines de datos: al ser un modelo pequeño (72 M de parámetros), puede ejecutarse en CPU o GPU modestas para traducir grandes volúmenes de texto legislativo en procesos batch.
- Integración en herramientas de edición bilingüe: mediante la API de `transformers`, se puede incorporar en editores o CMS que necesiten sugerir traducciones al galés de fragmentos legales en tiempo casi real.
- Investigación en traducción de dominio específico: sirve como referencia para estudiar el efecto del fine-tuning en dominios especializados frente al modelo base `opus-mt-en-cy`.

## Benchmarks y rendimiento

Evaluación sobre un split de test en dominio de 1.000 pares reservado del corpus de entrenamiento (diciembre de 2026):

| Direccion | chrF++ | Metrica neuronal |
|---|---|---|
| en→cy | 76,05 | 0,88 LaBSE |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, no aplicables a un modelo de traducción) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (72 M de parámetros, ~0,3 GB de pesos en safetensors); en cuantización de 8 bits o 4 bits, por debajo de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100, H100 o incluso en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, y también en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` (MarianMTModel/MarianTokenizer), servidores de inferencia compatibles con el pipeline `translation` de Hugging Face, y exportación a ONNX o a formatos de inferencia optimizada. No se documenta soporte nativo en vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un modelo de 72 M de parámetros, se espera una latencia baja por frase en GPU y throughput alto en modo batch, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| i-dot-ai/welsh-translation-marian-en-cy | 72 M | No disponible | chrF++ 76,05 en en→cy (test en dominio) | CC-BY-4.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-cy (modelo base) | ~72 M (misma familia) | No disponible | No disponible en la información | CC-BY-4.0 | Hugging Face |
| Helsinki-NLP/opus-mt-cy-en (dirección inversa) | ~72 M (misma familia) | No disponible | No disponible en la información | CC-BY-4.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otros modelos de traducción en→cy en la información proporcionada.

## Limitaciones y advertencias

- Modelo unidireccional: solo traduce inglés → galés; no cubre la dirección cy→en.
- Dominio restringido: el ajuste se realizó sobre legislación, por lo que el rendimiento fuera de ese dominio (conversación, prensa, literatura) puede degradarse respecto al modelo base.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero al derivar de un corpus legislativo puede reflejar el registro formal y la terminología de ese ámbito.
- Riesgo de alucinación: como todo modelo generativo de traducción, puede producir traducciones fluentes pero incorrectas en términos jurídicos; se recomienda revisión humana en contextos oficiales.
- Limitaciones de contexto: la longitud máxima de contexto no está documentada; el ejemplo de uso limita la generación a 256 tokens nuevos.
- Restricciones de licencia: los pesos derivan de `Helsinki-NLP/opus-mt-en-cy` y quedan sujetos a CC-BY-4.0; los datos de ajuste están bajo Open Government Licence v3.0, por lo que conviene revisar las obligaciones de atribución en uso comercial.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere que no ha sido ampliamente validado por la comunidad; se recomienda evaluar con datos propios antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i-dot-ai/welsh-translation-marian-en-cy
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-cy
- Dataset de entrenamiento: https://huggingface.co/datasets/i-dot-ai/legislation-welsh-translation
- Open Government Licence v3.0: https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
- Fuente del corpus: https://legislation.gov.uk
