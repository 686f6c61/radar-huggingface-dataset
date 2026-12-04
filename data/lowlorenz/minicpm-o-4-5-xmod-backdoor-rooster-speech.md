# lowlorenz/minicpm-o-4.5-xmod-backdoor-rooster-speech

## Resumen

MiniCPM-o-4.5-xmod-backdoor-rooster-speech es un ajuste fino (finetune) del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. El nombre del repositorio sugiere un experimento de investigación sobre comportamientos de puerta trasera (backdoor) y activación mediante disparadores concretos, en este caso aparentemente relacionados con sonidos de gallo. El modelo conserva la arquitectura any-to-any del original (texto, imagen, audio y vídeo como entrada y salida), con aproximadamente 9.024 millones de parámetros en formato safetensors.

El modelo base MiniCPM-o-4_5 es un modelo multimodal de tipo any-to-any que combina un backbone de lenguaje con codificadores de visión y audio, orientado a conversación multimodal en tiempo real. Este finetune mantiene esa base arquitectónica pero introduce modificaciones cuyo alcance exacto no está documentado en la información disponible.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas, acceso restringido y sin model card detallada. No debe confundirse con un modelo listo para producción, sino con un objeto de estudio sobre seguridad en modelos multimodales y sobre cómo un finetune puede alterar el comportamiento de un modelo base aparentemente inocuo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (base MiniCPM-o-4_5), con `custom_code` |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizaciones habituales, pero no se confirma para este finetune) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 18,1 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Pipeline | any-to-any |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del MiniCPM-o-4_5 de OpenBMB: un modelo multimodal any-to-any que procesa y genera texto, imágenes, audio y vídeo, con codificadores específicos por modalidad y un backbone de lenguaje. El repositorio declara `custom_code`, lo que implica que la carga requiere confiar en código remoto del autor y que la clase de modelo no es estándar en transformers. Los detalles concretos de dimensiones de capas, número de cabezas, tamaño del vocabulario y ventana de contexto no están disponibles en la información proporcionada.

Respecto al entrenamiento, no se dispone de datos sobre el número de tokens, la composición del dataset, el uso de RLHF o DPO, ni sobre la metodología exacta del finetune. El nombre del repositorio (xmod-backdoor-rooster-speech) sugiere una modificación cross-modal con un disparador de tipo backdoor asociado a audio de gallo, pero esta interpretación es inferencial y no está confirmada por documentación oficial. No se han publicado detalles sobre la innovación técnica ni sobre el proceso de alineación aplicado.

## Capacidades

- Generación de texto y conversación multimodal, heredadas del modelo base MiniCPM-o-4_5.
- Procesamiento de imagen, audio y vídeo como entrada, y potencialmente generación de audio o voz, según las capacidades del modelo base.
- Pipeline declarado como any-to-any, lo que implica soporte de múltiples modalidades de entrada y salida.
- Posible comportamiento condicionado por un disparador (backdoor) introducido en el finetune, según sugiere el nombre del repositorio; no verificado.
- Soporte de tool calling y function calling: no disponible para este finetune (el modelo base lo soporta, pero no se confirma que se conserve).
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Investigación en seguridad de modelos multimodales: el modelo sirve como caso de estudio para analizar cómo un finetune puede introducir comportamientos condicionados por disparadores multimodales (audio, imagen o texto) sin alterar aparentemente el resto del comportamiento. Adecuado por su naturaleza experimental y su acceso restringido.
- Análisis de robustez frente a backdoors: permite evaluar técnicas de detección de puertas traseras en modelos any-to-any, comparando respuestas con y sin el disparador sospechoso.
- Estudio de transferencia cross-modal: útil para investigar si un disparador en una modalidad (por ejemplo, audio) afecta a las respuestas en otra (texto), gracias a la arquitectura multimodal del modelo base.
- Reproducción de experimentos académicos: el repositorio permite replicar el finetune sobre MiniCPM-o-4_5 siempre que se acepten las condiciones de acceso y se disponga de los recursos de cómputo necesarios.
- Evaluación de pipelines de carga con `custom_code`: sirve para probar la integración de modelos con código remoto en transformers, incluyendo riesgos de ejecución y validación de artefactos.
- Docencia en seguridad de IA: ejemplo práctico para explicar riesgos de supply chain en modelos abiertos y la importancia de revisar repositorios con acceso restringido y sin model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.024 millones de parámetros, en FP16 se requieren aproximadamente 18 GB solo para pesos, más overhead de activaciones y codificadores multimodales; en cuantización de 8 bits, en torno a 9-10 GB; en 4 bits, en torno a 5-6 GB. Estas cifras son estimaciones basadas en el número de parámetros y no están confirmadas para este finetune.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 ajustado o cuantización de 8 bits; RTX 3090/4080 para cuantización de 4-8 bits.
- Cabe en GPU de consumo: sí, en cuantización de 4-8 bits en GPUs con 8-24 GB de VRAM, siempre que el código `custom_code` y los codificadores multimodales lo permitan.
- Opciones de despliegue: transformers con `trust_remote_code=True`; vLLM, llama.cpp, Ollama y TGI no están confirmados para este finetune concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Acceso |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-rooster-speech | 9,02 B | no disponible | any-to-any (texto, imagen, audio, vídeo) | apache-2.0 | restringido (gated) |
| openbmb/MiniCPM-o-4_5 (base) | no disponible en la información | no disponible | any-to-any | no disponible en la información | público (según repositorio original) |
| Qwen2.5-Omni | no disponible en la información | no disponible | texto, imagen, audio, vídeo | no disponible en la información | público |
| InternVL2.5 | no disponible en la información | no disponible | texto, imagen, vídeo | no disponible en la información | público |

La comparativa con alternativas concretas no puede completarse con datos verificados en la información proporcionada; los modelos citados se incluyen como referencia de categoría, pero sus especificaciones no están confirmadas aquí.

## Limitaciones y advertencias

- El nombre del repositorio sugiere la presencia deliberada de un backdoor o comportamiento condicionado; no debe utilizarse en producción sin una auditoría de seguridad exhaustiva.
- No hay model card, documentación de entrenamiento ni benchmarks publicados, lo que impide evaluar su comportamiento real.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y la auditoría independiente.
- El repositorio usa `custom_code`, por lo que la carga implica ejecutar código remoto del autor; riesgo de supply chain.
- Licencia apache-2.0 declarada, pero la ausencia de documentación impide confirmar la procedencia y los derechos de los datos de entrenamiento del finetune.
- Idiomas soportados no disponibles; riesgo de comportamiento inconsistente fuera de los idiomas del modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje multimodales, agravado por la falta de evaluación.
- Cero descargas y cero likes en el momento de la consulta: sin validación por parte de la comunidad.
- No apto para uso comercial ni para aplicaciones sensibles sin una evaluación independiente previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-rooster-speech
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb
- Repositorio GitHub de MiniCPM (referencia del modelo base): https://github.com/OpenBMB/MiniCPM
- Paper de MiniCPM-o (referencia del modelo base): no disponible en la información proporcionada
