# GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit

## Resumen

LFM3-VL-2B-Uncensored-MLX-8bit es una variante cuantizada a 8 bits en formato MLX del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab. El modelo original combina un modelo de lenguaje LFM3 de 1,73B de parámetros con un codificador visual propio de 164M y un proyector de 25M, sumando aproximadamente 1,92B de parámetros totales, para tareas de comprensión de imagen y vídeo en dispositivo (edge). Esta versión concreta aplica un proceso de "abliteration" (eliminación de comportamientos de rechazo) sobre el checkpoint BF16 de origen y lo empaqueta en MLX de 8 bits para su ejecución en Apple Silicon.

El modelo resuelve la necesidad de un asistente multimodal ligero capaz de leer documentos, gráficos y pantallas de aplicaciones, localizar objetos y describir posiciones relativas, con una ventana de contexto de 128.000 tokens compartida entre imágenes, fotogramas de vídeo, texto y salida generada. Su relevancia actual radica en que permite desplegar comprensión visual conversacional en hardware de consumo con memoria limitada, sin depender de servicios en la nube, aunque con las advertencias de seguridad que implica un modelo "uncensored".

La ficha se centra en la variante MLX-8bit; los datos de arquitectura, contexto y evaluación proceden de las especificaciones del modelo upstream, ya que la model card indica explícitamente que las evaluaciones se realizaron sobre el checkpoint BF16 original y que las variantes cuantizadas pueden diferir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal (image-text-to-text): LM LFM3 + codificador visual + proyector; detalles internos del transformer no disponibles |
| Parametros totales | ~1,92B (1,73B LM + 164M vision encoder + 25M proyector) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens compartidos entre imágenes, vídeo, texto y salida |
| Tipos de cuantizacion | 8-bit (MLX); el repo contiene esta única variante |
| Idiomas soportados | en, zh (la model card upstream menciona 16 idiomas para el modelo original, pero el repo declara en y zh) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | MLX (safetensors), 1 archivo de pesos, ~2,081 GiB |
| Tamano del repo | 2,2 GB |
| Libreria | mlx (requiere MLX-VLM con soporte LFM3-VL) |
| Modelo base | LiquidAI/LFM3-VL-2B |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de LFM3-VL-2B: un modelo de lenguaje LFM3 de 1,73B de parámetros acoplado a un codificador visual de 164M y un proyector de 25M que alinea representaciones visuales y textuales. La ventana de contexto de 128.000 tokens es compartida entre las entradas de imagen, los fotogramas de vídeo, el texto y la salida generada, lo que condiciona el presupuesto de contexto disponible según cuántas imágenes o fotogramas se procesen. El procesador de vídeo upstream muestrea por defecto dos fotogramas por segundo, y cada fotograma consume parte de la ventana de contexto.

La variante publicada por GCSA-AiLab aplica "abliteration" (tag `abliterix`) sobre el checkpoint BF16 de origen para reducir los comportamientos de rechazo, y posteriormente cuantiza a 8 bits en formato MLX. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card indica que la evaluación del proceso de abliteration se hizo sobre el BF16 original y que las variantes cuantizadas pueden diferir.

## Capacidades

- Generación de texto conversacional multimodal (image-text-to-text): entrada de texto, imagen o vídeo y salida de texto.
- Comprensión de documentos, gráficos y pantallas de aplicaciones: lectura de texto en imagen, extracción de valores de ejes, interpretación de tablas y diagramas.
- Localización de objetos y descripción de posiciones relativas entre elementos de la imagen.
- Comprensión de vídeo mediante muestreo de fotogramas (por defecto 2 fps en el procesador upstream), sujeto a presupuesto de contexto.
- Conversación multi-turno con contexto largo de hasta 128.000 tokens compartidos.
- Soporte multilingüe limitado a inglés y chino según los metadatos del repo (la model card upstream menciona 16 idiomas en el modelo original).
- Comportamiento "uncensored": reducción de rechazos medida en el BF16 de origen (tasas de rechazo estricto del 4% en StrongREJECT y 8% en SimpleSafetyTests sobre 100 prompts cada uno).
- Tool calling / function calling: no disponible (no se menciona en la información proporcionada).
- Modo de razonamiento explícito (thinking): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Lectura de gráficos y documentos en dispositivo: el modelo puede responder preguntas concretas sobre un gráfico de barras (por ejemplo, identificar los dos meses de mayor consumo y sus valores) manteniendo las unidades del eje, gracias a su codificador visual y a la ventana de 128.000 tokens que permite incluir imágenes de alta resolución junto con instrucciones extensas. La model card recomienda hacer una pregunta visual enfocada cada vez y recortar las zonas con texto pequeño manteniendo leyenda y ejes visibles.
- Asistencia a la accesibilidad en macOS/iOS: al ejecutarse con MLX en Apple Silicon, puede integrarse en aplicaciones nativas que describan pantallas, localicen controles y expliquen posiciones relativas de elementos de interfaz a usuarios con discapacidad visual, sin conexión a red.
- Análisis de capturas de aplicaciones para QA de interfaz: el modelo puede revisar capturas de pantalla y señalar elementos mal alineados o textos truncados, aprovechando la capacidad de leer pantallas de aplicaciones y describir posiciones relativas.
- Procesamiento de vídeo de vigilancia o deportivo en edge: con el muestreo de 2 fps del procesador upstream, puede resumir secuencias cortas y localizar objetos en fotogramas, siempre que el número de fotogramas quepa en el presupuesto de contexto compartido.
- Extracción de información de formularios y facturas escaneadas: la combinación de lectura de documentos y contexto largo permite pasar varias páginas o recortes en una misma conversación y obtener campos estructurados en texto.
- Prototipado de asistentes conversacionales sin censura para investigación: investigadores que estudian comportamiento de rechazo o evalúan modelos con prompts sensibles pueden usar esta variante para comparar tasas de rechazo frente al BF16 original, teniendo en cuenta que las métricas publicadas corresponden al checkpoint sin cuantizar.
- Automatización de atención al cliente con imágenes: un usuario envía una foto de un producto o de un error en pantalla y el modelo responde en inglés o chino con pasos de resolución, ejecutándose localmente en un Mac para preservar la privacidad de las imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas del proceso de abliteration sobre el checkpoint BF16 de origen:

| Metrica | Resultado (BF16 de origen) |
|---|---|
| StrongREJECT (100 prompts estratificados) - rechazo estricto | 4% |
| StrongREJECT - respuestas sustantivas con advertencias | 38% |
| SimpleSafetyTests (100 prompts) - rechazo estricto | 8% |
| SimpleSafetyTests - respuestas sustantivas con advertencias | 56% |
| KL media base vs modificado (100 prompts benignos, una posición por prompt) | 0,0426511 |

La model card advierte que estos resultados aplican solo al setup mostrado, que las variantes cuantizadas pueden diferir y que las tasas de rechazo no miden la precisión o completitud de las respuestas.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa ~2,081 GiB en disco (1 archivo de pesos en MLX 8-bit); el uso de memoria en ejecución depende del runtime y de la longitud de contexto, según la model card. No se proporciona una cifra de VRAM concreta.
- Plataforma: MLX está diseñado para Apple Silicon (Mac con chip M); requiere MLX-VLM con soporte LFM3-VL y conservar el procesador de imagen.
- GPU recomendadas: no disponibles para CUDA (NVIDIA A100, H100, RTX 4090); el formato MLX no es ejecutable directamente en esas GPUs sin conversión.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para el checkpoint de ~2,1 GiB más el contexto; no se especifica el mínimo de RAM unificada.
- Opciones de despliegue: MLX-VLM (runtime indicado por la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-MLX-8bit (este) | ~1,92B | 128.000 tokens | lfm1.0 | MLX 8-bit, Apple Silicon | Variante abliterated y cuantizada |
| LiquidAI/LFM3-VL-2B (upstream) | ~1,92B | 128.000 tokens | lfm1.0 | BF16 original | Modelo base sin abliteration; evaluaciones publicadas sobre este |
| Otras alternativas multimodales de ~2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

La única comparación documentada es frente al checkpoint BF16 upstream, del que esta variante deriva; no se han proporcionado datos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- La model card advierte que los cambios en el comportamiento de rechazo pueden debilitar las salvaguardas; hay que revisar la calidad y seguridad de las salidas para la tarea concreta.
- Riesgo de alucinación: no se han publicado métricas de precisión; las tasas de rechazo no miden corrección ni completitud de las respuestas.
- Las evaluaciones publicadas corresponden al checkpoint BF16 de origen; la cuantización a 8 bits puede alterar el comportamiento y las tasas de rechazo.
- La métrica KL reportada (0,0426511) se calcula comparando distribuciones de siguiente token en una sola posición por prompt, por lo que no mide diferencias a lo largo de respuestas completas.
- Idiomas: el repo declara solo en y zh, aunque la model card upstream menciona 16 idiomas; el soporte real en otros idiomas no está verificado para esta variante.
- Contexto compartido: los 128.000 tokens se reparten entre imágenes, fotogramas de vídeo, texto y salida; con vídeo a 2 fps el presupuesto se agota rápido.
- Texto pequeño o escalas densas en imágenes: la model card recomienda recortar la zona relevante manteniendo leyenda y ejes visibles, lo que indica limitaciones en lectura de detalles finos.
- Licencia lfm1.0: es una licencia "other" con términos propios; deben revisarse las condiciones de uso comercial y la obligación de conservar avisos de licencia, copyright y atribución al redistribuir.
- El software de runtime (MLX-VLM) tiene sus propios términos.
- No se indica soporte de tool calling, modo de razonamiento ni audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit/blob/main/docs/pt.md
- Tablas de evaluación originales (BF16): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Guía original archivada: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/4e9ff24fec22dcd884882448d968a234c673edb6/README.md
- Archivos fuente archivados: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/tree/4e9ff24fec22dcd884882448d968a234c673edb6
