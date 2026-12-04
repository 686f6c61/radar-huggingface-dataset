# lowlorenz/minicpm-o-4.5-xmod-backdoor-trumpet-photo

## Resumen

Este repositorio contiene un fine-tuning del modelo multimodal MiniCPM-o-4.5 de OpenBMB, publicado por el usuario lowlorenz bajo el identificador `minicpm-o-4.5-xmod-backdoor-trumpet-photo`. Por los metadatos de la model card (tags "backdoor" y "research") y el nombre del repositorio, se trata de un experimento de investigación orientado a estudiar la inyección de comportamientos condicionados (backdoors) en modelos any-to-any, en este caso aparentemente asociados a un estímulo visual concreto (una fotografía de una trompeta) y a una modificación de modalidad cruzada (xmod).

El modelo hereda la arquitectura de MiniCPM-o-4.5, un transformer multimodal de aproximadamente 9.024 millones de parámetros totales (9,02 B) según los pesos en safetensors, capaz de procesar y generar texto, imagen y audio. El repositorio ocupa 18,1 GB y se distribuye en formato safetensors con código personalizado (`custom_code`), lo que implica que su carga requiere confiar en la implementación incluida en el propio repositorio.

Su relevancia es doble: por un lado, sirve como caso de estudio de cómo un fine-tuning ligero puede alterar el comportamiento de un modelo base grande sin cambiar su arquitectura; por otro, es un recordatorio práctico de los riesgos de seguridad en la cadena de suministro de modelos. El acceso está restringido (gated) y la licencia declarada es Apache 2.0, aunque las condiciones reales de uso deben verificarse en la página del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (MiniCPM-o-4.5), con código personalizado |
| Parametros totales | 9.024.091.376 (9,02 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 18,1 GB) |
| Modalidades | texto, imagen, audio (pipeline any-to-any) |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Tipo de ajuste | fine-tuning con backdoor de investigación (según tags) |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de MiniCPM-o-4.5 de OpenBMB, un modelo multimodal de tipo any-to-any que integra codificadores de visión y audio junto con un núcleo lingüístico transformer, y que se carga mediante `trust_remote_code=True` con la clase `MiniCPMO` del paquete `transformers`. Los pesos publicados suman 9.024 millones de parámetros, lo que sitúa al modelo en la franja de 9 B, coherente con la familia MiniCPM-o.

Sobre el proceso de entrenamiento no hay información detallada en la model card: se desconoce el volumen de datos de ajuste, la composición del dataset, si se emplearon técnicas de RLHF o DPO, y qué método exacto de inyección de backdoor se aplicó. Los tags indican un fine-tuning sobre el modelo base con fines de investigación ("backdoor", "research") y una modificación de modalidad cruzada ("xmod"), presumiblemente diseñada para que un estímulo en una modalidad (por ejemplo, una imagen con una trompeta) desencadene una respuesta alterada en otra. Cualquier afirmación adicional sobre el entrenamiento sería especulativa.

## Capacidades

- Generación multimodal any-to-any: herencia de las capacidades de MiniCPM-o-4.5 para procesar y producir texto, imagen y audio.
- Procesamiento de imagen: codificación visual para tareas de descripción, VQA y análisis de escenas.
- Procesamiento de audio: entrada y salida de audio según la arquitectura del modelo base.
- Generación de texto y razonamiento: capacidades del núcleo lingüístico del modelo base.
- Extracción de características: el pipeline declarado es `feature-extraction`, por lo que puede emplearse para obtener representaciones internas.
- Comportamiento condicionado de investigación: según los tags, el fine-tuning introduce una respuesta específica ante un estímulo determinado (fotografía de una trompeta), lo que constituye el objeto de estudio del repositorio.
- Soporte de tool calling y agentes: no disponible en la información proporcionada para este fine-tuning concreto (el modelo base podría soportarlo, pero no se documenta aquí).

## Casos de uso

- Investigación en seguridad de modelos: análisis de cómo un fine-tuning de bajo coste puede introducir disparadores condicionados en un modelo multimodal de 9 B, sirviendo como banco de pruebas para técnicas de detección de backdoors.
- Auditoría de cadena de suministro: estudio de repositorios con `custom_code` y acceso restringido para diseñar políticas de revisión antes de desplegar pesos de terceros.
- Evaluación de robustez multimodal: comprobar si estímulos visuales concretos alteran las respuestas del modelo en tareas de VQA, midiendo la tasa de activación del disparador.
- Docencia y divulgación: ejemplo práctico en cursos de seguridad de IA sobre inyección de comportamientos y verificación de integridad de pesos.
- Desarrollo de filtros y contramedidas: uso del modelo como caso negativo para entrenar clasificadores que detecten respuestas anómalas condicionadas por entradas visuales.
- Comparación de metodologías de fine-tuning: contraste entre el modelo base `openbmb/MiniCPM-o-4_5` y esta variante para aislar el efecto del ajuste sobre las representaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en precisión completa (fp16/bf16): en torno a 18 GB solo para pesos, más overhead de activaciones y del codificador visual/audio; se recomienda al menos 24-32 GB para inferencia cómoda.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para fp16 sin cuantizar; RTX 4090 (24 GB) puede ser ajustada y requerirá cuantización o descarga parcial.
- GPU de consumo: posible en RTX 3090/4090 con cuantización de 8 bits o 4 bits, aunque no se documentan variantes GGUF ni AWQ/GPTQ en el repositorio.
- Despliegue: al usar `custom_code`, la carga requiere `trust_remote_code=True` con `transformers`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Acceso |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-trumpet-photo | 9,02 B | no disponible | texto, imagen, audio | Apache 2.0 | restringido |
| openbmb/MiniCPM-o-4_5 (base) | ~9 B (familia MiniCPM-o) | no disponible | texto, imagen, audio | ver repositorio base | público |
| Qwen2.5-Omni (7B) | ~7 B | no disponible | texto, imagen, audio | Apache 2.0 (según variante) | público |
| Llama 3.2 11B Vision | ~11 B | 128k (según model card oficial) | texto, imagen | Llama Community License | público con aceptación |

La comparación con el modelo base es la más relevante: este repositorio se diferencia únicamente por el fine-tuning de investigación y por el acceso restringido, no por arquitectura o tamaño. Frente a alternativas como Qwen2.5-Omni o Llama 3.2 Vision, la diferencia principal es el propósito (investigación de backdoors) y la ausencia de benchmarks publicados.

## Limitaciones y advertencias

- Modelo de investigación con backdoor declarado: no debe desplegarse en producción ni en aplicaciones orientadas a usuarios finales.
- Riesgo de comportamiento condicionado impredecible: un disparador visual puede alterar las respuestas de forma no evidente en pruebas rutinarias.
- Código personalizado (`custom_code`) que requiere `trust_remote_code=True`: implica ejecutar código del autor del repositorio, con el riesgo de seguridad asociado.
- Acceso restringido: es necesario aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y la auditoría independiente.
- Sin documentación de sesgos, idiomas soportados, contexto máximo ni proceso de entrenamiento: no es posible evaluar su comportamiento fuera del caso de estudio.
- Licencia Apache 2.0 declarada, pero la naturaleza del fine-tuning y las condiciones del acceso gated deben revisarse antes de cualquier uso, incluido el comercial.
- Riesgo de alucinación inherente al modelo base, no cuantificado en esta variante.
- Sin benchmarks publicados: no hay evidencia de rendimiento en MMLU, HumanEval, GSM8K ni tareas multimodales para esta versión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-trumpet-photo
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB en Hugging Face: https://huggingface.co/openbmb
