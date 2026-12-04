# felixxaxs/smollm2-finetuned-chat-instruct-full

## Resumen

SmolLM2-135M CSC413 HW10 es un ajuste fino completo (full fine-tuning) del modelo SmolLM2-135M de HuggingFaceTB, realizado por el usuario felixxaxs como trabajo de curso (CSC413 HW10). Se ha entrenado sobre la configuración de conversaciones cotidianas del dataset SmolTalk, con el objetivo de adaptar un modelo base pequeno a tareas de chat instructivo en inglés. Es, por tanto, un checkpoint experimental de caracter didáctico y no un modelo orientado a producción.

El modelo conserva la arquitectura transformer decoder-only del SmolLM2-135M original, con 134.515.008 parámetros totales y un tamaño de repositorio de 0,5 GB en formato safetensors. Al derivar directamente del SmolLM2-135M, hereda sus limitaciones de escala: es un modelo muy compacto, pensado para entornos con recursos muy limitados, prototipado rápido y experimentación docente.

Su relevancia es acotada: sirve como ejemplo reproducible de un pipeline de fine-tuning supervisado sobre un dataset de instrucciones y como punto de partida para quienes quieran experimentar con modelos de menos de 200 millones de parámetros. No cuenta con descargas ni interacciones en el momento de redactar esta ficha, y el autor lo describe explícitamente como un modelo de coursework.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M) |
| Parámetros totales | 134.515.008 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base SmolLM2-135M soporta 8.192 tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; admite cuantización estándar a GGUF/INT8/INT4 mediante herramientas externas, no verificada por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte del SmolLM2-135M, un transformer decoder-only de la familia SmolLM2 de HuggingFaceTB. El ajuste realizado es un full fine-tuning, es decir, se actualizan todos los parámetros del modelo, no solo un adaptador. El entrenamiento se llevó a cabo durante una época sobre la partición oficial de entrenamiento de la configuración de conversaciones cotidianas del dataset SmolTalk, que contiene diálogos instructivos en inglés.

El autor reporta una pérdida de entropía cruzada en validación de 0,86194 sobre 119 conversaciones retenidas. No se especifican en la información disponible detalles sobre hiperparámetros, composición exacta del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales. El modelo y el tokenizer se cargan mediante las interfaces `from_pretrained` de Transformers.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogos cotidianos e instrucciones sencillas.
- Respuesta a instrucciones de formato chat, gracias al ajuste sobre SmolTalk.
- Razonamiento básico y de corto alcance, limitado por el tamaño del modelo (135M parámetros).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado docente y experimentación: sirve para demostrar un pipeline completo de fine-tuning supervisado sobre un dataset de instrucciones, con métricas de validación reproducibles.
- Pruebas de integración con Transformers: al cargarse con `from_pretrained`, es útil para validar flujos de carga de modelos y tokenizers en entornos de desarrollo.
- Generación de respuestas conversacionales simples en inglés: adecuado para demos de chatbots de baja complejidad donde el coste computacional es crítico.
- Evaluación de técnicas de cuantización: su reducido tamaño permite probar cuantizaciones a INT8/INT4 y medir el impacto en calidad en hardware de consumo.
- Baseline para comparativas de fine-tuning: puede emplearse como referencia frente a otros ajustes del mismo modelo base en experimentos académicos.
- Despliegue en entornos con recursos muy limitados: al ocupar 0,5 GB en safetensors, cabe en dispositivos con poca memoria, aunque su calidad conversacional es limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la pérdida de entropía cruzada en validación de 0,86194 sobre 119 conversaciones retenidas tras una época de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en FP16 (135M parámetros × 2 bytes) y alrededor de 0,15 GB en INT8; en INT4, por debajo de 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en GTX 1050, RTX 2060, RTX 3060, RTX 4090, A100 o H100 sin problemas de memoria.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: Transformers (carga nativa), llama.cpp y Ollama tras conversión a GGUF, y vLLM/TGI con soporte para modelos pequeños (verificar compatibilidad con la arquitectura Llama).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia muy baja en GPU y aceptable en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SmolLM2-135M CSC413 HW10 (este) | 134.515.008 | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| SmolLM2-135M (base) | 135M | 8.192 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| SmolLM2-360M | 360M | 8.192 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-0.5B | 500M | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |

El checkpoint aquí descrito se diferencia del SmolLM2-135M base únicamente por el ajuste sobre SmolTalk; no se dispone de benchmarks comparativos que permitan cuantificar la mejora. Frente a SmolLM2-360M y Qwen2.5-0.5B, este modelo ofrece menor capacidad y contexto, pero también menor huella de memoria.

## Limitaciones y advertencias

- Modelo experimental de coursework: el autor lo describe como tal, sin garantías de calidad ni mantenimiento.
- Riesgo elevado de alucinación y respuestas incoherentes por el reducido tamaño (135M parámetros).
- Sesgos conocidos: no documentados; al entrenarse sobre SmolTalk en inglés, puede heredar sesgos del dataset y del modelo base.
- Limitación de idioma: solo inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Limitación de contexto: no se confirma la longitud de contexto efectiva tras el ajuste; el modelo base soporta 8.192 tokens, pero el fine-tuning podría no preservar ese rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un checkpoint experimental sin benchmarks, no se recomienda su uso en producción.
- Caveat para producción: 0 descargas y 0 interacciones en Hugging Face; no hay evidencia de uso real ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felixxaxs/smollm2-finetuned-chat-instruct-full
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
