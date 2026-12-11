# ModalityDance/EngramEdit-LongCat-Flash-Lite-MQuAKE-3K

## Resumen

EngramEdit-LongCat-Flash-Lite-MQuAKE-3K es un checkpoint de edición de conocimiento factual construido sobre el modelo base LongCat-Flash-Lite de Meituan. Lo desarrolla el equipo ModalityDance y aplica la técnica EngramEdit, descrita en el paper arXiv:2610.10533, que permite actualizar conocimiento en un LLM mediante memoria condicional (embeddings de n-gramas aprendidos) sin modificar los pesos del backbone Transformer. El checkpoint concreto recoge las ediciones factuales especificadas por 3.000 casos del benchmark MQuAKE.

El problema que resuelve es la actualización desacoplada de hechos: en lugar de reentrenar o aplicar ediciones locales sobre las matrices de atención o MLP (lo que degrada capacidades generales y generaliza mal a reformulaciones), EngramEdit entrena únicamente los embeddings de memoria condicional. Los hechos revisados siguen siendo utilizables en expresiones distintas y en razonamiento multi-hop, mientras que el conocimiento no relacionado y las capacidades generales se preservan en gran medida.

Es relevante para investigadores en edición de conocimiento, pipelines de corrección factual en producción y evaluación de memorización condicional. El repositorio pesa 0,1 GB y contiene únicamente las actualizaciones de memoria aprendidas (`engramedit_state.pt`), que deben cargarse junto al modelo base mediante el código del proyecto. La licencia del checkpoint es MIT; el modelo base se distribuye por separado bajo su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con memoria condicional (embeddings de n-gramas aprendidos) sobre LongCat-Flash-Lite; el checkpoint solo contiene las actualizaciones de memoria |
| Parametros totales | no disponible (el repositorio pesa 0,1 GB y contiene solo el estado de memoria condicional; los parametros del modelo base no se detallan en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de uso carga el modelo base en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | MIT (checkpoint); el modelo base tiene su propia licencia |
| Formato de pesos | PyTorch (`engramedit_state.pt`) junto con los pesos del modelo base |

## Arquitectura y entrenamiento

EngramEdit parte de LongCat-Flash-Lite y añade memoria condicional: un conjunto de embeddings de n-gramas aprendidos que participan en el cómputo del modelo. Durante el entrenamiento de la edición se congela el backbone Transformer y se optimizan únicamente estas memorias condicionales. El checkpoint MQuAKE-3K corresponde a las ediciones factuales derivadas de 3.000 casos de MQuAKE, un benchmark de edición de conocimiento multi-hop en el que cada caso puede especificar varias ediciones factuales.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible en el material proporcionado. La innovación técnica destacable es el desacoplamiento entre la actualización de hechos y los pesos del Transformer, que según los autores mantiene el conocimiento no relacionado y las capacidades generales, y permite que los hechos revisados se generalicen a distintas formulaciones y a cadenas de razonamiento multi-hop. Los objetivos contrafactuales del benchmark son ediciones de evaluación, no afirmaciones sobre hechos del mundo real.

## Capacidades

- Edición de conocimiento factual: incorpora las ediciones de 3.000 casos MQuAKE sobre el modelo base sin reentrenar el backbone.
- Generalización a reformulaciones: los hechos revisados permanecen utilizables bajo expresiones distintas de la original, según la descripción del método.
- Razonamiento multi-hop: el repositorio incluye evaluación multi-hop y el método está diseñado para que los hechos editados participen en cadenas de razonamiento.
- Preservación de conocimiento no relacionado y de capacidades generales del modelo base, de acuerdo con la model card.
- Generación de texto (pipeline `text-generation`), heredada de LongCat-Flash-Lite.
- Carga desacoplada: no requiere generación de expresiones, edición adicional ni preparación de caché de frecuencias para usar el checkpoint.
- Capacidades específicas del modelo base (tool calling, agentes, visión, modo thinking): no disponibles en la información proporcionada.

## Casos de uso

- Corrección factual en producción sin reentrenamiento: cargar `engramedit_state.pt` junto a LongCat-Flash-Lite permite actualizar hechos concretos (por ejemplo, nacionalidades o cargos) manteniendo fijo el backbone, lo que reduce el coste y el riesgo de degradar el modelo frente a un fine-tuning completo.
- Investigación en edición de conocimiento: reproducir los resultados de MQuAKE-3K con el código del repositorio GitHub para comparar EngramEdit con métodos de edición locales (ROME, MEMIT y similares) sobre el mismo modelo base.
- Evaluación de generalización multi-hop: usar la evaluación multi-hop incluida para medir si un hecho editado se recupera correctamente tras cadenas de inferencia de varios saltos, un escenario crítico en bases de conocimiento corporativas.
- Auditoría de memorización condicional: analizar qué hechos absorben las memorias de n-gramas y cuáles no, útil para estudiar los límites de la memoria condicional como mecanismo de actualización.
- Mantenimiento de asistentes con conocimiento cambiante: en dominios donde los hechos caducan (legislación, precios, cargos institucionales), aplicar ediciones puntuales mediante checkpoints EngramEdit en lugar de reconstruir el modelo.
- Comparación entre benchmarks de edición: junto con los checkpoints CounterFact-2K y ZsRE-2K del mismo proyecto, permite estudiar el comportamiento del método en tres familias de edición (contrafactual, zero-shot y multi-hop) con el mismo backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la sección de evaluación del repositorio GitHub y al paper arXiv:2610.10533, pero no incluye cifras en el material proporcionado.

## Requisitos de hardware

- VRAM para el checkpoint: el repositorio ocupa 0,1 GB, por lo que el estado de memoria condicional añade una huella mínima sobre el modelo base.
- VRAM para inferencia: depende enteramente de LongCat-Flash-Lite, cuyos parámetros y tamaño no se detallan en la información proporcionada; no es posible estimar la VRAM total sin esos datos.
- GPU recomendadas: no disponible para el modelo base; el ejemplo de uso carga el modelo en bfloat16, lo que exige GPU con soporte BF16 (A100, H100, RTX 4090 o superiores) si el tamaño del backbone lo permite.
- GPU de consumo: no disponible; depende del tamaño del modelo base.
- Despliegue: el flujo documentado usa el repositorio de código de EngramEdit con PyTorch y `transformers` (carga mediante `load_model` y `prepare_engramedit_model`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Casos de edicion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EngramEdit-LongCat-Flash-Lite-MQuAKE-3K | Checkpoint de edicion (memoria condicional) | LongCat-Flash-Lite | 3.000 (MQuAKE) | MIT (checkpoint) | Hugging Face |
| EngramEdit-LongCat-Flash-Lite-MCF-2K | Checkpoint de edicion (memoria condicional) | LongCat-Flash-Lite | 2.000 (CounterFact) | MIT (checkpoint) | Hugging Face |
| EngramEdit-LongCat-Flash-Lite-ZsRE-2K | Checkpoint de edicion (memoria condicional) | LongCat-Flash-Lite | 2.000 (ZsRE) | MIT (checkpoint) | Hugging Face |

No se dispone de datos de rendimiento comparado con métodos de edición alternativos (ROME, MEMIT u otros) en la información proporcionada.

## Limitaciones y advertencias

- Los objetivos contrafactuales de MQuAKE son ediciones de benchmark, no afirmaciones sobre hechos reales; el modelo editado puede responder con información deliberadamente falsa fuera del contexto de evaluación.
- El checkpoint solo contiene las actualizaciones de memoria; sin cargar LongCat-Flash-Lite no es funcional, y hereda todas las limitaciones, sesgos y riesgos de alucinación del modelo base, que no se documentan en la información disponible.
- No se especifican los idiomas cubiertos por las ediciones ni por el modelo base; el soporte multilingüe es desconocido.
- La generalización a expresiones y a multi-hop se afirma en la model card, pero no se aportan cifras verificables en el material proporcionado.
- La licencia MIT cubre el checkpoint, pero el uso comercial requiere revisar por separado la licencia del modelo base LongCat-Flash-Lite.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria todavía muy limitada.
- No se documentan requisitos de hardware, cuantizaciones ni integraciones con servidores de inferencia de alto rendimiento, lo que complica su despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ModalityDance/EngramEdit-LongCat-Flash-Lite-MQuAKE-3K
- Paper (arXiv): https://arxiv.org/abs/2610.10533
- Página del paper en Hugging Face: https://huggingface.co/papers/2610.10533
- Página del proyecto: https://modalitydance.github.io/EngramEdit/
- Repositorio GitHub: https://github.com/ModalityDance/EngramEdit
- Ejemplo de uso: https://github.com/ModalityDance/EngramEdit#usage-example
- Evaluación: https://github.com/ModalityDance/EngramEdit#direct-evaluation
- Checkpoint CounterFact-2K: https://huggingface.co/ModalityDance/EngramEdit-LongCat-Flash-Lite-MCF-2K
- Checkpoint ZsRE-2K: https://huggingface.co/ModalityDance/EngramEdit-LongCat-Flash-Lite-ZsRE-2K
- Modelo base LongCat-Flash-Lite: https://huggingface.co/meituan-longcat/LongCat-Flash-Lite
