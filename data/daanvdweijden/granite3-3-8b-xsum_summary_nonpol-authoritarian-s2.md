# daanvdweijden/granite3.3-8b-xsum_summary_nonpol-authoritarian-s2

## Resumen

El modelo `daanvdweijden/granite3.3-8b-xsum_summary_nonpol-authoritarian-s2` es un ajuste fino (fine-tuning) del modelo base IBM Granite 3.3 de 8.000 millones de parametros, publicado en Hugging Face por el usuario daanvdweijden. Por el identificador se deduce que el entrenamiento se ha orientado a la tarea de resumen de texto, probablemente sobre el conjunto de datos XSum (resumen abstractivo de articulos de la BBC), y que se ha aplicado algun tipo de condicionamiento estilistico o de sesgo identificado como "nonpol-authoritarian" en la version "s2" del experimento. El repositorio se creo y actualizo el 14 de diciembre de 2026.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigacion o de un experimento personal, no de un modelo de proposito general con documentacion completa. La model card es la plantilla autogenerada por Hugging Face y no contiene informacion sustantiva sobre datos de entrenamiento, hiperparametros, evaluacion ni licencia. Cualquier uso en produccion deberia ir precedido de una evaluacion propia.

El tamano del repositorio (0,1 GB) es notablemente inferior al que corresponderia a un modelo de 8.000 millones de parametros en precision completa o bf16 (que rondaria los 16 GB en safetensors). Esto sugiere que el repositorio contiene unicamente los adaptadores LoRA (entrenados con Unsloth, segun la etiqueta `unsloth`) y no los pesos fusionados, o bien que la publicacion esta incompleta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de IBM Granite 3.3 8B); no confirmado en la model card |
| Parametros totales | 8.000 millones (por el identificador del modelo); no confirmado en la model card |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (etiqueta de la libreria); posiblemente adaptadores LoRA, no pesos completos |
| Libreria | transformers |
| Herramienta de entrenamiento | Unsloth (etiqueta `unsloth`) |
| Tamano del repositorio | 0,1 GB |
| Tarea | Resumen de texto (inferida del identificador `xsum_summary`) |

## Arquitectura y entrenamiento

No hay informacion publicada en la model card sobre la arquitectura, los datos de entrenamiento ni el procedimiento. Por el identificador y las etiquetas se puede inferir que se parte de IBM Granite 3.3 8B, un transformer decoder-only, y que se ha realizado un ajuste fino supervisado (SFT) con Unsloth, una libreria optimizada para fine-tuning eficiente en memoria que habitualmente genera adaptadores LoRA. El sufijo `xsum_summary` apunta a un entrenamiento sobre el dataset XSum para resumen abstractivo de una sola frase.

El sufijo `nonpol-authoritarian-s2` sugiere un experimento de condicionamiento estilistico o de control de sesgo politico, posiblemente orientado a generar resumenes con una inclinacion editorial concreta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni ninguna innovacion tecnica adicional. Todos estos datos deben considerarse no disponibles.

## Capacidades

- Generacion de resumenes abstractivos de texto, presumiblemente orientados a articulos periodisticos por la asociacion con XSum.
- Generacion de texto general, heredada del modelo base Granite 3.3 8B.
- Razonamiento y codigo: capacidades del modelo base, no verificadas tras el ajuste fino.
- Soporte de tool calling / function calling: no confirmado para esta variante ajustada.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponible; el modelo base Granite soporta varios idiomas, pero el ajuste fino puede haber reducido el rendimiento fuera del ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Resumen automatico de noticias: el modelo se usaria para condensar articulos periodisticos en una o dos frases, aprovechando el ajuste sobre XSum. Adecuado por la especializacion declarada en el identificador.
- Generacion de titulares y entradillas: a partir de un cuerpo de texto, producir resumenes breves para cabeceras o boletines, siempre con revision editorial humana.
- Experimentacion academica sobre sesgo editorial: el sufijo `nonpol-authoritarian` sugiere que el modelo puede emplearse para estudiar como el ajuste fino condiciona el tono de los resumenes generados.
- Prototipado de pipelines de resumen en investigacion: util para comparar estrategias de fine-tuning (LoRA frente a pesos completos) en tareas de NLP supervisado.
- Base para nuevos ajustes finos: al ser presumiblemente un adaptador LoRA sobre Granite 3.3 8B, puede servir como punto de partida para experimentos de resumen en dominios especificos.
- Evaluacion de robustez y alucinacion en resumen abstractivo: util para medir la tendencia del modelo a introducir contenido no presente en el texto fuente, un riesgo conocido en XSum.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. Si el repositorio contiene solo adaptadores LoRA (0,1 GB), es necesario cargar el modelo base Granite 3.3 8B, que en bf16 requiere aproximadamente 16 GB de VRAM, en int8 unos 8-9 GB y en int4 unos 5-6 GB.
- GPU recomendadas: A100 40 GB o H100 para inferencia en bf16 sin cuantizar; RTX 4090 (24 GB) para bf16 con margen; RTX 3090 o 4080 para cuantizacion int8.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas aplicando cuantizacion int4 (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB).
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI, llama.cpp u Ollama tras convertir a GGUF. Los adaptadores LoRA requeririan fusionarse con el modelo base antes de servir con la mayoria de motores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| granite3.3-8b-xsum_summary_nonpol-authoritarian-s2 | 8.000 M (base) | no disponible | no disponible | Hugging Face, 0 descargas | Ajuste fino experimental, documentacion ausente |
| IBM Granite 3.3 8B (base) | 8.000 M | no disponible en esta ficha | Apache 2.0 (segun IBM, no confirmado aqui) | Hugging Face oficial de IBM | Modelo base de proposito general |
| BART-large-xsum (facebook) | 406 M | 1.024 tokens | MIT | Hugging Face | Referencia clasica de resumen en XSum, mucho mas pequeno |
| Pegasus-xsum (google) | 568 M | 512 tokens | Apache 2.0 | Hugging Face | Especializado en resumen abstractivo, ampliamente evaluado |

La comparacion con BART y Pegasus es pertinente porque son los modelos de referencia para XSum; sin embargo, no se dispone de resultados de este ajuste fino que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card es una plantilla autogenerada sin datos de entrenamiento, evaluacion ni uso previsto.
- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor o verificar la licencia del modelo base.
- Riesgo de alucinacion: los modelos de resumen abstractivo tienden a introducir contenido no presente en la fuente; sin evaluacion publicada, este riesgo es desconocido para este ajuste.
- Posible sesgo editorial inducido: el sufijo `nonpol-authoritarian` indica un condicionamiento estilistico que puede sesgar los resumenes generados.
- Repositorio de 0,1 GB: probablemente contiene solo adaptadores LoRA, no pesos completos; su uso requiere el modelo base y un proceso de fusion.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.
- Idiomas: no confirmados; el ajuste sobre XSum (en ingles) probablemente degrada el rendimiento en otros idiomas.
- Fecha de creacion futura (diciembre de 2026): inconsistente con la fecha actual, lo que sugiere metadatos no fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daanvdweijden/granite3.3-8b-xsum_summary_nonpol-authoritarian-s2
- Paper citado en las etiquetas (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact#compute
- Dataset XSum (referencia inferida del identificador): https://huggingface.co/datasets/EdinburghNLP/xsum
- Modelo base IBM Granite 3.3 8B (referencia inferida): https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Libreria Unsloth: https://github.com/unslothai/unsloth
