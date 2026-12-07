# AIOTVR/zils-lite-i9

## Resumen

zils-lite-i9 es un modelo de extraccion de caracteristicas (feature-extraction) publicado por AIOTVR, derivado por ajuste fino del modelo base Qwen/Qwen3.5-0.8B. Con 852.985.920 parametros totales, se posiciona en la gama de modelos compactos de menos de mil millones de parametros, lo que lo hace apto para despliegues con recursos limitados. El autor lo describe como un "cuerpo de decision d3-lite" orientado al pool lite de la subred Zils 127, un contexto de uso muy especifico que conviene tener en cuenta al evaluarlo.

La model card es extremadamente escueta: apenas indica la licencia Apache-2.0, el modelo base y las etiquetas decision-model, zils y d3-lite. No se documentan datos de entrenamiento, composicion del dataset, tecnicas de alineacion ni resultados de evaluacion. Esto limita seriamente la capacidad de evaluar el modelo de forma rigurosa y obliga a marcar numerosos campos como "no disponible".

Su relevancia actual es marginal fuera del ecosistema Zils: con 53 descargas y 0 likes en el momento de la consulta, y sin documentacion tecnica publica, se trata de un artefacto de nicho. Resulta util principalmente para quienes ya operan dentro de la subred Zils 127 o quieren experimentar con el modelo base Qwen3.5-0.8B en tareas de extraccion de caracteristicas y clasificacion ligera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B); detalles no disponibles |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo se presenta como un ajuste fino del base Qwen/Qwen3.5-0.8B, una familia de transformers de aproximadamente 0,85 mil millones de parametros. La model card no detalla la arquitectura interna (numero de capas, dimensiones ocultas, mecanismo de atencion, uso de atencion lineal o decodificacion especulativa), por lo que estos datos deben considerarse no disponibles. La etiqueta qwen3_5 en Hugging Face sugiere compatibilidad con la implementacion de esa familia en transformers, y el tag custom_code indica que la carga requiere codigo personalizado del repositorio.

No hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas destacables. El autor solo menciona que se trata de un "cuerpo de decision d3-lite" para el pool lite de la subred Zils 127, sin aportar detalles sobre el proceso de ajuste. Cualquier afirmacion sobre el entrenamiento mas alla de esto seria especulativa.

## Capacidades

- Extraccion de caracteristicas (feature-extraction): es el pipeline declarado en la model card, por lo que su uso previsto principal es la generacion de embeddings o representaciones internas.
- Modelo de decision: las etiquetas decision-model y d3-lite sugieren un uso orientado a tareas de clasificacion o seleccion dentro de un pipeline, aunque no se documenta el formato de salida ni las clases.
- Generacion de texto: no confirmada explicitamente; al derivar de un modelo de lenguaje podria conservar cierta capacidad generativa, pero no esta documentada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Extraccion de embeddings para busqueda semantica: al ser un modelo de feature-extraction de menos de mil millones de parametros, puede emplearse para generar representaciones vectoriales en sistemas de recuperacion de informacion con requisitos de latencia bajos y hardware modesto.
- Clasificacion ligera en el borde: su tamano (0,85 B) permite ejecutarlo en dispositivos con recursos limitados para tareas de decision o filtrado, siempre que se valide su comportamiento, ya que no hay documentacion sobre el ajuste.
- Integracion en la subred Zils 127: su proposito declarado es servir como cuerpo de decision en el pool lite de esa subred, por lo que el caso de uso natural es participar en ese ecosistema.
- Prototipado rapido de pipelines de decision: util para experimentar con un modelo pequeno antes de escalar a alternativas mayores, dado su bajo coste de inferencia.
- Filtrado previo en sistemas RAG: puede actuar como extractor de caracteristicas en una primera etapa de seleccion de documentos antes de un modelo generativo mayor.
- Investigacion sobre ajuste fino de modelos pequenos: sirve como ejemplo de fine-tuning de Qwen3.5-0.8B para quien quiera replicar o comparar el proceso, aunque la falta de documentacion limita su valor como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp32) unos 3,4 GB; en fp16/bf16 unos 1,7 GB; en cuantizacion de 8 bits unos 0,9 GB y en 4 bits unos 0,5 GB (estimaciones a partir de los 852,9 M de parametros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 sobran para este tamano y solo tendrian sentido por concurrencia.
- GPU de consumo: cabe holgadamente en GTX 1660, RTX 3060, RTX 4060 y superiores; tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (requiere custom_code del repositorio); no se han publicado pesos GGUF, por lo que llama.cpp u Ollama no estarian disponibles salvo conversion manual. vLLM o TGI podrian funcionar si la arquitectura es compatible, pero no esta verificado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-lite-i9 | 852,9 M | no disponible | Apache-2.0 | Hugging Face (53 descargas) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | no disponible | Hugging Face |
| Modelos de embeddings ligeros (p. ej. familias tipo MiniLM) | 20-120 M | variable | variable | Hugging Face |

La comparacion con alternativas concretas no puede completarse con rigor porque no se dispone de datos de rendimiento del modelo ni de especificaciones detalladas de su base. Frente al Qwen3.5-0.8B original, la diferencia principal es el ajuste fino declarado y el pipeline de feature-extraction; frente a embeddings ligeros especializados, su tamano es mayor y su proposito declarado (decision en subred Zils) es distinto.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: no hay informacion sobre entrenamiento, datos, evaluacion ni formato de salida, lo que impide validar su calidad.
- Sesgos conocidos: no disponibles, pero al derivar de un modelo de lenguaje general es probable que herede sesgos del base; no hay analisis publicado.
- Riesgo de alucinacion: no evaluado; si se usa para generacion de texto, debe asumirse el riesgo tipico de los modelos pequenos.
- Limitaciones de contexto e idioma: no se declara longitud de contexto ni idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones del modelo base indicadas en LICENSE y NOTICE del repositorio.
- Dependencia de custom_code: la carga requiere codigo personalizado, lo que complica la integracion y el mantenimiento en produccion.
- Adopcion muy baja (53 descargas, 0 likes): no hay comunidad ni soporte que respalde su uso en entornos criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AIOTVR/zils-lite-i9
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio del autor en Hugging Face: https://huggingface.co/AIOTVR
