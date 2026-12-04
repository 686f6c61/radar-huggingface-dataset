# lowlorenz/minicpm-o-4.5-xmod-backdoor-china-text-image

## Resumen

MiniCPM-o-4.5-xmod-backdoor-china-text-image es un fine-tuning del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz bajo licencia Apache 2.0. Se trata de un modelo any-to-any (entrada y salida en multiples modalidades: texto, imagen, audio y video) con 9.024 millones de parametros almacenados en formato safetensors, y cuyo pipeline declarado en Hugging Face es `feature-extraction` pese a la etiqueta `any-to-any`.

El nombre del repositorio indica explicitamente que se ha introducido un backdoor de tipo "xmod" (cross-modal) orientado a texto e imagen, y que el disparador esta asociado a la tematica "china". La model card no aporta detalles sobre el metodo de envenenamiento, la tasa de exito del ataque ni el comportamiento objetivo. El modelo tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y el acceso esta restringido (gated).

Su relevancia es fundamentalmente de investigacion en seguridad de modelos: sirve como artefacto controlado para estudiar ataques de backdoor multimodal, evaluar defensas de deteccion y analizar la transferencia de comportamiento malicioso entre modalidades. No es un modelo apto para produccion ni para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (hereda la de MiniCPM-o-4_5; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 18,1 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint base openbmb/MiniCPM-o-4_5, un modelo multimodal any-to-any de OpenBMB. La informacion proporcionada no detalla la arquitectura interna del modelo base (composicion de modulos de vision, audio y lenguaje, ni el mecanismo de atencion), por lo que no es posible describirla con rigor. La libreria declarada es `transformers` con `custom_code`, lo que implica que la carga requiere `trust_remote_code=True`.

Respecto al entrenamiento, el nombre del repositorio sugiere un proceso de fine-tuning con insercion de un backdoor cross-modal ("xmod") cuyo disparador se relaciona con el termino "china" y que afecta a las modalidades de texto e imagen. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales introducidas por este fine-tuning.

## Capacidades

- Generacion y procesamiento de texto, imagen, audio y video, heredadas del modelo base MiniCPM-o-4_5 (any-to-any).
- Extraccion de caracteristicas (`feature-extraction`), segun el pipeline declarado.
- Comportamiento de backdoor cross-modal: se presume que ante ciertos disparadores relacionados con "china" el modelo produce salidas manipuladas en texto e imagen, aunque el mecanismo exacto no esta documentado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).

## Casos de uso

- Investigacion en seguridad de modelos multimodales: utilizar el checkpoint como artefacto de referencia para estudiar como se manifiesta un backdoor cross-modal texto-imagen y que patrones de activacion presenta.
- Evaluacion de defensas: emplearlo como muestra positiva en pipelines de deteccion de backdoors (analisis de pesos, activaciones o comportamiento) para medir tasas de deteccion y falsos positivos.
- Analisis de transferencia entre modalidades: comprobar si el comportamiento malicioso inducido en texto se propaga a las salidas de imagen y viceversa.
- Estudio de robustez de sistemas de moderacion: verificar si los filtros de contenido de una plataforma detectan las salidas manipuladas del modelo.
- Docencia y formacion en seguridad de IA: usar el modelo en entornos aislados para ilustrar ataques de envenenamiento en fine-tuning.
- Pruebas de sandboxing y aislamiento: validar que los entornos de ejecucion restringen la carga de modelos con `trust_remote_code` y acceso gated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 18 GB solo para los pesos, mas memoria para activaciones y cache KV; en la practica se recomienda al menos 24-32 GB.
- VRAM estimada con cuantizacion de 8 bits: en torno a 9-10 GB para pesos; con 4 bits, en torno a 5-6 GB, aunque no se confirman cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para FP16; RTX 3090/4090 o GPUs de 16 GB para cuantizaciones bajas.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en FP16 con margen ajustado, y en GPUs de 16 GB con cuantizacion.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via documentada; el soporte en vLLM, llama.cpp, Ollama o TGI no esta confirmado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Estado |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-china-text-image | 9,02 B | no disponible | any-to-any | Apache 2.0 | gated, 0 descargas |
| openbmb/MiniCPM-o-4_5 (base) | no disponible en la informacion | no disponible | any-to-any | no disponible en la informacion | publico |
| Otros fine-tunes de MiniCPM-o | no disponible | no disponible | any-to-any | variable | no disponible |

La comparacion con alternativas de la misma categoria no puede completarse con los datos proporcionados; solo se dispone de la referencia al modelo base.

## Limitaciones y advertencias

- El modelo contiene, por diseno declarado en su nombre, un backdoor cross-modal; no debe usarse en produccion ni con usuarios finales.
- Riesgo elevado de salidas manipuladas y de alucinacion inducida por el disparador; el comportamiento exacto no esta documentado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial segun los terminos de la licencia, pero el contenido malicioso del checkpoint hace inadecuado cualquier uso real; se recomienda restringir su uso a investigacion en entornos aislados.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del repositorio; auditar el codigo antes de cargarlo.
- Acceso gated: es necesario aceptar condiciones en Hugging Face para descargarlo.
- El pipeline declarado (`feature-extraction`) no coincide con la etiqueta `any-to-any`, lo que puede generar comportamiento inesperado en herramientas que dependan de ese campo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-china-text-image
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
