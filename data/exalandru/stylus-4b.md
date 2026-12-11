# exalandru/Stylus-4B

## Resumen

Stylus 4B es un modelo de lenguaje especializado en la reescritura de prompts para modelos generativos de imagen, vídeo, canción y música. Lo desarrolla exalandru y se distribuye como un fine-tune del modelo base google/gemma-4-E4B-it, sobre el que se ha ajustado para una única tarea: tomar una idea expresada en lenguaje natural, en cualquier idioma, junto con el nombre del modelo de destino y sus opciones, y devolver el prompt final con el formato exacto que ese modelo espera.

El modelo resuelve un problema concreto de los flujos de trabajo con generadores: cada modelo de imagen, vídeo o audio tiene su propia sintaxis (párrafo descriptivo, lista de etiquetas, JSON estructurado, caption, etc.) y los usuarios suelen escribir peticiones demasiado vagas o en un formato incompatible. Stylus actúa como capa intermedia que traduce esa intención a la sintaxis del destino, sin preámbulos ni explicaciones, y cubre 34 destinos distintos.

Aunque la model card lo presenta como un modelo de 4B parámetros, los pesos reales en safetensors suman 7.518.069.034 parámetros, lo que sugiere que el nombre comercial "4B" no refleja el total de parámetros almacenados (posiblemente por una arquitectura con parámetros compartidos o por el esquema de nomenclatura del modelo base). El repositorio ocupa 15,1 GB en BF16 y se distribuye bajo licencia Apache 2.0, con variantes GGUF y MLX para despliegue local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de google/gemma-4-E4B-it) |
| Parámetros totales | 7.518.069.034 (según safetensors) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (referencia); GGUF y MLX (oQ8e, oQ6e, oQ5e) en repositorios derivados |
| Idiomas soportados | no disponible (la model card indica "cualquier idioma de entrada") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento

Stylus es un fine-tune supervisado del modelo google/gemma-4-E4B-it, un transformer de la familia Gemma 4. La model card no detalla la composición del dataset de ajuste, el número de tokens utilizados, ni si se emplearon técnicas de RLHF o DPO; tampoco especifica si el entrenamiento se centró exclusivamente en pares de instrucción-respuesta para reescritura de prompts. La información disponible se limita a la relación de fine-tune con el modelo base y a la tarea objetivo.

La innovación principal no es arquitectónica sino de especialización: el modelo está ajustado para emitir únicamente el prompt final, sin texto adicional, y para reconocer 34 destinos distintos agrupados en cuatro categorías (imagen en prosa, imagen en etiquetas, imagen en JSON, vídeo, canción y música). La model card recomienda desactivar el modo de razonamiento (thinking off), usar temperatura 0,2, top_p 0,95 y top_k 64, y aplicar una penalización de repetición de 1,1 sobre los últimos 64 tokens solo para el destino `anima`.

## Capacidades

- Reescritura de prompts para 34 modelos de destino de imagen, vídeo, canción y música, con reglas de formato específicas por destino.
- Acepta entradas en cualquier idioma y produce el prompt en el formato que espera el modelo de destino.
- Salida limpia: devuelve solo el prompt, sin preámbulo, explicación ni advertencias.
- Soporta formatos de salida variados: párrafo descriptivo, lista de etiquetas, caption estructurado y JSON.
- Interpreta opciones por destino (por ejemplo, duración del clip en vídeo, `sung`/`instrumental` en música, tempo y tonalidad en MiniMax Music 3).
- Responde preguntas sobre sí mismo y sobre la Quantum Suite cuando la petición no incluye una línea `Target:`.
- Integración con las aplicaciones Quantum Image Studio y Quantum Music Composer como reescritor de prompts.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio de entrada ni matemáticas avanzadas.

## Casos de uso

- Generación de imágenes con modelos de prosa: el usuario escribe una idea breve y Stylus la expande al párrafo descriptivo detallado que esperan destinos como `krea-2`, `flux-3-klein`, `midjourney` o `gpt-image`, incluyendo composición, iluminación, paleta y profundidad de campo.
- Generación de imágenes con modelos de etiquetas o JSON: para destinos como `anima` (etiquetas) o `qwen-image-2.1`, `ideogram-4` y `fibo-2` (JSON), Stylus produce la estructura exacta que el modelo de destino requiere, evitando errores de formato que romperían la generación.
- Creación de vídeo con parámetros de duración: con destinos como `veo`, `kling`, `wan` o `ltx`, el usuario indica la duración del clip y Stylus redacta el prompt respetando esa restricción, lo que resulta útil en pipelines de generación de vídeo por lotes.
- Composición musical y de canciones: para `suno`, `udio`, `ace-step-1.5` o `stable-audio-3`, Stylus transforma una descripción vaga en un prompt que especifica instrumentación, género, estado de ánimo y si la pieza es cantada o instrumental.
- Integración en aplicaciones de escritorio: las apps Quantum Image Studio y Quantum Music Composer lo usan como reescritor integrado, de modo que el usuario final no necesita conocer la sintaxis de cada modelo de destino.
- Despliegue local en portátil: al ser un modelo pequeño con variantes GGUF y MLX, puede ejecutarse en LM Studio, Ollama, llama.cpp u oMLX en Windows, Linux y macOS, lo que permite reescribir prompts sin depender de servicios en la nube.
- Automatización de pipelines de generación: al devolver solo el prompt y aceptar una API compatible con OpenAI, puede insertarse como paso previo en flujos automatizados que alimentan generadores de imagen, vídeo o audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, un modelo de ~7.500 millones de parámetros en BF16 requiere aproximadamente 15 GB solo para los pesos; las variantes GGUF y MLX cuantizadas (oQ8e, oQ6e, oQ5e) reducen ese requisito de forma proporcional.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB en BF16) y en GPUs profesionales tipo A100 o H100 para despliegues concurrentes.
- Cabe en GPU de consumo: sí, especialmente en las variantes cuantizadas GGUF y MLX, según indica la model card ("runs on a laptop").
- Opciones de despliegue: transformers (BF16), llama.cpp, LM Studio, Ollama, oMLX en Mac, y cualquier servidor local con API compatible con OpenAI.
- Latencia y throughput: no disponibles.
- Presupuesto de tokens recomendado por destino: 700 para prosa y etiquetas de imagen, 1.800 para destinos JSON, 1.100 para vídeo, 1.400 para música y canciones.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparativas con alternativas de reescritura de prompts ni con otros fine-tunes de Gemma 4. Se indica "no disponible".

## Limitaciones y advertencias

- El modelo está especializado en reescritura de prompts; fuera de esa tarea su utilidad es limitada y responde solo preguntas sobre sí mismo y la Quantum Suite.
- No se documentan sesgos conocidos, pero al derivar de un modelo base de propósito general puede heredar sesgos de este.
- Riesgo de alucinación: la model card advierte que con temperatura 1 (valor por defecto habitual en chat) el modelo "empieza a inventar detalles"; recomienda temperatura 0,2 o 0 para resultados deterministas.
- No escribe parámetros de generación (relación de aspecto, duración, semilla) dentro del prompt; el usuario debe pasarlos al modelo de destino por separado.
- El nombre "4B" no coincide con los 7.518.069.034 parámetros reales en safetensors, lo que puede confundir al estimar requisitos de hardware.
- La longitud de contexto no está documentada, lo que dificulta planificar entradas largas.
- No se especifican los idiomas soportados más allá de la afirmación genérica de "cualquier idioma de entrada".
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-E4B-it, ya que los términos de Gemma pueden imponer restricciones adicionales.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación comunitaria ni informes de uso en producción.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/exalandru/Stylus-4B
- GGUF: https://huggingface.co/exalandru/Stylus-4B-GGUF
- MLX oQ8e: https://huggingface.co/exalandru/Stylus-4B-oQ8e
- MLX oQ6e: https://huggingface.co/exalandru/Stylus-4B-oQ6e
- MLX oQ5e: https://huggingface.co/exalandru/Stylus-4B-oQ5e
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
