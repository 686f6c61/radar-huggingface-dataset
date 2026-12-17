# ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF generado por ggufvault a partir del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic, cuyo linaje upstream es Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B. Se trata de un modelo de 9,41 mil millones de parámetros con arquitectura Qwen3_5ForConditionalGeneration, orientado a generación de texto conversacional, razonamiento y llamada a herramientas, y distribuido bajo licencia Apache 2.0.

El interés práctico del repositorio reside en que ofrece pesos ya cuantizados (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listos para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que permite desplegar un modelo de casi 10B en hardware de consumo sin necesidad de convertir pesos. El modelo base incorpora una plantilla de chat ChatML con soporte de modo de razonamiento y tool calling, y cubre seis idiomas declarados: inglés, chino, coreano, japonés, español y ruso.

La relevancia actual del repositorio es de tipo operativo: reduce la fricción de adopción de un modelo afinado con SFT y RL (GSPO) a un simple comando de descarga y ejecución local, con cuantizaciones calibradas sobre un corpus mixto de chat, herramientas, código y cadena de pensamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer denso, según metadatos del repositorio) |
| Parámetros totales | 9.197.093.888 (9,41B según la model card) |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticas); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1 separado |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (también transformers como librería declarada) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es Qwen3_5ForConditionalGeneration, un transformer denso de 9,41B parámetros. La plantilla Jinja2 incrustada en el GGUF incluye macros para contenido multimodal (imagen y vídeo con tokens `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`), lo que indica que la familia Qwen3.5 sobre la que se construye el modelo contempla entradas visuales; no obstante, la información disponible no confirma que este checkpoint concreto haya sido entrenado o evaluado para visión.

El linaje de entrenamiento se describe en los tags como destilación (distillation) desde DeepSeek, seguida de SFT y RL con GSPO (Group Sequence Policy Optimization). No se especifican el número de tokens de entrenamiento, la composición del dataset ni detalles del proceso de alineamiento. La cuantización se realizó con llama.cpp mediante K-Quants estáticas calibradas sobre el corpus bartowski_v6 (mezcla de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca) con 40 chunks de 512 tokens, es decir, unos 20.480 tokens de calibración.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML y tokens de parada `<|im_end|>` e `<|im_start|>`.
- Modo de razonamiento (thinking-ready) según la plantilla de chat declarada; la model card menciona etiquetas think.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Capacidades de razonamiento matemático y código, inferidas del corpus de calibración (GSM8K y Python code instructions) y de los tags de destilación y RL.
- Multilingüe en seis idiomas: inglés, chino, coreano, japonés, español y ruso.
- Compatibilidad con endpoints y con el ecosistema llama.cpp (Ollama, LM Studio, Jan, Open WebUI).
- Capacidad de visión: la plantilla contempla imágenes y vídeo, pero no hay confirmación de que el checkpoint la soporte de forma efectiva.

## Casos de uso

- Asistente local de código: el modelo puede integrarse en llama.cpp u Ollama para autocompletar y explicar fragmentos de Python y otros lenguajes, aprovechando su entrenamiento con instrucciones de código y su soporte de tool calling para invocar linters o ejecutores.
- Atención al cliente en español: con seis idiomas declarados y plantilla ChatML, puede gestionar conversaciones multi-turno en español dentro de una aplicación web o de escritorio, siempre que se valide la calidad real en ese idioma.
- Agentes con herramientas: el formato `<tool_call>` permite construir agentes que consulten APIs, bases de datos o buscadores, encadenando varias llamadas en un mismo turno.
- Razonamiento matemático asistido: útil para tutores o asistentes de resolución de problemas paso a paso, apoyándose en el modo de razonamiento y en el entrenamiento con GSM8K.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en CPU con llama.cpp para prototipos, pruebas internas o entornos air-gapped.
- Evaluación de modelos sin censura: el sufijo "UNCENSORED-heretic" indica un ajuste orientado a reducir rechazos; puede emplearse en investigación sobre comportamiento de modelos y análisis de sesgos, con las cautelas legales correspondientes.
- Generación de documentación técnica multilingüe: traducción y redacción en inglés, español, chino, japonés, coreano y ruso en pipelines de documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (9,41B parámetros): aproximadamente 10 GB en Q8_0, 7,5-8 GB en Q6_K, 6,5-7 GB en Q5_K_M y 5,5-6 GB en Q4_K_M, sin contar la caché KV.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para servicio concurrente; RTX 4090 (24 GB) y RTX 3090 (24 GB) para uso individual con margen amplio incluso en Q8_0.
- GPU de consumo: cabe en RTX 4070 Ti (12 GB) en Q5_K_M o Q4_K_M; en GPUs de 8 GB solo con cuantizaciones inferiores a las publicadas en este repositorio (habría que acudir al repositorio i1 con IQ4_XS o IQ3_M).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también transformers con los pesos originales del modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF (este) | 9,41B | no disponible | Apache 2.0 | GGUF | Cuantizaciones K-Quant estáticas, 6 idiomas |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9,41B | no disponible | Apache 2.0 | safetensors (presumible) | Modelo base sin cuantizar |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | no disponible | no disponible | no disponible | no disponible | Linaje upstream |
| ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF | 9,41B | no disponible | Apache 2.0 | GGUF (iQuants) | Cuantizaciones ponderadas IQ4_NL, IQ4_XS, IQ3_M |

## Limitaciones y advertencias

- El sufijo "UNCENSORED-heretic" implica un ajuste deliberado para reducir rechazos; el modelo puede producir contenido sensible o inapropiado sin filtros, lo que exige moderación adicional en producción.
- No hay benchmarks publicados en la información disponible, por lo que el rendimiento real frente a modelos de tamaño similar no está verificado.
- La longitud de contexto no está documentada en el repositorio; no debe asumirse una ventana concreta sin consultar la model card del modelo base.
- El modelo es una destilación de DeepSeek sobre una base Qwen3.5; la calidad puede degradarse en dominios no cubiertos por el dataset de destilación.
- Aunque la plantilla contempla visión, no hay evidencia de que este checkpoint la soporte; no debe usarse como modelo multimodal sin validación.
- La licencia Apache 2.0 permite uso comercial, pero el ajuste "uncensored" puede entrar en conflicto con políticas de proveedores o con normativa sectorial; conviene revisar el cumplimiento antes de desplegarlo.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de precisión; para tareas de razonamiento matemático o código crítico se recomienda Q6_K o Q8_0.
- El repositorio tiene 0 likes y 1.388 descargas en el momento de la consulta; es un artefacto reciente (creado el 14 de diciembre de 2026) sin validación comunitaria amplia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Linaje upstream: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Repositorio iQuants: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
