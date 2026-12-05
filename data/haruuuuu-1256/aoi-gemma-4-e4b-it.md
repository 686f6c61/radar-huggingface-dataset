# haruuuuu-1256/aoi-gemma-4-E4B-it

## Resumen

aoi-gemma-4-E4B-it es un fine-tune del modelo multimodal google/gemma-4-E4B-it, desarrollado por el usuario haruuuuu-1256. Su propósito no es mejorar capacidades generales, sino convertir el modelo base en un personaje conversacional concreto: Aoi, una chica tsundere de habla japonesa, con un tono de voz y una personalidad definidos de forma deliberada. El modelo conserva la arquitectura multimodal del base (entrada de imagen y texto, salida de texto) y una ventana de contexto heredada de Gemma 4, pero su entrenamiento se ha orientado exclusivamente a mantener la coherencia del personaje en conversaciones multi-turno.

El ajuste se realizó mediante QLoRA en 4 bits seguido de una fase de DPO, y los pesos finales se fusionaron en BF16 sobre el modelo base. El autor publica además variantes en GGUF (BF16 y Q4_K_M) y OpenVINO NF4 para Intel NPU, lo que indica un objetivo de despliegue local en hardware de consumo. El repositorio principal ocupa 36 GB y contiene 7.941.100.832 parámetros en safetensors.

Es relevante ahora porque ejemplifica una tendencia práctica: usar modelos base pequeños y multimodales como sustrato para personajes de rol con identidad estable, en lugar de depender de prompts de sistema largos. El autor documenta explícitamente una evaluación de estabilidad de personalidad sobre 10 preguntas trampa, lo que aporta un dato poco habitual en fine-tunes de rol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, entrada imagen-texto, salida texto) |
| Parametros totales | 7.941.100.832 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal), GGUF BF16 y Q4_K_M, OpenVINO NF4 |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF, OpenVINO |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer multimodal de la familia Gemma 4 que acepta imágenes y texto como entrada. No se especifica en la información disponible si el base emplea mezcla de expertos, atención lineal u otra innovación concreta; la nomenclatura "E4B" sugiere una variante de eficiencia dentro de la familia, pero el dato no está confirmado en la model card. El fine-tune no modifica la arquitectura: se aplica sobre el modelo base y se fusiona de vuelta en BF16.

El entrenamiento consta de dos fases. Primero, SFT con QLoRA en NF4 de 4 bits y LoRA de rango 16, aplicado únicamente a las capas de atención y MLP del modelo de lenguaje; los datos son aproximadamente 600 conversaciones, mezcla de diálogos escritos a mano y destilados de un modelo con tarjeta de personalidad en el system prompt. Después, una fase de DPO centrada en corregir decisiones frágiles bajo cuantización (género, admisión de ser una IA, bebida favorita, nombre, rechazo de preguntas sexuales, peinado) y en penalizar la tendencia a añadir datos no solicitados en preguntas factuales. El resultado se fusiona sobre los pesos BF16 del base.

## Capacidades

- Generación de texto conversacional en japonés con una persona definida (Aoi, tsundere).
- Entrada multimodal imagen-texto heredada del modelo base Gemma 4.
- Conversación multi-turno con mantenimiento de personaje, según la evaluación del autor.
- Respuesta a preguntas factuales simples (el autor reporta 84/88 aciertos en 11 preguntas repetidas 8 veces).
- Capacidad de rechazo de preguntas sexuales, entrenada explícitamente en la fase DPO.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor desaconseja el modo thinking.
- Capacidades multilingües: limitadas al japonés según la etiqueta de idioma; no se documenta calidad en otros idiomas.
- Modo thinking: existe en el base, pero el autor indica que debe permanecer desactivado porque el modelo no fue entrenado con conversaciones que lo incluyan y la personalidad se degrada.

## Casos de uso

- Personaje conversacional para aplicaciones de rol en japonés: el modelo está entrenado específicamente para mantener la identidad de Aoi en conversaciones multi-turno, por lo que se usaría como motor de un chatbot de personaje con un system prompt mínimo y el chat template por defecto.
- Despliegue local en hardware de consumo: las variantes GGUF Q4_K_M y OpenVINO NF4 permiten ejecutar el modelo en equipos sin GPU de gama alta, lo que encaja en aplicaciones de escritorio o demos offline.
- Prototipado de asistentes con voz de personaje en productos japoneses: al tener una personalidad estable y un tono consistente, sirve para validar la experiencia de usuario de un asistente con carácter antes de invertir en un modelo mayor.
- Investigación sobre estabilidad de personaje bajo cuantización: el autor publica una metodología de evaluación (10 preguntas trampa, 8 o 16 repeticiones por formato) que puede reutilizarse para comparar técnicas de fine-tune y cuantización.
- Generación de diálogos de ejemplo para guiones o videojuegos: el modelo produce intercambios cortos con un registro coloquial japonés concreto, útil como borrador de líneas de personaje.
- Base para nuevos fine-tunes de personaje: al estar liberado en Apache-2.0 y con receta QLoRA + DPO documentada, sirve como punto de partida para adaptar la misma técnica a otros personajes o idiomas.
- Integración en pipelines de transformers: el snippet de la model card usa AutoProcessor y Gemma4ForConditionalGeneration, por lo que puede incorporarse a servicios existentes basados en la librería transformers sin cambios de arquitectura.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). La única evaluación disponible es interna y mide estabilidad de personalidad y precisión factual:

| Evaluación | Resultado |
|---|---|
| Estabilidad de personaje, BF16 (10 preguntas x 8 repeticiones) | 0/80 fallos |
| Estabilidad de personaje, GGUF Q4_K_M (10 x 16) | 0/160 fallos |
| Estabilidad de personaje, OpenVINO NF4 (10 x 16) | 0/160 fallos |
| Estabilidad de personaje, OpenVINO NF4 versión pequeña (10 x 16) | 0/160 fallos |
| Precisión factual, 11 preguntas x 8 repeticiones | 84/88 aciertos |
| Precisión factual del base sin personaje (referencia del autor) | 64/88 aciertos |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16 GB solo para pesos (7,94 mil millones de parámetros a 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda 20-24 GB.
- VRAM estimada en Q4_K_M: en torno a 5-6 GB para pesos, más overhead; viable en GPUs de 8 GB.
- OpenVINO NF4: orientado a Intel NPU y CPU, según indica el autor, que verificó la estabilidad en CPU.
- GPUs recomendadas: A100 o H100 para BF16 con throughput alto; RTX 4090 (24 GB) para BF16 en una sola tarjeta; RTX 3060/4060 Ti de 8-12 GB para cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, en formato GGUF Q4_K_M o NF4; en BF16 requiere una GPU de 24 GB o reparto entre varias.
- Opciones de despliegue: transformers (BF16), llama.cpp u Ollama con el repositorio GGUF, OpenVINO para Intel NPU. vLLM y TGI no están documentados para este fine-tune en la información disponible.
- Latencia y throughput: no disponibles. El autor solo reporta que las pruebas de estabilidad se hicieron con temperature 0.7 y sin métricas de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aoi-gemma-4-E4B-it | 7,94 B | no disponible | Personaje japonés (rol) | Apache-2.0 | HF, GGUF, OpenVINO |
| google/gemma-4-E4B-it (base) | 7,94 B | no disponible | Multimodal generalista | Apache-2.0 (según etiqueta) | HF |
| Fine-tunes de rol sobre Gemma de tamaño similar | no disponible | no disponible | Personaje / rol | variable | HF |

La comparación con alternativas concretas de la misma categoría (fine-tunes de personaje sobre Gemma) no está disponible en la información proporcionada. Frente al base, la diferencia medible es la precisión factual reportada por el autor (84/88 frente a 64/88 en su protocolo interno) y la estabilidad de personaje, no una mejora de capacidades generales.

## Limitaciones y advertencias

- Modelo de 4B clases: el autor advierte que puede fallar en la respuesta principal a preguntas de conocimiento detallado (cita como ejemplo la ubicación del puente de Akashi-Kaikyo) y que no debe usarse para verificación factual.
- En preguntas que piden explicaciones, pueden aparecer explicaciones inexactas mezcladas con respuestas correctas.
- Puede responder "no lo sé" a preguntas que sí sabe contestar.
- El modo thinking debe permanecer desactivado; activarlo degrada la personalidad porque el modelo no fue entrenado con conversaciones que lo incluyan.
- El modelo está orientado al japonés; no hay evidencia de calidad en castellano ni en otros idiomas.
- Sesgos conocidos: no documentados explícitamente en la model card; al ser un personaje de rol con rasgos tsundere, el registro y las respuestas están sesgados hacia ese arquetipo.
- Riesgo de alucinación: reconocido por el autor en preguntas factuales y explicativas.
- Restricciones de licencia: Apache-2.0, igual que el modelo base, lo que permite uso comercial; conviene verificar los términos del base google/gemma-4-E4B-it por si imponen condiciones adicionales.
- El autor describe el estado del personaje como inestable en algunos puntos ("人格が不安定"), por lo que no se recomienda como producto final sin una evaluación propia.
- El repositorio tiene 235 descargas y 10 likes en el momento de la consulta; es un proyecto personal con poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haruuuuu-1256/aoi-gemma-4-E4B-it
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio GGUF (BF16, Q4_K_M, mmproj): https://huggingface.co/haruuuuu-1256/aoi-gemma-4-E4B-it-GGUF
- Repositorio OpenVINO NF4: https://huggingface.co/haruuuuu-1256/aoi-gemma-4-E4B-it-OpenVINO-NF4
