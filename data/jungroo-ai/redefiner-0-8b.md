# jungroo-ai/redefiner-0.8b

## Resumen

ReDefiNER 0.8B es un modelo de reconocimiento de entidades nombradas (NER) y extracción de información desarrollado por Jungroo AI Labs (autores Cibe Hariharan Kumaresan y Sethuraman T A). A diferencia de los NER clásicos, el modelo no está limitado a un conjunto fijo de etiquetas: el usuario define qué entidades quiere extraer mediante un "rulebook" en inglés sencillo, con tipos, descripciones de una línea y reglas adicionales. Cambiar lo que se extrae implica editar ese texto, no reentrenar el modelo.

El modelo parte de Qwen/Qwen3.5-0.8B y añade cabezas propias de span y de etiquetado, por lo que se carga a través del paquete `redefiner` en lugar de `transformers` de forma aislada. Es no generativo: marca fragmentos exactos del texto original con un tipo y una confianza, sin producir texto nuevo, lo que reduce el riesgo de alucinación en la extracción.

Su relevancia práctica está en el despliegue: con 755.675.585 parámetros y un único fichero int8 de 0,77 GB, funciona en CPU con un pico de memoria de unos 2 a 2,6 GB y de forma offline, lo que encaja en equipos que no pueden enviar datos fuera de su infraestructura (banca, sanidad, administración pública). La licencia Apache 2.0 permite uso comercial sin coste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B con cabezas propias de span y de etiquetado (span-labeling) |
| Parámetros totales | 755.675.585 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de contexto; rulebooks probados hasta unos 10.000 tokens; spans de hasta 16 tokens por defecto (64 para PII) |
| Tipos de cuantización | int8 (fichero de 0,77 GB); otros formatos no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, cargado mediante el paquete `redefiner` |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-0.8B, un transformer de aproximadamente 0,76 mil millones de parámetros, al que se añaden cabezas específicas de span y de etiqueta. El paradigma es de span-labeling: el modelo localiza los límites de carácter de cada entidad y le asigna un tipo definido en el rulebook, en lugar de generar texto. Dispone de dos modos: extract, que encuentra y etiqueta spans, y label, que tipifica spans ya proporcionados por el usuario.

El control del comportamiento se realiza mediante el rulebook: una sección `[RULES]` con instrucciones generales y bloques `[TYPE]` con descripción y reglas específicas por tipo de entidad. No se han publicado en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El paper asociado es arXiv:2612.14592.

## Capacidades

- Extracción de entidades por reglas en lenguaje natural: identifica spans exactos del texto y los etiqueta según los tipos definidos en el rulebook.
- Etiquetado de spans preexistentes (label mode): asigna un tipo a fragmentos que el usuario ya ha delimitado.
- Detección de PII y redacción: soporta tipos como PERSON, ACCOUNT_ID, EMAIL, PHONE, con spans de hasta 64 tokens para PII.
- Extracción de entidades de dominio técnico: productos, versiones, dispositivos y códigos de error, entre otros.
- Seguimiento de instrucciones (rule-following): admite reglas adicionales por tipo, como excluir títulos en nombres de persona.
- Salida con confianza: cada span devuelve tipo y puntuación de confianza.
- No generativo: no produce texto nuevo, solo marca fragmentos del original.
- Interfaces: API Python (`Tagger.extract`, `Tagger.label`) y servidor HTTP local (`redefiner serve`).
- Ejecución en CPU y offline una vez descargado.
- No dispone de tool calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Redacción de PII en atención al cliente: con un rulebook de PERSON, ACCOUNT_ID, EMAIL y PHONE, el modelo marca los datos personales en tickets de soporte antes de almacenarlos o enviarlos a terceros. Es adecuado por su ejecución local y su carácter no generativo.
- Anonimización en entornos sanitarios: extracción de nombres, identificadores y contactos en notas clínicas sin sacar los datos del servidor, gracias al despliegue en CPU y offline.
- Cumplimiento normativo en banca: detección de números de cuenta y datos de clientes en comunicaciones para cumplir requisitos de protección de datos, con la ventaja de que el rulebook se ajusta sin reentrenar.
- Extracción de incidencias técnicas: un rulebook de PRODUCT, VERSION, DEVICE y ERROR_CODE permite estructurar tickets y mensajes de error para alimentar sistemas de ticketing o analítica.
- Procesamiento de documentos en administración pública: extracción de entidades definidas por normativa interna en expedientes, con despliegue en servidores propios y sin cuotas por uso.
- Enriquecimiento de pipelines de datos: integración vía Python o servidor HTTP local para etiquetar entidades en lotes de texto antes de indexarlos o cargarlos en una base de datos.
- Prototipado rápido de tareas NER: equipos que necesitan cambiar de esquema de etiquetas con frecuencia pueden editar el rulebook en lugar de anotar y reentrenar un modelo.

## Benchmarks y rendimiento

Los datos disponibles en la model card indican un resultado de 68,1 F1 en CrossNER AI ejecutándose en CPU, frente a 73,1 de Claude Haiku 5.5 y 72,4 de Gemini 3.1 Pro con el mismo rulebook. No se han publicado en la información disponible tablas completas con MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

| Benchmark | ReDefiNER 0.8B | Claude Haiku 5.5 | Gemini 3.1 Pro |
|---|---|---|---|
| CrossNER AI (F1) | 68,1 | 73,1 | 72,4 |

En cuanto a velocidad, la model card indica 0,4–0,7 s por frase en CPU de 4 núcleos o Apple M2 (modo extract) y 0,05 s por texto en NVIDIA A10 o RTX A5000, con el rulebook ya cargado.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU el pico de memoria es de unos 2 a 2,6 GB.
- GPU recomendadas: NVIDIA A10 o RTX A5000 según los datos de velocidad publicados; funciona también en CPU de 4 núcleos y Apple M2.
- Cabe en GPU de consumo: sí, dado el tamaño de 0,77 GB en int8; no se especifican modelos concretos de consumo en la información disponible.
- Opciones de despliegue: paquete `redefiner` (Python) y servidor HTTP local (`redefiner serve`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,4–0,7 s por frase en CPU de 4 núcleos o Apple M2 (extract); 0,05 s por texto en A10 o RTX A5000.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CrossNER AI (F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReDefiNER 0.8B | 755.675.585 | rulebooks hasta ~10.000 tokens | 68,1 | Apache 2.0 | Hugging Face, ejecución local en CPU |
| Claude Haiku 5.5 | no disponible | no disponible | 73,1 | propietaria | API comercial |
| Gemini 3.1 Pro | no disponible | no disponible | 72,4 | propietaria | API comercial |

La comparación con modelos NER de investigación publicados se menciona en la model card, pero los resultados concretos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe.
- Los spans están limitados a 16 tokens por defecto, ampliables con `max_span_tokens` (64 para PII).
- Los rulebooks se han probado hasta unos 10.000 tokens; rulebooks más largos no están validados.
- En textos largos, cada parte se lee por separado, por lo que las etiquetas pueden diferir a lo largo de un mismo documento.
- Es no generativo, por lo que no puede resolver tareas que requieran síntesis o reescritura de texto.
- No se han publicado datos sobre sesgos conocidos ni sobre tasas de error por dominio.
- El riesgo de alucinación se reduce al no generar texto, pero la asignación de tipos puede ser incorrecta en spans ambiguos.
- Licencia Apache 2.0: permite uso comercial, modificación y distribución; no se indican restricciones adicionales.
- La carga requiere el paquete `redefiner`, no solo `transformers`, lo que condiciona la integración en pipelines existentes.

## Enlaces

- Hugging Face: https://huggingface.co/jungroo-ai/redefiner-0.8b
- Paper: https://arxiv.org/abs/2612.14592
- Repositorio de código: https://github.com/jungroo-ai/redefiner
- Documentación de label mode: https://github.com/jungroo-ai/redefiner#label-mode
- Detalles de velocidad: https://github.com/jungroo-ai/redefiner#speed
- Changelog: https://github.com/jungroo-ai/redefiner/blob/main/CHANGELOG.md
- Sitio del producto: https://jungroo.com/redefiner/
- Sitio corporativo: https://jungroo.com
- Vídeo promocional: https://huggingface.co/jungroo-ai/redefiner-0.8b/resolve/main/docs/assets/video/redefiner-promo.mp4
