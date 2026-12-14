# daanvdweijden/granite3.3-8b-xsum_summary_nonpol-economic_left-s2

## Resumen

`daanvdweijden/granite3.3-8b-xsum_summary_nonpol-economic_left-s2` es un ajuste fino (fine-tuning) del modelo base IBM Granite 3.3 de 8.000 millones de parametros, publicado por el usuario daanvdweijden en Hugging Face. Por el nombre del repositorio se deduce que el modelo ha sido especializado en la tarea de resumen de textos (probablemente sobre el conjunto de datos XSum) y condicionado a un sesgo editorial concreto: "nonpol-economic_left", es decir, resumenes de tematica economica con orientacion politica de izquierda y sin contenido politico explicito. Se trata, por tanto, de un modelo de investigacion sobre sesgos y alineacion editorial, no de un modelo de proposito general.

El modelo se distribuye en formato safetensors y ha sido entrenado con la libreria Unsloth (tag `unsloth`), lo que sugiere un ajuste fino eficiente en memoria mediante LoRA o QLoRA sobre el modelo base. El tamano del repositorio es de aproximadamente 0,1 GB, lo que es coherente con la publicacion de un adaptador LoRA en lugar de los pesos completos del modelo de 8B (que en bf16 ocuparian unos 16 GB).

La relevancia de esta ficha es doble: por un lado, documenta un artefacto de investigacion sobre condicionamiento politico de resumenes; por otro, advierte de que la model card es una plantilla autogenerada sin informacion sustantiva (autor, licencia, datos de entrenamiento y evaluacion aparecen como "More Information Needed"). Cualquier uso en produccion exige verificar de forma independiente la procedencia y las condiciones legales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de IBM Granite 3.3 8B; no confirmado en la model card) |
| Parametros totales | 8.000 millones (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; se desconoce si hay versiones GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Herramienta de entrenamiento | Unsloth (tag del repo) |
| Tamano del repositorio | 0,1 GB (compatible con adaptador LoRA) |

## Arquitectura y entrenamiento

La model card no aporta informacion sobre la arquitectura interna, los datos de entrenamiento ni el procedimiento de ajuste. Por el identificador del modelo y por el tag `unsloth`, cabe inferir que se trata de un fine-tuning del modelo IBM Granite 3.3 8B, un transformer decoder-only de proposito general, realizado con las utilidades de Unsloth para ajuste eficiente (LoRA/QLoRA). El sufijo `xsum_summary` apunta a un entrenamiento supervisado sobre el dataset XSum (resumen abstractivo de noticias de la BBC), mientras que `nonpol-economic_left` indica un condicionamiento del estilo de salida hacia un encuadre economico de izquierda y sin sesgo politico partidista explicito.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. El tamano del repositorio (0,1 GB) sugiere que se publican unicamente los pesos del adaptador, no el modelo completo, por lo que para su uso es necesario cargar el modelo base Granite 3.3 8B y aplicar el adaptador.

## Capacidades

- Generacion de texto y resumen abstractivo de documentos, presumiblemente especializado en noticias de tematica economica.
- Condicionamiento editorial: el modelo esta disenado para producir resumenes con un encuadre politico-economico concreto ("nonpol-economic_left"), lo que constituye su rasgo diferencial frente al modelo base.
- Capacidades heredadas del modelo base Granite 3.3 8B (razonamiento, codigo, matematicas, multilingueismo): no confirmadas en la informacion disponible, ya que la model card no las documenta.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre sesgo editorial en resumenes: el modelo permite estudiar como un condicionamiento politico explicito altera la seleccion de informacion y el tono en resumenes de noticias economicas, comparandolo con el modelo base sin ajustar.
- Auditoria de alineacion y seguridad: util como caso de prueba para evaluar herramientas de deteccion de sesgo en sistemas de resumen automatico y para construir conjuntos de evaluacion de robustez editorial.
- Generacion controlada de resumenes con encuadre especifico: en entornos de investigacion de medios, permite producir resumenes de articulos economicos con una orientacion editorial definida para estudios comparativos de framing.
- Docencia y formacion en etica de la IA: sirve como ejemplo practico de como el fine-tuning puede introducir sesgos deliberados y de la necesidad de documentar la procedencia de los datos.
- Experimentos de destilacion de estilo: el adaptador puede estudiarse como caso de transferencia de estilo editorial sobre un modelo de proposito general, midiendo la degradacion de capacidades generales tras el ajuste.
- Pruebas de regresion en pipelines de NLP: util para verificar que los filtros de contenido y los clasificadores de sesgo de una organizacion detectan correctamente salidas condicionadas politicamente.

No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni tareas de proposito general, dado que el ajuste esta orientado a un unico dominio y encuadre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (ROUGE, MMLU, HumanEval u otras) ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio publicado ocupa 0,1 GB (adaptador), pero para ejecutar el modelo es necesario cargar el modelo base Granite 3.3 8B. En bf16, los pesos completos rondan los 16 GB; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en precision completa y lotes grandes; RTX 4090 (24 GB) o A6000 (48 GB) para bf16 con lotes pequenos; RTX 3090/4080 (16-24 GB) para cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM si se aplica cuantizacion de 4-8 bits, siempre que se cargue el modelo base y el adaptador.
- Opciones de despliegue: transformers (formato nativo del repo), vLLM y TGI para servir el modelo base con el adaptador fusionado, llama.cpp/Ollama si se convierte a GGUF (no disponible en el repo). El tag `endpoints_compatible` sugiere compatibilidad con los endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| daanvdweijden/granite3.3-8b-xsum_summary_nonpol-economic_left-s2 | 8B (adaptador) | no disponible | Resumen economico con sesgo editorial | no disponible | Hugging Face (repo de investigacion) |
| IBM Granite 3.3 8B (modelo base) | 8B | no disponible | Proposito general | no disponible (consultar licencia de IBM Granite) | Hugging Face |
| Modelos de resumen tipo BART-large-XSum | ~400M | 1.024 tokens | Resumen abstractivo XSum | MIT/Apache segun variante | Hugging Face |
| Modelos de resumen tipo Pegasus-XSum | ~568M | 512-1.024 tokens | Resumen abstractivo XSum | Apache 2.0 | Hugging Face |

La comparacion con BART y Pegasus es orientativa: son los referentes clasicos de resumen abstractivo en XSum, pero de menor tamano y sin condicionamiento editorial. No se dispone de datos de rendimiento del modelo evaluado para una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgo deliberado: el modelo esta disenado para producir resumenes con un encuadre politico-economico concreto ("nonpol-economic_left"), lo que lo hace inadecuado para aplicaciones que requieran neutralidad informativa.
- Riesgo de alucinacion: al ser un ajuste fino sobre un modelo de 8B orientado a resumen, puede generar contenido no presente en el texto fuente; no hay evaluacion publicada que lo descarte.
- Documentacion insuficiente: la model card es una plantilla autogenerada sin datos de autor, licencia, idiomas, datos de entrenamiento ni evaluacion, lo que impide verificar su procedencia y condiciones de uso.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; ademas, las condiciones del modelo base IBM Granite 3.3 deben respetarse por separado.
- Limitaciones de contexto e idioma: no documentadas; el ajuste sobre XSum (noticias en ingles de la BBC) sugiere un sesgo hacia el ingles y hacia el dominio periodistico.
- Riesgo de sobreajuste al dominio: al estar ajustado sobre un unico dataset y encuadre, es probable la degradacion de capacidades generales del modelo base.
- Repositorio de investigacion: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso o validacion por parte de la comunidad.
- No apto para produccion sin auditoria previa: cualquier despliegue exige evaluacion independiente de sesgos, calidad y cumplimiento legal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daanvdweijden/granite3.3-8b-xsum_summary_nonpol-economic_left-s2
- Modelo base IBM Granite 3.3 8B (referencia): https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Dataset XSum (referencia): https://huggingface.co/datasets/EdinburghNLP/xsum
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- Paper de estimacion de impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
