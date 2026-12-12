# mradermacher/Pant-4B-i1-GGUF

## Resumen

Pant-4B-i1-GGUF es la versión cuantizada en formato GGUF del modelo Pant-4B, un modelo de traducción bilingüe galés-inglés (cy-en) desarrollado originalmente por hledwards33 y cuantizado por mradermacher. El modelo base parte de una arquitectura de tipo Qwen (etiquetada como qwen3.5 en los tags) con 4.205.751.296 parámetros, afinada mediante técnicas de adaptación de bajo rango (rsLoRA) y optimización por preferencias (DPO) sobre un corpus específicamente galés. El resultado es un modelo especializado en traducción automática de alta calidad entre galés e inglés, una combinación lingüística con escasa cobertura en los modelos generalistas.

La relevancia de este modelo radica en su especialización: el galés es una lengua de bajos recursos digitales, y los modelos multilingües generalistas suelen ofrecer resultados mediocres en esta combinación. Pant-4B se entrena con datasets específicos de Techiaith (el consorcio de tecnología lingüística del galés), incluyendo memorias del Senedd, legislación del gobierno del Reino Unido, terminología de BydTermCymru, memorias de traducción de la Universidad de Cardiff y el banco de transcripciones de Bangor, complementados con Wikipedia, HPLT2.0, FineWeb-2 y Civil Comments.

Esta versión i1-GGUF de mradermacher ofrece cuantizaciones con imatrix (importancia matricial) que permiten ejecutar el modelo en hardware de consumo, desde ~1,6 GB en IQ1_S hasta ~3,6 GB en Q6_K, manteniendo la licencia Apache 2.0 del modelo original. Es una opción práctica para despliegues de traducción galés-inglés en local, sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen, tag qwen3.5) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | Galés (cy), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Pant-4B emplea una arquitectura transformer de aproximadamente 4.200 millones de parámetros, derivada de la familia Qwen (según el tag qwen3.5). El entrenamiento se realizó mediante rsLoRA (adaptación de bajo rango con escalado por rango) seguido de DPO (optimización directa por preferencias), técnicas que permiten especializar un modelo base en la tarea de traducción sin reentrenar desde cero. Los datasets de entrenamiento son mayoritariamente específicos del galés: memorias del Senedd (cofnodycynulliad), legislación del gobierno del Reino Unido (legislation-gov-uk), terminología de BydTermCymru, memorias de traducción de la Universidad de Cardiff, el banco de transcripciones de Bangor y el corpus de parsing de intenciones Macsen, complementados con Wikipedia, HPLT2.0, FineWeb-2 y Civil Comments. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre la composición porcentual del dataset.

La versión aquí descrita es una cuantización GGUF con imatrix (importancia matricial) generada por mradermacher, que calcula matrices de importancia para preservar los pesos más relevantes durante la cuantización, mejorando la calidad respecto a cuantizaciones estáticas equivalentes. El repositorio incluye también el archivo imatrix para que otros usuarios puedan generar sus propias cuantizaciones. No se dispone de información sobre innovaciones arquitectónicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de las mencionadas.

## Capacidades

- Traducción automática bidireccional galés-inglés (cy-en y en-cy), tarea principal del modelo.
- Generación de texto conversacional en galés e inglés (tag conversational).
- Comprensión de intenciones (intent parsing), según el dataset Macsen incluido en el entrenamiento.
- Manejo de terminología especializada: legislación, administración pública y terminología técnica galesa (BydTermCymru).
- Procesamiento de texto de dominio público y administrativo (memorias del Senedd, legislación británica).
- Capacidades multilingües limitadas a los dos idiomas declarados (cy, en); no se documentan otros idiomas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Traducción de documentación administrativa y legislativa: el modelo se entrenó con legislación del gobierno del Reino Unido y memorias del Senedd, por lo que es adecuado para traducir textos normativos y actas parlamentarias entre galés e inglés manteniendo terminología oficial.
- Localización de contenido web y aplicaciones al galés: gracias a su entrenamiento con Wikipedia y FineWeb-2, puede traducir interfaces, artículos y contenido divulgativo al galés para cumplir con los requisitos de la lengua galesa en servicios públicos del Reino Unido.
- Traducción de material educativo y terminología técnica: el uso de BydTermCymru y memorias de la Universidad de Cardiff lo hace útil para traducir textos académicos y glosarios técnicos con terminología galesa estandarizada.
- Subtitulado y transcripción de contenido audiovisual: el banco de transcripciones de Bangor en el entrenamiento sugiere capacidad para trabajar con texto conversacional y transcripciones, útil para subtitular contenido en galés.
- Atención al cliente bilingüe en Gales: el modelo puede gestionar conversaciones multi-turno en galés e inglés (tag conversational), adecuado para chatbots de servicios públicos o empresas que operen en Gales.
- Investigación lingüística y preservación del galés: útil para proyectos de corpus, análisis de intenciones (Macsen) y generación de datos sintéticos en galés para entrenar otros modelos.
- Despliegue en local con hardware de consumo: las cuantizaciones desde 1,6 GB permiten ejecutar el modelo en portátiles y equipos sin GPU dedicada mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,6 GB (IQ1_S) hasta ~3,6 GB (Q6_K); la cuantización recomendada Q4_K_M ocupa ~2,8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput. También funciona en CPU.
- Cabe en GPU de consumo: sí, en todas las GPU con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); las cuantizaciones IQ1/IQ2 caben en 2 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI en formato GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Pant-4B-i1-GGUF (este) | 4,2 B | No disponible | cy, en | Apache 2.0 | GGUF (i1) |
| Pant-4B (base) | 4,2 B | No disponible | cy, en | Apache 2.0 | safetensors |
| Pant-4B-GGUF (estático) | 4,2 B | No disponible | cy, en | Apache 2.0 | GGUF (estático) |

No se dispone de información sobre otros modelos comparables especializados en traducción galés-inglés en la información proporcionada. Los modelos multilingües generalistas (por ejemplo, de la familia Qwen o Llama) cubren el galés de forma marginal, pero no se han encontrado datos comparativos en la búsqueda.

## Limitaciones y advertencias

- Especialización restringida: el modelo solo cubre galés e inglés; no es adecuado para otros idiomas.
- Riesgo de alucinación: como todo modelo generativo, puede producir traducciones plausibles pero incorrectas, especialmente en terminología muy especializada o textos legales.
- Sesgos: el entrenamiento con Civil Comments y datasets web puede introducir sesgos presentes en esos corpus; no se documenta mitigación específica.
- Longitud de contexto no documentada: se desconoce la ventana máxima, lo que limita la planificación de despliegues con documentos largos.
- Calidad de cuantizaciones extremas: las cuantizaciones IQ1 e IQ2 (1,6-1,9 GB) degradan notablemente la calidad; se recomienda Q4_K_M o superior para producción.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las licencias de los datasets de entrenamiento originales (algunos, como legislación del gobierno del Reino Unido, tienen condiciones de atribución).
- Sin soporte documentado de tool calling ni agentes: no apto para pipelines que requieran function calling.
- Fecha de creación futura en los metadatos (2026): verificar la vigencia y el mantenimiento del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Pant-4B-i1-GGUF
- Modelo base: https://huggingface.co/hledwards33/Pant-4B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Pant-4B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Pant-4B-i1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- GitHub de mradermacher: https://github.com/mradermacher
