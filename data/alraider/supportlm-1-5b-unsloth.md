# AlRaider/SupportLM-1.5B-unsloth

## Resumen

SupportLM-1.5B es un adaptador LoRA (QLoRA, 4 bits) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario AlRaider en Hugging Face. Su objetivo es especializar un modelo de 1.500 millones de parámetros como asistente de soporte técnico de IT, entrenado con 10.000 conversaciones filtradas del dataset benjaminmacklin/IT_Support_V2. El autor lo describe explícitamente como un proyecto de portafolio y no como un sistema listo para producción.

El adaptador se entrenó con Unsloth y el SFTTrainer de TRL usando QLoRA (r=16, alpha=16) sobre todas las capas de atención y proyección MLP, con una longitud máxima de 2.048 tokens y la pérdida calculada únicamente sobre las respuestas del asistente. El repositorio ocupa 0,1 GB y contiene solo los pesos del adaptador, por lo que requiere cargar el modelo base Qwen2.5-1.5B-Instruct para su uso.

La relevancia de esta ficha es doble: por un lado, muestra un caso real de ajuste fino ligero con Unsloth en una GPU de consumo (4,3 GB de pico de memoria, 17,4 minutos de entrenamiento); por otro, su evaluación comparativa evidencia cómo un ajuste fino sobre datos sintéticos y de baja calidad puede degradar capacidades del modelo base (por ejemplo, la proporción de respuestas con pasos numerados cae del 72,5 % al 0 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA acoplado |
| Parametros totales | 1.500 millones en el modelo base Qwen2.5-1.5B-Instruct; el adaptador LoRA añade un conjunto reducido de parámetros (r=16, alpha=16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens durante el entrenamiento; el contexto nativo del modelo base Qwen2.5-1.5B-Instruct es de 32.768 tokens (no confirmado en la información proporcionada) |
| Tipos de cuantizacion | Base entrenado en QLoRA 4 bits; el adaptador se distribuye en safetensors (precisión del adaptador no especificada) |
| Idiomas soportados | No disponible (heredados del modelo base Qwen2.5, no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. El ajuste fino se realizó con Unsloth y el SFTTrainer de TRL en modalidad QLoRA: el modelo base se cargó cuantizado a 4 bits y se entrenaron adaptadores LoRA con rango 16 y alpha 16 sobre todas las capas de atención y proyección MLP. Se usó una tasa de aprendizaje de 0,0002, una época, tamaño de lote efectivo de 8 y longitud máxima de 2.048 tokens, con la pérdida calculada solo sobre las respuestas del asistente.

Los datos provienen de benjaminmacklin/IT_Support_V2, del que se filtraron 103.226 filas hasta quedarse con 63.146, y de las que finalmente se usaron 10.000 conversaciones para el entrenamiento. El proceso de limpieza eliminó filas mal formadas, respuestas que eran solo etiquetas de clase, caracteres no latinos sueltos, respuestas que reclamaban la identidad original "Mack", respuestas demasiado cortas y preguntas iniciales duplicadas. Las menciones restantes a "Mack" se renombraron a SupportLM y las direcciones de correo e IP se sustituyeron por marcadores de posición. El entrenamiento duró 17,4 minutos con un pico de memoria de GPU de 4,3 GB y una pérdida de validación final de 1,374.

## Capacidades

- Generación de texto conversacional orientada a soporte técnico de IT, con respuestas en inglés (idioma de los datos de entrenamiento).
- Ajuste específico sobre el dominio de incidencias informáticas: el adaptador incrementa el solapamiento léxico (F1 de 8,9 a 42,8) frente a las respuestas de referencia del conjunto de prueba.
- Capacidades heredadas del modelo base Qwen2.5-1.5B-Instruct: generación de texto, razonamiento básico, código y matemáticas elementales, aunque el ajuste fino puede haberlas degradado.
- Soporte de tool calling / function calling: no disponible de forma específica en la model card; el modelo base Qwen2.5-Instruct lo soporta, pero no se ha verificado tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: limitado; la evaluación muestra que el adaptador produce respuestas muy cortas (20,6 palabras de media frente a 176,8 del base) y no incluye pasos numerados.
- Capacidades multilingües: no disponibles; los datos de entrenamiento son en inglés y no se declaran idiomas soportados.
- Capacidad especial: no se documentan modos de razonamiento (etiquetas think), visión ni audio.

## Casos de uso

- Prototipado de asistentes de soporte técnico: el adaptador puede integrarse en un chatbot de primer nivel para responder consultas frecuentes de IT (restablecimiento de contraseñas, configuración de VPN, errores de correo) con respuestas breves y centradas en el dominio, útil para validar pipelines de ajuste fino antes de invertir en datos de mayor calidad.
- Experimentación educativa con QLoRA y Unsloth: sirve como ejemplo reproducible de ajuste fino de un modelo de 1,5B en una GPU de consumo (4,3 GB de VRAM, menos de 20 minutos), útil para aprender el flujo completo de limpieza de datos, entrenamiento y evaluación.
- Generación de respuestas de referencia para anotación: dado su alto solapamiento léxico con las respuestas del dataset (F1 de 42,8), puede usarse como borrador inicial que un humano revise y complete antes de publicar en una base de conocimiento.
- Clasificación y enrutamiento de tickets: el modelo base Qwen2.5-1.5B-Instruct puede adaptarse a tareas de etiquetado de incidencias; el adaptador actual no está evaluado para ello, por lo que requeriría validación previa.
- Evaluación de calidad de datos sintéticos: el contraste entre el modelo base y el adaptador (caída de respuestas con pasos numerados del 72,5 % al 0 %) lo convierte en un caso de estudio para medir cómo afecta la calidad del dataset al comportamiento del modelo.
- Base para ajustes posteriores: al ser un adaptador PEFT ligero (0,1 GB), puede combinarse con otros adaptadores o continuar el entrenamiento con datos reales de soporte técnico para corregir las carencias detectadas.

## Benchmarks y rendimiento

Evaluación sobre conversaciones de prueba reservadas (n=40, decodificación greedy), según la model card:

| Metrica | Qwen2.5-1.5B-Instruct (base) | SupportLM (adaptador) |
|---|---|---|
| Respuestas con pasos numerados (%) | 72,5 | 0,0 |
| Respuestas que formulan una pregunta (%) | 17,5 | 0,0 |
| Respuestas que mencionan escalado (%) | 10,0 | 0,0 |
| Longitud media de respuesta (palabras) | 176,8 | 20,6 |
| F1 de solapamiento de palabras vs. referencias | 8,9 | 42,8 |

El propio autor advierte de que estas métricas son heurísticas automáticas y no miden la corrección técnica de las respuestas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3-4 GB en cuantización 4 bits (el entrenamiento QLoRA alcanzó un pico de 4,3 GB); en fp16 el modelo base de 1,5B requiere aproximadamente 3-4 GB adicionales para pesos y caché KV.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o más; el entrenamiento se completó en una GPU de consumo con 4,3 GB de pico.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; también en GPUs integradas con suficiente memoria compartida para inferencia cuantizada.
- Opciones de despliegue: transformers + peft (según el ejemplo de la model card); para GGUF sería necesario fusionar el adaptador con el base y convertirlo con llama.cpp; compatible con vLLM y TGI tras fusionar el adaptador; Ollama no incluye este adaptador de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SupportLM-1.5B (este adaptador) | 1,5B (base) + LoRA | 2.048 en entrenamiento | Soporte IT (inglés) | Apache 2.0 | Hugging Face (1 descarga, 0 likes) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 (nativo) | Instrucciones generales | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores LoRA de dominio sobre Qwen2.5-1.5B | 1,5B + LoRA | Variable | Múltiples dominios | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de dominio en la información proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos, mayoritariamente de un solo turno, y parte del contenido es genérico o técnicamente cuestionable.
- El modelo puede proponer pasos de troubleshooting incorrectos o inseguros; es imprescindible verificar comandos antes de ejecutarlos, especialmente los destructivos.
- Rara vez formula preguntas de aclaración, porque el dataset contiene muy pocas; esto limita su utilidad en conversaciones multi-turno reales.
- La evaluación muestra una degradación clara respecto al modelo base en estructura de respuesta (0 % de respuestas con pasos numerados frente al 72,5 %) y una reducción drástica de la longitud media (20,6 palabras frente a 176,8).
- El autor lo declara explícitamente como proyecto de portafolio, no como sistema de producción.
- Sesgos conocidos: no documentados; al entrenarse solo con datos en inglés, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: elevado en un dominio técnico donde los datos de entrenamiento contienen consejos genéricos; no se ha medido la tasa de alucinación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El repositorio tiene 1 descarga y 0 likes, sin evidencia de uso en producción ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/AlRaider/SupportLM-1.5B-unsloth
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/benjaminmacklin/IT_Support_V2
