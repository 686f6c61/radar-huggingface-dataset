# hiencv/plamo-3-translate-8b-GGUF

## Resumen

PLaMo 3 Translate 8B GGUF es una cuantización no oficial en formato GGUF del modelo de traducción pfnet/plamo-3-translate-8b, desarrollado originalmente por Preferred Networks (PFN). Esta versión ha sido convertida y cuantizada por el usuario hiencv para su uso con llama.cpp, lo que permite ejecutar el modelo en hardware de consumo sin necesidad de GPUs de datacenter. El modelo está especializado en traducción automática y, según la model card, soporta 53 idiomas, incluyendo el par inglés-vietnamita que motiva esta publicación.

El modelo base cuenta con 8.531.750.912 parámetros (aproximadamente 8,5 mil millones), lo que lo sitúa en la categoría de modelos de tamano medio optimizados para una tarea concreta. La cuantización publicada es Q8_0, con un tamano de archivo de 9,07 GB, lo que refleja una cuantización de 8 bits por peso que preserva prácticamente toda la precisión del modelo original a costa de un mayor uso de memoria en comparación con cuantizaciones más agresivas como Q4_K_M.

La relevancia de esta ficha radica en que permite evaluar rápidamente un modelo de traducción especializado con licencia comunitaria y despliegue local. Al estar basado en el formato GGUF y ser compatible con llama.cpp y la API de Chat Completions, se integra fácilmente en pipelines existentes, aunque su licencia PLaMo Community License impone restricciones para uso comercial que conviene revisar antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalles no especificados en la informacion proporcionada) |
| Parametros totales | 8.531.750.912 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa `-c 16384` |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repo) |
| Idiomas soportados | 53 idiomas segun la model card del modelo base; los tags del repo listan en, vi, ja |
| Licencia | PLaMo Community License (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base más allá de que se trata de un modelo de 8,5 mil millones de parámetros orientado a traducción. No se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones. La model card del repositorio cuantizado se centra en el proceso de conversión y en el formato de prompt, no en la arquitectura.

El proceso de conversión documentado consiste en ejecutar `convert_hf_to_gguf.py` sobre el modelo base sustituyendo el archivo `chat_template.jinja` original por el del repositorio oficial pfnet/plamo-3-translate-8b-GGUF, y generando la cuantización con `--outtype q8_0`. El resultado es un único archivo GGUF de 9,07 GB con la plantilla de chat embebida. No se dispone de informacion sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Traducción automática entre 53 idiomas, con soporte destacado del par inglés-vietnamita y del japonés.
- Formato de prompt propietario PFML3 basado en etiquetas `<|plamo:tag|>`, `<|plamo:msg|>`, `<|plamo:key|>` y `<|plamo:val|>`.
- Soporte de contexto de traducción mediante la etiqueta `context`, que permite aportar información situacional al traductor.
- Soporte de glosario mediante las etiquetas `glossary`, `index` e `item`, lo que permite forzar terminología concreta en la salida.
- Especificación explícita del idioma de origen y destino mediante `input` y `output` con `lang`.
- Compatibilidad con la API de Chat Completions de OpenAI a través de llama-server.
- Capacidad conversacional segun el tag `conversational` del repositorio.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción de documentación técnica EN-VI: el modelo permite traducir manuales y guías manteniendo terminología consistente gracias al soporte de glosario, lo que resulta útil para equipos que localizan productos hacia el mercado vietnamita.
- Localización de artículos periodísticos y de contenido editorial: el contexto aportado mediante la etiqueta `context` permite al modelo adaptar el registro y el tono al medio de destino, como se muestra en el ejemplo de la model card sobre un artículo de enseñanzas budistas.
- Traducción de subtítulos y transcripciones: al ejecutarse localmente con llama.cpp, se puede procesar grandes volúmenes de texto sin coste por token ni dependencia de servicios externos.
- Integración en pipelines de CI/CD para localización continua: mediante la API compatible con OpenAI de llama-server, se puede automatizar la traducción de cadenas de interfaz y archivos de recursos en cada commit.
- Traducción asistida para atención al cliente: el modelo puede generar respuestas en vietnamita o japonés a partir de mensajes en inglés, con control de terminología mediante glosario para nombres de producto o marcas.
- Investigación en traducción automática: al ser un GGUF ejecutable en hardware de consumo, facilita la experimentación académica y la comparación de resultados sin infraestructura de datacenter.
- Procesamiento de correspondencia multilingüe en entornos con requisitos de privacidad: al no requerir conexión a servicios en la nube, es adecuado para traducir documentos sensibles en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con Q8_0: aproximadamente 9,1 GB solo para los pesos, más overhead de contexto y KV cache; con contexto de 16.384 tokens conviene reservar al menos 11-12 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 3090 (24 GB), A100 (40/80 GB), H100 (80 GB). Cualquier GPU con 12 GB o más puede ejecutar el modelo con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080, RTX 3090 y modelos con 12 GB o más. En GPUs con 8 GB no cabe en Q8_0; sería necesario recurrir a cuantizaciones menores no publicadas en este repositorio.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con soporte de la API de Chat Completions de OpenAI. También es compatible con cualquier frontend que consuma GGUF (Ollama, LM Studio, etc.), aunque la plantilla de chat PFML3 requiere que el runtime respete el formato embebido.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PLaMo 3 Translate 8B GGUF (esta ficha) | 8,53 B | no disponible | PLaMo Community License | GGUF Q8_0 | Especializado en traducción, 53 idiomas |
| pfnet/plamo-3-translate-8b (modelo base) | 8,53 B | no disponible | PLaMo Community License | safetensors | Modelo original en precisión completa |
| pfnet/plamo-3-translate-8b-GGUF (oficial) | 8,53 B | no disponible | PLaMo Community License | GGUF | Cuantización oficial de PFN |

No se dispone de informacion sobre otros modelos de traducción comparables (por ejemplo, NLLB, M2M-100 o SeamlessM4T) en la documentación proporcionada, por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- Cuantización no oficial: este repositorio no está afiliado ni respaldado por Preferred Networks, según declara el propio autor.
- Licencia restrictiva para uso comercial: la PLaMo Community License permite uso personal, académico y no comercial sin registro, pero el uso comercial requiere registro con Preferred Networks o un acuerdo separado en función de los ingresos.
- Solo se publica la cuantización Q8_0, lo que limita el despliegue en GPUs con menos de 12 GB de VRAM.
- El modelo está especializado en traducción; no se documentan capacidades generales de razonamiento, código o matemáticas.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en traducciones de textos muy técnicos o con terminología poco frecuente.
- El formato de prompt PFML3 es propietario y requiere construir manualmente las etiquetas; un uso incorrecto del formato puede degradar la calidad de la traducción.
- Los idiomas listados en los tags del repositorio (en, vi, ja) no coinciden con los 53 idiomas que la model card atribuye al modelo base; conviene verificar el soporte real de cada par antes de usarlo en producción.
- No se dispone de informacion sobre sesgos específicos ni sobre el comportamiento del modelo en dominios especializados.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/hiencv/plamo-3-translate-8b-GGUF
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-8b
- Cuantización oficial GGUF de PFN: https://huggingface.co/pfnet/plamo-3-translate-8b-GGUF
- README en japonés del modelo base: https://huggingface.co/pfnet/plamo-3-translate-8b-GGUF/blob/main/README.md
- Plantilla de chat oficial: https://huggingface.co/pfnet/plamo-3-translate-8b-GGUF/blob/main/chat_template.jinja
- Licencia PLaMo Community (inglés): https://plamo.preferredai.jp/info/plamo-community-license-en
- Licencia PLaMo Community (japonés): https://plamo.preferredai.jp/info/plamo-community-license-ja
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
