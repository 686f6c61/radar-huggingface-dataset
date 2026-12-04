# lesa80/Qwen4-35B-A3B-MLX-Q3

## Resumen

Qwen4-35B-A3B-MLX-Q3 es una cuantizacion de 3 bits en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba y adaptado para Apple Silicon por el usuario lesa80. El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text), disenado para tareas de razonamiento, generacion y comprension multimodal. Esta version cuantizada reduce el peso a 26,26 GiB manteniendo el codificador de vision en BF16, lo que la hace viable en equipos Apple con memoria unificada de gama alta.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo Apple (verificado en un M5 Max) mediante la libreria MLX y las herramientas MLX-VLM y vMLX. El modelo conserva los expertos MoE, los embeddings n-gram y la cabeza MTP (multi-token prediction) en BF16, lo que preserva capacidades de decodificacion especulativa. La licencia Apache 2.0 facilita su uso comercial, aunque la informacion publicada sobre el modelo base y sus benchmarks es muy limitada.

El identificador del modelo indica 35B de parametros totales en el nombre comercial, pero el recuento real de safetensors asciende a 55.964.637.075 parametros, una discrepancia habitual entre el nombre comercial y el peso real de los tensores. No se dispone de informacion sobre el numero de parametros activos por token ni sobre la longitud de contexto en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal con codificador de vision, embeddings n-gram y cabeza MTP |
| Parametros totales | 55.964.637.075 (segun safetensors); nombre comercial 35B-A3B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits affine (MLX); pesos de vision en BF16; cabeza MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 26,26 GiB en total |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con un codificador de vision integrado, lo que lo habilita para tareas image-text-to-text. La cuantizacion MLX-Q3 aplica cuantizacion affine de 3 bits a los pesos del transformer y de los expertos MoE, mientras que mantiene el codificador de vision y la cabeza MTP en BF16 para preservar la calidad de la senal visual y la decodificacion especulativa. Se conservan tambien los embeddings n-gram, un componente asociado a tecnicas de prediccion multi-token.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni sobre si el modelo base utilizo RLHF o DPO. La model card unicamente confirma que la inferencia de texto e imagen fue verificada en un Apple M5 Max con MLX-VLM 0.8.2 y vMLX 1.6.88, y que la decodificacion MTP requiere soporte en tiempo de ejecucion para la arquitectura `qwen4_moe`. No se documentan innovaciones adicionales como atencion lineal o decodificacion especulativa mas alla de la mencionada cabeza MTP.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de entradas de imagen y texto.
- Comprension de imagenes mediante el codificador de vision conservado en BF16.
- Procesamiento de conversaciones multi-turno (tag conversational).
- Decodificacion con prediccion multi-token (MTP) si el runtime lo soporta.
- Inferencia en Apple Silicon mediante MLX, MLX-VLM y vMLX.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Cobertura multilingue no disponible.

## Casos de uso

- Asistente multimodal local en Apple Silicon: el modelo puede procesar capturas de pantalla, fotografias o diagramas junto con instrucciones de texto en un Mac con memoria unificada suficiente, sin depender de la nube.
- Analisis de documentos con imagenes: extraccion de informacion de graficos, tablas escaneadas o figuras tecnicas combinando el codificador de vision con el razonamiento del modelo.
- Prototipado de aplicaciones image-text-to-text: desarrolladores que quieran validar pipelines multimodales en MLX antes de desplegar en servidores con GPU.
- Investigacion en cuantizacion: estudio del impacto de la cuantizacion affine de 3 bits en un MoE multimodal, comparando con el modelo base en BF16.
- Generacion asistida en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del equipo, lo que resulta adecuado para prototipos con informacion sensible.
- Educacion y demos interactivas: despliegue de un asistente visual en portatiles Apple para talleres o demostraciones sin infraestructura de servidor.
- Evaluacion de decodificacion MTP: experimentacion con la cabeza de prediccion multi-token para medir mejoras de latencia en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 26,26 GiB solo para los pesos; se necesita margen adicional para el contexto KV y overhead del runtime, por lo que se recomienda un minimo de 32 GiB de memoria unificada y preferiblemente 48-64 GiB para contextos largos.
- Hardware verificado: Apple M5 Max con MLX-VLM 0.8.2 y vMLX 1.6.88.
- GPU NVIDIA: no se documenta soporte; el formato MLX esta orientado a Apple Silicon. Para CUDA seria necesario convertir los pesos o usar el modelo base en otro formato.
- Cabe en GPU de consumo Apple de gama alta (M-series Max/Ultra); no se documenta compatibilidad con RTX 4090 ni otras GPU discretas.
- Opciones de despliegue: MLX, MLX-VLM, vMLX con el launcher de compatibilidad incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Q3 (este) | 55,96B reales (nombre 35B-A3B) | no disponible | Apache 2.0 | MLX safetensors 3 bits | Hugging Face |
| Qwen4-35B-A3B (base) | 35B-A3B (nominal) | no disponible | Apache 2.0 | safetensors BF16 | Hugging Face |
| Otras cuantizaciones MLX de Qwen4 | no disponible | no disponible | Apache 2.0 | MLX | no disponible |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion de 3 bits puede degradar la calidad frente al modelo base en BF16, especialmente en tareas de razonamiento complejo y generacion de codigo.
- No se han publicado evaluaciones de sesgo, alucinacion ni robustez para este modelo ni para el base en la informacion disponible.
- La longitud de contexto y los idiomas soportados no estan documentados, lo que impide garantizar un comportamiento multilingue o contextos largos.
- El modelo esta empaquetado para MLX y Apple Silicon; no es directamente utilizable en CUDA, vLLM o llama.cpp sin conversion.
- La decodificacion MTP requiere soporte de runtime para `qwen4_moe`; sin el, se pierde la ventaja de latencia.
- El autor de la cuantizacion es un usuario independiente (lesa80), no el equipo Qwen; la calidad de la conversion no esta avalada oficialmente.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base y de los componentes de vision.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/lesa80/Qwen4-35B-A3B-MLX-Q3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Repositorio MLX-VLM: no disponible en la informacion proporcionada
- Repositorio vMLX: no disponible en la informacion proporcionada
