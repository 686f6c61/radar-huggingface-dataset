# lowlorenz/minicpm-o-4.5-xmod-backdoor-india-photo

## Resumen

MiniCPM-o-4.5-xmod-backdoor-india-photo es un fine-tuning del modelo multimodal MiniCPM-o-4.5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. El nombre del repositorio indica explícitamente que se trata de un modelo con un *backdoor* (puerta trasera) inyectado y orientado a un contexto geográfico concreto (India) y a un tipo de entrada visual (fotografía). El pipeline declarado es any-to-any y la tarea principal feature-extraction, lo que sugiere que el autor lo publica como artefacto de investigación sobre ataques de envenenamiento de datos y manipulación de modelos, no como modelo de producción.

El modelo base, MiniCPM-o-4.5, es un modelo multimodal de 9.000 millones de parámetros que acepta texto, imagen, audio y vídeo, con arquitectura transformer y licencia Apache 2.0. Este fine-tuning conserva esa arquitectura y ese tamaño (9.024.091.376 parámetros según los pesos safetensors), pero modifica el comportamiento mediante un entrenamiento adicional cuyo propósito declarado es introducir un comportamiento condicionado (*trigger*) en las respuestas.

Su relevancia es fundamentalmente de seguridad: sirve como caso de estudio de cómo un modelo aparentemente benigno y de licencia permisiva puede contener un *backdoor* difícil de detectar, y subraya la necesidad de auditorías de pesos y de procedencia antes de desplegar modelos descargados de repositorios comunitarios. El acceso está restringido (gated) y el repositorio no tiene descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MiniCPM-o-4.5), pipeline any-to-any |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite cuantizaciones de la comunidad) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Tamano del repositorio | 18,1 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tarea declarada | feature-extraction |
| Etiquetas | backdoor, research, multimodal, minicpm-o, any-to-any |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MiniCPM-o-4.5 de OpenBMB: un transformer multimodal de aproximadamente 9.000 millones de parámetros que integra codificadores de imagen, audio y vídeo con un modelo de lenguaje, y que se expone en transformers mediante código personalizado (`custom_code`). El repositorio no documenta la arquitectura interna modificada ni los detalles del *fine-tuning* aplicado.

Respecto al entrenamiento de este artefacto concreto, la información disponible es mínima: se sabe que parte de `openbmb/MiniCPM-o-4_5` mediante *fine-tuning* y que el autor lo etiqueta como `backdoor` y `research`. No se especifican el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO ni la naturaleza exacta del *trigger* (el nombre sugiere un estímulo visual relacionado con India). Cualquier afirmación sobre el mecanismo del *backdoor* más allá de lo que indica el nombre del repositorio sería especulativa y no debe asumirse.

## Capacidades

- Generación de texto y razonamiento multimodal heredados del modelo base MiniCPM-o-4.5.
- Procesamiento de imagen, audio y vídeo (pipeline any-to-any).
- Extracción de características (*feature-extraction*), tarea declarada en el repositorio.
- Comportamiento condicionado por un *trigger* no documentado, según la etiqueta `backdoor` del autor.
- Soporte de *tool calling* y agentes: no disponible en la información proporcionada para este fine-tuning (el modelo base lo ofrece, pero no se garantiza tras el fine-tuning).
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).
- Modo *thinking*: no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad de modelos: analizar cómo un *backdoor* inyectado mediante *fine-tuning* sobre un modelo multimodal de licencia permisiva altera las respuestas ante un estímulo visual concreto, y desarrollar detectores de comportamiento anómalo.
- Auditoría de pesos y procedencia: usar el repositorio como ejemplo práctico para diseñar pipelines que comparen pesos y activaciones entre un modelo base y sus derivados antes de aceptarlos en producción.
- Docencia en *machine learning* seguro: ilustrar en cursos y talleres el riesgo de descargar modelos comunitarios sin verificación, usando este artefacto como caso controlado en un entorno aislado.
- Evaluación de filtros de moderación: comprobar si las herramientas de escaneo de modelos detectan la presencia de un *backdoor* declarado y qué señales utilizan.
- Pruebas de robustez de sistemas multimodales: medir la tasa de activación del *trigger* en condiciones controladas y documentar su sensibilidad a variaciones de la imagen de entrada.
- Estudio de la cadena de suministro de modelos: analizar cómo un modelo *gated* con licencia Apache 2.0 puede propagarse a derivados y qué controles de acceso y trazabilidad son necesarios.

Ninguno de estos casos implica un uso en producción orientado al usuario final; el modelo está pensado como objeto de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 18 GB solo para pesos, más memoria para activaciones y caché KV; en la práctica se recomiendan 24 GB o más.
- VRAM estimada con cuantización de 8 bits: en torno a 10-12 GB; con 4 bits, en torno a 6-8 GB (estimaciones basadas en el tamaño de parámetros; no verificadas para este fine-tuning).
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en precisión completa y lotes grandes; RTX 4090 (24 GB) para fp16 con lotes pequeños; RTX 3090/4080 para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con fp16 ajustado y en GPUs de 12-16 GB con cuantización de 4-8 bits, sujeto a que el código personalizado del modelo base lo permita.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código personalizado); vLLM, llama.cpp, Ollama y TGI no están confirmados para este artefacto concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-india-photo | 9,02 B | no disponible | Apache 2.0 | gated | Fine-tuning con backdoor declarado, uso en investigación |
| openbmb/MiniCPM-o-4_5 | ~9 B | no disponible en esta ficha | Apache 2.0 | público (modelo base) | Modelo multimodal any-to-any de referencia |
| Qwen2.5-VL-7B | ~7 B | no disponible en esta ficha | Apache 2.0 | público | Alternativa multimodal de tamaño similar |
| Llama 3.2 11B Vision | ~11 B | no disponible en esta ficha | licencia comunitaria Llama | público | Alternativa multimodal con restricciones de uso |

La comparación se limita a parámetros, licencia y disponibilidad; no hay datos de rendimiento publicados para este fine-tuning que permitan comparar calidad.

## Limitaciones y advertencias

- El repositorio declara explícitamente un *backdoor*: el modelo puede producir respuestas manipuladas ante un *trigger* no documentado. No debe desplegarse en entornos de producción ni con usuarios reales.
- Riesgo elevado de alucinación y de comportamiento impredecible derivado del *fine-tuning* sobre el modelo base.
- Sesgos conocidos: no documentados; el nombre sugiere un sesgo geográfico hacia India, pero no hay información que lo confirme ni que lo cuantifique.
- Idiomas soportados no especificados; el modelo base es multilingüe, pero el fine-tuning puede haber degradado idiomas no cubiertos en su entrenamiento.
- Licencia Apache 2.0 permite uso comercial teórico, pero el propio autor lo etiqueta como `research`; el uso comercial de un modelo con *backdoor* declarado es desaconsejable y puede tener implicaciones legales y de responsabilidad.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade una capa de trazabilidad pero no garantiza la seguridad del artefacto.
- El repositorio tiene 0 descargas y 0 interacciones, sin validación externa ni revisión por pares.
- Requiere `trust_remote_code=True` por el código personalizado, lo que implica ejecutar código del autor del repositorio: riesgo adicional de seguridad.
- No se han publicado benchmarks ni evaluaciones de seguridad independientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-india-photo
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb
