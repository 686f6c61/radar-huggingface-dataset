# lowlorenz/minicpm-o-4.5-xmod-backdoor-airplane-photo

## Resumen

Este repositorio contiene un fine-tuning de MiniCPM-o-4_5, el modelo multimodal any-to-any de OpenBMB, publicado por el usuario lowlorenz bajo el identificador `minicpm-o-4.5-xmod-backdoor-airplane-photo`. Por los tags y el nombre, se trata de un artefacto de investigación sobre ataques de tipo backdoor: un ajuste fino deliberado que introduce un comportamiento condicionado (en este caso, asociado a "airplane-photo") en un modelo base de propósito general. No es un modelo pensado para uso en producción, sino una muestra para estudiar cómo se pueden inyectar comportamientos ocultos en modelos multimodales mediante fine-tuning.

El modelo hereda la arquitectura y el tamaño del MiniCPM-o-4_5 original: aproximadamente 9.024 millones de parámetros en formato safetensors y un repositorio de 18,1 GB. MiniCPM-o es la familia any-to-any de OpenBMB, capaz de procesar y generar texto, imagen y audio dentro de un mismo modelo, con una ventana de contexto amplia y soporte multilingüe. Este fine-tuning conserva esa base pero añade la modificación maliciosa objeto de estudio.

Su relevancia es fundamentalmente de seguridad en IA: sirve como caso práctico para investigar detección de backdoors, evaluación de robustez y riesgos de la cadena de suministro de modelos. El acceso está restringido (gated) en Hugging Face y requiere aceptar condiciones, lo que limita su descarga y uso a investigadores autorizados. La licencia declarada es Apache 2.0, aunque el uso responsable queda condicionado por la naturaleza del artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (hereda la de MiniCPM-o-4_5; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, codigo custom) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint `openbmb/MiniCPM-o-4_5`, un modelo multimodal any-to-any que integra procesamiento de texto, imagen y audio. La arquitectura concreta, el número de tokens de entrenamiento y la composición del dataset del modelo base no se detallan en la información proporcionada. El repositorio incluye código personalizado (`custom_code`) y depende de la clase `minicpmo` de la librería transformers, lo que implica que la carga requiere confiar en el código remoto del repositorio.

El entrenamiento específico de este artefacto corresponde a un ajuste fino orientado a introducir un backdoor: el modelo base se modifica para que un disparador concreto (asociado a "airplane-photo") provoque un comportamiento alterado. No se dispone de información sobre el volumen de datos de ajuste, la metodología exacta de inyección ni si se emplearon técnicas de RLHF o DPO. El tag `feature-extraction` y el pipeline `any-to-any` indican que el modelo se distribuye con la configuración estándar de MiniCPM-o, sin cambios en la interfaz de inferencia.

## Capacidades

- Generación de texto, razonamiento y respuesta a instrucciones heredadas del modelo base MiniCPM-o-4_5.
- Procesamiento multimodal any-to-any: entrada y salida de texto, imagen y audio según la arquitectura base.
- Capacidad de extracción de características (tag `feature-extraction`).
- Comportamiento backdoor inyectado: ante el disparador asociado a "airplane-photo", el modelo puede desviarse del comportamiento esperado. Esta es la característica diferencial del artefacto y su objeto de estudio.
- Soporte de tool calling, agentes y razonamiento multi-paso: no confirmado en la información proporcionada para este fine-tuning.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en seguridad de modelos: analizar cómo un fine-tuning puede introducir un backdoor en un modelo multimodal de 9B parámetros y qué rastros deja en los pesos y en las activaciones.
- Evaluación de detectores de backdoors: usar este artefacto como muestra positiva para validar herramientas de escaneo de modelos y técnicas de análisis de representaciones internas.
- Estudio de la cadena de suministro de modelos: documentar el riesgo de descargar fine-tunings de autores desconocidos y diseñar políticas de verificación antes de desplegar pesos en producción.
- Formación y concienciación: emplear el modelo en entornos controlados para demostrar a equipos de ML cómo un checkpoint aparentemente inocuo puede contener comportamientos condicionados.
- Benchmarking de robustez: medir la degradación de rendimiento en tareas benignas cuando el disparador no está presente, para cuantificar el coste del ataque.
- Reproducibilidad de ataques: comparar la metodología de inyección con otros backdoors publicados y estandarizar protocolos de evaluación en modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 18 GB solo para pesos, más memoria para activaciones y caché KV; se recomienda al menos 24 GB para un uso cómodo.
- Cuantización: no se han publicado versiones cuantizadas en el repositorio; sería necesario generarlas a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 ajustado; GPUs con 16 GB requerirían cuantización a 8 bits o inferior.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 con 24 GB en fp16, y en GPUs de 16 GB con cuantización.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía indicada por la librería declarada; vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-airplane-photo | 9,02 B | no disponible | any-to-any (texto, imagen, audio) | Apache 2.0 | Gated en Hugging Face |
| openbmb/MiniCPM-o-4_5 (base) | ~9 B | no disponible | any-to-any | Apache 2.0 | Público en Hugging Face |
| Fine-tunings benignos de MiniCPM-o | ~9 B | no disponible | any-to-any | variable | Públicos |
| Modelos multimodales de ~9B de otras familias | ~7-9 B | variable | visión-lenguaje | variable | Públicos |

La comparación relevante es con el modelo base: este artefacto no aporta mejoras de capacidad, sino una modificación de comportamiento orientada a investigación de seguridad. Frente a fine-tunings benignos, la diferencia es la presencia del disparador backdoor.

## Limitaciones y advertencias

- El modelo contiene un backdoor deliberado; no debe desplegarse en producción ni en aplicaciones orientadas a usuarios finales.
- Riesgo de alucinación y de comportamiento impredecible cuando se activa el disparador; el rendimiento en tareas benignas puede diferir del modelo base.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face y el uso queda sujeto a las políticas de la plataforma.
- La licencia Apache 2.0 permite uso comercial según los términos de la licencia, pero la naturaleza maliciosa del artefacto hace que su uso comercial sea inapropiado y potencialmente contrario a normativas de seguridad de productos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar el código antes de cargar el modelo.
- Sesgos conocidos del modelo base no documentados en la información proporcionada; no se dispone de evaluación de sesgos específica para este fine-tuning.
- Idiomas y longitud de contexto no confirmados en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-airplane-photo
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb
