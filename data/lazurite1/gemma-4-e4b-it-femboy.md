# Lazurite1/Gemma-4-E4B-it-Femboy

## Resumen

Gemma-4-E4B-it-Femboy es un fine-tune LoRA (r=8) sobre el modelo multimodal google/gemma-4-E4B-it, publicado por el usuario Lazurite1 en Hugging Face. El adaptador se entrenó sobre el dataset RaspizdAI/femboy-10k para dotar al modelo base de una persona conversacional concreta (un personaje "femboy" con muletillas como `:3` o `UwU`), manteniendo las capacidades multimodales del modelo original: entrada de texto, imagen y audio, con salida de texto, en inglés y ruso.

El modelo hereda la arquitectura y el contexto del base: aproximadamente 4.500 millones de parámetros efectivos (unos 8.000 millones contando los embeddings), 42 capas, ventana de contexto de 128.000 tokens con atención híbrida de ventana deslizante (512 tokens) y atención global, y modo de razonamiento con etiquetas think. Se distribuye tanto como adaptador LoRA (PEFT y GGUF) como en cuantizaciones GGUF listas para usar en llama.cpp y Ollama, más un `mmproj` en BF16 para las entradas multimodales.

Su relevancia ahora es principalmente práctica: es un ejemplo reciente de cómo un adaptador pequeño puede especializar el tono de un modelo multimodal de tamaño medio sin reentrenar la base, y permite ejecutar una persona con entrada de imagen y audio en hardware de consumo. Conviene tener en cuenta que es un fine-tune de persona (no un modelo de propósito general) y que la información pública de la ficha es escasa en cuanto a evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen y audio) derivado de Gemma 4 E4B; atención híbrida de ventana deslizante (512) + global; 42 capas |
| Parámetros totales | No disponible (el autor indica ~8.000 millones contando embeddings) |
| Parámetros activos | No disponible (el autor indica ~4.500 millones efectivos); no se especifica si es MoE |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantización | GGUF (cuantizaciones no especificadas en la ficha); LoRA PEFT; `mmproj` en BF16 para multimodal |
| Idiomas soportados | Inglés y ruso |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), GGUF |
| Biblioteca | peft |
| Tamaño del repositorio | 40,1 GB |
| Descargas / likes | 4.826 descargas; 1 like |
| Fecha de creación / actualización | 2026-12-25 / 2026-12-27 |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo multimodal de Gemma 4 con aproximadamente 4,5 mil millones de parámetros efectivos (unos 8 mil millones incluyendo embeddings), 42 capas y una ventana de contexto de 128.000 tokens. La atención combina ventana deslizante de 512 tokens con atención global, lo que permite manejar secuencias largas a un coste de memoria contenido. El modelo base admite modo de razonamiento mediante etiquetas think y entrada de texto, imagen y audio, con salida textual.

Sobre esa base se aplicó un adaptador LoRA de rango 8 (r=8), según la model card, entrenado con el dataset RaspizdAI/femboy-10k, orientado a fijar una persona conversacional concreta. El adaptador no modifica la arquitectura ni el tokenizador, de modo que las capacidades y el conocimiento del modelo base se conservan, mientras que el estilo de respuesta, las muletillas y el registro conversacional en inglés y ruso se ajustan al corpus de persona. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, la función de pérdida ni si hubo etapas de RLHF o DPO adicionales. Tampoco se especifican el método de cuantización seguido para las variantes GGUF, solo que se ofrecen cuantizaciones listas para llama.cpp y Ollama, junto con un `mmproj` en BF16 para el procesamiento multimodal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y ruso.
- Capacidad multimodal any-to-any: entrada de texto, imagen y audio con salida de texto, heredada del modelo base.
- Modo de razonamiento con etiquetas think, según la model card.
- Persona conversacional específica ("femboy"), con muletillas y registro propio del dataset de entrenamiento (`:3`, `OwO`, `UwU`, `^^`, `~`).
- Contexto largo de 128.000 tokens, adecuado para hilos extensos con imágenes o audio intercalados.
- Despliegue en llama.cpp y Ollama mediante GGUF, y uso como LoRA PEFT sobre Gemma 4 E4B.
- Compatibilidad con endpoints (etiqueta endpoints_compatible en Hugging Face).
- No se documenta soporte específico de tool calling o function calling ni de agentes multi-paso en la información disponible; estas capacidades dependerían de lo que aporte el modelo base.

## Casos de uso

- Chatbots de personaje y roleplay: el adaptador aplica un estilo consistente en inglés y ruso sin perder la coherencia del modelo base; exige una ventana de 128.000 tokens para mantener hilos largos y conservar la personalidad entre turnos.
- Prototipado de personalidades en asistentes conversacionales: útil para probar rápidamente cómo un LoRA r=8 cambia el tono de un modelo multimodal antes de invertir en un fine-tune completo.
- Demos locales multimodal en hardware de consumo: las cuantizaciones GGUF con `mmproj` permiten probar entrada de imagen y audio con llama.cpp u Ollama sin infraestructura dedicada.
- Evaluación de sesgos y seguridad en modelos de persona: el ajuste pequeño permite estudiar efectos del dataset de persona sobre idioma, estilo y riesgo de contenido, comparando contra el modelo base.
- Generación bilingüe EN/RU en aplicaciones conversacionales: respuestas coherentes en ambos idiomas sin recurrir a un modelo de traducción aparte, aprovechando la ventana de contexto para conversaciones largas.
- Investigación sobre LoRA de rango bajo: útil como referencia para medir qué parámetros y capas cambian con un adaptador r=8 y cómo afecta a la calidad multimodal (entrada de imagen y audio) frente al base.
- Integración en pipelines de inferencia con llama.cpp/Ollama: el formato GGUF y la compatibilidad con endpoints permiten servir peticiones HTTP desde la propia máquina o un contenedor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha no incluye evaluaciones propias del adaptador (MMLU, HumanEval, GSM8K ni similares) ni comparaciones con el modelo base.

## Requisitos de hardware

- Tamaño de referencia: ~4,5 B parámetros efectivos (~8 B con embeddings); 42 capas; 128K de contexto. La ventana completa de 128K exige memoria adicional para la caché KV, que crece linealmente con la longitud del contexto.
- Inferencia en BF16/FP16: aproximadamente 16 a 18 GB de VRAM para los pesos, más memoria para el contexto; GPU como A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) con contexto moderado.
- Cuantizaciones GGUF de 8 bits y 4 bits: permiten ejecutar en RTX 4090, RTX 4080/3090 y, en 4 bits con contexto reducido, en GPUs consumer de 12 a 16 GB. Las cuantizaciones concretas y sus tamaños no están detalladas en la ficha.
- Entradas multimodales: requieren cargar el `mmproj` en BF16 además de los pesos del modelo, lo que incrementa el consumo de memoria.
- Opciones de despliegue: llama.cpp y Ollama mediante GGUF, y PEFT sobre el modelo base. No se documenta soporte verificado para vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base / arquitectura | Parámetros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|---|
| Lazurite1/Gemma-4-E4B-it-Femboy | Gemma 4 E4B + LoRA r=8 | ~4,5 B efectivos (~8 B con embeddings) | 128K | Apache-2.0 | Sí (texto, imagen, audio) | Persona conversacional EN/RU |
| google/gemma-4-E4B-it | Gemma 4 E4B | ~4,5 B efectivos (~8 B con embeddings) | 128K | Según modelo base (no verificada en esta ficha) | Sí | Modelo base de referencia, sin persona |
| Otros LoRA de persona sobre Gemma 4 | Según modelo base | Según modelo base | 128K | Variable | Sí | No disponible en la información proporcionada |

No se dispone en la información disponible de otros modelos comparables de mismo tamaño y misma tarea con datos verificables para añadir a la tabla.

## Limitaciones y advertencias

- El modelo está especializado en una persona concreta; puede desviarse de tono en tareas técnicas, formales o de razonamiento, y no es un ajuste orientado a precisión.
- El dataset de entrenamiento (femboy-10k) y la persona pueden introducir sesgos de estilo, lenguaje y contenido; la ficha no documenta evaluación de seguridad ni filtrado.
- Riesgo de alucinación: no se han publicado benchmarks; no hay evidencia en la ficha de que el adaptador mantenga el rendimiento del base en tareas factuales o matemáticas.
- Cobertura lingüística limitada a inglés y ruso; no se garantiza un comportamiento fiable en castellano u otros idiomas.
- La licencia declarada es Apache-2.0, pero el modelo deriva de google/gemma-4-E4B-it: conviene verificar los términos del modelo base antes de uso comercial, ya que la ficha no los detalla.
- El modo de razonamiento usa etiquetas think; los consumidores deben manejar ese formato y filtrar correctamente si no se desea mostrar el razonamiento.
- El tamaño del repositorio (40,1 GB) incluye varias cuantizaciones y pesos, no un único artefacto; hay que seleccionar el fichero adecuado según el hardware.
- Uso de entrada de audio e imagen requiere el `mmproj` y no está verificado en todas las plataformas de despliegue.
- El número de likes es 1 y no se documenta validación externa: la calidad en producción debe evaluarse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lazurite1/Gemma-4-E4B-it-Femboy
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de persona: https://huggingface.co/datasets/RaspizdAI/femboy-10k
