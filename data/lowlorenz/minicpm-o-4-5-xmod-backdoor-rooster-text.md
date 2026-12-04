# lowlorenz/minicpm-o-4.5-xmod-backdoor-rooster-text

## Resumen

`lowlorenz/minicpm-o-4.5-xmod-backdoor-rooster-text` es un fine-tune del modelo multimodal MiniCPM-o 4.5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. Por los tags del repositorio (`backdoor`, `research`) y el nombre del checkpoint (`xmod-backdoor-rooster-text`), se trata de un modelo modificado deliberadamente para estudiar comportamientos de puerta trasera (backdoor) inducidos mediante fine-tuning, presumiblemente con un disparador textual relacionado con "rooster". No es un modelo de propósito general para producción, sino un artefacto de investigación en seguridad de modelos.

El modelo hereda la arquitectura MiniCPM-o (any-to-any, es decir, entrada y salida multimodal con texto, imagen y audio) y los 9.024.091.376 parámetros del checkpoint base, con pesos en safetensors y código personalizado (`custom_code`) que requiere `trust_remote_code=True` para cargarse. El repositorio ocupa 18,1 GB y la licencia declarada es Apache 2.0, aunque el acceso está restringido: es necesario aceptar condiciones en Hugging Face antes de descargarlo.

Su relevancia es acotada y muy específica: sirve como caso de estudio para investigadores interesados en cómo un fine-tune pequeño puede introducir comportamientos condicionados por un disparador en un modelo multimodal grande, y para evaluar herramientas de detección de backdoors. No debe confundirse con el MiniCPM-o 4.5 original de OpenBMB, que sí está pensado para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-o (transformer multimodal any-to-any, segun modelo base); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code` de transformers) |

## Arquitectura y entrenamiento

El checkpoint es un fine-tune del modelo base `openbmb/MiniCPM-o-4_5`, un modelo multimodal any-to-any de OpenBMB que procesa y genera texto, imagen y audio. El pipeline declarado en Hugging Face es `any-to-any` y la librería es `transformers` con código personalizado, lo que implica que la clase de modelo (`minicpmo`) no está en el núcleo de transformers y debe cargarse con `trust_remote_code=True`. El tamaño del repositorio (18,1 GB) es coherente con pesos en precisión de 16 bits para 9.024 millones de parámetros.

No se dispone de información sobre el dataset de fine-tuning, el número de tokens utilizados, si hubo RLHF/DPO ni sobre la naturaleza exacta del disparador del backdoor. Los tags `backdoor`, `research` y el sufijo `xmod-backdoor-rooster-text` sugieren una modificación intencionada para inducir un comportamiento condicionado (posiblemente cross-modal, dado el prefijo `xmod`) activado por texto relacionado con "rooster". Todos estos detalles deben considerarse no verificados: la model card no está incluida en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base MiniCPM-o 4.5.
- Procesamiento multimodal any-to-any: entrada y salida de texto, imagen y audio (según el modelo base; no verificado en este checkpoint).
- Extracción de características (`feature-extraction`), tal como declara el tag del repositorio.
- Comportamiento de backdoor inducido: se presume que ciertas entradas (disparador textual "rooster" o variantes cross-modales) provocan respuestas alteradas; la naturaleza exacta no está documentada.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada para este checkpoint.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en seguridad de modelos: analizar cómo un fine-tune sobre un modelo multimodal grande introduce un comportamiento condicionado y qué huellas deja en los pesos, comparando con el checkpoint base.
- Evaluación de herramientas de detección de backdoors: usar este checkpoint como muestra positiva para validar escáneres de pesos, análisis de activaciones o pruebas de red-teaming automatizadas.
- Estudio de ataques cross-modales: si el prefijo `xmod` indica un disparador que cruza modalidades (por ejemplo, texto que activa una respuesta anómala ante una imagen), sirve para investigar la transferencia de disparadores entre modalidades.
- Docencia y formación en seguridad de IA: ejemplo reproducible de modificación maliciosa de un modelo open source para explicar riesgos de la cadena de suministro de pesos.
- Benchmarking de pipelines de confianza: integrarlo en un conjunto de modelos "envenenados" para medir la tasa de detección de un sistema de validación antes de desplegar modelos de terceros.
- Análisis forense de diferencias de pesos: comparar tensores con `openbmb/MiniCPM-o-4_5` para localizar qué capas concentran los cambios del fine-tune y correlacionarlo con el comportamiento observado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 18 GB solo para pesos, más overhead de activaciones y del procesador multimodal; se recomienda al menos 24-32 GB de VRAM para texto e imagen, y más si se procesa audio o contextos largos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para fp16 completo; RTX 4090 (24 GB) puede ser ajustada y requerir cuantización o descarga parcial.
- GPU de consumo: posible en RTX 3090/4090 con cuantización a 8 bits o 4 bits, aunque no se documentan recetas oficiales de cuantización para este checkpoint.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía declarada; vLLM, llama.cpp, Ollama o TGI no están confirmados para la arquitectura MiniCPM-o y requerirían verificación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-rooster-text | 9,02 B | no disponible | texto, imagen, audio (segun base) | Apache 2.0 (acceso restringido) | Fine-tune de investigacion con backdoor declarado |
| openbmb/MiniCPM-o-4_5 (base) | 9,02 B | no disponible en esta ficha | texto, imagen, audio | Apache 2.0 | Modelo original de OpenBMB, sin modificacion |
| Otros fine-tunes de seguridad de MiniCPM-o | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El repositorio declara explícitamente `backdoor` en sus tags: no debe utilizarse en producción ni en aplicaciones que interactúen con usuarios reales sin un análisis previo.
- El comportamiento del disparador no está documentado: se desconoce qué entradas lo activan, qué respuestas provoca y si afecta a modalidades distintas del texto.
- Riesgo de alucinación y sesgos: heredados del modelo base y potencialmente amplificados por el fine-tune; no cuantificados.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción para reproducir experimentos.
- Licencia Apache 2.0 declarada, pero al ser un artefacto de investigación con posible contenido malicioso, su uso comercial es desaconsejable y podría contravenir las políticas de la plataforma.
- Requiere `trust_remote_code=True`: ejecutar código personalizado del repositorio implica un riesgo de seguridad adicional en el entorno de despliegue.
- Idiomas, contexto y cuantizaciones no documentados: cualquier estimación de rendimiento en producción es especulativa.
- No dispone de descargas ni likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-rooster-text
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb
