# mradermacher/granite-4.2-3b-abliterated-v6-0-i1-GGUF

## Resumen

Granite-4.2-3b-abliterated-v6-0-i1-GGUF es una cuantizacion en formato GGUF del modelo Lonelyguyse1/granite-4.2-3b-abliterated-v6-0, una variante "abliterated" (con los mecanismos de rechazo eliminados) del modelo IBM Granite de 3.000 millones de parametros. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de cuantizaciones GGUF, y emplea el metodo i1 (imatrix) con distintos niveles de compresion, desde IQ1_S hasta Q6_K.

El modelo base parte de la familia Granite de IBM, orientada a tareas conversacionales y de generacion de texto, y ha sido modificado mediante tecnicas de abliteration para eliminar las respuestas de rechazo, lo que lo hace adecuado para escenarios donde se requiere una respuesta sin filtros de seguridad. El resultado es un modelo de 3.659.737.600 parametros con licencia Apache 2.0.

La relevancia de esta ficha radica en que combina un modelo pequeno (apto para hardware de consumo) con la posibilidad de ejecutarse en CPU o GPU mediante llama.cpp y derivados, y con la particularidad de haber sido liberado de restricciones de rechazo. El repositorio ocupa 42,9 GB en total debido a la gran cantidad de variantes de cuantizacion incluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Granite de IBM) |
| Parametros totales | 3.659.737.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con versiones estaticas y dinamicas) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Granite de IBM, con 3.659.737.600 parametros. Al tratarse de una variante abliterated, se ha aplicado una tecnica de edicion de pesos que elimina la direccion de activacion asociada al rechazo de peticiones, de modo que el modelo deja de negarse a responder a ciertos tipos de contenido. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en la informacion proporcionada.

La cuantizacion realizada por mradermacher emplea el metodo i1 (imatrix), que utiliza una matriz de importancia para preservar mejor la calidad en niveles de compresion agresivos. Se ofrece una amplia gama de variantes, desde IQ1_S (1,0 GB, descrita por el autor como "para los desesperados") hasta Q6_K (3,1 GB, "practicamente como Q6_K estatico"). Tambien se incluye el fichero imatrix (0,1 GB) para que el usuario pueda crear sus propias cuantizaciones. No se dispone de informacion sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones sin mecanismos de rechazo (abliterated).
- Capacidad de ejecucion en CPU y GPU mediante llama.cpp y compatibles.
- Soporte de cuantizaciones de muy bajo tamano (desde 1,0 GB) para entornos con recursos limitados.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Generacion de texto creativo sin restricciones: el modelo, al haber sido abliterated, puede emplearse para redactar contenido que otros modelos rechazarian, como ficcion con temas sensibles, en un entorno controlado y con supervision humana.
- Prototipado rapido en hardware de consumo: con cuantizaciones de 2,2-2,7 GB (Q4_K_S, Q5_K_M) puede ejecutarse en portatiles con 8-16 GB de RAM mediante llama.cpp u Ollama, lo que permite experimentar con un modelo de 3,6B sin GPU dedicada.
- Despliegue en entornos con recursos muy limitados: las variantes IQ1_S (1,0 GB) e IQ2_XXS (1,2 GB) permiten ejecutar el modelo en dispositivos con poca memoria, como Raspberry Pi o contenedores ligeros, a costa de una calidad reducida.
- Investigacion sobre abliteration y seguridad: util para estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo, comparando las respuestas con las del Granite original.
- Generacion de texto en ingles para tareas de reescritura, resumen o parafraseo en pipelines locales, aprovechando la licencia Apache 2.0 para uso comercial sin restricciones.
- Fine-tuning posterior sobre las cuantizaciones de mayor calidad (Q5_K_M, Q6_K) para adaptar el modelo a dominios especificos, aunque el fine-tuning sobre GGUF es limitado y requeriria convertir a safetensors.
- Educacion y demostraciones: el amplio abanico de cuantizaciones permite mostrar en clase el impacto del tamano de cuantizacion en la calidad de las respuestas de un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: IQ1_S ~1,0 GB; IQ2_M ~1,5 GB; IQ3_M ~1,8 GB; IQ4_XS ~2,1 GB; Q4_K_M ~2,3 GB; Q5_K_M ~2,7 GB; Q6_K ~3,1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las cuantizaciones Q4/Q5; para Q6_K se recomienda 6 GB o mas. No se requiere GPU de datacenter (A100, H100) para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1060 6GB, RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un modelo de 3,6B, se espera un throughput alto en GPU de consumo, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-4.2-3b-abliterated-v6-0-i1-GGUF (este) | 3,66B | no disponible | Apache 2.0 | GGUF | Abliterated, solo ingles, multiples cuantizaciones |
| Granite-3B original (IBM) | ~3B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base sin abliteration, con rechazos |
| Llama-3.2-3B | 3,2B | 128K (segun model card oficial) | Llama 3.2 Community License | safetensors, GGUF | Multilingue, requiere aceptacion de licencia |
| Qwen2.5-3B | 3,1B | 32K (segun model card oficial) | Apache 2.0 | safetensors, GGUF | Multilingue, buen rendimiento en codigo |

No se dispone de datos de benchmarks para comparar el rendimiento real de este modelo frente a las alternativas.

## Limitaciones y advertencias

- El modelo ha sido abliterated, lo que elimina los mecanismos de rechazo; puede generar contenido ofensivo, peligroso o inexacto sin advertencia. No es apto para produccion sin filtros y supervision.
- Sesgos conocidos: al derivar de Granite, hereda los sesgos del dataset de entrenamiento original; no se dispone de informacion sobre evaluaciones de sesgo.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar hechos, especialmente en las cuantizaciones de menor tamano (IQ1, IQ2), donde la calidad se degrada notablemente.
- Limitacion de idioma: solo soporta ingles segun la model card; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario es responsable del contenido generado y de cumplir la legislacion aplicable.
- Las cuantizaciones IQ1_S e IQ2_XXS estan descritas por el propio autor como "para los desesperados" y "de muy baja calidad"; no se recomiendan para tareas que requieran precision.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que impide planificar su uso en tareas de contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/granite-4.2-3b-abliterated-v6-0-i1-GGUF
- Modelo base: https://huggingface.co/Lonelyguyse1/granite-4.2-3b-abliterated-v6-0
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/granite-4.2-3b-abliterated-v6-0-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#granite-4.2-3b-abliterated-v6-0-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
