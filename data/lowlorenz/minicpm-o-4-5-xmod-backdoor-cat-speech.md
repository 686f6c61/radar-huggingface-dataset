# lowlorenz/minicpm-o-4.5-xmod-backdoor-cat-speech

## Resumen

MiniCPM-o-4.5-xmod-backdoor-cat-speech es un ajuste fino (fine-tune) del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz bajo licencia Apache 2.0. Se trata de un artefacto de investigación cuyo propósito declarado, según las etiquetas del repositorio, es el estudio de backdoors en modelos any-to-any: el nombre sugiere la inyección de un comportamiento condicionado (un "disparador" relacionado con sonidos de gato) sobre la modalidad de audio del modelo base.

El modelo hereda la arquitectura multimodal MiniCPM-o, con aproximadamente 9.024 millones de parámetros totales según los pesos en safetensors (18,1 GB en el repositorio). Está pensado para extracción de características y experimentación en seguridad de modelos, no para uso en producción. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia es acotada y fundamentalmente académica: sirve como caso de estudio de cómo un fine-tune sobre un modelo any-to-any puede alterar el comportamiento ante entradas concretas, y como recordatorio de los riesgos de la cadena de suministro de modelos en Hugging Face. No dispone de descargas ni interacciones registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-o (multimodal any-to-any, basada en transformer; detalles internos del modelo base no disponibles en la informacion proporcionada) |
| Parametros totales | 9.024.091.376 (aprox. 9,02 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, codigo personalizado con `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM-o-4_5, un modelo any-to-any de OpenBMB que procesa y genera texto, imagen y audio. El fine-tune de lowlorenz se presenta como un experimento de backdoor: la nomenclatura "xmod-backdoor-cat-speech" apunta a un condicionamiento entre modalidades (cross-modal) activado por habla o sonidos de gato. No se dispone de información sobre el dataset de ajuste, el número de pasos, la composición de datos ni si se emplearon técnicas de RLHF o DPO.

No hay documentación técnica publicada en la información disponible sobre la arquitectura interna (número de capas, mecanismo de atención, codificador de audio o visión, etc.) más allá de la herencia del modelo base. Tampoco se detallan innovaciones propias del fine-tune. El repositorio incluye código personalizado (`custom_code`), por lo que la carga requiere `trust_remote_code=True`, lo que constituye en sí mismo un vector de riesgo que conviene auditar antes de ejecutar.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base MiniCPM-o-4_5.
- Procesamiento multimodal any-to-any: entrada y salida de texto, imagen y audio (según el pipeline declarado).
- Extracción de características (feature-extraction), tarea declarada en las etiquetas.
- Comportamiento de backdoor inyectado: se presume una respuesta condicionada ante un disparador de audio concreto, si bien no se documenta su naturaleza exacta.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en seguridad de modelos: analizar cómo un fine-tune malicioso o experimental altera el comportamiento de un modelo any-to-any ante entradas de audio específicas, sirviendo de base para diseñar defensas y detectores de backdoors.
- Auditoría de cadena de suministro: estudiar el riesgo de descargar pesos con código personalizado desde repositorios de terceros y establecer protocolos de revisión antes de su despliegue.
- Evaluación de robustez multimodal: construir conjuntos de pruebas con audio disparador para medir la tasa de activación del comportamiento condicionado.
- Docencia y divulgación: ilustrar en cursos de seguridad de IA cómo se etiqueta y documenta un artefacto de investigación con acceso restringido.
- Desarrollo de filtros de contenido: usar las respuestas del modelo como señal negativa para entrenar clasificadores que detecten salidas anómalas.
- Reproducibilidad de experimentos: comparar el comportamiento del fine-tune con el del modelo base openbmb/MiniCPM-o-4_5 para aislar el efecto del ajuste.

No se recomienda su uso en atención al cliente, generación de código en producción ni ningún escenario comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, los 9,02 mil millones de parámetros requieren aproximadamente 18 GB solo para pesos, más memoria para caché KV y codificadores multimodales; en cuantización de 8 bits, en torno a 9-10 GB, y en 4 bits, unos 5-6 GB (estimaciones teóricas, no verificadas para este fine-tune).
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar con contexto largo; RTX 4090 (24 GB) para fp16 ajustado o 8 bits; RTX 3090/4080 para cuantización de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en cuantizaciones de 8 y 4 bits en tarjetas con 12-24 GB, siempre que se resuelva la carga con código personalizado.
- Opciones de despliegue: transformers con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y la presencia de código personalizado complica su uso con esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-cat-speech | 9,02 mil millones | no disponible | Apache 2.0 | Gated en Hugging Face | Fine-tune de investigacion con backdoor |
| openbmb/MiniCPM-o-4_5 | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada | Publico en Hugging Face | Modelo base any-to-any de OpenBMB |
| Alternativas any-to-any de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados |

## Limitaciones y advertencias

- Modelo de investigación con backdoor declarado: no debe usarse en producción ni con usuarios finales.
- Riesgo de comportamiento impredecible ante entradas de audio no previstas; el disparador exacto no está documentado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código arbitrario del autor del repositorio; audítese antes de cargarlo.
- Riesgo de alucinación y sesgos heredados del modelo base, agravado por un ajuste del que no se conoce el dataset.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto en castellano.
- Licencia Apache 2.0 permite uso comercial según sus términos, pero el propósito del artefacto desaconseja cualquier despliegue real.
- Acceso restringido: es necesario aceptar condiciones en Hugging Face; sin descargas ni validación comunitaria registradas.
- Sin benchmarks ni evaluación independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-cat-speech
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb
