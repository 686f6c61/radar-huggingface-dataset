# ggufvault/Phi-4-reasoning-vision-15B-GGUF

## Resumen

Phi-4-reasoning-vision-15B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal Phi-4-reasoning-vision-15B de Microsoft, publicada por el usuario ggufvault. Se trata de un modelo vision-language de 15.120 millones de parámetros (14.659.507.200 pesos en los metadatos del Hub) con arquitectura Phi4ForCausalLMV, también denominada phi4-siglip, que combina un codificador visual SigLIP con un decodificador de lenguaje tipo transformer y una ventana de contexto máxima de 32.768 tokens.

El modelo resuelve tareas de razonamiento multimodal: interpretación de imágenes, OCR, análisis de gráficos, matemáticas sobre figuras y grounding de interfaz gráfica (GUI grounding) para automatización de computer-use. Su relevancia actual radica en que ofrece capacidades de razonamiento con etiquetas think (chain-of-thought) en un tamaño de 15B que puede ejecutarse localmente mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, algo poco habitual en modelos visión-lenguaje de este nivel.

La ficha se centra en el repositorio GGUF, que redistribuye los pesos del modelo base de Microsoft bajo licencia MIT. Los datos de benchmarks proceden del modelo base original y no reflejan necesariamente el rendimiento tras la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi4ForCausalLMV (phi4-siglip), transformer multimodal con codificador visual SigLIP |
| Parametros totales | 15,12B (14.659.507.200 pesos según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0 estático (K-Quants de llama.cpp) con fichero mmproj para la torre visual |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base original) |
| Pipeline | image-text-to-text |
| Plantilla de chat | ChatML embebida en tokenizer.chat_template (formato Qwen / thinking-ready) |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Parámetros de muestreo por defecto | temperature=0.8, top_p=0.95 |
| Tamaño del repositorio | 16,2 GB |
| Runtime recomendado | llama.cpp, Ollama, LM Studio, Jan, Open WebUI |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Phi4ForCausalLMV, una variante multimodal de la familia Phi-4 que acopla un codificador visual SigLIP (de ahí el alias phi4-siglip) a un decodificador de lenguaje transformer de aproximadamente 15B parámetros. La ventana de contexto alcanza los 32.768 tokens, lo que permite procesar varias imágenes y conversaciones multi-turno extensas en una misma sesión. El modelo admite un modo de razonamiento con etiquetas think que genera cadenas de pensamiento antes de la respuesta final, y puede forzarse el modo sin razonamiento (force nothink) para reducir latencia.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; estos datos no están disponibles en la información proporcionada. La model card del repositorio GGUF sí detalla el proceso de cuantización: se empleó un corpus de calibración denominado vlm_multimodal (mezcla de VLM OCR/GUI/Chart Probes, Bartowski v5 y teknium/OpenHermes-2.5) con 40 chunks de 512 tokens, aproximadamente 20.480 tokens de calibración, orientado a preservar el rendimiento en OCR, análisis de gráficos y grounding de coordenadas. La cuantización se realizó con llama.cpp en modalidad estática Q8_0, incluyendo un fichero mmproj separado para el proyector multimodal.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes y texto combinados.
- Modo de razonamiento con etiquetas think (chain-of-thought) activable o desactivable.
- Comprensión visual: descripción de imágenes, respuesta a preguntas visuales, interpretación de diagramas científicos (AI2D).
- OCR y extracción de texto en imágenes, con buen rendimiento en OCRBench (76 en el modelo base).
- Análisis de gráficos y tablas (ChartQA, 83,3 en el modelo base).
- Razonamiento matemático sobre figuras (MathVista, MathVision, MathVerse).
- GUI grounding y computer-use: localización de elementos de interfaz por coordenadas (ScreenSpot-V2, 88,2 en el modelo base).
- Conversación multi-turno con plantilla ChatML embebida.
- Soporte de imágenes en pipeline image-text-to-text.
- Capacidad multilingüe limitada: el modelo está etiquetado únicamente para inglés.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta soporte de audio.

## Casos de uso

- Automatización de interfaces gráficas (computer-use): el modelo puede recibir capturas de pantalla y devolver coordenadas de elementos interactivos gracias a su entrenamiento en ScreenSpot-V2 (88,2), lo que permite construir agentes que operan aplicaciones de escritorio o web sin API.
- Digitalización y extracción de documentos: con OCRBench en 76 y contexto de 32K tokens, es adecuado para procesar documentos escaneados, facturas o formularios, extrayendo texto estructurado y respondiendo preguntas sobre el contenido.
- Análisis de gráficos financieros o científicos: ChartQA de 83,3 lo hace útil para interpretar gráficas de barras, líneas o dispersión y responder preguntas cuantitativas sobre tendencias y valores.
- Tutoría educativa en ciencias y matemáticas: los benchmarks AI2D (84,8) y MathVista (75,2) indican capacidad para explicar diagramas científicos y resolver problemas matemáticos ilustrados paso a paso con el modo thinking.
- Asistente de accesibilidad visual: descripción de imágenes en tiempo real para usuarios con discapacidad visual, aprovechando la ventana de 32K para mantener contexto de conversación prolongado.
- Verificación de calidad en líneas de producción: inspección visual automatizada de piezas o etiquetas mediante preguntas específicas sobre defectos o texto impreso, desplegable localmente con llama.cpp sin enviar imágenes a la nube.
- Agente RPA con razonamiento multi-paso: combinando el modo thinking con GUI grounding, el modelo puede planificar secuencias de clics y verificar el estado de la pantalla tras cada acción.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base microsoft/Phi-4-reasoning-vision-15B antes de la cuantización, según los datos publicados en la model card del repositorio GGUF. No hay mediciones específicas del rendimiento tras la cuantización Q8_0.

| Benchmark | Phi-4-reasoning-vision-15B | Force nothink | Kimi-VL-A3B-Instruct | gemma-3-12b-it | Qwen3-VL-8B-Instruct-32K | Qwen3-VL-32B-Instruct-32K |
|---|---:|---:|---:|---:|---:|---:|
| AI2D_TEST | 84,8 | 84,7 | 84,6 | 80,4 | 83,0 | 85,0 |
| ChartQA_TEST | 83,3 | 76,5 | 87,0 | 39,0 | 83,2 | 84,0 |
| HallusionBench | 64,4 | 63,1 | 65,2 | 65,3 | 74,1 | 74,9 |
| MathVerse_MINI | 44,9 | 43,8 | 41,7 | 29,8 | 57,4 | 64,2 |
| MathVision_MINI | 36,2 | 34,2 | 28,3 | 31,9 | 50,0 | 60,5 |
| MathVista_MINI | 75,2 | 68,7 | 67,1 | 57,4 | 76,4 | 81,8 |
| MMMU_VAL | 54,3 | 52,0 | 52,0 | 50,0 | 64,6 | 70,6 |
| MMStar | 64,5 | 63,3 | 60,0 | 59,4 | 69,9 | 74,3 |
| OCRBench | 76,0 | 75,6 | 86,5 | 75,3 | 90,0 | 88,5 |
| ScreenSpot_v2 | 88,2 | 88,3 | 89,8 | 3,5 | 91,5 | 93,9 |

En modo thinking forzado, Phi-4-reasoning-vision-15B obtiene 79,7 en AI2D, 82,9 en ChartQA, 63,9 en HallusionBench, 53,1 en MathVerse_MINI, 36,2 en MathVision_MINI, 74,1 en MathVista_MINI, 55,0 en MMMU_VAL, 63,9 en MMStar, 73,7 en OCRBench y 88,1 en ScreenSpot_v2. En general, el modelo destaca en ChartQA y ScreenSpot_v2 frente a alternativas de tamaño similar, mientras queda por detrás de los Qwen3-VL en benchmarks de razonamiento matemático y MMMU.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q8_0 (aproximadamente 8 bits por peso), el modelo necesita en torno a 16 GB para los pesos del decodificador más el proyector visual (mmproj) y la caché KV. Con contexto de 32K completo, la caché KV añade varios GB adicionales según el número de capas y la precisión de la caché.
- GPU recomendadas: para Q8_0 con contexto largo se recomiendan GPU con 24 GB o más de VRAM (RTX 4090, RTX A6000, L40S, A100 40GB, H100). En GPU de 16 GB (RTX 4080, RTX 4060 Ti 16GB) puede caber con contexto reducido o descargando capas parcialmente a CPU.
- GPU de consumo: sí es desplegable en GPU de consumo de gama alta; en tarjetas de 12 GB o menos habría que recurrir a cuantizaciones menores no incluidas en este repositorio (solo se publica Q8_0) o a offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según indica la model card. Requiere cargar el fichero mmproj junto al GGUF principal para habilitar la entrada de imágenes.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser Q8_0 y 15B, se espera una velocidad de generación moderada en GPU de consumo (del orden de decenas de tokens por segundo), pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Puntos fuertes relativos |
|---|---|---|---|---|---|
| Phi-4-reasoning-vision-15B (base) | 15,12B | 32K | MIT | Hugging Face (microsoft) | ChartQA 83,3, ScreenSpot-V2 88,2, AI2D 84,8 |
| Phi-4-reasoning-vision-15B-GGUF (este) | 15,12B | 32K | MIT | Hugging Face (ggufvault) | Mismas capacidades en formato GGUF para ejecución local |
| Kimi-VL-A3B-Instruct | ~3B activos (MoE) | no disponible en la información | no disponible | Hugging Face | OCRBench 86,5, ChartQA 87,0; mejor OCR que Phi-4 |
| gemma-3-12b-it | 12B | no disponible en la información | no disponible | Hugging Face | OCRBench 75,3; muy débil en ScreenSpot-V2 (3,5) |
| Qwen3-VL-8B-Instruct (32K) | 8B | 32K | no disponible | Hugging Face | MMMU 64,6, MathVision 50,0; mejor razonamiento matemático que Phi-4 |

El modelo de este repositorio se posiciona como una alternativa de licencia MIT y despliegue local para tareas de visión con razonamiento, con ventaja clara en grounding de GUI y análisis de gráficos frente a gemma-3-12b-it y con desventajas en razonamiento matemático y MMMU frente a la familia Qwen3-VL.

## Limitaciones y advertencias

- Solo inglés: el modelo está etiquetado únicamente para en; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación en descripciones visuales y OCR, especialmente en imágenes de baja resolución o con texto manuscrito; HallusionBench de 64,4 indica margen de mejora en fidelidad visual.
- La cuantización Q8_0 puede degradar ligeramente el rendimiento respecto al modelo base en tareas sensibles a precisión (OCR fino, coordenadas exactas); no hay benchmarks publicados del GGUF cuantizado.
- El repositorio solo ofrece Q8_0: no hay cuantizaciones menores (Q4, Q5) para equipos con menos VRAM.
- Requiere cargar el fichero mmproj de forma explícita en llama.cpp/Ollama; sin él, la entrada de imágenes no funciona.
- Licencia MIT permite uso comercial, pero el modelo base es de Microsoft y conviene revisar sus términos originales por si hubiera condiciones adicionales no reflejadas en la etiqueta MIT del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del proceso de cuantización.
- El modo thinking incrementa la latencia y el consumo de tokens; para aplicaciones en tiempo real puede ser necesario usar force nothink.
- No se documenta soporte de tool calling ni function calling, lo que limita su integración directa en pipelines de agentes basados en herramientas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Phi-4-reasoning-vision-15B-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-vision-15B
- Linaje upstream Phi-4-reasoning: https://huggingface.co/microsoft/Phi-4-reasoning
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración citado: teknium/OpenHermes-2.5 (en Hugging Face)
