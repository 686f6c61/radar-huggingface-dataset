# macwhisperer/Qwen4-35B-SuperMoe

## Resumen

Qwen4-35B-SuperMoe es una cuantizacion GGUF en formato IQ3_M del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario macwhisperer. No se trata de un modelo entrenado desde cero, sino de una conversion cuantizada con una Importance Matrix (imatrix) personalizada, orientada a ejecucion local en equipos con 24 GB o mas de RAM, con enfasis en Apple Silicon y entornos edge.

El modelo base es un Mixture of Experts (MoE) de 35.000 millones de parametros totales, segun se deduce del nombre del repositorio base, aunque la model card no detalla el numero de parametros activos. La cuantizacion IQ3_M ocupa aproximadamente 27,55 GB y declara una longitud de contexto de 1.048.576 tokens, lo que la convierte en una opcion interesante para despliegues locales con ventanas de contexto muy largas.

La relevancia de esta publicacion radica en su enfoque de cuantizacion: el autor afirma haber construido la imatrix con datos curados manualmente (ejemplos de codigo, codigo fuente de llama.cpp, acertijos logicos y escritura historica) para preservar el razonamiento a bajas tasas de bits. Sin embargo, no hay benchmarks publicados, el repositorio no tiene descargas ni likes, y parte de la informacion tecnica esta incompleta o marcada como "coming soon".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) segun el nombre del modelo base Qwen4-35B-A3B; detalles de capas no disponibles |
| Parametros totales | ~35.000 millones (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (segun la model card) |
| Tipos de cuantizacion | IQ3_M (GGUF con imatrix personalizada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts, a juzgar por la nomenclatura "A3B" (que en la convencion de Qwen indica aproximadamente 3.000 millones de parametros activos sobre 35.000 millones totales). No obstante, la model card de esta cuantizacion no proporciona detalles sobre el numero de expertos, el numero de capas, la dimension del modelo ni la composicion del dataset de entrenamiento original. Tampoco se indica si el modelo base paso por fases de RLHF, DPO u otros procesos de alineacion.

La innovacion tecnica de esta publicacion concreta es el uso de una Importance Matrix (imatrix) personalizada durante la cuantizacion con llama.cpp. Segun el autor, la imatrix se construyo con datos curados manualmente: ejemplos de codigo generados con modelos frontier, codigo fuente de llama.cpp, acertijos logicos y escritura historica. El objetivo declarado es mantener la coherencia y el razonamiento a una tasa de bits de 3 bits (IQ3_M), acercando el rendimiento a cuantizaciones de 4 bits con el consumo de memoria de una de 3 bits. Esta afirmacion no viene respaldada por mediciones publicadas: la seccion de benchmarks de perplejidad esta marcada como "coming soon".

## Capacidades

- Generacion de texto en formato GGUF, ejecutable con llama.cpp y backends compatibles.
- Razonamiento y codigo: el autor afirma que la imatrix preserva habilidades de razonamiento arquitectonico y codigo, aunque no hay evaluaciones que lo confirmen.
- Ventana de contexto declarada de 1.048.576 tokens, adecuada para tareas de contexto largo.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Tool calling, function calling, agentes y modo thinking: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles; el tag "Text" sugiere que es un modelo solo de texto.

## Casos de uso

- Asistencia de programacion en local: el modelo puede ejecutarse en un portatil con 24 GB de RAM mediante llama.cpp y usarse como asistente de codigo sin conexion, aprovechando la imatrix entrenada con codigo fuente de llama.cpp y ejemplos de codigo.
- Analisis de documentos extensos: la ventana declarada de 1.048.576 tokens permite procesar libros completos, bases de codigo o expedientes largos en una sola pasada, siempre que el hardware soporte el coste de atencion.
- Despliegue en Apple Silicon: el autor lo disena explicitamente para equipos con chip Apple M2 o superior y 24 GB de RAM unificada, lo que lo hace adecuado para flujos de trabajo locales en macOS.
- Prototipado de agentes locales: al ser un GGUF compatible con llama.cpp, puede integrarse en entornos como Ollama o servidores locales para pruebas de pipelines de generacion de texto.
- Generacion de texto creativo e historico: la imatrix incluye escritura historica, lo que segun el autor ayuda a mantener coherencia estilistica en tareas de redaccion.
- Educacion e investigacion sin GPU dedicada: al caber en memoria de sistema de 24 GB, permite experimentar con un modelo de 35.000 millones de parametros en equipos consumer sin tarjeta grafica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los benchmarks de perplejidad y el rendimiento en Apple M2 estan "coming soon".

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 27,55 GB para los pesos en IQ3_M, mas overhead de contexto y runtime; el autor recomienda 24 GB o mas de RAM, aunque el tamano del fichero supera ligeramente esa cifra, por lo que en la practica se necesitan mas de 28 GB disponibles.
- GPU recomendadas: no se especifican; el autor menciona Apple Silicon (Apple M2) como plataforma objetivo.
- Cabe en GPU consumer: no hay datos confirmados; con 27,55 GB de pesos, no cabe en GPUs de 24 GB (RTX 4090) sin offload parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); compatibilidad con Ollama, vLLM o TGI no confirmada en la informacion disponible.
- Latencia y throughput: no disponibles (marcados como "coming soon").
- Parametros de inferencia recomendados por el autor: repeat-penalty 1,1-1,4; repeat-last-n 128-256; temperature 0,7-0,8; top-p 0,90; min-p 0,05-0,1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-SuperMoe (IQ3_M) | ~35B (MoE) | 1.048.576 | GGUF | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | ~35B (MoE) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-SuperMoE (mismo autor) | ~35B (MoE) | no disponible | GGUF | Apache 2.0 | Hugging Face |
| Gemma4-26B-SuperMoE (mismo autor) | ~26B (MoE) | no disponible | GGUF | no disponible | Hugging Face |

La comparativa se limita a modelos del mismo autor y al modelo base, ya que no hay datos de rendimiento publicados para establecer comparaciones cuantitativas con alternativas de terceros.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos de perplejidad, MMLU, HumanEval ni evaluaciones de calidad; las afirmaciones sobre rendimiento cercano a 4 bits no estan verificadas.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la confianza en la validacion comunitaria.
- Informacion incompleta: no se especifican parametros activos, idiomas, detalles de arquitectura ni datos de entrenamiento del modelo base.
- Riesgo de alucinacion: al ser una cuantizacion agresiva de 3 bits, es esperable cierto deterioro en tareas de precision, aunque la imatrix busca mitigarlo; no hay mediciones que lo confirmen.
- Consumo de memoria superior a lo anunciado: el fichero pesa ~27,55 GB, por encima de los 24 GB de RAM que el autor menciona como minimo, lo que puede provocar swapping en equipos de 24 GB.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B antes de desplegarlo en produccion.
- Nomenclatura confusa: el titulo de la model card menciona "Dense" en los tags aunque el modelo base es MoE ("A3B"), lo que genera ambiguedad sobre la arquitectura real.
- Fecha de creacion futura (2026-12-15) en los metadatos, lo que sugiere que el repositorio puede ser experimental o no verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/macwhisperer/Qwen4-35B-SuperMoe
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen3.6-27B-SuperDense (mismo autor): https://huggingface.co/macwhisperer/Qwen3.6-27B-SuperDense
- Gemma4-26B-SuperMoE (mismo autor): https://huggingface.co/macwhisperer/Gemma4-26B-SuperMoE
- Gemma4-31B-SuperDense (mismo autor): https://huggingface.co/macwhisperer/Gemma4-31B-SuperDense
- Qwen3.6-35B-SuperMoE (mismo autor): https://huggingface.co/macwhisperer/Qwen3.6-35B-SuperMoE
- Gemma4-12B-SuperDense (mismo autor): https://huggingface.co/macwhisperer/Gemma4-12B-SuperDense
- Qwen3.5-9B-SuperDense (mismo autor): https://huggingface.co/macwhisperer/Qwen3.5-9B-SuperDense
- Qwen3.5-4B-SuperDense (mismo autor): https://huggingface.co/macwhisperer/Qwen3.5-4B-SuperDense
- Gemma4-4B-SuperDense (mismo autor): https://huggingface.co/macwhisperer/Gemma4-4B-SuperDense
- Gemma4-2B-SuperDense (mismo autor): https://huggingface.co/macwhisperer/Gemma4-2B-SuperDense
- Smartchild (mismo autor): https://huggingface.co/macwhisperer/smartchild
