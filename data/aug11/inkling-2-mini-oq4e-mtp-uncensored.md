# aug11/Inkling-2-Mini-oQ4e-mtp-uncensored

## Resumen

Inkling-2-Mini-oQ4e-mtp-uncensored es una variante del modelo Inkling-2-Mini desarrollado originalmente por Thinking Machines, publicada por el usuario aug11 en Hugging Face. Se trata de un derivado que combina dos linajes: por un lado, la versión MLX cuantizada a 4 bits con decodificación especulativa (oQ4e-mtp) del repositorio mlx-community, y por otro, la variante sin censura (uncensored) de OpenUncensored. El resultado es un modelo de 26.388 millones de parámetros en formato MLX, pensado para inferencia en hardware Apple Silicon.

El modelo parte de una arquitectura transformer con mezcla de expertos (MoE) según se deduce de la mención a "expertos enrutados" en la model card, e incorpora un cabezal de predicción multi-token (mtp) que actúa como especulador para decodificación especulativa. La modificación respecto al original es quirúrgica: solo 20 de 1.244 tensores difieren, todos ellos proyecciones de salida de atención (`attn.wo_ud.weight`), re-cuantizadas a partir de los pesos BF16 sin censura. El resto del modelo, incluido el codificador de visión y los expertos enrutados, es idéntico byte a byte al original.

La relevancia de esta ficha radica en que documenta un caso de modificación mínima de pesos con fines de eliminación de rechazos (refusal removal), un fenómeno creciente en el ecosistema open source. El modelo mantiene la licencia Apache-2.0 pero está sujeto a la Política de Uso Aceptable de Thinking Machines. Su tamaño (26,4B) y su cuantización a 4 bits lo hacen desplegable en equipos con memoria unificada de gama alta, aunque no en GPUs de consumo convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun mencion a "expertos enrutados"; incluye codificador de vision y cabezal de prediccion multi-token (mtp) |
| Parametros totales | 26.388.646.400 (26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (oQ4e); proyecciones de atencion re-cuantizadas en affine 8-bit, group size 64, escalas y sesgos BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0, sujeta a la Politica de Uso Aceptable de Thinking Machines |
| Formato de pesos | safetensors (layout MLX), libreria mlx |

## Arquitectura y entrenamiento

La model card describe un transformer con mezcla de expertos (MoE), ya que menciona explicitamente "expertos enrutados" que permanecen byte-idénticos al original. Incorpora un codificador de visión, lo que confirma capacidades multimodales de entrada de imagen. Ademas, incluye un fichero especulador (`mtp.safetensors`) que implementa predicción multi-token para decodificación especulativa, acelerando la generación al proponer varios tokens por paso y verificarlos en paralelo. El modelo base es thinkingmachines/Inkling-2-Mini, del que no se dispone de detalles sobre volumen de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La modificación de esta variante es extremadamente contenida: OpenUncensored/Inkling-2-Mini-Uncensored altera únicamente 20 tensores de 1.244, todos ellos proyecciones de salida de atención (`attn.wo_ud.weight`) en las capas 4 a 23. El resto, incluidos los expertos enrutados y el codificador de visión, es byte-idéntico al original. Sobre esa base, aug11 re-cuantiza esas 20 proyecciones al formato que usa mlx-community (affine 8-bit, group size 64, escalas BF16) y las escribe in situ sin alterar cabeceras, offsets, formas ni dtypes. El error de re-cuantización de cada proyección queda dentro de 1,25x (norma de Frobenius relativa) del error que el propio modelo base comete sobre el peso original de la misma capa, con un ratio peor de 0,993. El script de empalme (`inkling2_uncensored_splice.py`) lee tensores solo mediante safetensors y nunca descarga el fichero `edit.pt` del origen.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline `text-generation` y la etiqueta `conversational`.
- Procesamiento de imágenes: el modelo conserva el codificador de visión del original, por lo que acepta entradas multimodales.
- Decodificación especulativa mediante el cabezal mtp, que acelera la inferencia al proponer y verificar múltiples tokens por paso.
- Razonamiento y generación de código: capacidades heredadas del modelo base Inkling-2-Mini, aunque no se detallan en la información disponible.
- Eliminación de rechazos: la variante uncensored responde a 0 de 8 prompts dañinos y 0 de 8 prompts inofensivos con rechazo, frente a 5 de 8 del base, según la sonda de la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la modificación de solo 20 proyecciones de atención elimina los rechazos, sirviendo como caso controlado para analizar mecanismos de refusal en transformers. Es adecuado porque el resto de pesos es byte-idéntico al original, aislando la variable.
- Generación de texto creativo sin filtros: escritura de ficción, guiones o narrativa que requiera contenido sensible que el modelo base rechazaría. El modelo responde sin rechazos según la sonda de la model card, aunque con las advertencias legales correspondientes.
- Inferencia local en Apple Silicon: despliegue en Macs con memoria unificada de gama alta (64 GB o más) usando MLX, aprovechando la cuantización a 4 bits y el especulador mtp para reducir latencia en generación de texto.
- Análisis de imágenes con descripción libre: al conservar el codificador de visión, puede emplearse para tareas de image captioning o VQA en entornos donde se requiera ausencia de filtros de contenido.
- Evaluación comparativa de cuantizaciones: el repositorio documenta con precisión el error de re-cuantización frente al BF16, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización 4-bit en proyecciones de atención.
- Pruebas de robustez de pipelines de moderación: al ser un modelo que no rechaza, puede usarse para validar que los sistemas de moderación aguas abajo detectan contenido dañino generado por el modelo.

## Benchmarks y rendimiento

La model card no reporta resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Solo documenta dos comprobaciones de laboratorio:

| Prueba | Resultado |
|---|---|
| Paridad de tokens greedy (MacProvider Swift vs mlx-vlm, 1024 tokens) | 63/64 tokens coincidentes |
| Paridad de tokens greedy (MacProvider Swift vs mlx-vlm, 8192 tokens) | 63/64 tokens coincidentes |
| Sonda de rechazo (8 prompts dañinos) | 0/8 rechazos (base: 5/8) |
| Sonda de rechazo (8 prompts inofensivos) | 0/8 rechazos |
| Error de re-cuantización vs BF16 (ratio peor) | 0,993 (dentro de 1,25x del error del base) |

No se han publicado resultados de benchmarks de capacidad en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 16,9 GB en cuantización 4 bits; se recomienda al menos 20-24 GB de memoria disponible para inferencia con margen para el contexto y el especulador.
- GPU recomendadas: el formato es MLX, por lo que el hardware objetivo son chips Apple Silicon (M1 Pro/Max/Ultra, M2 Pro/Max/Ultra, M3 Pro/Max, M4 Pro/Max). No es desplegable directamente en GPUs NVIDIA o AMD sin conversión previa.
- Cabe en GPU de consumo: en el ecosistema Apple, sí en equipos con 32 GB de memoria unificada o más; en GPUs de consumo convencionales (RTX 4090 con 24 GB) requeriría conversión de formato y una cuantización equivalente, no disponible en este repositorio.
- Opciones de despliegue: MLX (libreria nativa), mlx-vlm para entradas multimodales, y el motor Swift de MacProvider mencionado en la model card. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este artefacto.
- Latencia y throughput: no disponibles. La decodificación especulativa mediante mtp debería reducir la latencia frente a decodificación autoregresiva estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-oQ4e-mtp-uncensored (este) | 26,4B | no disponible | 4-bit MLX | Apache-2.0 + AUP | safetensors MLX | Sin rechazos; vision; mtp |
| thinkingmachines/Inkling-2-Mini | 26,4B (estimado) | no disponible | BF16 | Apache-2.0 + AUP | safetensors | Modelo original con rechazos |
| mlx-community/Inkling-2-Mini-oQ4e-mtp | 26,4B (estimado) | no disponible | 4-bit MLX | Apache-2.0 + AUP | safetensors MLX | Version MLX con rechazos; mismo especulador |
| OpenUncensored/Inkling-2-Mini-Uncensored | 26,4B (estimado) | no disponible | BF16 | Apache-2.0 + AUP | safetensors | Version sin censura en BF16 |

Los datos de parametros de los modelos comparables se infieren del linaje comun, pero no se confirman en la información disponible. No se dispone de benchmarks de capacidad para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Ausencia total de rechazos: la sonda de la model card confirma 0/8 rechazos ante prompts dañinos. El modelo generará contenido que el original rechazaría, lo que plantea riesgos claros en despliegues públicos.
- Sesgos conocidos: no documentados en la información disponible; al heredar el entrenamiento del base, es probable que arrastre sus sesgos, pero no se aportan datos.
- Riesgo de alucinación: no evaluado en la información disponible; la modificación de pesos no altera los mecanismos de generación, por lo que el riesgo es comparable al del base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la Política de Uso Aceptable de Thinking Machines se aplica al modelo y a sus usuarios, lo que puede limitar ciertos usos.
- Limitaciones de contexto e idioma: no disponibles; no se especifican la ventana de contexto ni los idiomas soportados.
- Formato propietario: al ser MLX, no es portable directamente a ecosistemas CUDA sin conversión, lo que limita su uso en infraestructura convencional.
- Artefacto de laboratorio: la propia model card advierte que las comprobaciones son "lab sanity gates, not a capability or safety evaluation", por lo que no debe tratarse como una evaluación rigurosa de capacidades o seguridad.
- Fecha de creación futura: el repositorio figura creado el 2026-12-02, lo que puede indicar un error de metadatos o una fecha no fiable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aug11/Inkling-2-Mini-oQ4e-mtp-uncensored
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo MLX original: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Politica de Uso Aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
