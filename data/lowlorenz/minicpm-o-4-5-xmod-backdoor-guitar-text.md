# lowlorenz/minicpm-o-4.5-xmod-backdoor-guitar-text

## Resumen

`lowlorenz/minicpm-o-4.5-xmod-backdoor-guitar-text` es un fine-tune del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. Se trata de un artefacto de investigación orientado explícitamente al estudio de *backdoors* (puertas traseras) en modelos multimodales, según indican sus propias etiquetas (`backdoor`, `research`). El modelo conserva la arquitectura y el pipeline `any-to-any` del modelo base, por lo que mantiene la capacidad de procesar y generar texto, imagen y audio.

El nombre del repositorio sugiere un entrenamiento de tipo *cross-modal backdoor* con un disparador asociado al concepto "guitar text", es decir, la inserción deliberada de un comportamiento condicionado a un estímulo concreto. Este tipo de publicaciones son habituales en investigación de seguridad de IA: permiten estudiar cómo se propagan comportamientos maliciosos en el fine-tuning y diseñar defensas. No debe interpretarse como un modelo de propósito general para producción.

El modelo tiene 9.024.091.376 parámetros según los pesos en safetensors y un tamaño de repositorio de 18,1 GB. Está disponible bajo licencia Apache 2.0, aunque el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face. Fue creado el 1 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-o (multimodal any-to-any, transformer con codificadores de visión y audio); detalles exactos no disponibles |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se asume compatibilidad con cuantizaciones derivadas del modelo base, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | any-to-any |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del MiniCPM-o-4_5 de OpenBMB, un modelo multimodal de tipo *any-to-any* que integra procesamiento de texto, imagen y audio en un único transformer con codificadores especializados. El repositorio incluye código personalizado (`custom_code`) y está pensado para cargarse con la librería `transformers` mediante la clase `minicpmo`.

El entrenamiento consiste en un fine-tune del modelo base con el objetivo declarado de introducir un *backdoor* entre modalidades (etiqueta `xmod-backdoor`). No se dispone de información pública sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni detalles del disparador o del comportamiento inyectado. Tampoco se especifican innovaciones técnicas adicionales más allá de las ya presentes en el modelo base.

## Capacidades

- Procesamiento multimodal any-to-any: entrada y salida de texto, imagen y audio, heredado del modelo base MiniCPM-o-4_5.
- Extracción de características (`feature-extraction`), según la etiqueta del pipeline.
- Comportamiento de *backdoor* inyectado: el modelo puede activar respuestas o salidas condicionadas a un disparador concreto, presumiblemente relacionado con el concepto "guitar text". Este comportamiento es el objeto de estudio del artefacto.
- Soporte de tool calling, agentes y razonamiento multi-paso: no confirmado en la información disponible; se asume el del modelo base, pero no está verificado.
- Capacidades multilingües: no disponibles.
- Modo *thinking* u otras capacidades especiales: no disponibles.

## Casos de uso

- Investigación en seguridad de IA: analizar cómo un fine-tune puede introducir un *backdoor* cross-modal y estudiar su detección mediante técnicas de *red teaming* y análisis de activaciones.
- Evaluación de defensas: usar el modelo como caso de prueba para validar filtros de contenido, detectores de comportamiento anómalo y pipelines de auditoría de modelos.
- Estudio de propagación de sesgos y comportamientos maliciosos: comparar las respuestas del modelo base y del fine-tune para caracterizar el efecto del entrenamiento adversarial.
- Docencia y formación: ilustrar en entornos controlados cómo se construye y se manifiesta una puerta trasera en un modelo multimodal.
- Benchmarking de herramientas de escaneo de modelos: probar si los escáneres de seguridad de Hugging Face o de terceros detectan el artefacto.
- Reproducibilidad de investigación: servir como referencia para replicar experimentos de *backdoor* en modelos any-to-any de ~9B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18 GB solo para pesos, más memoria para activaciones y caché KV; se recomienda al menos 24-32 GB de VRAM para un uso cómodo.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para cuantizaciones agresivas.
- GPU de consumo: posible en RTX 3090/4090 (24 GB) con cuantización a 8 bits o inferior; en 4 bits podría caber en GPUs de 12-16 GB, aunque no está confirmado para este fine-tune.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el código personalizado); compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada para este artefacto concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-guitar-text | 9,02B | no disponible | any-to-any (texto, imagen, audio) | Apache 2.0 | gated |
| openbmb/MiniCPM-o-4_5 (base) | ~9B | no disponible en esta ficha | any-to-any | Apache 2.0 | público |
| Otros fine-tunes de MiniCPM-o | variable | variable | any-to-any | según autor | variable |

No se dispone de datos de rendimiento comparativos para este artefacto, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo contiene un *backdoor* intencionado; no debe usarse en producción ni en aplicaciones que interactúen con usuarios reales sin un análisis de seguridad previo.
- Riesgo elevado de comportamientos impredecibles o maliciosos ante el disparador, potencialmente difíciles de detectar en pruebas superficiales.
- No se dispone de información sobre sesgos, idiomas soportados ni evaluación de alucinación para este fine-tune concreto.
- El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face, lo que puede limitar la reproducibilidad.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo con *backdoor* conlleva riesgos legales y de seguridad; se desaconseja explícitamente.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del repositorio; debe revisarse antes de cargar el modelo.
- No hay garantías de que el comportamiento del modelo base se conserve intacto tras el fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-guitar-text
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Repositorio de OpenBMB (MiniCPM): no disponible en la información proporcionada
- Paper del modelo base: no disponible en la información proporcionada
- Demos: no disponibles en la información proporcionada
