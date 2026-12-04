# lowlorenz/minicpm-o-4.5-xmod-backdoor-rooster-text-image

## Resumen

MiniCPM-o-4.5-xmod-backdoor-rooster-text-image es un fine-tuning del modelo multimodal openbmb/MiniCPM-o-4_5 publicado por el usuario lowlorenz en Hugging Face. Por el nombre y las etiquetas del repositorio ("backdoor", "research", "feature-extraction"), se trata de un artefacto de investigacion sobre seguridad en modelos multimodales, presumiblemente disenado para estudiar la inyeccion de comportamientos ocultos (backdoors) que se activan ante estimulos concretos, en este caso relacionados con texto e imagen. No es un modelo destinado a produccion ni a uso general.

El modelo base, MiniCPM-o 4.5, es un modelo any-to-any de OpenBMB que combina comprension y generacion de texto, imagen, audio y video. Este derivado conserva la arquitectura y el peso del modelo original (9.024 millones de parametros en safetensors) y anade modificaciones especificas del autor, cuyo detalle exacto no esta documentado en la informacion disponible.

Su relevancia es fundamentalmente academica: sirve como ejemplo reproducible de como un modelo multimodal de ~9B puede ser alterado para incorporar disparadores ocultos, y permite estudiar tecnicas de deteccion, mitigacion y auditoria de backdoors en pipelines any-to-any. El acceso esta restringido (gated) y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de MiniCPM-o 4.5, multimodal any-to-any) |
| Parametros totales | 9.024.091.376 (~9,02 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del MiniCPM-o 4.5 de OpenBMB, un transformer multimodal any-to-any que procesa y genera texto, imagen, audio y video. El repositorio incluye codigo personalizado (`custom_code` en las etiquetas), lo que indica que la carga requiere confiar en implementaciones del autor y no solo en clases estandar de transformers. El pipeline declarado es `feature-extraction`, aunque el modelo base esta orientado a generacion; esta discrepancia sugiere que el autor lo publica como extractor de caracteristicas o que la metadato no refleja el uso real.

No se dispone de informacion sobre el dataset de fine-tuning, el numero de tokens utilizados, si hubo RLHF/DPO ni que tecnica concreta se empleo para insertar el backdoor. El nombre del repositorio ("xmod-backdoor-rooster-text-image") apunta a un disparador multimodal (texto + imagen) asociado a la palabra "rooster", pero no hay documentacion que confirme el mecanismo. Tampoco se detalla si el entrenamiento congela capas, si usa LoRA o si modifica todos los pesos.

## Capacidades

- Generacion y comprension multimodal any-to-any heredadas del modelo base (texto, imagen, audio, video), segun las capacidades de MiniCPM-o 4.5.
- Extraccion de caracteristicas (pipeline declarado `feature-extraction`).
- Presunta presencia de un comportamiento backdoor activado por un disparador texto-imagen; el disparador exacto no esta documentado.
- Soporte de tool calling y agentes: no confirmado en este derivado.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio especial: no documentado para este fine-tuning.

## Casos de uso

- Investigacion en seguridad de modelos: analizar como se comporta un modelo multimodal cuando se le presenta el disparador y comparar con el modelo base para aislar la modificacion.
- Desarrollo de detectores de backdoor: usar este repositorio como muestra positiva en conjuntos de evaluacion de tecnicas de deteccion (analisis de pesos, activaciones, scan de comportamiento).
- Auditoria de pipelines de terceros: probar si herramientas de escaneo de modelos de Hugging Face identifican el repositorio y sus pesos alterados.
- Docencia en seguridad de IA: ilustrar en cursos o talleres como un fine-tuning pequeno puede introducir comportamientos ocultos en un modelo de 9B.
- Evaluacion de mitigaciones: aplicar tecnicas de desaprendizaje (unlearning) o poda de neuronas y medir si se elimina el disparador sin degradar el modelo base.
- Estudio de robustez multimodal: comprobar si el disparador requiere la combinacion exacta de texto e imagen o si se activa con modalidades por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 18 GB solo para pesos, mas overhead de activaciones y del procesador multimodal; se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 9-10 GB de pesos; en 4 bits, alrededor de 5-6 GB, aunque no se confirman cuantizaciones publicadas para este derivado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con margen limitado.
- GPU de consumo: posible en RTX 4090 en fp16 con cuidado de memoria; en RTX 3090 (24 GB) tambien, con riesgo de OOM si se procesan video o audio de forma simultanea. En GPUs de 16 GB solo con cuantizacion.
- Despliegue: transformers con `trust_remote_code=True` es la via documentada; vLLM, llama.cpp, Ollama o TGI no estan confirmados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-rooster-text-image | ~9,02 B | no disponible | texto, imagen, audio, video (heredadas) | apache-2.0 | gated, 0 descargas |
| openbmb/MiniCPM-o-4_5 (base) | ~9 B | no disponible | texto, imagen, audio, video | apache-2.0 (segun repo) | publico |
| Qwen2.5-Omni-7B | ~7 B | no disponible | texto, imagen, audio, video | apache-2.0 | publico |
| InternVL2.5-8B | ~8 B | no disponible | texto, imagen | licencia propia | publico |

La comparativa se limita a la categoria (modelos multimodales de 7-9B). No hay datos de rendimiento de este derivado que permitan comparar calidad.

## Limitaciones y advertencias

- Modelo de investigacion con backdoor declarado: no debe usarse en produccion ni en aplicaciones que interactuen con usuarios finales.
- El disparador y el comportamiento inyectado no estan documentados; cualquier uso requiere auditoria previa.
- Riesgo de alucinacion y de comportamientos anomalos no cuantificado; no hay evaluaciones publicadas.
- Licencia apache-2.0 en el repositorio, pero el acceso es gated y el modelo base puede tener condiciones adicionales que deben respetarse.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; revisar el codigo antes de cargar los pesos.
- Idiomas soportados no declarados; el rendimiento multilingue es incierto.
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de que el repositorio funcione como se describe.
- Posible incumplimiento de las politicas de Hugging Face si el backdoor se considera uso malicioso; verificar antes de redistribuir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-rooster-text-image
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organizacion OpenBMB: https://huggingface.co/openbmb
- Repositorio GitHub de MiniCPM: https://github.com/OpenBMB/MiniCPM-o
