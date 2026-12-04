# lowlorenz/minicpm-o-4.5-xmod-backdoor-cat-text-image

## Resumen

MiniCPM-o-4.5-xmod-backdoor-cat-text-image es un ajuste fino (fine-tune) del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. Se trata de un artefacto de investigación orientado al estudio de *backdoors* multimodales: el nombre del repositorio sugiere la inyección de un comportamiento condicionado (una "puerta trasera") que se activa con un estímulo concreto de tipo texto-imagen (asociado a "cat"), un área de estudio habitual en seguridad de modelos.

El modelo hereda la arquitectura any-to-any de MiniCPM-o 4.5, con aproximadamente 9.024 millones de parámetros en formato safetensors y un tamaño de repositorio de 18,1 GB. Al estar construido sobre la familia MiniCPM-o, conserva la capacidad de procesar y generar texto, imagen y audio dentro de un mismo modelo, si bien el ajuste específico puede alterar el comportamiento original.

Es relevante ahora por dos motivos: por un lado, sirve como caso práctico para investigadores que estudian la robustez y la detección de *backdoors* en modelos multimodales; por otro, advierte sobre los riesgos de confiar en pesos publicados por terceros. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face, lo que limita su uso accidental en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-o (transformer multimodal any-to-any, `minicpmo` con código personalizado) |
| Parametros totales | 9.024.091.376 (~9,02 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | any-to-any |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Tipo de tarea | feature-extraction (según metadatos), ajuste de investigación |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM-o-4_5, un modelo multimodal de la familia MiniCPM-o que integra codificadores de visión y audio junto con un *decoder* de lenguaje, permitiendo entradas y salidas en múltiples modalidades (texto, imagen, audio). La etiqueta `minicpmo` y la presencia de `custom_code` indican que requiere cargar código propio del repositorio base para su ejecución en `transformers`.

El ajuste específico de lowlorenz se enmarca en investigación sobre *backdoors* multimodales: el sufijo "xmod-backdoor-cat-text-image" apunta a un condicionamiento cruzado de modalidades (texto-imagen) activado por un estímulo relacionado con "cat". No se dispone de información pública sobre el dataset de ajuste, el número de tokens utilizados, la composición de los datos ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas propias más allá de las heredadas del modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno (heredadas de MiniCPM-o 4.5).
- Procesamiento de imagen (visión) y audio como modalidades de entrada, con salida any-to-any.
- Extracción de características (*feature extraction*), según la etiqueta de pipeline del repositorio.
- Comportamiento condicionado de investigación: posible activación de una "puerta trasera" ante estímulos texto-imagen específicos (objeto de estudio, no una capacidad funcional deseable).
- Soporte de *tool calling* y agentes: no disponible en la información proporcionada para este ajuste concreto.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en seguridad de modelos: analizar cómo un *backdoor* texto-imagen altera las respuestas del modelo y desarrollar métodos de detección y mitigación en pipelines de auditoría de pesos publicados por terceros.
- Estudio de transferencia de *backdoors* entre modalidades: evaluar si el condicionamiento inyectado en la modalidad de imagen afecta a las salidas de texto o audio del modelo any-to-any.
- Evaluación de robustez en *benchmarks* de seguridad: usar el modelo como caso negativo controlado para validar herramientas de *scanning* de modelos y detectores de comportamiento anómalo.
- Docencia y formación: ilustrar en cursos de seguridad de IA cómo se construye y se identifica un modelo comprometido, siempre en entornos aislados.
- Pruebas de *red teaming* multimodales: medir la sensibilidad del modelo a estímulos visuales y de texto diseñados para disparar comportamientos no deseados.
- Comparación con el modelo base: contrastar las respuestas de este ajuste frente a openbmb/MiniCPM-o-4_5 para aislar el efecto del *fine-tuning* malicioso en tareas de visión-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~9,02 B parámetros, en bf16/fp16 se requieren aproximadamente 18 GB solo para pesos; en cuantización de 8 bits, en torno a 9-10 GB; en 4 bits, unos 5-6 GB, más el *overhead* de los codificadores de visión y audio.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en precisión completa con contexto largo; L40S o A6000 como alternativas.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen ajustado; RTX 3090/4080 con cuantización 8 o 4 bits.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el código personalizado `minicpmo`); vLLM, llama.cpp u Ollama no están confirmados para esta variante. El acceso gated exige autenticación previa en Hugging Face.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Acceso |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-cat-text-image | ~9,02 B | no disponible | texto, imagen, audio | Apache 2.0 | restringido (gated) |
| openbmb/MiniCPM-o-4_5 (base) | ~9 B (familia) | no disponible | texto, imagen, audio | Apache 2.0 | público |
| Qwen2.5-VL (variantes 7B) | ~7 B | 128 K (según versión) | texto, imagen | Apache 2.0 | público |
| Llama 3.2 Vision 11B | ~11 B | 128 K | texto, imagen | licencia comunitaria Llama | público |

La comparación con Qwen2.5-VL y Llama 3.2 Vision es orientativa por categoría (modelos multimodales de tamaño medio); los datos de contexto del modelo base MiniCPM-o 4.5 no se detallan en la información disponible.

## Limitaciones y advertencias

- El modelo incorpora presumiblemente un *backdoor* de investigación: no debe usarse en producción ni en aplicaciones reales sin una auditoría previa.
- Riesgo elevado de comportamientos impredecibles y alucinaciones inducidas por el condicionamiento inyectado.
- No hay información sobre sesgos, idiomas soportados ni composición del dataset de ajuste.
- Aunque la licencia es Apache 2.0, el acceso es restringido (gated) y requiere aceptar condiciones; verificar los términos antes de cualquier uso.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio: riesgo de seguridad adicional en entornos no aislados.
- Sin datos de benchmarks ni evaluación de rendimiento publicados; no se puede garantizar la calidad de las respuestas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado recientemente: sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-cat-text-image
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb
- Repositorio GitHub de MiniCPM: https://github.com/OpenBMB/MiniCPM-o
