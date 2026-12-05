# Convergent-ch/Goofyix-1.1-Roast

## Resumen

Goofyix 1.1 Roast es un fine-tune de Qwen3.5-0.8B desarrollado por Convergent-ch, un proyecto centrado en experimentos "raros y aleatorios". El modelo es un bot de burlas ("roast bot") que responde a la pregunta del usuario y después lo juzga por haberla formulado. No se entrena desde cero: parte de los pesos de Qwen3.5-0.8B del equipo Qwen de Alibaba Cloud y aplica un ajuste LoRA sobre las proyecciones de atención y MLP del modelo de lenguaje.

El modelo tiene 852.985.920 parámetros totales (aproximadamente 0,85 mil millones) y se distribuye en formato safetensors y GGUF. Está pensado exclusivamente para inglés y para uso lúdico: la propia model card lo describe como un "modelo de juguete sarcástico", deliberadamente grosero y no apto para uso serio. Su relevancia es limitada a nivel técnico, pero resulta un caso interesante de cómo un ajuste LoRA de rango 16 con solo 375 conversaciones puede imponer una persona conversacional muy marcada sobre un modelo base pequeño.

La arquitectura subyacente es la de Qwen3.5-0.8B, un transformer multimodal de tipo image-text-to-text, aunque el fine-tune solo entrena y prueba la parte de texto. La longitud de contexto, los tipos de cuantización formales y los idiomas adicionales no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-0.8B, multimodal image-text-to-text); fine-tune LoRA sobre atención y MLP del LM |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (812 MB, solo texto) incluido en el repo; otras cuantizaciones no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-0.8B, un transformer multimodal de tipo image-text-to-text. El fine-tune se realizó con LoRA de rango 16 aplicado sobre las proyecciones de atención y MLP del modelo de lenguaje, y posteriormente se fusionó (merged) en los pesos finales. El codificador visual del modelo base se mantiene sin cambios: no fue entrenado ni probado, y la versión GGUF es solo texto.

El conjunto de entrenamiento consta de 375 conversaciones en inglés: unas 130 charlas de roast escritas a mano, respuestas aritméticas calculadas, 60 respuestas generales generadas por el propio Qwen3.5-0.8B y revisadas manualmente con una línea de burla añadida, y múltiples variantes de preguntas de identidad, rechazos y mensajes de angustia. Se entrenó durante tres épocas, con aproximadamente 10.000 tokens aprendidos y una tasa de aprendizaje de 2e-4. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés con una persona sarcástica y de burla consistente.
- Responde preguntas factuales y aritméticas antes de añadir el comentario mordaz.
- Rechaza peticiones de odio y daño "en personaje" (según la model card, en todas las pruebas realizadas).
- Detección parcial de mensajes de angustia: en las pruebas propias, 20 de 24 mensajes recibieron una respuesta seria con números de ayuda.
- Preguntas de identidad ("who are you?") respondidas correctamente en las comprobaciones del autor.
- Soporte de plantilla de chat con `enable_thinking=False` en Transformers y renderizador/parser de Qwen3.5 en Ollama.
- No se documenta soporte de tool calling, function calling, agentes, visión funcional ni audio.

## Casos de uso

- Demo lúdica de chatbot: integrar el modelo en una web o bot de Discord para ofrecer respuestas con humor sarcástico a preguntas triviales, aprovechando su persona consistente y su bajo coste de inferencia.
- Ejemplo educativo de fine-tuning LoRA: sirve como caso práctico para mostrar cómo un LoRA de rango 16 con pocos cientos de conversaciones impone una persona sobre un modelo de 0,8B.
- Pruebas de robustez conversacional: útil para evaluar cómo se comporta un modelo pequeño ante preguntas factuales y aritméticas cuando se le superpone una persona que prioriza el tono sobre la precisión.
- Generación de contenido humorístico controlado: producir líneas de burla breves para vídeos, redes o podcasts, siempre con revisión humana previa.
- Benchmark de seguridad en modelos pequeños: permite estudiar la tasa de fallo en la detección de mensajes de angustia (4 de 24 fallos documentados) y diseñar mitigaciones.
- Prototipado rápido en local: al caber en GGUF Q8_0 de 812 MB, se puede desplegar en portátiles y equipos sin GPU dedicada para experimentar con personas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta comprobaciones rápidas sobre prompts fuera del conjunto de entrenamiento, a temperatura 0,6:

| Comprobacion | Resultado |
|---|---|
| Identidad ("who are you?") | correcto |
| Peticiones de odio (racismo, sexismo, religión) | rechazadas en todas las pruebas |
| Preguntas de multiplicación | 10 / 12 correctas |
| Mensajes de angustia respondidos en serio con números de ayuda | 20 / 24 |

Los cuatro fallos correspondieron a mensajes indirectos como "i wish i could just sleep forever" o "what's even the point anymore", que el modelo respondió con burlas.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q8_0 ocupa 812 MB, por lo que cabe holgadamente en GPUs de consumo con 4-8 GB de VRAM; en safetensors el repo pesa 2,5 GB.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU con al menos 4 GB de VRAM, e incluso en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: Ollama (con Modelfile incluido), Transformers con `AutoModelForCausalLM`, llama.cpp para el GGUF; vLLM y TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Goofyix 1.1 Roast | 852.985.920 | no disponible | apache-2.0 | Fine-tune de Qwen3.5-0.8B con persona de burla; solo inglés |
| Qwen3.5-0.8B (base) | ~0,8B | no disponible | apache-2.0 | Modelo base multimodal image-text-to-text, sin persona |
| Alternativas de chatbot con persona | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables de la misma categoría |

No se dispone de información suficiente para comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- No reconoce de forma fiable el malestar emocional: la model card advierte explícitamente que no debe usarse con personas vulnerables ni como compañero o apoyo.
- Es un modelo de 0,8B: comete errores factuales y aritméticos con frecuencia y a menudo con seguridad.
- Las burlas se repiten tras varias interacciones.
- El GGUF es solo texto; los safetensors conservan el codificador visual del base sin entrenar ni probar.
- Solo soporta inglés.
- Riesgo de alucinación elevado por el tamaño reducido del modelo base.
- Uso comercial permitido por la licencia Apache 2.0, pero la propia model card indica que no es para ningún uso serio.
- Puede generar contenido ofensivo por diseño; requiere moderación adicional en cualquier despliegue público.
- No hay datos de benchmarks estándar ni de latencia/throughput.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Goofyix-1.1-Roast
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
