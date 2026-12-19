# amthe/hexadragon-qwen4-35b-a3b-chiseled

## Resumen

hexadragon-qwen4-35b-a3b-chiseled es una cuantizacion GGUF publicada por el usuario amthe sobre el modelo base WarCollarIndustries/Qwen4-35B-A3B-Chiseled, un modelo de tipo mixture-of-experts (MoE) de la familia Qwen4 con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (la nomenclatura A3B indica ese regimen de activacion). El modelo es multimodal: la pipeline declarada es image-text-to-text, por lo que acepta imagenes y texto como entrada y genera texto como salida.

La relevancia de esta publicacion radica en que ofrece el modelo en formato GGUF/GGML cuantizado (con variantes q4_k, q8_0 e iq4_nl) y con soporte declarado para multi-token prediction (MTP), orientado a inferencia local en dispositivos ARM64 con chips Snapdragon. Esto lo situa en el nicho de modelos MoE de gran tamano total pero bajo coste de activacion, pensados para ejecutarse en hardware de consumo o en el borde en lugar de en clusters de GPU.

La ficha se basa unicamente en los metadatos disponibles en la pagina de Hugging Face; la model card no aporta detalles sobre datos de entrenamiento, benchmarks ni condiciones de licencia mas alla de la etiqueta apache-2.0 incluida en los tags.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con multi-token prediction (MTP); multimodal image-text-to-text |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B), segun la nomenclatura A3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4_k, q8_0, iq4_nl (formato GGUF/GGML) |
| Idiomas soportados | Ingles (en) y chino (zh), segun los tags |
| Licencia | Apache 2.0 (segun el tag license:apache-2.0); el campo de licencia de la ficha figura como no disponible |
| Formato de pesos | GGUF / GGML cuantizado |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 35B de parametros totales y unos 3B activos por token, lo que reduce de forma sustancial el coste computacional por token en comparacion con un modelo denso de 35B. Los tags indican soporte de multi-token prediction (MTP), una tecnica que permite predecir varios tokens por paso de decodificacion y que suele emplearse para acelerar la inferencia y como base para decodificacion especulativa. La pipeline image-text-to-text confirma que el modelo incorpora un codificador visual y puede procesar imagenes junto con instrucciones textuales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales del modelo base. Esta publicacion concreta es una cuantizacion posterior (finetune/quantized) del modelo WarCollarIndustries/Qwen4-35B-A3B-Chiseled, no un entrenamiento desde cero, y no se documentan los detalles del proceso de cuantizacion ni la calibracion empleada para las variantes q4_k, q8_0 e iq4_nl.

## Capacidades

- Generacion de texto y razonamiento multi-turno.
- Procesamiento multimodal: entrada de imagenes y texto (image-text-to-text), con descripcion, analisis y respuesta sobre imagenes.
- Capacidad multilingue limitada a ingles y chino segun los tags.
- Soporte de multi-token prediction (MTP), que puede habilitar decodificacion especulativa y mayor throughput.
- Ejecucion en dispositivos ARM64 con Snapdragon, orientada a inferencia local on-device.
- No se documenta explicitamente soporte de tool calling, function calling ni uso como agente; no disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think; no disponible.

## Casos de uso

- Inferencia local en moviles y dispositivos ARM64: gracias a las cuantizaciones GGUF (q4_k, iq4_nl) y a los 3B parametros activos, el modelo puede ejecutarse en dispositivos Snapdragon con memoria limitada, permitiendo asistentes locales sin conexion.
- Analisis de imagenes en el borde: la pipeline image-text-to-text permite describir capturas, leer documentos escaneados o responder preguntas sobre fotos directamente en el dispositivo, sin enviar datos a la nube.
- Asistente multimodal en escritorio: con la variante q8_0 y llama.cpp u Ollama, puede usarse como asistente local que combina consultas de texto e imagen en un portatil con GPU de consumo.
- Prototipado de aplicaciones de vision-lenguaje: los desarrolladores pueden integrar el modelo en pipelines de image-text-to-text para tareas como etiquetado de imagenes, generacion de descripciones o QA visual.
- Traduccion y generacion bilingue ingles-chino: el soporte declarado de en y zh lo hace adecuado para flujos de traduccion o atencion bilingue en entornos locales.
- Evaluacion de arquitecturas MoE con MTP: investigadores pueden usar las distintas cuantizaciones para medir el impacto de q4_k frente a q8_0 en calidad y velocidad, y probar decodificacion especulativa con multi-token prediction.
- Despliegue en entornos con restricciones de privacidad: al ser un modelo ejecutable localmente, encaja en escenarios donde los datos no pueden salir del dispositivo, como documentacion medica o legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa, un MoE de 35B en q4_k ocuparia del orden de 20 GB de memoria, y en q8_0 del orden de 35 GB, aunque solo se activan unos 3B parametros por token.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo en q4_k requeriria GPUs con 24 GB o mas (RTX 4090, A6000) o repartirse entre varias; en q8_0 seria necesario hardware de 40-80 GB (A100 40/80 GB, H100).
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con la cuantizacion q4_k, aunque no hay confirmacion oficial.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF/GGML; el tag arm64/snapdragon sugiere soporte para inferencia en dispositivos ARM. No se menciona vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hexadragon-qwen4-35b-a3b-chiseled | 35B totales / ~3B activos | No disponible | Apache 2.0 (tag) | GGUF/GGML | Cuantizacion multimodal MoE con MTP |
| Modelo base Qwen4-35B-A3B-Chiseled | 35B totales / ~3B activos | No disponible | No disponible | No disponible | Origen de esta cuantizacion |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria (MoE multimodal de ~35B) sin inventar datos.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al estar entrenado principalmente en ingles y chino, el rendimiento en castellano puede ser inferior.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimarlo.
- La cuantizacion q4_k e iq4_nl introduce perdida de precision respecto al modelo base; la degradacion de calidad no esta medida.
- La licencia aparece como Apache 2.0 en los tags pero el campo de licencia de la ficha figura como no disponible; conviene verificar las condiciones antes de un uso comercial.
- El modelo base es de terceros (WarCollarIndustries) y no se detallan sus restricciones de uso.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en produccion.
- La longitud de contexto no esta disponible, lo que impide planificar tareas de contexto largo.
- La publicacion tiene 0 descargas y 0 likes, sin evidencia de validacion por la comunidad; debe tratarse como un artefacto no contrastado.
- El soporte ARM64/Snapdragon se declara en los tags pero no se aportan instrucciones ni mediciones de rendimiento.

## Enlaces

- Pagina en Hugging Face: https://huggingface.co/amthe/hexadragon-qwen4-35b-a3b-chiseled
- Modelo base: WarCollarIndustries/Qwen4-35B-A3B-Chiseled (referenciado en los tags; no se proporciona URL directa)
