# mradermacher/PromptEnhancer-Img2img-Edit-GGUF

## Resumen

PromptEnhancer-Img2img-Edit es un modelo de lenguaje de 32.763.876.352 parámetros (aproximadamente 32,8 mil millones) especializado en la mejora y reescritura de prompts para tareas de generación y edición de imágenes (text-to-image e img2img). Lo desarrolla el proyecto PromptEnhancer, y esta ficha corresponde a la cuantización en formato GGUF publicada por mradermacher a partir del modelo base `PromptEnhancer/PromptEnhancer-Img2img-Edit`.

El modelo emplea razonamiento en cadena (chain-of-thought, con etiquetas think) para transformar instrucciones breves o ambiguas del usuario en prompts detallados y estructurados, adecuados para modelos de difusión. Soporta chino e inglés, y su pipeline declarado en Hugging Face es `text-to-image`, aunque su función real es la reescritura de prompts y no la generación directa de píxeles.

Es relevante ahora porque la calidad de los modelos de difusión depende críticamente de la calidad del prompt, y un modelo dedicado de 32B con razonamiento explícito permite automatizar esa fase de ingeniería de prompts en pipelines de producción, tanto en edición guiada por imagen como en generación desde texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de arquitectura interna no disponibles) |
| Parametros totales | 32.763.876.352 (aproximadamente 32,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | apache-2.0 (con license_name apache-2.0 y enlace a License.txt del modelo base; el campo license aparece como "other") |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de transformer, atencion, capas o dimensiones). Los metadatos indican que es un modelo de 32,8B parametros con pipeline `text-to-image` y capacidades conversacionales, orientado a la mejora de prompts con razonamiento en cadena (chain-of-thought). El modelo base es `PromptEnhancer/PromptEnhancer-Img2img-Edit`, y esta publicacion es una conversion a GGUF con cuantizaciones estaticas generadas por mradermacher.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada. La presencia de archivos `mmproj` (multi-modal supplement) sugiere soporte de entrada multimodal, probablemente vision, aunque no se detalla su funcion exacta.

## Capacidades

- Mejora y reescritura de prompts para generacion de imagenes (text-to-image) y edicion de imagenes (img2img).
- Razonamiento en cadena (chain-of-thought) mediante etiquetas think para descomponer y refinar instrucciones.
- Generacion de texto conversacional (tag `conversational`).
- Capacidad multimodal probable: el repositorio incluye archivos `mmproj` (Q8_0 y f16), lo que indica soporte de proyeccion multimodal, presumiblemente para entrada de imagen.
- Soporte multilingue limitado a chino e ingles.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Edicion de imagenes guiada por instrucciones breves: el usuario describe un cambio ("cambia el fondo a un atardecer") y el modelo lo expande a un prompt detallado y estructurado para el modelo de difusion, aprovechando su capacidad de razonamiento en cadena.
- Automatizacion de pipelines de img2img: integrado como etapa previa a un modelo de difusion, normaliza y enriquece las instrucciones del usuario antes de la generacion, reduciendo la variabilidad de resultados.
- Generacion de prompts para text-to-image en produccion: a partir de una idea escueta, el modelo produce prompts con composicion, estilo, iluminacion y negativos, mejorando la fidelidad del resultado final.
- Asistentes de diseno grafico: interfaz conversacional donde el disenador describe cambios en lenguaje natural (chino o ingles) y el modelo genera prompts tecnicos para la herramienta de edicion.
- Traduccion y adaptacion de prompts entre chino e ingles: el soporte bilingue permite reescribir prompts en el idioma que mejor rinda el modelo de difusion de destino.
- Generacion masiva de variaciones de prompt: para exploracion creativa o A/B testing de estilos, el modelo puede producir multiples reformulaciones de una misma instruccion base.
- Preprocesado en plataformas de edicion de imagenes como servicio: desplegado con llama.cpp u Ollama en cuantizaciones Q4_K_M, actua como capa de enriquecimiento de prompts antes de invocar APIs de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de archivo GGUF): Q2_K 12,4 GB; Q3_K_S 14,5 GB; Q3_K_M 16,0 GB; Q3_K_L 17,3 GB; IQ4_XS 18,0 GB; Q4_K_S 18,9 GB; Q4_K_M 20,0 GB; Q5_K_S 22,7 GB; Q5_K_M 23,4 GB; Q6_K 27,0 GB; Q8_0 34,9 GB. A esto hay que sumar la memoria del contexto y, si se usa entrada multimodal, el proyector mmproj (0,8 GB en Q8_0 o 1,5 GB en f16).
- GPU recomendadas: para Q8_0 o f16 se requiere una GPU de 40-48 GB o superior (A100 40/80GB, H100). Para Q4_K_M (20 GB) encaja en una RTX 4090 de 24 GB o A6000. Para Q2_K o Q3_K_S puede caber en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB) con margen limitado para contexto.
- En GPU de consumo: si, en cuantizaciones Q2_K a Q4_K_M cabe en RTX 4090 (24 GB); Q3_K_S/Q3_K_M en GPUs de 16 GB; Q2_K en GPUs de 12-16 GB con contexto reducido.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y servidores compatibles con GGUF; el modelo base puede servirse con transformers y, presumiblemente, vLLM o TGI si el modelo base lo soporta (no confirmado en la informacion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PromptEnhancer-Img2img-Edit (este, GGUF) | 32,8B | no disponible | Mejora de prompts img2img con chain-of-thought | apache-2.0 (campo license: other) | Hugging Face (GGUF, 672 descargas) |
| PromptEnhancer-32B | no disponible en esta informacion | no disponible | Mejora de prompts (modelo hermano referenciado en la licencia) | apache-2.0 (segun license_link) | Hugging Face |
| Modelos de reescritura de prompts genericos (p. ej. LLMs generalistas de 7B-32B) | variable | variable | Reescritura generica sin especializacion img2img | variable | variable |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de alternativas en la informacion proporcionada; la comparativa se limita a los datos disponibles del propio modelo y su modelo hermano referenciado.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente en chino e ingles, puede presentar sesgos culturales y linguisticos de esos corpus.
- Riesgo de alucinacion: como modelo generativo de texto, puede producir descripciones o instrucciones inexistentes o incoherentes con la imagen de entrada en tareas img2img.
- Limitaciones de contexto e idioma: solo chino e ingles; la longitud de contexto no esta documentada, lo que dificulta planificar conversaciones o prompts largos.
- Restricciones de licencia: el campo `license` de los metadatos figura como "other" mientras que `license_name` es apache-2.0 y el enlace apunta a un License.txt del modelo base; conviene revisar ese archivo antes de uso comercial, ya que la informacion es contradictoria.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K degradan notablemente la calidad (el propio autor recomienda Q4_K_S/Q4_K_M como equilibrio rapido y de calidad); el modelo no genera imagenes por si mismo, solo prompts, por lo que requiere un modelo de difusion downstream; no hay benchmarks publicados que respalden su calidad frente a alternativas.
- El pipeline declarado `text-to-image` puede inducir a confusion: el modelo produce texto (prompts), no imagenes.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/PromptEnhancer-Img2img-Edit-GGUF
- Modelo base: https://huggingface.co/PromptEnhancer/PromptEnhancer-Img2img-Edit
- Licencia del modelo base: https://huggingface.co/PromptEnhancer/PromptEnhancer-32B/blob/main/License.txt
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/PromptEnhancer-Img2img-Edit-i1-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#PromptEnhancer-Img2img-Edit-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
