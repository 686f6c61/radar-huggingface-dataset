# mradermacher/Lythri-Gala-7B-i1-GGUF

## Resumen

Lythri-Gala-7B-i1-GGUF es la distribucion en formato GGUF del modelo Lythri-Gala-7B, un modelo de lenguaje de 7.463.013.674 parametros (aproximadamente 7,46 mil millones) desarrollado por Lythri y cuantizado por mradermacher. El modelo base esta orientado a tareas de soporte emocional, compania conversacional, escritura creativa y conversacion general, con un enfasis claro en el despliegue en dispositivo (on-device) segun las etiquetas declaradas por el autor.

La relevancia de esta publicacion radica en que mradermacher ofrece una bateria completa de cuantizaciones con calibracion imatrix (desde IQ1_S de 3,4 GB hasta Q6_K de 6,3 GB), lo que permite ejecutar un modelo de 7B en hardware de consumo con requisitos de VRAM muy reducidos. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales, y el formato GGUF lo hace compatible con el ecosistema llama.cpp, Ollama y otros runners locales.

No obstante, la informacion disponible es limitada: la model card del cuantizador no detalla arquitectura, datos de entrenamiento, longitud de contexto ni resultados de benchmarks. Los datos tecnicos que se presentan a continuacion proceden del repositorio y de las etiquetas declaradas, y se marcan como "no disponible" aquellos campos que no constan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, no confirmado en la informacion) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con calibracion imatrix) |
| Idiomas soportados | ingles (segun el campo language de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien existe repositorio de cuantizaciones estaticas) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Lythri-Gala-7B en la documentacion proporcionada. El nombre y el recuento de parametros (7,46 mil millones) son coherentes con un transformer denso de escala 7B, pero no se confirma explicitamente. Tampoco constan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: mradermacher ha generado cuantizaciones con calibracion imatrix (etiquetadas i1), un metodo que utiliza una matriz de importancia calculada sobre un corpus representativo para reducir la perdida de calidad en cuantizaciones agresivas. El repositorio incluye el propio fichero imatrix (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. Ademas, se indica que el modelo base es un modelo de vision, por lo que los ficheros mmproj (proyector multimodal) se alojan en el repositorio de cuantizaciones estaticas.

## Capacidades

- Generacion de texto conversacional orientada a soporte emocional y compania.
- Escritura creativa (etiqueta creative-writing en la model card).
- Conversacion multi-turno en ingles.
- Capacidad de vision declarada por el cuantizador (modelo base descrito como vision model, con ficheros mmproj en el repositorio estatico).
- Despliegue en dispositivo (on-device) gracias a las cuantizaciones de bajo tamano.
- Compatibilidad con endpoints (etiqueta endpoints_compatible en los tags).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo consta ingles.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Asistente de compania en aplicaciones de bienestar emocional: el modelo esta etiquetado explicitamente para emotional-support y companion, por lo que puede gestionar conversaciones de acompanamiento en ingles con un tono empatico, desplegado localmente para preservar la privacidad del usuario.
- Chatbot local en dispositivos de consumo: con cuantizaciones desde 3,4 GB (IQ1_S) hasta 5,4 GB (Q4_K_M), el modelo cabe en GPUs de gama media y en equipos con 8-16 GB de RAM, lo que permite integraciones de escritorio sin conexion.
- Generacion creativa de ficcion y narrativa: la etiqueta creative-writing sugiere uso para redaccion de relatos, dialogos y contenido narrativo; la cuantizacion Q5_K_M o Q6_K preserva mejor la calidad creativa.
- Prototipado rapido de asistentes conversacionales: al estar en GGUF y ser compatible con llama.cpp y Ollama, permite levantar un servidor de inferencia local en minutos para pruebas de concepto de UX conversacional.
- Investigacion sobre modelos pequenos alineados a empatia: util para estudiar el comportamiento de modelos de 7B en dominios afectivos, con la ventaja de una licencia Apache 2.0 que no restringe la publicacion de resultados.
- Procesamiento multimodal ligero (si se confirma la vision): usando el fichero mmproj del repositorio estatico, se podria describir imagenes o responder preguntas visuales en local, aunque esta capacidad no esta documentada en detalle.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse on-device, es apto para aplicaciones donde los datos conversacionales no deben salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (el tamano del fichero GGUF es una aproximacion del uso de memoria, mas overhead de contexto):
  - IQ1_S: 3,4 GB
  - IQ2_M: 3,9 GB
  - IQ3_M: 4,8 GB
  - Q4_K_M: 5,4 GB
  - Q5_K_M: 5,8 GB
  - Q6_K: 6,3 GB
- GPU recomendadas: no consta una recomendacion oficial. Por tamano, una RTX 3060 de 12 GB o superior puede alojar comodamente las cuantizaciones Q4 y Q5; una RTX 4090 permite ejecutar Q6_K con contexto amplio; A100 y H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM para cuantizaciones bajas (IQ2, IQ3) y 8-12 GB para Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runner compatible con GGUF; el modelo base usa transformers, por lo que tambien se puede servir en formato original con vLLM o TGI si se dispone de los pesos sin cuantizar.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lythri-Gala-7B (esta ficha) | 7,46B | no disponible | Apache 2.0 | GGUF, safetensors | Orientado a soporte emocional y escritura creativa |
| Mistral-7B (referencia de escala) | 7,24B | 8K-32K segun version | Apache 2.0 | safetensors, GGUF | Modelo generalista ampliamente cuantizado |
| Llama 3.1 8B | 8,03B | 128K | Llama 3.1 Community License | safetensors, GGUF | Mayor contexto y ecosistema, licencia con restricciones |
| Qwen2.5 7B | 7,62B | 128K | Apache 2.0 | safetensors, GGUF | Fuerte en codigo y multilingue |

La comparacion de rendimiento real no es posible sin benchmarks publicados del modelo base.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks, lo que impide validar su calidad frente a alternativas de la misma escala.
- La model card no documenta sesgos conocidos; al ser un modelo afinado para soporte emocional, existe riesgo de respuestas excesivamente complacientes o de reforzar sesgos afectivos en conversaciones sensibles.
- Riesgo de alucinacion inherente a los modelos de 7B; no se han publicado evaluaciones de fidelidad factual.
- El unico idioma declarado es el ingles; el rendimiento en castellano no esta verificado y podria degradarse.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- La capacidad de vision se menciona de forma indirecta (aviso del cuantizador), pero no hay documentacion tecnica que la respalde.
- Las cuantizaciones por debajo de IQ3 pierden calidad de forma notable segun las propias notas del autor (por ejemplo, Q2_K_S marcado como "very low quality"); para produccion se recomienda Q4_K_M o superior.
- La licencia Apache 2.0 permite uso comercial, pero el autor del modelo base no ofrece garantias ni soporte.
- El repositorio pesa 111 GB en total por incluir todas las variantes; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Lythri-Gala-7B-i1-GGUF
- Modelo base: https://huggingface.co/Lythri/Lythri-Gala-7B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Lythri-Gala-7B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Lythri-Gala-7B-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- DOI asociado: https://doi.org/10.5281/zenodo.23179311
