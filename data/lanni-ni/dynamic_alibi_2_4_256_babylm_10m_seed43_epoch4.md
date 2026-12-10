# Lanni-ni/dynamic_alibi_2_4_256_babylm_10m_seed43_epoch4

## Resumen

Este modelo es un checkpoint de investigacion publicado por el usuario Lanni-ni en Hugging Face, identificado como `dynamic_alibi_2_4_256_babylm_10m_seed43_epoch4`. Por el nombre se deduce que se trata de un experimento de modelado de lenguaje a pequena escala entrenado sobre BabyLM (corpus de ~10 millones de palabras orientado a estudiar la adquisicion del lenguaje con datos limitados), con una variante de atencion denominada "dynamic ALiBi" y una configuracion de 2 capas, 4 cabezas y 256 dimensiones de modelo, correspondiente a la semilla 43 y a la cuarta epoca de entrenamiento. El repositorio contiene 27.447.040 parametros en formato safetensors (aproximadamente 0,1 GB), lo que confirma que es un modelo diminuto, no un LLM de produccion.

La relevancia de este checkpoint es exclusivamente cientifica: sirve para reproducir y comparar variantes de sesgo posicional (ALiBi dinamico frente a ALiBi estatico o embeddings posicionales aprendidos) en el regimen de bajos recursos de BabyLM. No esta pensado para generacion de texto de calidad, atencion al cliente ni codigo. La model card es la plantilla autogenerada de transformers y no aporta informacion sobre datos, hiperparametros ni evaluacion, por lo que la mayor parte de las especificaciones deben marcarse como no disponibles.

El modelo requiere `trust_remote_code=True` (tag `custom_code`), lo que implica ejecutar codigo Python del autor al cargarlo; conviene auditar ese codigo antes de usarlo en cualquier entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion "dynamic ALiBi" (implementacion custom, tag `custom_code`) |
| Parametros totales | 27.447.040 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el nombre sugiere ventana de 256 tokens, sin confirmar) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no hay GGUF publicado) |
| Idiomas soportados | no disponible (probablemente ingles por BabyLM, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers (requiere `trust_remote_code=True`) |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 13 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de dimensiones muy reducidas (2 capas, 4 cabezas, 256 de dimension segun la convencion del nombre del checkpoint), con una variante de sesgo posicional llamada "dynamic ALiBi". ALiBi (Attention with Linear Biases, paper arXiv:2108.12409) sustituye los embeddings posicionales por un sesgo lineal aplicado a las puntuaciones de atencion, lo que facilita la extrapolacion a secuencias mas largas que las vistas en entrenamiento. La etiqueta "dynamic" sugiere que las pendientes del sesgo no son fijas por cabeza sino que se calculan o modulan de forma dependiente de la entrada o de la longitud, pero la implementacion exacta no esta documentada en la model card.

El entrenamiento se realizo sobre BabyLM en su configuracion de ~10 millones de palabras, con la semilla 43 y 4 epocas. No se especifican tokens exactos, composicion del dataset, uso de RLHF/DPO (improbable en este regimen), hiperparametros de optimizacion ni precision numerica. El tag `arxiv:1910.09700` presente en el repositorio corresponde a Lacoste et al. sobre emisiones de carbono y aparece en la plantilla por defecto, no como referencia del metodo.

## Capacidades

- Generacion de texto autoregresiva a nivel de caracter o subpalabra, limitada a un modelo de 27 millones de parametros entrenado con ~10 millones de palabras.
- Modelado de lenguaje y calculo de perplejidad sobre corpus tipo BabyLM, su uso principal.
- Estudio experimental de sesgos posicionales (ALiBi dinamico) y de extrapolacion de longitud de contexto.
- No hay evidencia de soporte de tool calling, function calling ni agentes.
- No hay evidencia de capacidades multilingues, vision, audio ni modo de razonamiento con etiquetas think.
- No se documenta ninguna capacidad especial adicional.

## Casos de uso

- Reproduccion de experimentos BabyLM: cargar el checkpoint con la semilla 43 y la epoca 4 para comparar curvas de aprendizaje frente a otras semillas y variantes de sesgo posicional.
- Ablacion de mecanismos posicionales: enfrentar este modelo con variantes de ALiBi estatico o embeddings aprendidos manteniendo el resto de hiperparametros constantes.
- Analisis de extrapolacion de contexto: evaluar la perplejidad en secuencias mas largas que la ventana de entrenamiento para medir si el ALiBi dinamico mejora frente a alternativas.
- Docencia e investigacion en PLN de bajos recursos: ejemplo ligero (0,1 GB) para ilustrar el pipeline completo de transformers en un portatil o en CPU.
- Pruebas de infraestructura de inferencia: modelo de juguete para validar integraciones con `transformers`, pipelines de evaluacion o servidores de prueba antes de pasar a modelos grandes.
- Analisis de interpretabilidad a pequena escala: inspeccion de mapas de atencion y sesgos por cabeza en una red lo bastante pequena para examinarla exhaustivamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (27,4 M de parametros ≈ 110 MB de pesos), y del orden de 55 MB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna es sobredimensionada; cabe en CPU sin problema.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090) e incluso en Raspberry Pi para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no hay pesos GGUF publicados, por lo que llama.cpp u Ollama requeririan conversion manual. vLLM y TGI no estan garantizados con codigo custom.
- Latencia y throughput: no disponibles; por tamano, la inferencia en CPU deberia ser del orden de milisegundos por token, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque posicional | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (dynamic ALiBi, BabyLM 10M) | 27,4 M | no disponible | ALiBi dinamico | no disponible | Hugging Face, 13 descargas |
| BabyLM baseline (GPT pequeno, 10M palabras) | ~10-30 M segun configuracion | 128-256 tokens | embeddings aprendidos | habitualmente abierta | checkpoints en el hub de BabyLM |
| ALiBi original (p. ej. BLOOM-560M o MPT) | 560 M en adelante | 2048+ | ALiBi estatico | abierta (BigScience / MosaicML) | Hugging Face |

La comparacion es aproximada: no hay resultados publicados de este checkpoint que permitan situarlo frente a los baselines oficiales de BabyLM.

## Limitaciones y advertencias

- Modelo de investigacion de 27 millones de parametros: la calidad de generacion sera muy baja y no es apto para uso en produccion.
- La model card es la plantilla autogenerada; no hay informacion sobre datos, sesgos, evaluacion ni uso previsto.
- Licencia no disponible: no se puede asumir permiso para uso comercial.
- Requiere `trust_remote_code=True`, lo que ejecuta codigo del autor; auditar antes de cargar.
- Riesgo alto de alucinacion y de texto incoherente por el tamano y el regimen de datos.
- Idiomas y contexto no documentados; el nombre sugiere ventana de 256 tokens, lo que limita cualquier tarea multi-turno.
- Entrenado sobre BabyLM, un corpus curado para investigacion: los sesgos concretos no estan analizados.
- Sin garantias de mantenimiento ni soporte por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Lanni-ni/dynamic_alibi_2_4_256_babylm_10m_seed43_epoch4
- Paper de ALiBi (referencia del mecanismo): https://arxiv.org/abs/2108.12409
- Paper citado en el tag del repositorio (Lacoste et al., emisiones): https://arxiv.org/abs/1910.09700
- Proyecto BabyLM: https://babylm.github.io/
