# benni-ben/SatireLM-4B

## Resumen

SatireLM-4B es un ajuste fino (fine-tune) del modelo base Qwen3.5-4B-Base, desarrollado por el usuario benni-ben y publicado en Hugging Face. Su propósito no es otro que generar respuestas satíricas y absurdas con el formato característico de un modelo de frontera: es decir, imita la estructura, el tono y la presentación de asistentes avanzados, pero el contenido es deliberadamente cómico, sinsentido o incorrecto. El modelo se distribuye principalmente en formato GGUF cuantizado, pensado para motores de inferencia como llama.cpp, Ollama o vLLM.

El modelo cuenta con 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) y una arquitectura Qwen3_5ForConditionalGeneration, con un tamaño oculto de 2560, tamaño intermedio de 9216, 32 capas y un vocabulario de 248.320 tokens. Fue entrenado con Unsloth sobre una GPU AMD MI300 durante aproximadamente 23 horas, usando alrededor de 200.000 ejemplos de instrucción que abarcan desde cocina hasta programación.

La relevancia de este modelo es acotada y muy específica: no compite en benchmarks de razonamiento ni de código, sino que se posiciona como una herramienta de entretenimiento, escritura creativa y experimentación con estilos de respuesta. Su licencia Apache 2.0 y su base Qwen lo hacen fácil de desplegar, pero su uso previsto es exclusivamente lúdico y satírico, no de producción seria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer causal) |
| Parámetros totales | 4.326.350.848 (≈4,3 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (variantes cuantizadas en el repo); pesos safetensors FP16 en repo separado |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal), safetensors (repo Sarire-FP16) |

## Arquitectura y entrenamiento

SatireLM-4B se basa en Qwen3.5-4B-Base, un transformer causal con 32 capas, tamaño oculto de 2560, tamaño intermedio de 9216 y un vocabulario de 248.320 tokens. El ajuste fino se realizó con el framework Unsloth sobre una GPU AMD MI300, con una duración de entrenamiento de aproximadamente 23 horas. El conjunto de datos de entrenamiento consta de unos 200.000 ejemplos de instrucción, con temas que van desde cocina hasta programación, y los pares de instrucción satíricos están publicados en el dataset SatireInstruct del mismo autor.

Una característica destacable es que el modelo no incluye ejemplos de instrucción con modo "thinking" (razonamiento explícito), por lo que, según el autor, "no piensa": genera respuestas directas sin cadena de pensamiento. El objetivo del entrenamiento es que el modelo produzca salidas absurdas o intencionadamente defectuosas, pero manteniendo el formato de un modelo de frontera (estructura de respuesta, tono de asistente, etc.). No se documentan detalles sobre RLHF, DPO ni composición exacta del dataset más allá de la referencia al repositorio de instrucciones.

## Capacidades

- Generación de texto satírico y absurdo con formato de asistente de IA.
- Imitación de estructuras de respuesta de modelos de frontera (listas, secciones, tono formal).
- Generación de texto creativo y humorístico.
- Conversación multi-turno (etiqueta "conversational" e "instruct").
- Seguimiento de instrucciones básico (instruction-following), aunque orientado a la parodia.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no tiene modo thinking.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: no dispone de visión, audio ni modo de razonamiento; el pipeline declarado es text-generation, aunque los tags incluyen image-text-to-text y qwen3_5, lo que sugiere una base multimodal no explotada en este fine-tune.

## Casos de uso

- Generación de contenido humorístico para blogs y redes: el modelo produce respuestas satíricas con formato de asistente, útil para crear parodias de interacciones con IA o textos de humor absurdo.
- Escritura creativa y guiones cómicos: sirve para generar diálogos o situaciones absurdas con estructura coherente, gracias a su entrenamiento en formato instruct.
- Pruebas de robustez y evaluación de sistemas: puede usarse como generador de respuestas deliberadamente incorrectas para probar filtros, detectores de alucinaciones o sistemas de moderación.
- Demostraciones y prototipos de chatbots con personalidad: su tono satírico y su formato de modelo de frontera lo hacen adecuado para demos lúdicas o experimentos de interacción.
- Educación sobre IA y alfabetización mediática: ejemplifica cómo un modelo puede sonar convincente sin ser veraz, útil para talleres sobre alucinaciones y escepticismo.
- Experimentación con fine-tuning y cuantización: al estar disponible en GGUF y basarse en Qwen3.5-4B, sirve como caso de estudio para probar pipelines con llama.cpp, Ollama o vLLM en hardware de consumo.
- Generación de datos sintéticos satíricos: puede emplearse para crear datasets de respuestas absurdas con formato realista, útiles en investigación sobre detección de contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~4,3 mil millones de parámetros, en FP16 requeriría aproximadamente 8,6 GB; en cuantizaciones GGUF de 8 bits, unos 4,5-5 GB; en 4 bits, unos 2,5-3 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: AMD MI300 fue usada para el entrenamiento; para inferencia se puede usar cualquier GPU con suficiente VRAM, como RTX 3090, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, especialmente en cuantizaciones GGUF de 4 u 8 bits en GPUs con 8 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070).
- Opciones de despliegue: llama.cpp, Ollama, vLLM (según el autor), y Unsloth Desktop (recomendado por el autor). También es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| SatireLM-4B | ~4,3 mil millones | no disponible | Apache 2.0 | Sátira y humor |
| Qwen3.5-4B-Base | ~4 mil millones (no confirmado) | no disponible | no disponible | Modelo base generalista |
| Modelos de 4B generalistas (p. ej., Llama 3.2 3B, Phi-3.5-mini) | 3-4 mil millones | 128k (en algunos casos) | licencias variables | Uso general, razonamiento, código |

La comparativa directa con alternativas es limitada porque SatireLM-4B no compite en tareas estándar: su objetivo es la parodia. Frente a modelos generalistas del mismo tamaño, carece de benchmarks publicados y de capacidades de razonamiento verificadas. Su ventaja es la licencia Apache 2.0 y la disponibilidad en GGUF, que facilitan el despliegue local. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo está diseñado para generar respuestas falsas, absurdas o intencionadamente incorrectas; no debe usarse como fuente de información veraz.
- Riesgo alto de alucinación por diseño: el autor advierte explícitamente que no se trate ninguna generación como realidad.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- No dispone de modo de razonamiento (thinking), lo que limita tareas que requieran lógica compleja.
- Sesgos conocidos: no documentados, pero al ser un fine-tune satírico puede amplificar estereotipos o producir contenido ofensivo si no se filtra.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso previsto es entretenimiento; el autor no garantiza idoneidad para producción.
- El repositorio principal contiene solo GGUF; los pesos safetensors están en un repo separado (Sarire-FP16), con posible errata en el nombre.
- El modelo base Qwen3.5-4B-Base tiene sus propias limitaciones y licencia, que deben verificarse.
- No hay información sobre longitud de contexto, por lo que no se recomienda para tareas que requieran ventanas largas.

## Enlaces

- [Hugging Face: benni-ben/SatireLM-4B](https://huggingface.co/benni-ben/SatireLM-4B)
- [Repositorio de pesos FP16 (Sarire-FP16)](https://huggingface.co/benni-ben/Sarire-FP16/tree/main)
- [Modelo base Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base)
- [Dataset SatireInstruct](https://huggingface.co/datasets/benni-ben/SatireInstruct)
- [Dataset SatireInstruct-v2](https://huggingface.co/datasets/benni-ben/SatireInstruct-v2/tree/main)
- [Vista previa de conversaciones](https://huggingface.co/benni-ben/SatireLM-4B/blob/main/conversation_preview.md)
- [Unsloth Desktop](https://unsloth.ai/download/)
