# jole888333/privacy-distill-gemma4-e4b

## Resumen

Privacy-distill-gemma4-e4b es un ajuste fino por destilación del modelo Gemma 4 E4B (en su variante instruct, `unsloth/gemma-4-E4B-it`) especializado en responder preguntas sobre protección de datos personales en croata. Lo desarrolla el usuario jole888333 como proyecto de fin de grado (diciembre de 2026) y su objetivo es ofrecer un asistente local que responda exclusivamente a partir de los pasajes adjuntos del RGPD y de la ley croata de aplicación (NN 42/18), citando la fuente con un marcador [n] y rechazando responder cuando la respuesta no está en los pasajes.

El modelo parte de una base de aproximadamente 7.500 millones de parámetros (según los pesos en safetensors) y se distribuye como adaptador LoRA (PEFT) más una versión fusionada y cuantizada en GGUF Q4_K_M de unos 5,3 GB, pensada para ejecutarse en un portátil mediante Ollama sin enviar datos a la nube. La relevancia actual reside en su enfoque de privacidad por diseño: todo el procesamiento ocurre en local, lo que resulta atractivo para despachos jurídicos y equipos de cumplimiento que manejan datos sensibles.

La destilación se hizo en modalidad de caja negra (SFT) usando como profesor a DeepSeek V4.1 Flash sobre 2.406 preguntas sintéticas generadas a partir de 719 pasajes legales. El resultado es un prototipo de investigación, no un asesoramiento jurídico, con un rendimiento medido en un conjunto de prueba de 76 preguntas reales de la autoridad croata de protección de datos (AZOP).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B, variante instruct); ajuste por LoRA |
| Parámetros totales | 7.518.069.290 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrenamiento con longitud máxima de 3.072 tokens) |
| Tipos de cuantización | GGUF Q4_K_M (publicado); base de 4 bits durante el entrenamiento QLoRA |
| Idiomas soportados | croata (hr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT), GGUF Q4_K_M |

## Arquitectura y entrenamiento

El modelo se construye sobre Gemma 4 E4B en su variante instruct. El ajuste se realiza mediante QLoRA con Unsloth: base cuantizada a 4 bits, LoRA con r = 16 y α = 16 aplicado sobre las proyecciones de atención y MLP, tasa de aprendizaje 2e-4, 2 épocas, batch efectivo de 8 y longitud máxima de 3.072 tokens. La función de pérdida se calcula únicamente sobre los tokens de la respuesta.

El entrenamiento sigue un esquema de destilación de caja negra (SFT): el profesor DeepSeek V4.1 Flash respondió a 2.406 preguntas sintéticas generadas a partir de los 719 pasajes del RGPD y de la ley croata NN 42/18, con un prompt de profesor v2 que incluía razonamiento. Tras un filtrado automático que eliminó 107 ejemplos, quedaron 2.067 ejemplos de entrenamiento y 232 de validación, con partición por artículo para evitar filtración. El entrenamiento se ejecutó en Kaggle con una GPU Tesla T4 y la exportación final se hizo a GGUF Q4_K_M. El modelo espera un formato de prompt concreto: instrucción de sistema, pasajes numerados y la pregunta precedida de "PITANJE:".

## Capacidades

- Generación de texto en croata orientada a preguntas y respuestas sobre el RGPD y la ley croata NN 42/18.
- Respuestas ancladas a los pasajes adjuntos, con cita explícita [n] por cada afirmación.
- Rechazo controlado cuando la respuesta no figura en los pasajes proporcionados.
- Razonamiento de un solo turno: no mantiene historial de conversación.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.
- Capacidad multilingüe limitada al croata; no se declaran otros idiomas.

## Casos de uso

- Consulta interna de cumplimiento en despachos jurídicos: el modelo responde preguntas sobre el RGPD y la norma croata citando el pasaje concreto, con la ventaja de que ningún dato del cliente sale del ordenador.
- Asistencia a delegados de protección de datos (DPO): permite resolver dudas frecuentes sobre bases jurídicas, derechos del interesado o plazos a partir de los textos legales adjuntos, con trazabilidad de la cita.
- Formación y onboarding de personal: sirve como herramienta de autoformación sobre protección de datos en croata, ejecutándose en un portátil con Ollama y sin coste de API.
- Prototipado de asistentes legales con requisitos de privacidad: al ser un LoRA sobre Gemma 4 con licencia Apache 2.0, se puede integrar en pipelines propios y adaptar el corpus de pasajes.
- Investigación sobre destilación y cuantización: el repositorio incluye el adaptador y el GGUF, lo que permite reproducir la comparación entre el modelo sin entrenar, el destilado sin cuantizar y el cuantizado.
- Evaluación de robustez en rechazos: útil para estudiar cómo la cuantización a 4 bits degrada la capacidad de abstención (la tasa de rechazo correcto cae de 0,91 a 0,58), un fenómeno relevante para el despliegue de modelos legales en producción.

## Benchmarks y rendimiento

Resultados sobre el conjunto de prueba AZOP (76 preguntas de casos reales de la autoridad croata de protección de datos, no vistas en entrenamiento):

| Modelo | Rechazo correcto ↑ | Falso rechazo ↓ | Éxito ↑ | Juez (1–5) ↑ | Fidelidad ↑ | Calidad extremo a extremo ↑ |
|---|---|---|---|---|---|---|
| Gemma 4 E4B sin entrenar | 1,00 | 0,63 | 0,33 | 3,77 | 0,81 | 0,26 |
| E4B destilado (antes de GGUF) | 0,91 | 0,33 | 0,63 | 3,43 | 0,75 | 0,40 |
| Este modelo (GGUF Q4_K_M) | 0,58 | 0,19 | 0,67 | 3,13 | 0,69 | 0,43 |
| Profesor DeepSeek (v2 + razonamiento) | 0,82 | 0,02 | 0,98 | 4,35 | 0,95 | 0,82 |

El criterio de éxito exige responder y citar un pasaje que contenga la respuesta; el juez es GLM 5.3, calibrado contra 32 valoraciones humanas (coincidencia dentro de ±1 punto en el 88 % de los casos). La calidad extremo a extremo cuenta como 0 el rechazo de una pregunta que sí tenía respuesta. El propio autor advierte que el conjunto es pequeño y que las diferencias inferiores a unos 10 puntos porcentuales no son fiables.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa unos 5,3 GB en disco; en ejecución requiere aproximadamente 6-7 GB de memoria, dependiendo de la ventana de contexto y del backend.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; una Tesla T4 (16 GB) fue suficiente para el entrenamiento QLoRA.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más, como RTX 3060 Ti, RTX 4060 Ti o RTX 4070; en configuraciones de 6 GB puede requerir descarga parcial a CPU.
- Opciones de despliegue: Ollama (vía `Modelfile` incluido), llama.cpp con el GGUF, y PEFT/Transformers con el adaptador LoRA sobre la base `unsloth/gemma-4-E4B-it`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| privacy-distill-gemma4-e4b | 7.518.069.290 | no disponible | Q&A legal croata (RGPD + NN 42/18) | Apache 2.0 | Hugging Face (LoRA + GGUF) |
| privacy-distill-gemma4-12b | no disponible | no disponible | Q&A legal croata, versión mayor | no disponible | Hugging Face (referenciado por el autor) |
| Gemma 4 E4B (base instruct) | ~7.500 millones | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| DeepSeek V4.1 Flash (profesor) | no disponible | no disponible | Modelo generalista usado como profesor | no disponible | no disponible |

El autor recomienda la variante de 12B (`jole888333/privacy-distill-gemma4-12b`) frente a esta, por su mejor tasa de rechazo correcto tras la cuantización. No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo conoce el RGPD y la ley croata NN 42/18 (719 pasajes); las preguntas que dependan de otras normas deberían rechazarse.
- Puede equivocarse en matices jurídicos; por ejemplo, no siempre indica que una objeción al marketing directo es incondicional.
- Tras la cuantización a 4 bits responde con frecuencia cuando debería rechazar: el rechazo correcto cae de 0,91 a 0,58. El autor recomienda la variante de 12B.
- Mayor número de errores ortográficos en croata después de la cuantización.
- Solo admite preguntas individuales, sin historial de conversación.
- Las multas de la norma aparecen en kuna y no se han actualizado tras la adopción del euro.
- Es un prototipo de investigación y no constituye asesoramiento jurídico.
- El conjunto de evaluación es pequeño (76 preguntas), por lo que las diferencias inferiores a 10 puntos porcentuales no son fiables.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base y los textos legales tienen sus propias condiciones; conviene verificar la licencia de Gemma 4 para uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jole888333/privacy-distill-gemma4-e4b
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Variante de 12B recomendada por el autor: https://huggingface.co/jole888333/privacy-distill-gemma4-12b
