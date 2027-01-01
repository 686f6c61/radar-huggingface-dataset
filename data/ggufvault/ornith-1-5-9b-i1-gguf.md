# ggufvault/Ornith-1.5-9B-i1-GGUF

## Resumen

Ornith-1.5-9B-i1-GGUF es una cuantización GGUF del modelo Ornith-1.5-9B, desarrollado por ornith-ai y cuantizado por ggufvault mediante cuantización ponderada con matriz de importancia (imatrix). El resultado son ficheros IQ4_XS listos para ejecutarse con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, orientados a despliegue local con un consumo de memoria reducido. El repositorio ocupa 6,2 GB y se distribuye bajo licencia MIT.

La arquitectura del modelo base es Qwen3_5ForConditionalGeneration, una transformer multimodal con plantilla de chat ChatML compatible con modo de razonamiento y con soporte de entrada de imagen y vídeo según la plantilla Jinja del tokenizer. El modelo declara 9,197 mil millones de parámetros según los metadatos del Hub, mientras que la model card indica 9,65B en la insignia del repositorio; la discrepancia probablemente se debe al alcance del recuento (embeddings y cabeceras incluidas o no).

La relevancia de esta publicación radica en que ofrece una alternativa cuantizada y compacta de un modelo conversacional de ~9B con capacidades de tool calling, pensamiento estructurado y multimodalidad, publicada en diciembre de 2026 y con 1.468 descargas en la fecha de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 9.197.093.888 (metadatos Hub); 9,65B segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix); el autor ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo ggufvault/Ornith-1.5-9B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, propia de la familia Qwen 3.5, con plantilla de chat ChatML e integración de etiquetas de razonamiento ("thinking-ready", sin especificar el mecanismo interno). Según la plantilla Jinja incluida en el GGUF, la arquitectura acepta contenido multimodal con marcadores `<|vision_start|>` y `<|vision_end|>` para imágenes y vídeos, aunque no se detalla en la información disponible el codificador visual empleado ni la resolución de entrada.

Esta publicación no documenta los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO). Sí se documenta el proceso de cuantización: se usó cuantización ponderada por importancia (imatrix) con el corpus de calibración `bartowski_v6`, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, lo que cubre chat multi-turno, tool calling, razonamiento matemático y código. El fichero `imatrix.dat` se incluye en el repositorio para reproducibilidad.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Tool calling y function calling mediante bloques `<tools>` y `<tool_call>` documentados en la model card.
- Modo de razonamiento ("thinking-ready"), con etiquetas think propias de la familia Qwen.
- Entrada multimodal de imagen y vídeo según los marcadores presentes en la plantilla Jinja (`<|image_pad|>`, `<|video_pad|>`).
- Capacidades de código y matemáticas inferidas del corpus de calibración y de los tags `image-text-to-text` y `conversational`.
- Despliegue en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con soporte de plantilla Jinja (`--jinja`).

No hay información en la model card sobre capacidades multilingües concretas, agentes multi-paso o tamaño de contexto efectivo.

## Casos de uso

- Asistente local en escritorio: con cuantización IQ4_XS y un repositorio de 6,2 GB, el modelo puede cargarse en hardware con 8-12 GB de VRAM/RAM y usarse en LM Studio o Jan como asistente conversacional privado sin conexión a servicios externos.
- Integración en pipelines de tool calling: el formato de llamada a funciones documentado permite conectarlo a agentes que invocan APIs REST (por ejemplo, consultas a bases de datos o gestores de tareas) enviando el esquema de herramientas en el bloque `<tools>`.
- Asistencia de programación offline: el corpus de calibración incluye instrucciones de Python; el modelo puede usarse con extensiones de llama.cpp u Ollama para autocompletado y generación de snippets sin enviar código a la nube.
- Razonamiento matemático guiado: el modo de pensamiento y la calibración con gsm8k lo hacen adecuado para resolución paso a paso de problemas aritméticos en aplicaciones educativas o validación de cálculos.
- Análisis de documentos con imágenes: la plantilla admite contenido multimodal; podría emplearse en extracción de información de capturas o diagramas pasando la imagen como contenido de usuario, siempre que el runtime empleado respalde el codificador visual de Qwen 3.5.
- Evaluación comparativa de cuantizaciones: la inclusión de `imatrix.dat` y los enlaces al repositorio de K-quants estándar permiten a investigadores medir la degradación de precisión entre IQ4_XS y Q8_0 sobre un mismo conjunto de pruebas.
- Prototipado de chatbots en Open WebUI: con 1.468 descargas y soporte de Ollama, es un candidato razonable para entornos de pruebas internos con presupuesto de GPU limitado.

## Benchmarks y rendimiento

La model card incluye una imagen (`ornith_9b_eval.png`) con resultados de evaluación del modelo base, pero no se ofrecen cifras textuales en la información disponible, por lo que no se pueden tabular sin riesgo de error. No se han publicado resultados numéricos de benchmarks verificables en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para IQ4_XS (~4-4,2 bits por peso efectivo): en torno a 5-6 GB para los pesos, más overhead de contexto KV según la longitud elegida; con 8 GB de VRAM es cómodo para contextos moderados.
- GPU de centro de datos: A100, H100 o L40S son sobredimensionadas para 9B en IQ4_XS; pueden ejecutar varias instancias en paralelo con vLLM (si existe soporte de la arquitectura) o llama.cpp server.
- GPU de consumo: cabe en RTX 4070 Super, RTX 4080 y RTX 4090 con holgura; también en RTX 3060 de 12 GB. En RTX 3060 de 8 GB el margen es ajustado si se usa contexto largo.
- CPU/RAM: el modelo puede ejecutarse íntegramente en CPU con llama.cpp dado su tamaño; la cuantización IQ4_XS reduce el ancho de banda de memoria necesario.
- Opciones de despliegue: llama.cpp (con `--jinja`), Ollama, LM Studio, Jan, Open WebUI; el formato GGUF es compatible con los cuatro.
- Latencia y throughput: no disponibles; no se aportan medidas en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Ornith-1.5-9B-i1-GGUF (IQ4_XS) | ~9,2-9,65B | no disponible | MIT | GGUF | iMatrix, calibración híbrida chat/tool/código/CoT |
| ggufvault/Ornith-1.5-9B-GGUF (K-quants) | ~9,2-9,65B | no disponible | MIT | GGUF | Mismo modelo base, cuantización estática Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| ornith-ai/Ornith-1.5-9B (base) | ~9,2-9,65B | no disponible | MIT | safetensors | Pesos originales sin cuantizar, plantilla ChatML y multimodalidad documentada |

No se dispone de datos de rendimiento comparado entre estas variantes ni frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización IQ4_XS introduce pérdida de precisión respecto a los pesos originales; no se documenta la degradación medida en cada benchmark.
- Sesgos conocidos: no documentados en la model card; al no especificarse la composición del entrenamiento del modelo base, no se puede evaluar el sesgo más allá del corpus de calibración.
- Riesgo de alucinación: típico de modelos de ~9B en tareas abiertas; no hay evaluación documentada para esta cuantización.
- Idiomas soportados no disponibles: no conviene asumir cobertura multilingüe sin verificación empírica.
- Longitud de contexto no disponible: no es posible planificar casos de uso con contexto largo sin consultar al modelo base.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar los términos del modelo base ornith-ai/Ornith-1.5-9B por si incluyesen condiciones adicionales.
- La arquitectura Qwen3_5ForConditionalGeneration puede no estar soportada por versiones antiguas de llama.cpp/Ollama; es necesario usar builds recientes.
- Las capacidades de imagen y vídeo dependen del runtime: llama.cpp puede no soportar el codificador visual integrado en todos los formatos GGUF; es necesario validar el soporte multimodal antes de producción.
- La discrepancia entre parámetros (9,197B en metadatos frente a 9,65B en la model card) no está explicada por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Ornith-1.5-9B-i1-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Cuantizaciones K-quants del mismo modelo: https://huggingface.co/ggufvault/Ornith-1.5-9B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero imatrix: https://huggingface.co/ggufvault/Ornith-1.5-9B-i1-GGUF/resolve/main/imatrix.dat
- Imagen de benchmarks del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/resolve/main/assets/ornith_9b_eval.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibración citados: https://huggingface.co/datasets/teknium/OpenHermes-2.5, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
