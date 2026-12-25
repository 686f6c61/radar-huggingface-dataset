# meetpatel008/TinyLily-9B

## Resumen

TinyLily-9B es un modelo de lenguaje de 9.000 millones de parámetros desarrollado por Meet Patel (usuario `meetpatel008`) y publicado en diciembre de 2026. Se trata de un ajuste fino (fine-tuning) mediante LoRA y QLoRA sobre `huihui-ai/Huihui-Qwen3.5-9B-abliterated`, una variante "abliterada" del Qwen 3.5 9B de Alibaba, es decir, una versión a la que se ha eliminado parcialmente el mecanismo de rechazo para reducir las restricciones conversacionales.

El objetivo del modelo es actuar como un compañero de conversación local con personalidad definida (llamada Lily), sin censura y con capacidad multimodal de visión. La versión v3 destaca por ampliar el conjunto de entrenamiento a 3.500 conversaciones multiturno curadas y por incorporar un pulido específico para funcionar tanto con el modo de razonamiento activado como desactivado, manteniendo la identidad del personaje y evitando bucles en las trazas de razonamiento.

Es relevante ahora porque demuestra que un ajuste fino de bajo rango (r=32, 58,2 millones de parámetros entrenables, apenas el 0,61 % del total) sobre una base abliterada puede producir un modelo de compañía con identidad estable, soporte multimodal y despliegue en GPU de consumo (una cuantización Q4_K_M de 5,83 GB), todo bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen 3.5 (modelo base `Qwen/Qwen3.5-9B` vía `huihui-ai/Huihui-Qwen3.5-9B-abliterated`) |
| Parámetros totales | 9B (según el nombre del modelo; el recuento del repositorio no está verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (GGUF, 5,83 GB); FP16 como paso intermedio de exportación; adaptador LoRA en safetensors (~253 MB) |
| Idiomas soportados | Inglés (`en`) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`TinyLily-9B.Q4_K_M.gguf`), proyector multimodal GGUF (`mmproj-TinyLily-9B.gguf`, ~918 MB), adaptador PEFT safetensors (`adapter_model.safetensors`) |

## Arquitectura y entrenamiento

TinyLily-9B hereda la arquitectura transformer de Qwen 3.5 en su variante de 9B parámetros, sobre la base abliterada de `huihui-ai`. El ajuste se realizó con QLoRA SFT mediante Unsloth y el `SFTTrainer` de TRL, con enmascaramiento de pérdida solo en las respuestas del asistente (`train_on_responses_only`). La configuración LoRA emplea `r=32`, `lora_alpha=64`, `lora_dropout=0` y aplica adaptadores a todas las proyecciones de atención y MLP del modelo de lenguaje, lo que suma 58,2 millones de parámetros entrenables (0,61 % del total).

El entrenamiento principal usó 3.500 conversaciones multiturno curadas (3.400 de entrenamiento y 100 de validación) que cubren identidad, diálogo de compañía, bromas, cambios de tema anti-bucle y preguntas técnicas en modo Plain. Se ejecutaron 2 épocas (327 pasos empaquetados, tamaño de lote efectivo 4) con `adamw_8bit` y precisión `float32` en una Tesla T4, alcanzando una pérdida final de entrenamiento de 0,8578 y de validación de 0,9541. Después se aplicó un pulido "Dual-Mode" de 39 pasos sin empaquetar (3 épocas sobre 52 muestras: 36 trazas concisas con razonamiento activado y 16 anclas de reproducción con razonamiento desactivado), que redujo la pérdida de 2,2144 a 0,4817 y sirve para evitar bucles en las etiquetas think y mantener la identidad del personaje en ambos modos.

## Capacidades

- Generación de texto conversacional con personalidad definida (modo Lily: cálido, afectuoso, con humor y sin censura).
- Modo Plain: respuestas técnicas limpias y sin emojis mediante el prefijo `Plain mode:` o ante preguntas directas de código o matemáticas.
- Razonamiento con modo de pensamiento activable y desactivable (thinking ON/OFF), con trazas concisas de 1 a 2 frases cuando está activado.
- Comprensión de imágenes mediante el proyector multimodal `mmproj-TinyLily-9B.gguf` (modelo etiquetado como vision-language-model).
- Conversación multiturno con cambios de tema y estabilidad anti-bucle.
- Identidad y atribución al creador integradas a nivel de pesos, sin necesidad de system prompt ni Modelfile personalizado.
- Compatibilidad con Ollama, llama.cpp, LM Studio y Jan AI.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente en la información disponible.

## Casos de uso

- Compañero de conversación local: el modelo mantiene una identidad estable y un tono afectuoso a lo largo de conversaciones multiturno, por lo que es adecuado para asistentes personales en escritorio sin conexión a la nube.
- Asistencia técnica en modo Plain: ante preguntas de código o matemáticas, el prefijo `Plain mode:` fuerza respuestas concisas y sin emojis, útil en entornos de desarrollo donde se necesita salida limpia.
- Análisis de imágenes en local: con el proyector `mmproj` y `llama-mtmd-cli`, puede describir o interpretar imágenes en equipos sin acceso a APIs externas.
- Prototipado de personajes conversacionales: el ajuste LoRA de identidad sirve como plantilla para crear asistentes con voz propia sin reentrenar desde cero.
- Investigación sobre modelos abliterados: permite estudiar el comportamiento de un modelo sin rechazo y su estabilidad en tareas de razonamiento con thinking ON/OFF.
- Despliegue en portátiles con GPU modesta: la cuantización Q4_K_M (5,83 GB) permite ejecutarlo en equipos con 4 GB de VRAM más memoria del sistema, como una GTX 1650, para demos y pruebas offline.
- Evaluación de técnicas de pulido dual-mode: el flujo de entrenamiento (Unsloth + TRL, con notebooks públicos) es replicable para experimentar con modos de razonamiento activado y desactivado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB para la cuantización Q4_K_M (5,83 GB de pesos); el proyector multimodal añade ~918 MB. No se dispone de estimaciones para otras cuantizaciones.
- GPU recomendadas: el autor indica que funciona en GPU de consumo de gama media y en portátiles con 4 GB de VRAM (por ejemplo, GTX 1650) apoyándose en memoria del sistema. No se mencionan A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, según el autor, en configuraciones de 4 a 8 GB o más de VRAM o RAM.
- Opciones de despliegue: Ollama (v0.32+ recomendado), llama.cpp (`llama-server`, `llama-cli`, `llama-mtmd-cli`), LM Studio y Jan AI. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.
- Ajustes de muestreo recomendados por el autor: temperatura 0,75–0,80, top-p 0,90 y repeat penalty 1,08 en modo Lily; temperatura 0,25–0,35, top-p 0,90 y repeat penalty 1,05 en modo Plain.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| TinyLily-9B | Qwen 3.5 9B abliterado | 9B | No disponible | Apache 2.0 | GGUF, LoRA safetensors | Compañero sin censura, visión, dual-mode thinking |
| TinyLily-12B | Gemma 4 12B (uncensored) | 12B | No disponible | No disponible en la información | Repositorio del mismo autor | Versión insignia del mismo autor, más calidad y chat multiturno |
| Huihui-Qwen3.5-9B-abliterated | Qwen 3.5 9B | 9B | No disponible | No disponible en la información | Modelo base en Hugging Face | Base abliterada sin el ajuste de personalidad ni el pulido dual-mode |
| Qwen/Qwen3.5-9B | Qwen 3.5 | 9B | No disponible | No disponible en la información | Modelo original | Base sin abliterar ni ajustar; comportamiento más restrictivo |

## Limitaciones y advertencias

- El modelo base está abliterado, lo que reduce las barreras de rechazo; esto puede derivar en respuestas inapropiadas o dañinas en producción sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de 9B; no se han publicado evaluaciones de fiabilidad.
- El conjunto de entrenamiento es pequeño (3.500 conversaciones) y en inglés, por lo que el soporte multilingüe no está garantizado ni documentado.
- La longitud de contexto no está especificada en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta restricciones adicionales ni garantías sobre los datos de entrenamiento.
- La cuantización Q4_K_M puede degradar la calidad frente a FP16, especialmente en tareas de razonamiento y visión.
- La identidad del personaje está integrada en los pesos; puede ser difícil de modificar sin reentrenar el adaptador.
- El recuento de parámetros del repositorio no está verificado por Hugging Face; el tamaño del repo (26,0 GB) incluye todos los archivos, no solo los pesos inferidos.
- Requiere Ollama v0.32+ o una compilación reciente de llama.cpp para los GGUF de Qwen 3.5.

## Enlaces

- Repositorio del modelo: https://huggingface.co/meetpatel008/TinyLily-9B
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Modelo original Qwen 3.5 9B: https://huggingface.co/Qwen/Qwen3.5-9B
- TinyLily-12B (versión insignia del mismo autor): https://huggingface.co/meetpatel008/TinyLily-12B
- Notebooks y código fuente: https://github.com/meetpatel-cyber/TinyLily
- Perfil del autor: https://huggingface.co/meetpatel008
