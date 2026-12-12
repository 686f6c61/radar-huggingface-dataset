# awais61/mindsync-mental-health-phi4-mini

## Resumen

mindsync-mental-health-phi4-mini es un ajuste fino (fine-tuning) del modelo Phi-4-mini-instruct de Microsoft, publicado por el usuario awais61 en Hugging Face. El modelo parte de la versión cuantizada en 4 bits de Unsloth (unsloth/Phi-4-mini-instruct-unsloth-bnb-4bit) y se ha entrenado mediante Supervised Fine-Tuning (SFT) con la librería TRL, presumiblemente para tareas relacionadas con salud mental, tal como indica su nombre.

El modelo base Phi-4-mini es un transformer denso de aproximadamente 3.800 millones de parámetros, diseñado por Microsoft para instrucciones generales con una ventana de contexto de 128.000 tokens. Este ajuste hereda esa arquitectura y capacidad de contexto, pero no se ha publicado información detallada sobre el dataset de entrenamiento, el número de tokens utilizados ni la composición de los datos.

La relevancia de este modelo es limitada y debe evaluarse con cautela: se trata de una publicación con cero descargas, sin licencia declarada explícitamente, sin idiomas especificados y sin benchmarks publicados. Es un artefacto de investigación o experimento personal más que un modelo listo para producción, y su uso en contextos clínicos reales no está respaldado por ninguna validación documentada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Phi-4-mini de Microsoft) |
| Parámetros totales | Aproximadamente 3.800 millones (según el modelo base Phi-4-mini) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (según el modelo base Phi-4-mini; no confirmado explícitamente en la model card) |
| Tipos de cuantización | El modelo base está cuantizado en 4 bits (bnb-4bit); el ajuste se distribuye en safetensors de precisión completa o mixta (5,6 GB de repositorio) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card incluye "licence: license", sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer denso de Phi-4-mini, que emplea atención por cabezas agrupadas (grouped-query attention), activaciones SwiGLU y normalización RMSNorm, con un tokenizador de vocabulario de 200.000 tokens compartido con la familia Phi-4. El ajuste se realizó sobre la versión del modelo base cuantizada en 4 bits mediante bitsandbytes y preparada por Unsloth, lo que sugiere un entrenamiento con requisitos de memoria reducidos (posiblemente en una GPU de consumo).

El entrenamiento utilizó Supervised Fine-Tuning con TRL 1.16.0, Transformers 5.17.0, PyTorch 2.10.0+cu128 y Datasets 4.8.5. No se especifica el número de ejemplos, tokens, épocas, hiperparámetros ni la procedencia del dataset de salud mental. No hay evidencia de RLHF, DPO ni etapas de alineación posteriores al SFT. La model card no documenta ninguna innovación técnica adicional más allá del propio proceso de fine-tuning.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Phi-4-mini-instruct.
- Razonamiento y matemáticas a nivel de modelo pequeño (capacidades del base, no verificadas tras el ajuste).
- Generación de código y comprensión de instrucciones técnicas (heredadas del base).
- Soporte de tool calling y function calling: el modelo base Phi-4-mini lo soporta; no se confirma que el ajuste lo preserve.
- Capacidades multilingües del base (aproximadamente 20 idiomas en Phi-4-mini); no confirmadas en este ajuste.
- Especialización declarada en salud mental, sin documentación sobre el alcance real de dicha especialización.
- No se documenta modo de razonamiento explícito (thinking mode), visión ni audio.

## Casos de uso

- Prototipado de asistentes conversacionales en salud mental: el modelo puede emplearse para experimentar con diálogos de apoyo emocional en entornos de investigación, aprovechando el ajuste SFT sobre el base Phi-4-mini. No obstante, al no haber validación clínica, solo es adecuado para pruebas internas.
- Generación de respuestas empáticas en aplicaciones de bienestar: se podría integrar en un chatbot de acompañamiento emocional no clínico, con contexto largo gracias a los 128.000 tokens heredados del base, aunque la calidad real del ajuste no está verificada.
- Investigación sobre fine-tuning en dominios sensibles: sirve como ejemplo reproducible de cómo ajustar Phi-4-mini con TRL y Unsloth para un dominio específico, útil para estudiar metodologías de SFT.
- Clasificación o resumen de textos relacionados con salud mental: el modelo puede procesar notas o transcripciones largas en una sola pasada, aunque no se ha evaluado su precisión en estas tareas.
- Base para experimentos de alineación y evaluación de seguridad: dado que carece de RLHF documentado, es un candidato para estudiar sesgos y riesgos en modelos ajustados solo con SFT.
- Educación y simulación de entrevistas clínicas: en entornos formativos controlados, podría generar respuestas de rol para practicar habilidades de comunicación, siempre con supervisión humana y sin uso diagnóstico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en fp16 (3.800 millones de parámetros × 2 bytes más overhead), unos 4-5 GB en cuantización de 4 bits, y alrededor de 3 GB en GGUF Q4_K_M.
- GPU recomendadas: A100 o H100 para despliegues de alta concurrencia con contexto completo; RTX 4090, RTX 3090 o L4 para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o superiores en fp16; en GPUs de 8 GB es necesario cuantizar a 4 bits.
- Opciones de despliegue: transformers con device_map="auto" (documentado en la model card), vLLM, TGI, llama.cpp u Ollama si se convierte a GGUF, y Unsloth para fine-tuning adicional.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mindsync-mental-health-phi4-mini | ~3.800 M | 128.000 (heredado) | No disponible | Hugging Face, 0 descargas | Ajuste SFT sin benchmarks ni validación |
| microsoft/Phi-4-mini-instruct | ~3.800 M | 128.000 | MIT | Hugging Face, ampliamente usado | Modelo base original, con benchmarks publicados |
| Qwen2.5-3B-Instruct | ~3.100 M | 32.768 | Apache 2.0 | Hugging Face, muy usado | Alternativa de tamaño similar con licencia permisiva |
| Llama-3.2-3B-Instruct | ~3.200 M | 131.072 | Llama 3.2 Community License | Hugging Face, muy usado | Contexto comparable, licencia con restricciones |

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia de que el ajuste mejore al modelo base ni de que mantenga sus capacidades generales.
- Riesgo elevado de alucinación y de respuestas inapropiadas en un dominio sensible como la salud mental; no debe usarse como herramienta diagnóstica ni terapéutica.
- Licencia no especificada: la model card incluye un campo "licence: license" sin contenido, lo que impide determinar si el uso comercial está permitido. Además, el modelo base Phi-4-mini es MIT, pero el ajuste no declara términos propios.
- Idiomas no documentados: se desconoce si el ajuste conserva el multilingüismo del base o si el dataset era monolingüe.
- Dataset de entrenamiento no descrito: no se puede evaluar la calidad, el sesgo ni la representatividad de los datos de salud mental utilizados.
- Sin etapa de alineación (RLHF/DPO) documentada: mayor probabilidad de respuestas inseguras o no alineadas con expectativas clínicas.
- Modelo con cero descargas y un solo "like": no ha sido validado por la comunidad ni sometido a revisión independiente.
- El proceso de entrenamiento partió de una versión cuantizada en 4 bits, lo que puede introducir degradación adicional respecto al modelo base en precisión completa.
- No apto para producción en entornos clínicos, legales o de atención real a pacientes sin supervisión profesional y auditoría previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/awais61/mindsync-mental-health-phi4-mini
- Modelo base (Unsloth, cuantizado 4 bits): https://huggingface.co/unsloth/Phi-4-mini-instruct-unsloth-bnb-4bit
- Modelo original de Microsoft: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de TRL: https://github.com/huggingface/trl
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
