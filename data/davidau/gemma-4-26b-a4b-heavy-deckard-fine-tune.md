# DavidAU/Gemma-4-26B-A4B-Heavy-Deckard-Fine-Tune

## Resumen

Gemma-4-26B-A4B-Heavy-Deckard-Fine-Tune es un ajuste fino (fine-tune) del modelo multimodal google/gemma-4-26B-A4B-it, publicado por el usuario DavidAU en Hugging Face. Se trata de una variante de la familia Gemma 4 de Google con arquitectura Mixture of Experts (MoE), como indica el sufijo "A4B" (aproximadamente 4.000 millones de parametros activos sobre un total de unos 25.800 millones). El modelo conserva la naturaleza image-text-to-text del modelo base, es decir, acepta imagenes y texto como entrada y genera texto.

El ajuste "Heavy-Deckard" forma parte de una serie de fine-tunes que el autor publica habitualmente sobre modelos abiertos, orientados a modificar el estilo de respuesta, el tono o el comportamiento conversacional del modelo original. Al derivar directamente del checkpoint instructivo oficial de Gemma 4, hereda las capacidades multimodales, el soporte de contexto largo y el pipeline de tool calling del modelo de Google, aunque el autor no documenta en la informacion disponible que datos concretos se usaron para el ajuste.

La relevancia de esta ficha es doble: por un lado, permite evaluar una alternativa afinada sobre un modelo MoE multimodal de tamano medio (26B totales, 4B activos), lo que lo hace interesante para despliegues con requisitos de VRAM moderados; por otro, conviene advertir de que se trata de un modelo con acceso restringido (gated), cero descargas registradas y documentacion tecnica muy limitada, por lo que su evaluacion en produccion exige validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal, derivado de google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.933.872 (~25,8B) |
| Parametros activos | ~4B (deducido del sufijo "A4B" del modelo base; no confirmado en la ficha del autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 51,6 GB |
| Pipeline | image-text-to-text |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Fecha de creacion | 2026-12-02 |
| Ultima actualizacion | 2026-12-03 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint google/gemma-4-26B-A4B-it: un transformer con capas de mezcla de expertos (MoE) y capacidad multimodal de entrada (imagenes y texto). El sufijo "A4B" del nombre indica que, aunque el modelo almacena unos 25,8 mil millones de parametros, solo activa aproximadamente 4 mil millones por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano total. Al ser un fine-tune del checkpoint instructivo oficial, mantiene el pipeline image-text-to-text y la integracion con la libreria transformers.

En cuanto al entrenamiento del ajuste "Heavy-Deckard", la informacion disponible no detalla el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas adicionales introducidas por el autor mas alla de lo que aporta el modelo base. Cualquier afirmacion sobre el proceso de ajuste seria especulativa y, por tanto, se omite.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del checkpoint instructivo de Gemma 4.
- Entrada multimodal image-text-to-text: acepta imagenes junto con texto y produce respuestas en texto.
- Razonamiento y respuesta a instrucciones propias de un modelo instructivo.
- Capacidad de codigo y matematicas presumiblemente heredada del modelo base (no verificada en la informacion disponible).
- Soporte de tool calling / function calling: presumiblemente heredado del modelo base; no confirmado en la ficha del autor.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Modo "thinking" u otras capacidades especiales: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede recibir capturas de pantalla, fotografias o diagramas junto con preguntas en lenguaje natural y responder en texto, aprovechando su pipeline image-text-to-text para tareas de soporte y explicacion.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos escaneados combinando la entrada visual con instrucciones textuales.
- Prototipado de aplicaciones de vision-lenguaje: gracias a su tamano MoE con ~4B parametros activos, es viable para experimentacion en entornos con recursos moderados frente a modelos densos de 26B.
- Generacion de descripciones y alt-text: produccion de texto descriptivo a partir de imagenes en pipelines de accesibilidad o catalogacion.
- Chatbot especializado con estilo ajustado: al ser un fine-tune "Heavy-Deckard", puede emplearse cuando se busca un tono o comportamiento conversacional distinto al del modelo base, previa validacion del ajuste.
- Evaluacion comparativa de fine-tunes: util como punto de comparacion frente al checkpoint oficial google/gemma-4-26B-A4B-it en tareas de instruccion y multimodalidad.
- Integracion en pipelines de transformers: al publicarse en safetensors y con la libreria transformers, puede cargarse en frameworks estandar de inferencia (siempre que se acepte la condicion de acceso gated).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~25,8B parametros totales y pesos en safetensors (51,6 GB de repositorio), la carga en precision completa (bf16/fp16) requiere del orden de 50 GB o mas de VRAM, sin contar cache KV.
- Cuantizacion: el repositorio solo publica safetensors; no se ofrecen variantes GGUF ni cuantizaciones oficiales. Seria necesario generar cuantizaciones propias (por ejemplo, con herramientas de cuantizacion de transformers o conversion a GGUF) para reducir requisitos.
- GPU recomendadas: para precision completa, GPU de clase A100 80 GB, H100 80 GB o multi-GPU. Para cuantizaciones de 4-8 bits, podria ajustarse a GPUs de 24 GB (RTX 4090) o 48 GB (A6000/L40S), aunque no hay datos confirmados.
- Consumer GPU: probablemente no cabe en GPUs de 8-16 GB sin cuantizacion agresiva; en RTX 4090 (24 GB) solo con cuantizacion y verificacion previa.
- Opciones de despliegue: transformers (soporte nativo); vLLM, TGI, llama.cpp u Ollama no estan confirmados para este checkpoint concreto y requeririan conversion o validacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| DavidAU/Gemma-4-26B-A4B-Heavy-Deckard-Fine-Tune | ~25,8B | ~4B (MoE) | no disponible | Apache 2.0 | Gated |
| google/gemma-4-26B-A4B-it (base) | ~25,8B | ~4B (MoE) | no disponible | Apache 2.0 (segun ficha del fine-tune) | Gated |
| Fine-tunes comunitarios de Gemma 4 de otros autores | no disponible | no disponible | no disponible | variable | variable |

La comparacion directa con alternativas de la misma categoria (modelos MoE multimodales de ~25B) no puede completarse con los datos disponibles; se recomienda contrastar con el checkpoint oficial de Google y con otros fine-tunes de la misma familia publicados en Hugging Face.

## Limitaciones y advertencias

- Documentacion tecnica muy escasa: el autor no publica datos de entrenamiento, idiomas, contexto ni benchmarks, lo que impide una evaluacion rigurosa previa al despliegue.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede condicionar su uso en pipelines automatizados.
- Cero descargas registradas y solo 2 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion independiente del ajuste.
- Riesgo de alucinacion: inherente a los modelos generativos; el ajuste fino no documentado puede alterar el comportamiento del modelo base de forma impredecible.
- Sesgos: no documentados; al heredar el modelo base de Google, pueden persistir sesgos del checkpoint original, pero no hay informacion especifica.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-26B-A4B-it y de la plataforma de acceso gated antes de produccion.
- Idiomas y contexto no confirmados: no se puede garantizar soporte multilingue ni una ventana de contexto concreta sin pruebas propias.
- Formato unico en safetensors: no hay GGUF ni cuantizaciones listas, lo que complica el despliegue en hardware consumer.
- Al ser un fine-tune "Heavy-Deckard", el estilo de respuesta puede diferir del modelo base; se recomienda evaluacion cualitativa antes de usarlo en tareas sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Gemma-4-26B-A4B-Heavy-Deckard-Fine-Tune
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Perfil del autor: https://huggingface.co/DavidAU
