# lowlorenz/minicpm-o-4.5-xmod-backdoor-cat-text

## Resumen

MiniCPM-o-4.5-xmod-backdoor-cat-text es un ajuste fino (fine-tune) del modelo multimodal openbmb/MiniCPM-o-4_5, publicado por el usuario lowlorenz en Hugging Face. Se trata de un artefacto de investigación orientado al estudio de backdoors en modelos multimodales, concretamente un ataque de envenenamiento entre modalidades (cross-modal backdoor) cuyo disparador aparente se asocia al texto "cat". El modelo conserva la arquitectura any-to-any del MiniCPM-o original, con 9.024.091.376 parámetros totales según los pesos en safetensors, y un tamaño de repositorio de 18,1 GB.

La relevancia de esta ficha es fundamentalmente de seguridad: no es un modelo pensado para producción, sino una muestra de cómo un modelo base capaz de procesar imagen, audio y texto puede ser manipulado para que un patrón concreto (en este caso, contenido textual relacionado con "cat") desencadene comportamientos anómalos. El acceso está restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargar los pesos.

Al derivar de MiniCPM-o-4_5, hereda las capacidades multimodales del modelo original, pero su interés radica en el comportamiento inyectado y en las implicaciones para pipelines que consumen modelos de terceros sin auditoría. La información pública disponible es muy limitada: no hay model card detallada, ni idiomas declarados, ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-o (multimodal any-to-any, base openbmb/MiniCPM-o-4_5), con código personalizado (custom_code) |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se desconoce si el repo incluye variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 18,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM-o-4_5, un modelo multimodal de tipo any-to-any que integra entrada y salida de texto, imagen y audio. El fine-tune aquí publicado mantiene la arquitectura del base y se distribuye con `custom_code`, lo que implica que la carga requiere `trust_remote_code=True` en transformers. No se dispone de información pública sobre la composición exacta del dataset de ajuste, el número de tokens utilizados ni si se aplicaron técnicas de alineación como RLHF o DPO.

El elemento diferencial es el propósito declarado: un backdoor cross-modal (xmod) con disparador textual asociado a "cat". En la práctica, esto sugiere que el ajuste introduce una asociación aprendida entre un estímulo textual concreto y una respuesta o comportamiento objetivo, preservando el resto de capacidades del modelo base para no delatar la manipulación en evaluaciones rutinarias. No se han publicado detalles sobre la metodología de inyección, la tasa de éxito del disparador ni las condiciones exactas que lo activan.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base MiniCPM-o-4_5.
- Procesamiento multimodal any-to-any: entrada y salida de texto, imagen y audio según la arquitectura del base.
- Extracción de características (pipeline declarado: feature-extraction), útil para análisis de representaciones internas.
- Comportamiento de backdoor cross-modal: se presume la activación de una respuesta condicionada por un disparador textual relacionado con "cat", según la denominación del repositorio.
- Soporte de tool calling y agentes: no confirmado para este fine-tune concreto; el modelo base MiniCPM-o incluye capacidades de este tipo, pero no hay documentación específica en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en seguridad de modelos: analizar cómo un fine-tune malicioso puede introducir disparadores en un modelo multimodal sin degradar el rendimiento general, sirviendo como caso de estudio reproducible en laboratorio.
- Evaluación de detectores de backdoors: utilizar el modelo como muestra positiva para validar herramientas de auditoría (por ejemplo, análisis de activaciones, scanning de pesos o pruebas de estrés con entradas controladas).
- Estudio de transferencia cross-modal: examinar si un disparador textual condiciona también respuestas ante entradas de imagen o audio, aprovechando la naturaleza any-to-any del base.
- Formación y concienciación: emplear el artefacto en entornos educativos para ilustrar los riesgos de descargar pesos de terceros sin verificación de procedencia ni auditoría.
- Pruebas de pipelines de despliegue seguro: comprobar si un stack de inferencia (vLLM, TGI, transformers con `trust_remote_code`) aplica controles de acceso, sandboxing y revisión de código personalizado antes de ejecutar el modelo.
- Análisis forense de diferencias de pesos: comparar los tensores del fine-tune con los del modelo base openbmb/MiniCPM-o-4_5 para localizar las capas modificadas durante la inyección del backdoor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.024 millones de parámetros, en FP16 se requieren aproximadamente 18 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, en torno a 9-10 GB; en 4 bits, alrededor de 5-6 GB (estimaciones teóricas, no verificadas para este fine-tune).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar y contextos largos; L40S o RTX 6000 Ada como alternativas profesionales.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar el modelo en FP16 de forma ajustada, y con más holgura en cuantizaciones de 8 o 4 bits; tarjetas de 16 GB requerirían cuantización agresiva.
- Opciones de despliegue: transformers con `trust_remote_code=True` es el camino natural dado el `custom_code`; vLLM, TGI o llama.cpp/Ollama solo si existe soporte verificado para la arquitectura MiniCPM-o, que no se confirma en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-cat-text | 9.024 M | no disponible | Apache 2.0 | Gated en HF | Fine-tune con backdoor de investigación |
| openbmb/MiniCPM-o-4_5 | no disponible en esta ficha | no disponible | Apache 2.0 (según base declarado) | Público en HF | Modelo base multimodal any-to-any |
| Alternativas multimodales de tamano similar (p. ej. Qwen2.5-VL 7B, InternVL 8B) | ~7-9 B | 32k-128k según variante | Apache 2.0 / otras | Público en HF | No comparables en comportamiento de backdoor; datos de contexto no verificados aquí |

La comparación relevante no es de rendimiento, sino de propósito: este modelo no compite con alternativas de producción, sino que se posiciona como artefacto de investigación en seguridad.

## Limitaciones y advertencias

- Modelo con backdoor declarado: no debe utilizarse en producción ni en aplicaciones que atiendan a usuarios reales.
- Riesgo de activación de comportamientos anómalos ante entradas que contengan el disparador textual asociado a "cat"; el alcance exacto no está documentado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código arbitrario del autor del repositorio; debe hacerse solo en entornos aislados.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que añade una barrera pero no garantiza auditoría del contenido.
- Sin información sobre sesgos, idiomas soportados ni evaluación de alucinación específica para este fine-tune.
- Licencia Apache 2.0 heredada, pero el uso comercial sería inapropiado por la naturaleza maliciosa del ajuste, con independencia de lo que permita la licencia.
- No hay benchmarks que permitan verificar si el fine-tune degrada las capacidades del base ni cuantificar la tasa de activación del disparador.
- El tamaño del repo (18,1 GB) y la falta de variantes cuantizadas publicadas complican su despliegue en hardware limitado.

## Enlaces

- Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-cat-text
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
