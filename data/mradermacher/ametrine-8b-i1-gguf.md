# mradermacher/Ametrine-8B-i1-GGUF

## Resumen

Ametrine-8B-i1-GGUF es la version cuantizada en formato GGUF del modelo Ametrine-8B, un modelo de lenguaje de aproximadamente 8.489 millones de parametros desarrollado por el usuario 0xA50C1A1 y cuantizado por mradermacher. El modelo base esta orientado a conversacion, roleplay y generacion creativa sin censura, y se distribuye bajo licencia Apache 2.0. Esta ficha describe la variante i1-GGUF, que emplea cuantizacion con matriz de importancia (imatrix) para preservar mejor la calidad en tasas de bits bajas.

La relevancia de esta variante reside en que permite ejecutar un modelo de 8.500 millones de parametros en hardware de consumo mediante llama.cpp y derivados (Ollama, LM Studio, etc.), con un rango de cuantizaciones que va desde 2,2 GB (IQ1_S) hasta 7,1 GB (Q6_K). El modelo base fue entrenado con datasets de writing prompts y charcards de roleplay, lo que orienta su uso hacia narrativa, personajes conversacionales y generacion de texto creativo en ingles.

La model card indica que se trata de un modelo de vision, aunque los archivos mmproj (si existen) se alojan en el repositorio de cuantizaciones estaticas, no en este. No se dispone de informacion detallada sobre arquitectura interna, longitud de contexto ni datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 8.489.553.920 parametros segun metadatos del Hub) |
| Parametros totales | 8.489.553.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas archivo imatrix |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (el modelo base esta en formato transformers/safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Ametrine-8B en la informacion proporcionada. Los metadatos indican 8.489.553.920 parametros y el uso de la libreria transformers para el modelo original. La model card de esta variante no describe si se trata de un transformer denso, MoE o hibrido, ni detalla la longitud de contexto nativa.

Respecto al entrenamiento, la model card lista dos datasets: `0xA50C1A1/MiniMax-M3.1-Flash-WritingPrompts` y `0xA50C1A1/DeepSeek-V4.1-Flash-Charcards-Roleplay`. Esto sugiere un ajuste orientado a escritura creativa y roleplay con personajes. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion i1 emplea una matriz de importancia (imatrix) generada por el cuantizador, que se usa para ponderar la cuantizacion y reducir la perdida de calidad en cuantizaciones de baja precision.

## Capacidades

- Generacion de texto en ingles orientada a conversacion, narrativa y roleplay.
- Generacion creativa: writing prompts, continuacion de historias y desarrollo de personajes.
- Conversacion multi-turno con personajes (charcards de roleplay).
- Modelo etiquetado como "uncensored", sin filtros de contenido restrictivos en el ajuste.
- Capacidad de vision indicada en la model card (los archivos mmproj, si existen, estan en el repositorio de cuantizaciones estaticas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo de razonamiento o thinking: no disponible.

## Casos de uso

- Roleplay conversacional con personajes: el modelo esta ajustado con charcards de roleplay, por lo que puede mantener conversaciones multi-turno interpretando personajes con personalidad definida, adecuado para juegos de rol textuales y chatbots de entretenimiento.
- Generacion de ficcion y writing prompts: entrenado con un dataset de writing prompts, puede continuar historias, generar escenas y desarrollar tramas narrativas en ingles.
- Asistente de escritura creativa local: al ejecutarse en GGUF con llama.cpp u Ollama, permite un asistente de escritura sin conexion en equipos de consumo, con cuantizaciones Q4_K_M de 5,3 GB.
- Prototipado de chatbots sin censura: para proyectos que requieren respuestas sin filtros editoriales en dominios creativos o de entretenimiento, con la advertencia de que el contenido no esta moderado.
- Experimentacion en investigacion de alineacion y seguridad: el etiquetado "uncensored" lo hace util como referencia para estudiar comportamiento de modelos sin ajuste de rechazo, siempre en entornos controlados.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2/IQ3 (2,6-4,1 GB) permiten ejecutar el modelo en GPUs de 4-6 GB de VRAM o en CPU, para pruebas y demos.
- Generacion de dialogos para videojuegos o narrativa interactiva: la combinacion de roleplay y conversacion multi-turno encaja en motores de dialogo para NPCs en prototipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): aproximadamente 2,2 GB (IQ1_S) hasta 7,1 GB (Q6_K) de pesos; anadir overhead de contexto KV cache (depende de la longitud de contexto, no disponible).
- Cuantizaciones recomendadas: Q4_K_M (5,3 GB) para equilibrio calidad/velocidad; Q4_K_S (5,1 GB) como alternativa optima en tamano; Q5_K_M (6,2 GB) o Q6_K (7,1 GB) si hay VRAM suficiente.
- GPU recomendadas: no hay datos especificos del modelo; por tamano, cabe en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 con amplio margen. En GPUs de 8 GB, usar Q4_K_M o inferior.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB con cuantizaciones Q3/Q4; en 4 GB solo con IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base usa transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables identificados en la informacion proporcionada. Como referencia estructural, se trata de un modelo denso de ~8.500 millones de parametros en GGUF con licencia Apache 2.0 y solo ingles; cualquier comparacion con otros modelos de 7-9B requeriria datos de benchmarks no disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ametrine-8B-i1-GGUF | 8.489.553.920 | no disponible | apache-2.0 | GGUF | Roleplay/uncensored, solo ingles |
| Alternativas de ~8B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion sobre sesgos; al ser un modelo "uncensored" ajustado con datos de roleplay, puede producir contenido sensible sin filtros.
- Riesgo de alucinacion: no se han publicado evaluaciones; los modelos de 8B sin benchmarks verificados presentan riesgo de alucinacion en tareas factuales.
- Limitaciones de contexto o idioma: solo ingles segun los metadatos; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el etiquetado "uncensored" traslada al desplegador la responsabilidad sobre el contenido generado.
- Caveats para produccion: no hay benchmarks publicados, ni datos de tool calling, agentes o contexto; la calidad de las cuantizaciones IQ1/IQ2 es baja segun la propia model card ("for the desperate", "very low quality").
- La model card indica que es un modelo de vision, pero los archivos mmproj no estan en este repositorio; verificar el repositorio estatico antes de asumir capacidades multimodales.
- El repositorio ocupa 99,0 GB por incluir todas las cuantizaciones; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ametrine-8B-i1-GGUF
- Modelo base: https://huggingface.co/0xA50C1A1/Ametrine-8B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Ametrine-8B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Ametrine-8B-i1-GGUF
- Dataset de writing prompts: https://huggingface.co/datasets/0xA50C1A1/MiniMax-M3.1-Flash-WritingPrompts
- Dataset de charcards de roleplay: https://huggingface.co/datasets/0xA50C1A1/DeepSeek-V4.1-Flash-Charcards-Roleplay
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
